"""Sitedeki PDF'leri düzeltir. Kullanım: uret.py <site pdf klasörü> <çıktı klasörü>"""
import sys, os, re, io
import pymupdf as fz
import numpy as np
from PIL import Image
from sorular import Y
SRC, OUT = sys.argv[1:3]; os.makedirs(OUT, exist_ok=True)
FD = '/usr/share/fonts/truetype/liberation/LiberationSans-'
FN = {'r': FD+'Regular.ttf', 'b': FD+'Bold.ttf', 'i': FD+'Italic.ttf'}
F = {k: fz.Font(fontfile=v) for k, v in FN.items()}
for y in Y.values():
    for c in set(''.join(y)) - {'\n'}: assert F['r'].has_glyph(ord(c)), c
hx = lambda h: tuple(int(h[i:i+2], 16)/255 for i in (0, 2, 4))
KOYU, YESIL, TUR, GRI = hx('1e2b26'), hx('2e8b63'), hx('b9770e'), hx('9aa8a2')
BG, UST = (.957, .953, .925), (.0902, .196, .169)
def yaz(p, x, y, t, f, s, c): p.insert_text((x, y), t, fontname='L'+f, fontfile=FN[f], fontsize=s, color=c)
def sar(t, s, w):
    o = []
    for par in t.split('\n'):
        l = ''
        for k in par.split(' '):
            d = (l+' '+k) if l else k
            if F['r'].text_length(d, s) > w and l: o.append(l); l = k
            else: l = d
        o.append(l)
    return o
def blok(p, t, x, y, w, h, enb, enk=9):
    """Metni kutuya sığan en büyük boyda yazar; boş satır yarım aralık. Bittiği y'yi döndürür."""
    s = enb
    while True:
        L = sar(t, s, w); H = sum(1.2*s*(1 if l else .5) for l in L)
        if H <= h or s <= enk: break
        s -= .5
    assert H <= h, (t[:40], H, h)
    for l in L:
        if l: yaz(p, x, y+.905*s, l, 'r', s, KOYU)
        y += 1.2*s*(1 if l else .5)
    return y, s
AD, KAY = {}, {}
def ad(k): return AD.setdefault(k, fz.open(f'{SRC}/2026-2027-biy-{k}-yazili-sorulari.pdf')[1].get_text().split('\n')[1].strip())
def temel(d, i, bas, alt, no, sen=None):
    p = d.new_page(i, width=960, height=540)
    p.draw_rect(p.rect, color=None, fill=BG); p.draw_rect(fz.Rect(0, 0, 960, 72), color=None, fill=UST)
    if sen: senbas(p, *sen)
    else: yaz(p, 46.8, 46, bas, 'b', 26, (1, 1, 1))
    yaz(p, 46.8, 97.5, alt, 'i', 15, YESIL)
    if no: yaz(p, 930.4-F['r'].text_length(str(no), 10), 516, str(no), 'r', 10, GRI)
    return p
def senbas(p, sol, sag):
    yaz(p, 40, 47.5, sol, 'b', 22, (1, 1, 1)); yaz(p, 939.8-F['b'].text_length(sag, 13), 44.6, sag, 'b', 13, hx('ffd640'))
BOY = []
def soru_sayfa(d, i, k, n, top, no, sen=None):
    q, c, pu = Y[k, n]; bas = f'BİY.{k.replace("-", ".")} · Soru {n}/{top} · YZ Örnek Soru'
    p = temel(d, i, bas, ad(k), no, sen and (sen[0], sen[1]))
    _, s1 = blok(p, q, 46.8, 126.6, 866, 372, 30)
    p = temel(d, i+1, bas, ad(k), no and no+1, sen and (sen[0]+' • CEVAP', sen[1]))
    y, _ = blok(p, q, 46.8, 118.4, 866, 190, 15); y = max(y+20, 216)
    for x, ba, t, cb, dolgu, kenar in ((43.2, 'CEVAP', c, YESIL, (.91, .945, .925), (.243, .608, .431)), (489, 'PUANLAMA', pu, TUR, (.984, .941, .863), (.878, .659, .29))):
        p.draw_rect(fz.Rect(x, y, x+427.8, 511.2), color=kenar, fill=dolgu, width=1.25, radius=.03)
        yaz(p, x+14.4, y+23, ba, 'b', 14, cb)
        _, s = blok(p, t, x+14.4, y+36, 399, 511.2-y-44, 22); BOY.append((k, n, s1, ba, s))
def sil(p, r, renk):
    p.add_redact_annot(r, fill=renk); p.apply_redactions(images=0, graphics=0)
def kutu(p, r, t, enb):
    """Cevap kutusunun içini (başlık altı) yeniler. r: kutunun iç alanı."""
    r = fz.Rect(r); sil(p, r, (.91, .945, .925)); blok(p, t, r.x0+7, r.y0+2, r.width-13, r.height-4, enb)
def numara(p, no):
    sil(p, fz.Rect(912, 508.5, 940, 520), None); sil_no(p, no)
def sil_no(p, no): yaz(p, 930.4-F['r'].text_length(str(no), 10), 516, str(no), 'r', 10, GRI)
def baslik(p, k, n, top, alt=False):
    m = re.search(r'Soru \d+/\d+ · (.+)', p.get_text()); kay = m[1].strip()
    sil(p, fz.Rect(40, 20, 700, 54), UST); yaz(p, 46.8, 46, f'BİY.{k.replace("-", ".")} · Soru {n}/{top} · {kay}', 'b', 26, (1, 1, 1))
    if alt: sil(p, fz.Rect(40, 82, 900, 102), BG); yaz(p, 46.8, 97.5, ad(k), 'i', 15, YESIL)
def ac(ad_): return fz.open(f'{SRC}/2026-2027-{ad_}.pdf')
def kaydet(d, ad_):
    d.set_metadata({**d.metadata, 'title': d.metadata.get('title') or ad_})
    d.save(f'{OUT}/2026-2027-{ad_}.pdf', garbage=4, deflate=True); print(ad_, len(d))
TASI = {'9-1-4': [('9-1-1', 3), ('9-1-1', 4), ('9-1-1', 5)], '9-1-3': [('9-1-2', 1)], '10-1-3': [('10-1-2', 6)]}
SULUK = '''Beslenme: Kan emerek besinini dışarıdan hazır alması (heterotrof).
Organizasyon: Vücudunun halka, deri ve çekmen gibi yapılardan oluşması.
Uyum (Adaptasyon): Çekmenleriyle tutunup yer değiştirebilmesi.'''
MEYVE = '''Bilimsel bilginin doğası: Bilimsel bilgi özgündür, çıkarım ve gözleme dayalıdır.

Uygulanan basamak: Gözlem yapma.'''
ISIK = '''Işık kaynağı deney tüpüne yaklaştırılabilir veya ışık şiddeti artırılabilir. Suya sodyum bikarbonat (NaHCO₃) eklenerek CO₂ miktarı artırılabilir. Su sıcaklığı optimum dereceye getirilebilir. Fotosentez hızını artıracak dalga boyunda (mor, mavi, kırmızı) ışık kullanılabilir.'''
GRUP = '''1. Grup: 5 kişilik grupta yalnızca 3 kişi çalışmıştır. Rapor, çalışmaya katkısı olmayanları da kapsayacak şekilde grup adına verilmiştir.
2. Grup: Çevrede gözlem yapmaları istendiği hâlde gözlem yapmamış, internetteki bilgileri kendi çalışmaları gibi sunmuşlardır.
3. Grup: İncelemeleri sırasında kuşların yuvalarına ve yavrularına zarar vermişlerdir. Araştırmalarda canlılara ve yaşam alanlarına zarar verilmemelidir.'''
SCHON = '''Schön, uydurma veriler üretmiş, aynı şekilleri farklı makalelerde kullanmış ve gerçeğin ortaya çıkmasını engellemek için veri dosyalarını yok etmiştir. Bu durum bilimsel dürüstlük, doğrulanabilirlik ve güvenilirlik ilkelerine aykırıdır.'''
def cevaplar(d, k):
    if k == '9-1-3': kutu(d[8], (50, 307, 465, 505), SCHON, 21)
    if k == '9-1-4': kutu(d[10], (50, 288, 465, 505), SULUK, 23)
    if k == '9-1-2': kutu(d[4], (50, 307, 465, 505), MEYVE, 23)
    if k == '10-1-3': kutu(d[4], (525, 148, 928, 322), ISIK, 18.5)
    if k == '10-1-2':
        p = d[2]; L = [l for b in p.get_text('dict')['blocks'] for l in b.get('lines', []) if 'fotofosforilasyon' in ''.join(s['text'] for s in l['spans'])]
        for l in L:
            t = ''.join(s['text'] for s in l['spans']); r = fz.Rect(l['bbox']); s = l['spans'][0]['size']
            sil(p, fz.Rect(r.x0, r.y0+1.5, r.x1, r.y1-1.5), (.91, .945, .925)); yaz(p, r.x0, l['spans'][0]['origin'][1], t.replace('Fotoliz ve fotofosforilasyonla O₂', 'Fotoliz sonucu O₂').strip(), 'r', s, KOYU)
for k in dict.fromkeys([a for a, _ in Y] + list(TASI)):
    d = ac(f'biy-{k}-yazili-sorulari'); ek = TASI.get(k, []); top = 10+len(ek); cevaplar(d, k)
    for n in [n for a, n in Y if a == k]:
        d.delete_pages(2*n-1, 2*n); soru_sayfa(d, 2*n-1, k, n, top, 2*n)
    if ek:
        for q in range(1, 11):
            if (k, q) not in Y:
                for i in (2*q-1, 2*q): baslik(d[i], k, q, top)
        for j, (a, n) in enumerate(ek):
            d.insert_pdf(ac(f'biy-{a}-yazili-sorulari'), from_page=2*n-1, to_page=2*n)
            for i in (0, 1):
                p = d[-2+i]; baslik(p, k, 11+j, top, True); numara(p, len(d)-1+i)
                if i and a == '9-1-2': kutu(p, (525, 148, 928, 374), GRUP, 17)
    kaydet(d, f'biy-{k}-yazili-sorulari')
# ---- senaryolar: (senaryo, soru no, toplam, yeni soru)
def satir(ad_):
    """Kapaktaki sarı 'n MEB + m YZ' satırını zeminden ayırır: (y0, x0, alfa)."""
    d = ac(ad_); im = d.extract_image(d[0].get_images()[0][0]); a = np.asarray(Image.open(io.BytesIO(im['image'])).convert('RGB')).astype(float)
    bg = a[:, 5:6, :]; al = np.clip((a[:, :, 0]-bg[:, :, 0])/(255-bg[:, :, 0]), 0, 1)
    sari = (al > .35) & (a[:, :, 2] < 140); r = np.where(sari.any(1))[0]
    son = r[-1]; b = son
    while b-1 in r or b-2 in r or b-3 in r: b -= 1 if b-1 in r else 2 if b-2 in r else 3
    x = np.where(al[b-3:son+4].max(0) > .1)[0]
    return a, bg, b-3, son+4, x[0]-2, x[-1]+3, al[b-3:son+4, x[0]-2:x[-1]+3]
def harf(al):
    c = al.max(0) > .08; o = []; b = None
    for i, v in enumerate(list(c)+[False]):
        if v and b is None: b = i
        if not v and b is not None: o.append((b, i)); b = None
    return o
def kapak(d, ad_, kaynak, degis=False):
    a, bg, y0, y1, x0, x1, _ = satir(ad_); yal = satir(kaynak)[6]
    if degis:   # ilk ve ikinci rakam yer değiştirir (4 MEB + 2 YZ -> 2 MEB + 4 YZ)
        g = harf(yal); i2 = max(range(1, len(g)-1), key=lambda i: (g[i][0]-g[i-1][1] > 6 and g[i+1][0]-g[i][1] > 6)*100-abs(g[i][0]-yal.shape[1]*.5)/yal.shape[1]*100)
        A, B = g[0], g[i2]; ga, gb = yal[:, A[0]:A[1]].copy(), yal[:, B[0]:B[1]].copy()
        yal = np.concatenate([yal[:, :A[0]], gb, yal[:, A[1]:B[0]], ga, yal[:, B[1]:]], 1)
    a[y0:y1, x0-4:x1+4] = bg[y0:y1]
    w = yal.shape[1]; s = round(960-w/2); h = min(yal.shape[0], y1-y0+6); al = yal[:h, :, None]
    a[y0:y0+h, s:s+w] = bg[y0:y0+h]*(1-al)+np.array([255, 214, 64])*al
    b = io.BytesIO(); Image.fromarray(a.round().astype('uint8')).save(b, 'PNG'); p = d[0]; d[0].replace_image(p.get_images()[0][0], stream=b.getvalue())
def senaryo(ad_, isler, kap=None):
    d = ac(ad_); S = ad_[-1]
    for no, (k, n) in isler:
        i = [i for i in range(len(d)) if re.search(rf'Soru\s{no}/(\d)', d[i].get_text().replace('\xa0', ' ').split('Senaryo')[-1])]
        top = re.search(rf'Soru\s{no}/(\d)', d[i[0]].get_text().replace('\xa0', ' ').split('Senaryo')[-1])[1]; assert len(i) == 2, i
        d.delete_pages(i[0], i[1]); soru_sayfa(d, i[0], k, n, 10, None, (f'Senaryo {S} • Soru {no}/{top}', f'BİY.{k.replace("-", ".")} • YZ Örnek Soru'))
    if kap: kapak(d, ad_, *kap)
    if ad_ == '10-sinif-senaryo-4': kutu(d[len(d)-1], (525, 148, 928, 322), ISIK, 18.5)
    kaydet(d, ad_)
senaryo('10-sinif-senaryo-4', [(3, ('10-1-1', 7))])
senaryo('10-sinif-senaryo-3', [(5, ('10-1-5', 4))])
senaryo('10-sinif-senaryo-1', [(5, ('10-1-5', 2))], ('9-sinif-senaryo-1',))
senaryo('9-sinif-senaryo-1', [(4, ('9-1-2', 1))], ('10-sinif-senaryo-4',))
senaryo('9-sinif-senaryo-4', [(2, ('9-1-1', 3)), (3, ('9-1-1', 4))], ('9-sinif-senaryo-4', True))
print(*[b for b in BOY if b[2] < 24 or b[4] < 17], sep='\n')
