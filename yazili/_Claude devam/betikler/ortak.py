"""Video ve sunumun ortak işleri: PDF'yi bulma, işaretlenecek yazıların yeri, cevabı kutuya sığdırma."""
import os, re
import numpy as np
import pymupdf
from PIL import ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); FONT = os.path.join(HERE, 'fontlar')
_d = {}
def sayfa(kok, sinif, pdf):
    """pdf: (yıl, dönem, yazılı, sayfa[, kaynak sınıf]) ya da birles()/ekle() ile kurulan sayfa"""
    if isinstance(pdf, dict): return _kur(kok, pdf)
    y, d, z, p, *k = pdf; sinif = k[0] if k else sinif; f = os.path.join(kok, str(sinif), f'Biyoloji {sinif} - {y} - {d}. Dönem {z}. Yazılı.pdf')
    if f not in _d: _d[f] = pymupdf.open(stream=open(f, 'rb').read(), filetype='pdf')   # paralel işlerde dosya imleci paylaşılmasın
    return _d[f][p - 1]
def birles(yil, sinif, W, H, *par):
    """Aynı MEB sorusunun parçalarını (görsel, kök, tablo) boşlukları atarak tek kâğıda dizer; içeriği değiştirmez.
    par: (kaynak pdf, (x0, y0, x1, y1), (yeni x, yeni y), ölçek)"""
    return dict(yil=yil, sinif=sinif, W=W, H=H, par=par, ciz=None)
def ek(W, H, ciz): return dict(yil=None, sinif=0, W=W, H=H, par=(), ciz=ciz)      # kendi yazdığımız ek soru
def yil(pdf): return pdf['yil'] if isinstance(pdf, dict) else pdf[0]
def kaynak(pdf): return f'MEB örnek sorusu, {yil(pdf)}' if yil(pdf) else 'Ek soru (MEB sorusu değildir)'
class Kalem:
    """Ek soru kâğıdına yazı, çizgi ve tablo çizer"""
    def __init__(s, pg):
        s.pg = pg; pg.insert_font('ar', os.path.join(FONT, 'LiberationSans-Regular.ttf')); pg.insert_font('ab', os.path.join(FONT, 'LiberationSans-Bold.ttf'))
        s.f = {k: pymupdf.Font(fontfile=os.path.join(FONT, f'LiberationSans-{v}.ttf')) for k, v in (('ar', 'Regular'), ('ab', 'Bold'))}
    def yaz(s, x, y, t, pt=11, b=False, orta=False, renk=(.13, .12, .13)):
        k = 'ab' if b else 'ar'; x -= s.f[k].text_length(t, pt) / 2 if orta else 0; s.pg.insert_text((x, y), t, fontname=k, fontsize=pt, color=renk)
    def kutu(s, *r, dolgu=None, renk=(.3, .3, .3)): s.pg.draw_rect(pymupdf.Rect(r), color=renk, fill=dolgu, width=.8)
_k = {}
def _kur(kok, q):
    if id(q) not in _k:
        n = pymupdf.open(); p = n.new_page(width=q['W'], height=q['H'])
        for src, r, (x, y), o in q['par']:
            g = sayfa(kok, q['sinif'], src); r = pymupdf.Rect(r); p.show_pdf_page(pymupdf.Rect(x, y, x + r.width * o, y + r.height * o), g.parent, g.number, clip=r)
        if q['ciz']: q['ciz'](Kalem(p)); n.set_metadata({'title': 'ek'})
        _k[id(q)] = pymupdf.open(stream=n.tobytes(), filetype='pdf')
    return _k[id(q)][0]
def oturt(pg, q, Z=6):
    """PDF'nin yazı katmanı birkaç harf kayık olabiliyor: kenarları görüntüdeki en yakın kelime boşluğuna çeker"""
    c = pymupdf.Rect(q.x0 - 30, q.y0 + 2, q.x1 + 30, q.y1 - 1) & pg.rect
    p = pg.get_pixmap(matrix=pymupdf.Matrix(Z, Z), clip=c, colorspace=pymupdf.csGRAY, alpha=False)
    a = np.frombuffer(p.samples, np.uint8).reshape(p.height, p.stride)[:, :p.width]; dolu = (a < 110).any(0)
    ham = []; i = 0
    while i < len(dolu):                    # yazılı aralıklar (kelimeler)
        if dolu[i]:
            j = i; son = i
            while j < len(dolu) and j - son <= 1.7 * Z:
                if dolu[j]: son = j
                j += 1
            ham.append((c.x0 + i / Z, c.x0 + (son + 1) / Z)); i = son + 1
        i += 1
    if not ham: return (q.x0, q.y0, q.x1, q.y1)
    x0 = min((k[0] for k in ham), key=lambda v: abs(v - q.x0)); x1 = min((k[1] for k in ham if k[1] > x0), key=lambda v: abs(v - q.x1))
    return (x0, q.y0, x1, q.y1)
def bul(pg, metin, kirp):
    r = pg.search_for(metin, clip=pymupdf.Rect(kirp))
    if not r: raise SystemExit(f'PDF’de bulunamadı: {metin!r}')
    u = [r[0]]                      # yalnızca ilk geçiş; aynı satırda bölünen parçalar birleştirilir
    for q in r[1:]:
        if abs(q.y0 - u[0].y0) < 2 and -1 < q.x0 - u[0].x1 < 4: u[0] = u[0] | q
    return [oturt(pg, q) for q in u]
def numaralar(pg, kirp):
    """Görüntüdeki soru numaraları (3. ya da 3.1.): sunumdaki numarayla karışmasın diye beyazla kapatılır"""
    if pg.parent.metadata.get('title') == 'ek': return []
    W = pg.get_text('words', clip=pymupdf.Rect(kirp)); out = []
    for w in W:
        if (w[0] < 66 and re.fullmatch(r'\d\.', w[4])) or (w[0] < 90 and re.fullmatch(r'\d\.\d\.', w[4])):
            sag = min([v[0] for v in W if abs(v[1] - w[1]) < 4 and v[0] > w[0] + 2 and v is not w] or [w[2] + 3])
            out.append((w[0] - 4, w[1] - .5, max(w[2], min(sag - 1.5, w[2] + 5)), w[3] + .5))
    return out
_f = {}
def font(ad, px, w=None):
    k = (ad, px, w)
    if k not in _f:
        f = ImageFont.truetype(os.path.join(FONT, ad), px)
        if w: f.set_variation_by_axes([w])
        _f[k] = f
    return _f[k]
def parcala(t):
    """'*a b* c' -> [(kelime, vurgu)]"""
    out = []; onceki = ''
    for i, s in enumerate(t.split('*')):
        v = i % 2 == 1
        for j, w in enumerate(s.split(' ')):
            if j == 0 and out and i and not onceki.endswith(' ') and w:   # vurguya bitişik noktalama
                out.append((w, v, False)); continue
            if w: out.append((w, v, True))
        onceki = s
    return out
def yerlesim(kutu, maddeler, enb, ad, kalin=None, aralik=1.27, enk=8):
    """Sığan en büyük punto. Dönen: punto, madde başına [satır: [(kelime, vurgu, x)]], y listesi"""
    x, y, w, h = kutu; s = enb
    while s >= enk:
        F = font(ad, 200); G = font(kalin or ad, 200); L = lambda t, v: (G if v else F).getlength(t) / 200 * s
        sp = L(' ', False); hepsi = []; ok = True
        for m in maddeler:
            sat = [[]]; cx = 0
            for wd, v, bos in parcala(m):
                ww = L(wd, v); bx = cx + (sp if sat[-1] and bos else 0)
                if bx + ww > w and sat[-1]: sat.append([]); bx = 0
                if ww > w: ok = False
                sat[-1].append((wd, v, bx)); cx = bx + ww
            hepsi.append(sat)
        top = sum(len(m) for m in hepsi) * s * aralik + (len(hepsi) - 1) * s * .28
        if ok and top <= h: break
        s -= .25
    else: raise SystemExit(f'SIĞMIYOR: {maddeler}')
    ys = []; cy = y
    for m in hepsi: ys.append(cy); cy += len(m) * s * aralik + s * .28
    return s, hepsi, ys, s * aralik
