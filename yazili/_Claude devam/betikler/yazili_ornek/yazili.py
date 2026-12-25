"""Yazılı örneği üretir (Word).  python yazili.py <sınıf> <çıktı klasörü>"""
import sys, re, importlib
from cevap_tablo import T as CT
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH as AL, WD_LINE_SPACING, WD_TAB_ALIGNMENT as TB
from docx.enum.table import WD_TABLE_ALIGNMENT as TA, WD_CELL_VERTICAL_ALIGNMENT as VA
from docx.oxml.ns import qn
from docx.oxml import OxmlElement as OE
S = int(sys.argv[1]); CIK = sys.argv[2]; I = importlib.import_module(f'sorular{S}')
ANA, ORTA, ACIK = {9: ('4B2A9A', '7B52D3', 'EEE9FB'), 10: ('0F5C40', '1F8F66', 'E4F4EC'), 11: ('8A1A51', 'C2417F', 'FBE8F1')}[S]
GEN = 17.4; KIRMIZI = 'D00000'; IKI = {(9, 1, 2, 1), (9, 4, 2, 1)}      # iki özellik istenen sorular: çözümde ilk ikisi yazılır
YENI = {(9, 1): (2,), (9, 4): (2, 4, 6)}      # sayfa başından başlaması gereken sorular
NOTU = re.compile(r'\s*\((?:[^()]*(?:yeterli|kabul ed)[^()]*)\)')      # öğretmene notlar çözümde görünmez
ADRES = [('biyolojirehberi.com', 'https://biyolojirehberi.com'), ('YouTube: @BiyoRehber', 'https://www.youtube.com/@BiyoRehber'), ('Instagram: @biyolojininrehberi', 'https://www.instagram.com/biyolojininrehberi/')]
def ek(p, ad, **a):
    e = OE(ad); [e.set(qn('w:' + k), str(v)) for k, v in a.items()]; p.append(e); return e
def boya(h, renk): ek(h._tc.get_or_add_tcPr(), 'w:shd', val='clear', color='auto', fill=renk)
SIRA = {'tblPr': 'tblStyle tblpPr tblOverlap bidiVisual tblStyleRowBandSize tblStyleColBandSize tblW jc tblCellSpacing tblInd tblBorders shd tblLayout tblCellMar tblLook',
        'tcPr': 'cnfStyle tcW gridSpan hMerge vMerge tcBorders shd noWrap tcMar textDirection tcFitText vAlign hideMark', 'trPr': 'cnfStyle cantSplit trHeight tblHeader jc',
        'pPr': 'pStyle keepNext keepLines pageBreakBefore framePr widowControl numPr suppressLineNumbers pBdr shd tabs suppressAutoHyphens kinsoku wordWrap overflowPunct topLinePunct autoSpaceDE autoSpaceDN bidi adjustRightInd snapToGrid spacing ind contextualSpacing mirrorIndents suppressOverlap jc textDirection textAlignment textboxTightWrap outlineLvl divId cnfStyle rPr sectPr pPrChange'}
def sirala(d):
    """Word şemasının istediği öge sırası"""
    s = d.sections[0]; kok = [d.element, d.styles.element] + [x._element for x in (s.header, s.footer, s.first_page_footer)]
    for k in kok:
        for ad, sr in SIRA.items():
            L = sr.split()
            for e in k.iter(qn('w:' + ad)): e[:] = sorted(e, key=lambda c: L.index(c.tag.split('}')[1]))
class Belge:
    def __init__(s, n):
        s.n = n; s.d = d = Document(); b = d.sections[0]; b.page_width, b.page_height = Cm(21), Cm(29.7); b.left_margin = b.right_margin = Cm(1.8); b.top_margin = Cm(1.9); b.bottom_margin = Cm(1.7); b.header_distance = Cm(.8); b.footer_distance = Cm(.7); b.different_first_page_header_footer = True
        st = d.styles['Normal']; st.font.name = 'Arial'; st.font.size = Pt(10); r = st.element.get_or_add_rPr(); r.rFonts.set(qn('w:eastAsia'), 'Arial'); r.rFonts.set(qn('w:cs'), 'Arial'); ek(r, 'w:lang', val='tr-TR'); st.paragraph_format.space_after = Pt(5); st.paragraph_format.space_before = Pt(0); st.paragraph_format.line_spacing = 1.1; st.paragraph_format.widow_control = True
        for ad, pt in (('Heading 1', 13), ('Heading 2', 10.5)):
            h = d.styles[ad]; h.font.name = 'Arial'; h.font.size = Pt(pt); h.font.bold = True; h.font.color.rgb = RGBColor.from_string(ANA); f = h.element.rPr.rFonts; [f.attrib.pop(k) for k in list(f.attrib) if 'heme' in k]; f.set(qn('w:hAnsi'), 'Arial'); f.set(qn('w:ascii'), 'Arial'); h.paragraph_format.space_before = Pt(10); h.paragraph_format.space_after = Pt(5); h.paragraph_format.keep_with_next = True
        d.core_properties.title = f'{S}. Sınıf Biyoloji 1. Dönem 2. Yazılı Örneği, Senaryo {n}'; d.core_properties.author = ''; d.core_properties.comments = ''
        p = b.header.paragraphs[0]; s.sag(p, f'BİYOLOJİ - {S}. SINIF', f'YAZILI ÖRNEĞİ - SENARYO {n} (1. DÖNEM - 2. YAZILI)'); s.cizgi(p, 'bottom')
        for fo in (b.footer, b.first_page_footer): p = fo.paragraphs[0]; s.sag(p, f'2026-2027 / Senaryo {n}', ''); s.adres(p, fo.part); s.sayfano(p); s.cizgi(p, 'top')
    def cizgi(s, p, yon): ek(ek(p._p.get_or_add_pPr(), 'w:pBdr'), 'w:' + yon, val='single', sz=8, space=3, color=ORTA)
    def sag(s, p, a, b):
        p.paragraph_format.tab_stops.clear_all(); p.style = s.d.styles['Normal']; p.paragraph_format.tab_stops.add_tab_stop(Cm(GEN), TB.RIGHT)
        r = p.add_run(a + '\t' + b); r.font.size = Pt(8.5); r.bold = True; r.font.color.rgb = RGBColor.from_string(ANA)
    def adres(s, p, part):
        """altlığın ortasına site ve sosyal medya bağlantıları"""
        p.paragraph_format.tab_stops.add_tab_stop(Cm(9.9), TB.CENTER)
        for i, (y, u) in enumerate(ADRES):
            if i: r = p.add_run('   |   '); r.font.size = Pt(8.5); r.font.color.rgb = RGBColor.from_string('8A8A8A')
            h = ek(p._p, 'w:hyperlink'); h.set(qn('r:id'), part.relate_to(u, 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink', is_external=True))
            r = p.add_run(y); r.font.size = Pt(8.5); r.bold = True; r.font.color.rgb = RGBColor.from_string(ANA); h.append(r._r)
        p.add_run('\t')
    def sayfano(s, p):
        r = p.add_run(); r.font.size = Pt(9); r.bold = True
        for t in ('begin', None, 'end'):
            if t: ek(r._r, 'w:fldChar', fldCharType=t)
            else: e = OE('w:instrText'); e.set(qn('xml:space'), 'preserve'); e.text = 'PAGE'; r._r.append(e)
    def p(s, t='', b=False, i=False, sol=0, as_=0, pt=None, kal=False, hiza=None, renk=None, son=None, kap=None):
        q = (kap or s.d).add_paragraph(); f = q.paragraph_format; f.left_indent = Cm(sol); f.first_line_indent = Cm(-as_) if as_ else None
        if as_: f.tab_stops.add_tab_stop(Cm(sol))
        if hiza: q.alignment = hiza
        if son is not None: f.space_after = Pt(son)
        f.keep_with_next = kal; f.keep_together = True; s.yaz(q, t, b, i, pt, renk); return q
    def yaz(s, q, t, b=False, i=False, pt=None, renk=None):
        r = q.add_run(t.replace(' °C', '\u00a0°C')); r.bold = b; r.italic = i
        if pt: r.font.size = Pt(pt)
        if renk: r.font.color.rgb = RGBColor.from_string(renk)
        return r
    def tablo(s, sat, en, bos=0, sol=.8, bas=True, pt=9.5, orta=False, cev=None):
        cev = iter(cev) if cev else None
        t = s.d.add_table(len(sat), len(sat[0])); t.autofit = False; t.alignment = TA.LEFT; pr = t._tbl.tblPr; ek(pr, 'w:tblInd', w=int(sol * 567) + 108, type='dxa'); k = ek(pr, 'w:tblBorders')
        for y in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'): ek(k, 'w:' + y, val='single', sz=4, space=0, color='8A8A8A')
        o = min(1, (GEN - sol) / sum(en)); en = [e * o for e in en]
        for g, e in zip(t._tbl.tblGrid.findall(qn('w:gridCol')), en): g.set(qn('w:w'), str(int(e * 567)))
        kisa = [all(len(q[j]) < 14 for q in sat[1 if bas else 0:]) for j in range(len(sat[0]))]
        for i, sr in enumerate(sat):
            row = t.rows[i]; ek(row._tr.get_or_add_trPr(), 'w:cantSplit')
            if bos and '' in sr and i: row.height = Cm(bos)
            if bas and i == 0: ek(row._tr.get_or_add_trPr(), 'w:tblHeader')
            for j, v in enumerate(sr):
                h = row.cells[j]; h.width = Cm(en[j]); h.vertical_alignment = VA.CENTER; q = h.paragraphs[0]; q.paragraph_format.space_after = Pt(2); q.paragraph_format.space_before = Pt(2); q.paragraph_format.keep_with_next = i < len(sat) - 1
                baslik = bas and i == 0; c = next(cev) if cev and i and not v else None; s.yaz(q, c or v, bool(c) or baslik or (j == 0 and len(sr) > 1 and len(v) < 32), pt=pt, renk=KIRMIZI if c else 'FFFFFF' if baslik else None)
                if baslik: boya(h, ORTA)
                elif j == 0 and len(sr) > 1 and v: boya(h, ACIK)
                if baslik or orta or (j and kisa[j]): q.alignment = AL.CENTER
                if c and not any(sr): q.alignment = AL.LEFT if '\n' in c else AL.CENTER
        assert cev is None or next(cev, None) is None
        s.p('', son=2, pt=4).paragraph_format.line_spacing = Pt(6); return t
    def govde(s, L, no):
        ilk = True
        for x in L:
            on = f'{no}.\t' if ilk else ''; k = dict(sol=.8, as_=.8 if ilk else 0, kal=True)
            if isinstance(x, str):
                q = s.p('', **k)
                if on: s.yaz(q, on, True)
                s.yaz(q, x)
            elif x[0] == 'madde': [s.p('•\t' + m, sol=1.4, as_=.6, kal=True, son=3) for m in x[1]]
            elif x[0] == 'roma': [s.p(f'{r}.\t{m}', sol=1.7, as_=.9, kal=True, son=3) for r, m in zip(('I', 'II', 'III', 'IV', 'V', 'VI', 'VII'), x[1])]
            elif x[0] == 'tablo': t = s.tablo(x[1], x[2], x[3]); [setattr(q.paragraph_format, 'keep_with_next', True) for c in t._cells for q in c.paragraphs]; s.d.paragraphs[-1].paragraph_format.keep_with_next = True
            elif x[0] == 'resim':
                q = s.p('', sol=.8, hiza=AL.CENTER, kal=True, son=2); q.add_run().add_picture(f'gorsel/{x[1]}.png', width=Cm(x[2])); q._p.find('.//' + qn('wp:docPr')).set('descr', x[3] or 'Zaman çizelgesi')
                if x[3]: s.p(x[3], sol=.8, hiza=AL.CENTER, kal=True, pt=9, i=True)
            elif x[0] == 'not': s.p('Not: ' + x[1], sol=.8, kal=True, i=True, pt=9.5)
            ilk = False
    def cevap(s, L, n, sol):
        """soru kâğıdındaki boşlukla aynı yükseklikte çerçevesiz alan, içinde kırmızı örnek çözüm"""
        t = s.d.add_table(1, 1); t.autofit = False; ek(t._tbl.tblPr, 'w:tblInd', w=int(sol * 567) + 108, type='dxa'); w = GEN - sol; t._tbl.tblGrid.find(qn('w:gridCol')).set(qn('w:w'), str(int(w * 567))); h = t.rows[0].cells[0]; h.width = Cm(w); t.rows[0].height = Pt(n * getattr(I, 'SIKI', {}).get(s.n, 17)); ek(t.rows[0]._tr.get_or_add_trPr(), 'w:cantSplit')
        for i, x in enumerate(L): q = h.paragraphs[0] if i == 0 else h.add_paragraph(); q.paragraph_format.space_after = Pt(2); q.paragraph_format.line_spacing = 1.05; s.yaz(q, x, True, pt=9.5, renk=KIRMIZI)
    def bosluk(s, n):
        for i in range(n): s.p('', kal=i < n - 1, son=0).paragraph_format.line_spacing = Pt(getattr(I, 'SIKI', {}).get(s.n, 17))
    def parca(s, p, no, cz=None):
        O = [NOTU.sub('', x).replace('; bu nedenle homeostazi yanıtı da kabul edilir.', '.') for x in p['ornek']]; O = [re.sub(r' Adaptasyon yanıtı da kabul edilir:.*$', '', x) for x in O]
        if cz in IKI: O = O[:2]
        *on, kok = p['kok'].split('|'); ilk = True
        for x in on: q = s.p('', sol=1.7, as_=.9, kal=True); s.yaz(q, no + '\t', True); s.yaz(q, x); ilk = False
        q = s.p('', sol=1.7 if no else .8, as_=.9 if ilk and no else 0, kal=True); s.yaz(q, (no + '\t' if ilk and no else '') + kok, True); s.yaz(q, f' ({p["puan"]}\u00a0puan)', False, True, 9)
        a = p['alan']
        if isinstance(a, int): s.cevap(O, a, 1.7 if no else .8) if cz else s.bosluk(a)
        elif a[0] == 'tablo':
            k, alt = CT[cz] if cz else (None, []); s.tablo(a[1], a[2], a[3] * (.5 if alt and cz[:2] == (11, 5) else 1), cev=k)
            if alt: s.cevap(alt, 1, .8)
        elif a[0] == 'iddia':
            for i, x in enumerate(a[1], 1):
                q = s.p('', sol=2.3, as_=.6, kal=True, son=3); s.yaz(q, f'•\t{i}. İddia: ', True); s.yaz(q, f'“{x}”', i=True)
                q = s.p('', sol=2.3, kal=True, son=3); s.yaz(q, 'Değerlendirmem: ', True); 
                if cz:
                    m = re.match(rf'{i}\. iddia bilimsel olarak (hatalı|doğru)(?:dır|dur)\. (.+)$', O[i - 1]); h, g = m[1], m[2]
                    for ad in ('doğru', 'hatalı'): s.yaz(q, '('); s.yaz(q, ' X ' if ad == h else '    ', True, renk=KIRMIZI); s.yaz(q, f') Bilimsel olarak {ad}     ')
                else: s.yaz(q, '(    ) Bilimsel olarak doğru     (    ) Bilimsel olarak hatalı')
                s.p('Gerekçem ve dayanağım:', True, sol=2.3, kal=True, son=0); s.cevap([g], 3, 2.3) if cz else s.bosluk(3)
    def sorular(s, L, coz=False):
        for i, q in enumerate(L, 1):
            n0 = len(s.d.element.body); s.govde(q['govde'], i); tek = len(q['parca']) == 1
            if i in YENI.get((S, s.n), ()): next(x for x in s.d.paragraphs if x._p is s.d.element.body[n0 - 1]).paragraph_format.page_break_before = True
            for j, p in enumerate(q['parca'], 1): s.parca(p, '' if tek else f'{i}.{j}.', (S, s.n, i, j) if coz else None)
    def yaz_(s):
        d = s.d; L = I.SENARYO[s.n]
        t = d.add_table(1, 2); t.autofit = False; ek(t._tbl.tblPr, 'w:tblInd', w=108, type='dxa')
        for h, e, r in zip(t.rows[0].cells, (11.4, 6), (ANA, ORTA)): h.width = Cm(e); boya(h, r); h.vertical_alignment = VA.CENTER
        for g, e in zip(t._tbl.tblGrid.findall(qn('w:gridCol')), (11.4, 6)): g.set(qn('w:w'), str(int(e * 567)))
        a, b = t.rows[0].cells; q = a.paragraphs[0]; q.paragraph_format.space_before = Pt(6); q.paragraph_format.space_after = Pt(0); s.yaz(q, f'{S}. SINIF BİYOLOJİ', True, pt=18, renk='FFFFFF'); q = s.p('1. DÖNEM 2. YAZILI ÖRNEĞİ', True, pt=11, renk='FFFFFF', son=7, kap=a)
        q = b.paragraphs[0]; q.alignment = AL.CENTER; q.paragraph_format.space_after = Pt(0); s.yaz(q, f'SENARYO {s.n}', True, pt=18, renk='FFFFFF'); s.p('2026-2027', True, pt=11, renk='FFFFFF', hiza=AL.CENTER, son=0, kap=b)
        s.p('', son=0).paragraph_format.line_spacing = Pt(6)
        t = s.tablo([['Adı Soyadı:', '', 'Sınıfı / No:', '', 'Puanı:', '']], [2.3, 6.6, 2.4, 2.7, 1.5, 1.9], sol=0, bas=False); t.rows[0].height = Cm(.75)
        for h in t.rows[0].cells: [setattr(r, 'bold', True) for r in h.paragraphs[0].runs]
        s.sorular(L); s.p('Bu yazılı örneği MEB örnek sorularına paralel, özgün olarak hazırlanmıştır. MEB yayını değildir.', i=True, pt=8.5)
        q = d.add_heading('ÇÖZÜMLER', 1); q.paragraph_format.page_break_before = True; s.sorular(L, True)
        ad = f'{CIK}/Biyoloji {S} - 2026-2027 - 1. Dönem 2. Yazılı Örneği - Senaryo {s.n}.docx'; d.settings.element.find(qn('w:zoom')).set(qn('w:percent'), '100'); s.p('', son=0, pt=2) if d.element.body[-2].tag.endswith('tbl') else None; sirala(d); d.save(ad); return ad
for n in I.SENARYO: print(Belge(n).yaz_())
