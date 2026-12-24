import copy, re, os
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.enum.shapes import MSO_SHAPE as M
from pptx.enum.text import PP_ALIGN as A, MSO_ANCHOR as V
from pptx.enum.dml import MSO_THEME_COLOR as T
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION
from pptx.oxml import parse_xml
from pptx.oxml.ns import qn
from lxml import etree
from PIL import Image, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
F = 'C:/Windows/Fonts/'
YEDEK = not os.path.exists(F)   # Windows yoksa ölçüm için eş ölçülü Carlito ve Comic Relief
_c = {}
def font(b, h):
    k = (b, h)
    if k not in _c:
        if YEDEK:
            import glob
            y = os.path.join(HERE, 'fontlar', 'ComicRelief-Bold.ttf') if h else (glob.glob('/usr/share/fonts/**/Carlito-%s.ttf' % ('Bold' if b else 'Regular'), recursive=True) or [os.path.join(HERE, 'fontlar', 'ComicRelief-Regular.ttf')])[0]
            _c[k] = ImageFont.truetype(y, 200); return _c[k]
        _c[k] = ImageFont.truetype(F + (('trebucbd.ttf' if b else 'trebuc.ttf') if h else ('calibrib.ttf' if b else 'calibri.ttf')), 200)
    return _c[k]
def width(t, sz, b=False, h=False): return font(b, h).getlength(t) / 200 * sz / 72
def lines(t, w, sz, b=False, h=False):
    n = 0
    for p in t.split('\n'):
        cur = ''; n += 1
        for wd in p.split(' '):
            nx = (cur + ' ' + wd).strip()
            if width(nx, sz, b, h) > w and cur: n += 1; cur = wd
            else: cur = nx
    return n
def fit(t, w, h, hi, lo, b=False, gap=0.06):
    s = hi
    while s > lo:
        words = max(width(x, s, b) for x in re.split(r'[ \n]', t))
        if words <= w * .98 and lines(t, w * .97, s, b) * s * 1.22 / 72 + t.count('\n') * gap <= h: return s
        s -= 1
    ok = lines(t, w * .97, s, b) * s * 1.22 / 72 + t.count('\n') * gap <= h + .02
    if not ok: print('   SIĞMIYOR:', t[:70])
    return s

DK, LT, KOYU, ACIK, ANA, SARI, YESIL, GRI = T.TEXT_1, T.BACKGROUND_1, T.TEXT_2, T.BACKGROUND_2, T.ACCENT_1, T.ACCENT_2, T.ACCENT_3, T.ACCENT_4

def fill(s, c, br=0):
    if c is None: s.fill.background()
    else:
        s.fill.solid(); s.fill.fore_color.theme_color = c
        if br: s.fill.fore_color.brightness = br

class Deste:
    def __init__(d, sinif, renk, maskot, cikti):
        d.g, d.maskot_ad, d.cikti = sinif, maskot, cikti
        d.p = Presentation(); p = d.p
        p.slide_width, p.slide_height = Inches(13.333), Inches(7.5)
        d.tema(renk); d.duzen(); d.bolumler = []; d.n = 0; d.toplam = 0
    # --- tema ve yerleşimler
    def tema(d, r):
        part = [x.target_part for x in d.p.slide_master.part.rels.values() if x.reltype.endswith('/theme')][0]
        x = etree.fromstring(part.blob); a = '{http://schemas.openxmlformats.org/drawingml/2006/main}'
        x.set('name', f'Biyoloji {d.g}')
        cs = x.find(f'.//{a}clrScheme'); cs.set('name', f'Biyoloji {d.g}')
        for k, v in r.items():
            e = cs.find(a + k)
            for c in list(e): e.remove(c)
            etree.SubElement(e, a + 'srgbClr').set('val', v)
        fs = x.find(f'.//{a}fontScheme')
        for k, v in (('majorFont', 'Trebuchet MS'), ('minorFont', 'Calibri')): fs.find(f'{a}{k}/{a}latin').set('typeface', v)
        part._blob = etree.tostring(x, xml_declaration=True, encoding='UTF-8', standalone=True)
    def duzen(d):
        L = d.p.slide_layouts; keep = {0: 'Kapak', 2: 'Bölüm', 5: 'Soru', 3: 'Cevap', 1: 'Bilgi'}
        d.L = {v: L[k] for k, v in keep.items()}
        for i in reversed(range(len(L))):
            if i not in keep: L.remove(L[i])
        mt = d.p.slide_master
        for s in list(mt.placeholders):
            if s.placeholder_format.type in (13, 15, 16) or s.placeholder_format.idx in (10, 11, 12): s._element.getparent().remove(s._element)
            else: s.left, s.top, s.width, s.height = [Inches(v) for v in ((.6, .4, 10.6, .85) if s.placeholder_format.idx == 0 else (.6, 1.5, 12.1, 5))]
        for ad, l in d.L.items():
            l.name = ad
            for s in list(l.placeholders):
                if s.placeholder_format.type not in (1, 3): s._element.getparent().remove(s._element); continue
                box = {'Kapak': (.8, 1.35, 7.2, 2.3), 'Bölüm': (.8, 2.55, 7.6, 2.1)}.get(ad, (.6, .4, 10.6, .85))
                s.left, s.top, s.width, s.height = [Inches(v) for v in box]
                bp = s.text_frame._txBody.find(qn('a:bodyPr'))
                for c in list(bp): bp.remove(c)
                for k in 'lIns rIns tIns bIns'.split(): bp.set(k, '0')
                bp.set('anchor', 'b' if ad == 'Kapak' else 'ctr')
                ls = s.text_frame._txBody.find(qn('a:lstStyle'))
                for c in list(ls): ls.remove(c)
                sz = {'Kapak': 5400, 'Bölüm': 3600}.get(ad, 3600); c = 'bg1' if ad in ('Kapak', 'Bölüm') else 'tx2'
                ls.append(parse_xml(f'<a:lvl1pPr xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" algn="l"><a:defRPr sz="{sz}" b="1" cap="none"><a:solidFill><a:schemeClr val="{c}"/></a:solidFill></a:defRPr></a:lvl1pPr>'))
            bg = {'Kapak': KOYU, 'Bölüm': ANA, 'Cevap': ACIK}.get(ad, LT)
            l.background.fill.solid(); l.background.fill.fore_color.theme_color = bg
            if ad not in ('Kapak', 'Bölüm'):
                sp = parse_xml('<p:sp xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"><p:nvSpPr><p:cNvPr id="90" name="Sayfa no"/><p:cNvSpPr txBox="1"/><p:nvPr userDrawn="1"/></p:nvSpPr><p:spPr><a:xfrm><a:off x="11430000" y="6537960"/><a:ext cx="1188720" cy="274320"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:noFill/></p:spPr><p:txBody><a:bodyPr lIns="0" rIns="0" tIns="0" bIns="0" anchor="ctr"/><a:lstStyle/><a:p><a:pPr algn="r"/><a:fld id="{B6F15528-21DE-4FAA-801E-634DDDAF4B2B}" type="slidenum"><a:rPr lang="tr-TR" sz="1200"><a:solidFill><a:schemeClr val="accent4"/></a:solidFill></a:rPr><a:t>‹#›</a:t></a:fld></a:p></p:txBody></p:sp>')
                l.shapes._spTree.append(sp)
    # --- temel çizimler
    def yeni(d, duzen, baslik, not_, gecis='fade'):
        s = d.p.slides.add_slide(d.L[duzen]); s.shapes.title.text = baslik
        lim = {'Kapak': 9, 'Bölüm': 7.6 * 3.5}.get(duzen, 10.55)
        sz = {'Kapak': 54}.get(duzen, 36)
        if duzen not in ('Kapak', 'Bölüm') and width(baslik, 36, True, True) > lim: print('   BAŞLIK UZUN:', baslik)
        g = '<p:push dir="u"/>' if gecis == 'push' else '<p:fade/>'
        s._element.insert(list(s._element).index(s._element.find(qn('p:clrMapOvr'))) + 1, parse_xml(f'<p:transition xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" spd="med">{g}</p:transition>'))
        d.bolumler[-1][1].append(s.slide_id)
        return s
    def bolum(d, ad): d.bolumler.append((ad, []))
    def yazi(d, s, x, y, w, h, t, sz, c=DK, b=False, al=A.LEFT, an=V.TOP, baslik=False, ad=None, it=False):
        q = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h)); d.koy(q.text_frame, t, sz, c, b, al, an, 0, baslik, it)
        if ad: q.name = ad
        return q
    def koy(d, tf, t, sz, c=DK, b=False, al=A.LEFT, an=V.MIDDLE, m=.12, baslik=False, it=False):
        tf.word_wrap = True; tf.vertical_anchor = an
        tf.margin_left = tf.margin_right = Inches(m); tf.margin_top = tf.margin_bottom = Inches(m / 2)
        for i, ln in enumerate(t.split('\n')):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.alignment = al
            if i: p.space_before = Pt(4)
            r = p.add_run(); r.text = ln; r.font.size = Pt(sz); r.font.bold = b; r.font.italic = it; r.font.color.theme_color = c
            if baslik: r.font.name = '+mj-lt'
    def sekil(d, s, tip, x, y, w, h, c, t=None, sz=16, tc=LT, b=True, r=None, br=0, ad=None, rot=0, al=A.CENTER, m=.05, baslik=False):
        q = s.add_shape(tip, Inches(x), Inches(y), Inches(w), Inches(h)); fill(q, c, br); q.line.fill.background(); q.shadow.inherit = False
        if r is not None: q.adjustments[0] = r / min(w, h)
        if rot: q.rotation = rot
        if t: d.koy(q.text_frame, t, sz, tc, b, al, V.MIDDLE, m, baslik)
        if ad: q.name = ad
        return q
    # --- maskotlar
    def maskot(d, s, x, y, k, hal='dusun'):
        """k: genişlik (inç); hal: dusun / mutlu"""
        g = s.shapes.add_group_shape(); g.name = 'Maskot'; q = g.shapes
        def e(tip, X, Y, W, H, c, **kw): return d.sekil(q, tip, x + X * k, y + Y * k, W * k, H * k, c, **kw)
        def yuz(cx, cy, r=1.0, ag=DK):
            for sg in (-1, 1):
                e(M.OVAL, cx + sg * .13 * r - .085 * r, cy - .1 * r, .17 * r, .2 * r, LT)
                dx = .02 if hal == 'dusun' else 0
                e(M.OVAL, cx + sg * .13 * r - .045 * r + dx, cy - (.075 if hal == 'dusun' else .045) * r, .09 * r, .11 * r, DK)
            if hal == 'mutlu':
                z = e(M.CHORD, cx - .11 * r, cy + .02 * r, .22 * r, .24 * r, ag); z.adjustments[0] = 0; z.adjustments[1] = 108
            else: e(M.OVAL, cx - .04 * r, cy + .16 * r, .08 * r, .07 * r, ag)
        if d.maskot_ad == 'dedektif':
            e(M.OVAL, .1, .22, .8, .76, YESIL); e(M.OVAL, .16, .28, .68, .64, YESIL, br=.35)
            for X, Y in ((.24, .72), (.68, .74), (.7, .4)): e(M.OVAL, X, Y, .09, .07, YESIL)
            yuz(.5, .56)
            e(M.TRAPEZOID, .26, .06, .48, .24, ANA, br=.0); e(M.RECTANGLE, .26, .235, .48, .06, SARI); e(M.ROUNDED_RECTANGLE, .12, .285, .76, .07, ANA)
            e(M.ROUNDED_RECTANGLE, 1.0, .82, .07, .24, SARI, rot=-38); z = e(M.DONUT, .78, .58, .28, .28, SARI); z.adjustments[0] = .14
        elif d.maskot_ad == 'pil':
            e(M.ROUNDED_RECTANGLE, .37, .02, .26, .12, GRI); e(M.ROUNDED_RECTANGLE, .17, .1, .66, .88, SARI, r=.12 * k * 1.0)
            e(M.ROUNDED_RECTANGLE, .23, .16, .54, .76, SARI, br=.45, r=.09 * k); yuz(.5, .4)
            e(M.LIGHTNING_BOLT, .39, .68, .22, .21, ANA)
            for X, R in ((.02, 35), (.8, -35)) if hal == 'mutlu' else ((.03, -30), (.79, 30)): e(M.ROUNDED_RECTANGLE, X, .5 if hal == 'dusun' else .38, .18, .065, SARI, rot=R)
        else:
            e(M.ROUNDED_RECTANGLE, .45, .75, .07, .28, ANA)
            for i in range(3): e(M.ROUNDED_RECTANGLE, .425, .8 + i * .085, .12, .065, SARI)
            for X in (.32, .455, .59): e(M.OVAL, X, 1.05, .07, .07, ANA)
            z = e(M.STAR_10_POINT, .02, .0, .94, .88, ANA); z.adjustments[0] = .29
            e(M.OVAL, .2, .16, .58, .56, YESIL, br=.35); yuz(.49, .41)
        return g
    # --- sayfa tipleri
    def kapak(d, ust, baslik, alt, not_):
        d.bolum('Başlangıç'); s = d.yeni('Kapak', baslik, not_)
        for X, Y, R, c in ((8.3, 1.1, 4.7, ACIK), (12.3, .5, .5, SARI), (8.6, 5.9, .4, YESIL)): d.sekil(s.shapes, M.OVAL, X if X + R < 13.2 else 13.2 - R, Y, R, R, c)
        d.maskot(s, 9.1, 1.85, 2.95, 'mutlu')
        d.yazi(s, .8, .75, 7.2, .5, ust, 20, SARI, True)
        d.yazi(s, .8, 3.95, 7.2, 1.2, alt, 24, LT)
        d.sekil(s.shapes, M.ROUNDED_RECTANGLE, .8, 5.55, 5.6, .7, SARI, 'MEB örnek sorularıyla hazırlık', 20, DK, r=.2)
    def senaryo(d, baslik, nt, not_):
        s = d.yeni('Bilgi', baslik, not_); n = len(d.cikti[0][2]); r = len(d.cikti)
        k0, ks = (1.0, 1.1) if n > 4 else (1.5, 1.3); W = [k0, 12.1 - k0 - n * ks] + [ks] * n; H = min(.6, 3.7 / (r + 2)); z0 = 12 if r > 7 else 14 if r > 5 else 16
        t = s.shapes.add_table(r + 2, n + 2, Inches(.6), Inches(1.45), Inches(12.1), Inches(H * (r + 2))).table
        d.tablo_stil(t, W)
        for j, v in enumerate(['Kod', 'Ne isteniyor?'] + [f'Senaryo {i+1}' for i in range(n)]): d.hucre(t.cell(0, j), v, z0, LT, True, KOYU, A.LEFT if j < 2 else A.CENTER)
        for i, (k, ad, sy) in enumerate(d.cikti, 1):
            z = ACIK if i % 2 == 0 else LT
            d.hucre(t.cell(i, 0), k, z0, ANA, True, z); d.hucre(t.cell(i, 1), ad, z0, DK, False, z)
            for j, v in enumerate(sy): d.hucre(t.cell(i, j + 2), str(v) if v else '–', z0 + 1, DK if v else GRI, bool(v), SARI if v else z, A.CENTER)
        d.hucre(t.cell(r + 1, 0), 'Toplam', z0, DK, True, ACIK, ); d.hucre(t.cell(r + 1, 1), 'soru sayısı', z0, DK, False, ACIK)
        for j in range(n): d.hucre(t.cell(r + 1, j + 2), str(sum(c[2][j] or 0 for c in d.cikti)), z0 + 1, DK, True, ACIK, A.CENTER)
        d.ipucu(s, nt)
    def tablo_stil(d, t, W):
        for c, w in zip(t.columns, W): c.width = Inches(w)
        e = t._tbl.tblPr.find(qn('a:tableStyleId')); e.text = '{2D5ABB26-0587-4C30-8999-92F81FD0307C}'
        t.horz_banding = False
    def hucre(d, c, t, sz, renk, b, zemin, al=A.LEFT):
        c.fill.solid(); c.fill.fore_color.theme_color = zemin
        d.koy(c.text_frame, t, sz, renk, b, al, V.MIDDLE, .1); c.vertical_anchor = V.MIDDLE
        c.margin_left = c.margin_right = Inches(.12); c.margin_top = c.margin_bottom = Inches(.02)
    def ipucu(d, s, t, etiket=None):
        """Altta maskotlu konuşma kutusu"""
        d.maskot(s, .6, 5.55, 1.05, 'mutlu')
        z = fit((etiket + ' ' if etiket else '') + t, 10.2, .82, 20, 16)
        q = d.sekil(s.shapes, M.ROUNDED_RECTANGLE, 2.05, 5.6, 10.65, .98, SARI, r=.18, ad='İpucu')
        tf = q.text_frame; d.koy(tf, (etiket + ' ') if etiket else t, z, DK, bool(etiket), A.LEFT, V.MIDDLE, .2)
        if etiket:
            r = tf.paragraphs[0].add_run(); r.text = t; r.font.size = Pt(z); r.font.color.theme_color = DK; r.font.bold = False
    def kurallar(d, baslik, adim, not_):
        s = d.yeni('Bilgi', baslik, not_)
        for i, (b, t) in enumerate(adim):
            x = .6 + i * 4.15
            d.sekil(s.shapes, M.ROUNDED_RECTANGLE, x, 2.0, 3.8, 3.2, ACIK, r=.2)
            d.sekil(s.shapes, M.OVAL, x + .3, 1.6, .9, .9, ANA, str(i + 1), 28, baslik=True)
            d.yazi(s, x + .3, 2.7, 3.2, .5, b, 24, KOYU, True); d.yazi(s, x + .3, 3.3, 3.25, 1.8, t, 20)
        d.ipucu(s, 'Bir soruyu bilemezsen sorun değil: yanlış burada yapılır, sınavda doğrusu yazılır.')
    def kisim(d, kod, not_=None):
        i = [c[0] for c in d.cikti].index(kod); k, ad, sy = d.cikti[i]
        d.bolum(kod)
        s = d.yeni('Bölüm', ad, not_ or f'{i+1}. bölüm. Kod {kod}. Öğrenme çıktısı: {ad}.')
        d.sekil(s.shapes, M.OVAL, 8.9, 1.25, 4.0, 4.0, ACIK); d.maskot(s, 9.75, 2.0, 2.3)
        d.yazi(s, .8, 1.0, 7.6, 1.2, kod, 60, SARI, True, baslik=True)
        d.yazi(s, .8, 5.0, 7, .4, 'Senaryolara göre soru sayısı', 16, LT)
        for j, v in enumerate(sy):
            d.sekil(s.shapes, M.ROUNDED_RECTANGLE, .8 + j * 1.4, 5.5, 1.25, .95, SARI if v else KOYU, f'Senaryo {j+1}\n{v or "–"}', 16, DK if v else LT, r=.15)
    def hap(d, baslik, kart, ip, not_=None):
        s = d.yeni('Bilgi', baslik, not_ or 'Kısa hatırlatma. ' + ' '.join(f'{a}: {b}' for a, b in kart) + ' ' + ip)
        d.kartlar(s, kart, 1.6, 3.7, ACIK, ANA); d.ipucu(s, ip, 'Aklında kalsın:')
    def kartlar(d, s, kart, y, h, zemin, renk, x0=.6, W=12.1):
        n = len(kart)
        if W < 10: ko, sa = 1, n
        elif n == 4: ko, sa = 2, 2
        elif n > 4: ko, sa = 3, -(-n // 3)
        else: ko, sa = n, 1
        dar = sa > 3; g = .14 if dar else .25; u = .07 if dar else .15; w = (W - g * (ko - 1)) / ko; hh = (h - g * (sa - 1)) / sa
        tek = sa == 1 and W > 10; ps = 26 if tek and max(width(a, 26, True) for a, _ in kart) < w - .5 else 22 if tek or (sa < 3 and W < 10) else 18; bh = max(lines(a, w - .5, ps, True) for a, _ in kart) * ps * 1.22 / 72 + .06
        z = min(fit(b, w - .5, hh - 2 * u - bh, 28 if sa == 1 else 24 if sa < 3 else 20, 14) for _, b in kart)
        for i, (a, b) in enumerate(kart):
            x, yy = x0 + (i % ko) * (w + g), y + (i // ko) * (hh + g)
            if n == 5 and i == 4 and ko == 3: w = 2 * w + g
            d.sekil(s.shapes, M.ROUNDED_RECTANGLE, x, yy, w, hh, zemin, r=.15)
            yy += max(0, hh - 2 * u - bh - max(lines(b, w - .5, z) for _, b in kart) * z * 1.22 / 72) / (2 if W > 10 else 2)
            d.yazi(s, x + .25, yy + u, w - .5, bh, a, ps, renk, True); d.yazi(s, x + .25, yy + u + bh, w - .5, max(lines(b, w - .5, z) for _, b in kart) * z * 1.22 / 72 + .05, b, z)
    def gorsel(d, s, img, x, y, W, H, alt, cer=True):
        im = Image.open(f'{HERE}/{img}.png'); o = im.width / im.height
        w = min(W - .3, (H - .3) * o); h = w / o
        if cer: d.sekil(s.shapes, M.ROUNDED_RECTANGLE, x, y, W, H, LT if s.slide_layout.name == 'Cevap' else ACIK, r=.12)
        if cer and s.slide_layout.name != 'Cevap': d.sekil(s.shapes, M.RECTANGLE, x + (W - w) / 2 - .05, y + (H - h) / 2 - .05, w + .1, h + .1, LT)
        p = s.shapes.add_picture(f'{HERE}/{img}.png', Inches(x + (W - w) / 2), Inches(y + (H - h) / 2), Inches(w), Inches(h))
        p._element.nvPicPr.cNvPr.set('descr', alt); p.name = 'Soru görseli'
    def grafik(d, s, x, y, W, H, g):
        d.sekil(s.shapes, M.ROUNDED_RECTANGLE, x, y, W, H, ACIK, r=.12)
        cd = CategoryChartData(); cd.categories = g['k']; cd.add_series(g['ad'], g['v'])
        c = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(x + .1), Inches(y + .1), Inches(W - .2), Inches(H - .2), cd).chart
        c.has_legend = False; c.has_title = True; c.chart_title.text_frame.text = g['ad']
        r = c.chart_title.text_frame.paragraphs[0].runs[0]; r.font.size = Pt(16); r.font.bold = True; r.font.color.theme_color = DK
        c.font.size = Pt(14); c.font.color.theme_color = DK
        pl = c.plots[0]; pl.gap_width = 70; pl.has_data_labels = True; dl = pl.data_labels
        dl.number_format = g.get('f', '0'); dl.number_format_is_linked = False; dl.position = XL_LABEL_POSITION.OUTSIDE_END; dl.font.size = Pt(20); dl.font.bold = True
        c.value_axis.visible = False; c.value_axis.has_major_gridlines = False; c.value_axis.minimum_scale = 0; c.value_axis.maximum_scale = g['max']
        c.category_axis.format.line.color.theme_color = GRI
        for i in range(len(g['v'])):
            pt = pl.series[0].points[i]; pt.format.fill.solid(); pt.format.fill.fore_color.theme_color = g.get('c', [ANA] * 9)[i]
    def veri(d, s, x, y, W, H, tb, vurgu=()):
        r, k = len(tb), len(tb[0]); pay = [max(len(str(z[j])) for z in tb) + 4 for j in range(k)]
        en = [max(width(q, 18, True) for z in tb for q in str(z[j]).split()) + .32 for j in range(k)]; W_ = [e + (W - sum(en)) * p / sum(pay) for e, p in zip(en, pay)]
        t = s.shapes.add_table(r, k, Inches(x), Inches(y), Inches(W), Inches(H)).table; d.tablo_stil(t, W_)
        sz = 20
        while sz > 14 and sum(max(lines(str(v), W_[j] - .28, sz, True) for j, v in enumerate(z)) * sz * 1.22 / 72 + .1 for z in tb) > H: sz -= 1
        if sum(max(lines(str(v), W_[j] - .28, sz, True) for j, v in enumerate(z)) * sz * 1.22 / 72 + .1 for z in tb) > H + .05: print('   TABLO SIĞMIYOR', tb[0])
        for i, z in enumerate(tb):
            t.rows[i].height = Inches(H / r)
            for j, v in enumerate(z):
                b = i == 0 or j == 0; hot = (i, j) in vurgu
                d.hucre(t.cell(i, j), str(v), sz, LT if i == 0 else DK, b or hot, KOYU if i == 0 else SARI if hot else (LT if s.slide_layout.name == 'Cevap' else ACIK))
    def soru(d, baslik, metin, sor, kaynak, img=None, alt='', tablo=None, grafik=None, ek=False, not_=None):
        d.n += 1; n = d.n; d.ek = ek
        s = d.yeni('Soru', baslik, not_ or f'Soru {n}. {metin}\n{sor}\n(Bekle.) Süre senin: önce düşün, sonra cevabını yaz.')
        d.sekil(s.shapes, M.ROUNDED_RECTANGLE, 11.3, .5, 1.4, .65, YESIL if ek else ANA, f'EK {n}' if ek else f'SORU {n}', 16, DK if ek else LT, r=.2)
        Y, H = 1.55, 3.75; ters = n % 2 == 0
        if img:
            o = Image.open(f'{HERE}/{img}.png'); w = min(7.4, (H - .3) * o.width / o.height + .3)
            if width('x' * 1, 1) and w < 3.2: w = 3.2
        elif tablo: w = 6.0
        elif grafik: w = 6.0
        else: w = 3.3
        tw = 12.1 - w - .4; xt, xi = (.6, .6 + tw + .4) if not ters else (.6 + w + .4, .6)
        if img: d.gorsel(s, img, xi, Y, w, H, alt)
        elif tablo: d.veri(s, xi, Y, w, H, tablo)
        elif grafik: d.grafik(s, xi, Y, w, H, grafik)
        else:
            d.sekil(s.shapes, M.ROUNDED_RECTANGLE, xi, Y, w, H, ACIK, r=.2)
            bal = ['90 saniyen var!', 'Anahtar kelimeyi bul!', 'Önce düşün, sonra yaz!', 'Gerekçeni de ekle!', 'Cevabı sesli söyle!'][n % 5]
            q = d.sekil(s.shapes, M.ROUNDED_RECTANGULAR_CALLOUT, xi + .25, Y + .25, 2.8, .85, SARI, bal, 18, DK); q.adjustments[0], q.adjustments[1] = -.05, .78
            d.maskot(s, xi + .6, Y + 1.4, 1.95)
        z = fit(metin, tw, H, 28, 16); d.yazi(s, xt, Y, tw, H, metin, z, an=V.MIDDLE, ad='Soru metni')
        z = fit(sor, 11.6, .85, 24, 18, True)
        d.sekil(s.shapes, M.ROUNDED_RECTANGLE, .6, 5.5, 12.1, 1.1, KOYU, sor, z, LT, True, r=.2, al=A.LEFT, m=.25, ad='Soru')
        d.yazi(s, .6, 6.8, 10.6, .3, kaynak, 12, GRI, ad='Kaynak')
        return s
    def cevap(d, baslik, kart, ip, img=None, alt='', tablo=None, vurgu=(), resmi=False, not_=None, grafik=None):
        s = d.yeni('Cevap', baslik, not_ or f'Cevap: {baslik}. ' + ' '.join(f'{a}: {b}' for a, b in (kart or [])) + (' ' + ' | '.join(' – '.join(map(str, z)) for z in tablo[1:]) if tablo else '') + f'\nPuan ipucu: {ip}', 'push')
        d.sekil(s.shapes, M.ROUNDED_RECTANGLE, 11.3, .5, 1.4, .65, YESIL, 'CEVAP', 16, DK, r=.2)
        Y, H = 1.55, 3.75
        if img:
            o = Image.open(f'{HERE}/{img}.png'); w = max(3.2, min(5.6, (H - .3) * o.width / o.height + .3)); d.gorsel(s, img, .6, Y, w, H, alt)
            d.kartlar(s, kart, Y, H, LT, ANA, .6 + w + .3, 12.1 - w - .3)
        elif tablo: d.veri(s, .6, Y, 12.1, H, tablo, vurgu)
        else: d.kartlar(s, kart, Y, H, LT, ANA)
        d.ipucu(s, ip, 'Puanı kaçırma:')
        d.yazi(s, .6, 6.8, 10.6, .3, 'Cevap MEB’in yayımladığı çözüme göre hazırlandı.' if resmi else 'Ek sorunun önerilen cevabı (MEB sorusu değildir).' if d.ek else 'Önerilen cevap (PDF’de resmî çözüm yok).', 12, GRI, ad='Cevap kaynağı')
        return s
    def tekrar(d, baslik, kart):
        d.bolum('Son tekrar'); s = d.yeni('Bilgi', baslik, 'Son tekrar. ' + ' '.join(f'{a}: {b}' for a, b in kart))
        d.kartlar(s, kart, 1.55, 5.0, ACIK, ANA)
    def kapanis(d, baslik, alt, not_):
        s = d.yeni('Kapak', baslik, not_)
        d.sekil(s.shapes, M.OVAL, 8.3, 1.1, 4.7, 4.7, ACIK); d.maskot(s, 9.1, 1.85, 2.95, 'mutlu')
        d.yazi(s, .8, 3.95, 7.0, 1.6, alt, 24, LT)
    def kaydet(d, yol, ad):
        x = ''.join(f'<p14:section name="{a}" id="{{{i+1:08X}-1111-4222-8333-0000000000{d.g:02d}}}"><p14:sldIdLst>' + ''.join(f'<p14:sldId id="{k}"/>' for k in ids) + '</p14:sldIdLst></p14:section>' for i, (a, ids) in enumerate(d.bolumler))
        pr = d.p.part._element; el = pr.find(qn('p:extLst'))
        if el is None: el = etree.SubElement(pr, qn('p:extLst'))
        el.append(parse_xml(f'<p:ext xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" uri="{{521415D9-36F7-43E2-AB2F-B90AF26B5E84}}"><p14:sectionLst xmlns:p14="http://schemas.microsoft.com/office/powerpoint/2010/main">{x}</p14:sectionLst></p:ext>'))
        c = d.p.core_properties; c.title = ad; c.author = ''; c.language = 'tr-TR'
        for s in d.p.slides:
            for r in s._element.iter(qn('a:rPr')): r.set('lang', 'tr-TR')
        d.p.save(yol); print(ad, '|', len(d.p.slides), 'slayt |', d.n, 'soru')
