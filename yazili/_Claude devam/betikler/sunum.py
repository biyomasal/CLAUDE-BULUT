"""PowerPoint sunumu: soru PDF'den birebir görüntü, işaretler ve cevaplar üstünde düzenlenebilir nesne, tıklamayla canlanır.
python sunum.py <sınıf> <YAZILI klasörü> <çıktı.pptx>"""
import sys, io, importlib
from motor import *
from ortak import sayfa, bul, kaynak, numaralar, yerlesim, parcala, pymupdf
from pptx.dml.color import RGBColor
from PIL import ImageDraw
SIN = int(sys.argv[1]); KOK = sys.argv[2]; I = importlib.import_module(f'icerik{SIN}')
MUR, VUR = RGBColor(24, 58, 158), RGBColor(208, 32, 72); KIR = T.ACCENT_5
CX, CY, CW, CH = .3, .95, 9.95, 6.1            # kâğıt alanı (inç)
PNS = 'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"'

class Canli:
    """Tıklama sırası: her adım = [(şekil no, etki, süre ms)], adım içindekiler art arda oynar"""
    def __init__(s): s.adim = []; s.n = 2
    def yeni(s, *o): s.adim.append(list(o))
    def id(s): s.n += 1; return s.n
    def etki(s, sid, tip, ms, ilk, bek):
        pid, sub, sinif = {'sil': (22, 8, 'entr'), 'zoom': (23, 16, 'entr'), 'yok': (10, 0, 'exit'), 'sol': (10, 0, 'entr'), 'dus': (2, 1, 'entr'), 'salla': (32, 0, 'emph')}[tip]
        hd = f'<p:cBhvr><p:cTn id="{{}}" dur="{ms}"{{}}/><p:tgtEl><p:spTgt spid="{sid}"/></p:tgtEl>{{}}</p:cBhvr>'
        ic = '' if tip == 'salla' else ('' if sinif == 'exit' else f'<p:set><p:cBhvr><p:cTn id="{s.id()}" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn><p:tgtEl><p:spTgt spid="{sid}"/></p:tgtEl><p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr><p:to><p:strVal val="visible"/></p:to></p:set>')
        def anim(at, a, b): return f'<p:anim calcmode="lin" valueType="num"><p:cBhvr additive="base"><p:cTn id="{s.id()}" dur="{ms}" fill="hold"/><p:tgtEl><p:spTgt spid="{sid}"/></p:tgtEl><p:attrNameLst><p:attrName>{at}</p:attrName></p:attrNameLst></p:cBhvr><p:tavLst><p:tav tm="0"><p:val><p:{a}</p:val></p:tav><p:tav tm="100000"><p:val><p:{b}</p:val></p:tav></p:tavLst></p:anim>'
        if tip == 'sil': ic += f'<p:animEffect transition="in" filter="wipe(left)">{hd.format(s.id(), "", "")}</p:animEffect>'
        if tip == 'sol': ic += f'<p:animEffect transition="in" filter="fade">{hd.format(s.id(), "", "")}</p:animEffect>'
        if tip == 'zoom': ic += anim('ppt_w', 'fltVal val="0"/>', 'strVal val="#ppt_w"/>') + anim('ppt_h', 'fltVal val="0"/>', 'strVal val="#ppt_h"/>')
        if tip == 'dus': ic += anim('ppt_x', 'strVal val="#ppt_x"/>', 'strVal val="#ppt_x"/>') + anim('ppt_y', 'strVal val="0-#ppt_h/2"/>', 'strVal val="#ppt_y"/>')
        if tip == 'salla':
            for j, a in enumerate((120000, -240000, 240000, -240000, 120000)): ic += f'<p:animRot by="{a}"><p:cBhvr><p:cTn id="{s.id()}" dur="{ms//5}" fill="hold"><p:stCondLst><p:cond delay="{j*ms//5}"/></p:stCondLst></p:cTn><p:tgtEl><p:spTgt spid="{sid}"/></p:tgtEl><p:attrNameLst><p:attrName>r</p:attrName></p:attrNameLst></p:cBhvr></p:animRot>'
        return (f'<p:par><p:cTn id="{s.id()}" fill="hold"><p:stCondLst><p:cond delay="{bek}"/></p:stCondLst><p:childTnLst><p:par><p:cTn id="{s.id()}" presetID="{pid}" presetClass="{sinif}" presetSubtype="{sub}" fill="hold" '
                f'nodeType="{"clickEffect" if ilk else "afterEffect"}"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>{ic}</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>')
    def bitir(s, sl):
        if not s.adim: return
        x = ''
        for ad in s.adim:
            y = ''; bek = 0
            for j, (sid, tip, ms) in enumerate(ad): y += s.etki(sid, tip, ms, j == 0, bek); bek += ms
            x += f'<p:par><p:cTn id="{s.id()}" fill="hold"><p:stCondLst><p:cond delay="indefinite"/></p:stCondLst><p:childTnLst>{y}</p:childTnLst></p:cTn></p:par>'
        e = parse_xml(f'<p:timing {PNS}><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst><p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>{x}</p:childTnLst></p:cTn><p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst><p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq></p:childTnLst></p:cTn></p:par></p:tnLst></p:timing>')
        for i, z in enumerate(e.iter(qn('p:cTn')), 1): z.set('id', str(i))      # belge sırasına göre numara
        t = sl._element.find(qn('p:transition')); t.addnext(e)

def gecis(sl, k):
    g = ['<p:push dir="l"/>', '<p:cover dir="d"/>', '<p:circle/>', '<p:wheel spokes="1"/>', '<p:split orient="vert" dir="out"/>', '<p:wipe dir="r"/>'][k % 6]
    t = sl._element.find(qn('p:transition')); [t.remove(c) for c in list(t)]; t.append(parse_xml(g.replace('/>', f' {PNS}/>', 1)))

def balon(d, s, y, h, bas, t, renk, tc):
    q = d.sekil(s.shapes, M.ROUNDED_RECTANGLE, 10.5, y, 2.55, h, renk, r=.15, ad=bas); z = fit(t, 2.25, h - .55, 17, 13)
    d.koy(q.text_frame, bas, 18, tc, True, A.LEFT, V.MIDDLE, .14); p = q.text_frame.add_paragraph(); r = p.add_run(); r.text = t; r.font.size = Pt(z); r.font.color.theme_color = tc; return q

def soru(d, k, q):
    oku = q['tip'] == 'oku'
    if not oku: d.n += 1
    ad = 'METİN' if oku else f'SORU {d.n}'; s = d.yeni('Cevap', ad, ''); gecis(s, k); c = Canli(); tt = s.shapes.title
    tt.left, tt.top, tt.width, tt.height = [Inches(v) for v in (.3, .16, 1.9, .64)]; tt.text_frame.paragraphs[0].runs[0].font.size = Pt(24); tt.text_frame.paragraphs[0].runs[0].font.color.theme_color = LT; tt.text_frame.paragraphs[0].alignment = A.CENTER
    tt._element.spPr.append(parse_xml(f'<a:prstGeom {PNS} prst="roundRect"><a:avLst><a:gd name="adj" fmla="val 50000"/></a:avLst></a:prstGeom>')); tt.fill.solid(); tt.fill.fore_color.theme_color = ANA
    d.sekil(s.shapes, M.ROUNDED_RECTANGLE, 11.85, .22, 1.2, .54, SARI, q['kod'], 18, DK, r=.27)
    pg = sayfa(KOK, SIN, q['pdf']); K = q['kirp']; o = min(CW / (K[2] - K[0]), CH / (K[3] - K[1])); w, h = (K[2] - K[0]) * o, (K[3] - K[1]) * o; x0, y0 = CX + (.05 if 'bilgi' in q else (CW - w) / 2), CY + (CH - h) / 2
    pt = o * 72                                  # PDF puntosu -> slayt puntosu
    kg = d.sekil(s.shapes, M.RECTANGLE, x0 - .05, y0 - .05, w + .1, h + .1, LT, ad='Kâğıt'); kg.line.color.theme_color = ANA; kg.line.width = Pt(1.25)
    im = pg.get_pixmap(dpi=300, clip=pymupdf.Rect(K), alpha=False); g = Image.frombytes('RGB', (im.width, im.height), im.samples); z = ImageDraw.Draw(g)
    for a in numaralar(pg, K): z.rectangle([(a[0] - K[0]) * 300 / 72, (a[1] - K[1]) * 300 / 72, (a[2] - K[0]) * 300 / 72, (a[3] - K[1]) * 300 / 72], fill='white')
    im = io.BytesIO(); g.save(im, 'PNG'); im = im.getvalue(); r = s.shapes.add_picture(io.BytesIO(im), Inches(x0), Inches(y0), Inches(w), Inches(h)); r.name = 'MEB sorusu'
    r._element.nvPicPr.cNvPr.set('descr', ' '.join(pg.get_text(clip=pymupdf.Rect(K)).split()))
    X = lambda v: x0 + (v - K[0]) * o; Y = lambda v: y0 + (v - K[1]) * o
    isr = []
    for m in q['sari']:
        a = bul(pg, m, K)[0]; e = d.sekil(s.shapes, M.RECTANGLE, X(a[0] - 1.5), Y(a[1] + 1), (a[2] - a[0] + 3) * o, (a[3] - a[1] - 1.5) * o, SARI, ad='Fosfor')
        e.fill._xPr.find(qn('a:solidFill'))[0].append(parse_xml(f'<a:alpha {PNS} val="45000"/>')); isr.append((e.shape_id, 'sil', 500))
    for a in q.get('daire', ()):
        e = d.sekil(s.shapes, M.OVAL, X(a[0]), Y(a[1]), (a[2] - a[0]) * o, (a[3] - a[1]) * o, None, ad='Daire'); e.line.color.theme_color = KIR; e.line.width = Pt(3); isr.append((e.shape_id, 'zoom', 500))
    for m in q['kok']:
        a = bul(pg, m, K)[0]; e = d.sekil(s.shapes, M.ROUNDED_RECTANGLE, X(a[0]), Y(a[3] - .5), (a[2] - a[0]) * o, .045, KIR, ad='Altı çizili'); isr.append((e.shape_id, 'sil', 450))
    for e in s.shapes:                           # saydam işaretlerde tema gölgesi olmasın
        if e.name in ('Fosfor', 'Altı çizili', 'Daire'):
            st = e._element.find(qn('p:style')); st is not None and e._element.remove(st)
    c.yeni(*isr)
    b = balon(d, s, 1.0, 1.9, 'Dikkat!', q['uyari'], SARI, DK); c.yeni((b.shape_id, 'zoom', 400), (b.shape_id, 'salla', 500))
    if 'bilgi' in q:                             # kâğıdın yanındaki bilgi kutusu
        bx = x0 + w + .2; bw = CX + CW - bx; e = d.sekil(s.shapes, M.RECTANGLE, bx, y0 + .3, bw, 5.0, LT, ad='Bilgi kutusu'); e.fill.solid(); e.fill.fore_color.rgb = RGBColor(220, 236, 250); e.line.color.rgb = RGBColor(120, 165, 210); e.line.width = Pt(1)
        d.koy(e.text_frame, q['bilgi'][0], 18, DK, True, A.CENTER, V.MIDDLE, .12); f = e.text_frame; f.paragraphs[0].runs[0].font.italic = True; p = f.add_paragraph(); p.alignment = A.LEFT; r = p.add_run(); r.text = q['bilgi'][1]; r.font.size = Pt(15); r.font.italic = True; r.font.color.theme_color = DK
        c.yeni((e.shape_id, 'sol', 500))
    for kt, md, en in q.get('cevap', ()):
        sz, L, ys, lh = yerlesim(kt, md, en, 'ComicRelief-Regular.ttf', 'ComicRelief-Bold.ttf', 1.3); fs = int(sz * pt * 2) / 2 - (.5 if lh < 16 else 0)
        for m, l, y in zip(md, L, ys):
            e = s.shapes.add_textbox(Inches(X(kt[0])), Inches(Y(y)), Inches(kt[2] * o + .08), Inches(len(l) * lh * o)); e.name = 'Cevap'; f = e.text_frame; f.word_wrap = True; f.vertical_anchor = V.TOP
            f.margin_left = f.margin_right = f.margin_top = f.margin_bottom = 0; p = f.paragraphs[0]; p.line_spacing = Pt(fs * 1.3)
            for j, t in enumerate(m.split('*')):
                if t: u = p.add_run(); u.text = t; u.font.size = Pt(fs); u.font.bold = j % 2 == 1; u.font.name = 'Comic Sans MS'; u.font.color.rgb = VUR if j % 2 else MUR
            c.yeni((e.shape_id, 'sil', 350 + 450 * len(l)))
    if not oku:
        b = balon(d, s, 3.05, 1.95, 'Puanı kaçırma!', q['ipucu'], LT, DK); b.line.color.theme_color = YESIL; b.line.width = Pt(3)
        e = d.sekil(s.shapes, M.ROUNDED_RECTANGLE, 10.6, 5.12, 2.35, .42, YESIL, 'MEB çözümüne uygun' if q['resmi'] else 'Önerilen cevap', 14, DK, r=.1, ad='Damga'); c.yeni((e.shape_id, 'zoom', 300), (b.shape_id, 'zoom', 400))
    d.maskot(s, 11.05, 5.68, 1.3, 'dusun' if oku else 'mutlu'); 
    d.yazi(s, .35, 7.13, 9.5, .25, kaynak(q['pdf']), 12, GRI)
    c.bitir(s)

d = Deste(SIN, I.RENK, I.MASKOT, I.CIKTI); n = sum(q['tip'] == 'soru' for q in I.SORULAR)
d.kapak('', I.AD, I.ALT, ''); kp = d.p.slides[0]
for e in list(kp.shapes):                       # üst satır ve düğme kapakta yok
    if e.has_text_frame and (e.text_frame.text == 'MEB örnek sorularıyla hazırlık' or (not e.text_frame.text and e.shape_type == 17)): e._element.getparent().remove(e._element)
d.senaryo('Sınavda ne çıkacak?', I.SENARYO_NOT, ''); d.kurallar('Nasıl çalışacağız?', I.KURAL, '')
kod = None
for k, q in enumerate(I.SORULAR):
    if q['kod'] != kod: kod = q['kod']; d.kisim(kod); gecis(d.p.slides[len(d.p.slides) - 1], 4)
    soru(d, k, q)
d.tekrar('Sınavdan önce 60 saniye', I.TEKRAR); d.kapanis(I.KAPANIS[0], I.KAPANIS[1], '')
d.kaydet(sys.argv[3], f'Biyoloji {SIN} - 1. Dönem 2. Yazılı MEB Soruları')
