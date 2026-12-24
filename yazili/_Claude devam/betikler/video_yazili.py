"""Kendi yazılı örneklerimizin kartlı videosu.  python video_yazili.py <sınıf> <senaryo> <çıktı.mp4> [--kare]
Sorular yazili_ornek/sorular<sınıf>.py, görseller yazili_ornek/gorsel/ içinden okunur. Çizim ve ses video.py'den gelir."""
import sys, os, re, importlib
SN = int(sys.argv[2]); HR = os.path.dirname(os.path.abspath(__file__)); YO = os.environ.get('YAZILI_ORNEK', os.path.join(HR, 'yazili_ornek')); sys.path[:0] = [HR, YO]
import video as v
from video import *
Q = importlib.import_module(f'sorular{SIN}'); SOR = Q.SENARYO[SN]
PARCA = [(i, j) for i, q in enumerate(SOR) for j in range(len(q['parca']))]
WEB = ['biyolojirehberi.com', 'YouTube: @BiyoRehber', 'Instagram: @biyolojininrehberi']
EMIR = re.compile(r'^(?![Kk]ulland)\w{3,}(ınız|iniz|unuz|ünüz)[.,]?$'); SAYI = {1: 'Bir', 2: 'İki', 3: 'Üç', 4: 'Dört', 5: 'Beş'}
nb = lambda t: t.replace(' °C', '\u00a0°C').replace(' mg/dL', '\u00a0mg/dL')
no = lambda i, j: f'{i+1}.{j+1}' if len(SOR[i]['parca']) > 1 else f'{i+1}'

# ---------- kart içeriği (beyaz zemin üstüne): her blok (resim, altı çizilecek yerler)
def par(t, px, w, c=DK, kal=500, bas='', baskal=800, girinti=None, emir=False, basc=None):
    """bas: satır başı işareti ya da kalın etiket"""
    f, fb = B2(px, kal), B2(px, baskal); g = f.getlength(' '); lh = int(px * 1.24); X = 0; y = 0; L = []; R = []
    if bas: L.append((0, 0, bas, fb, basc or ANA)); X = fb.getlength(bas) + g
    ic = girinti if girinti is not None else 0
    if girinti is not None: X = max(X, girinti)
    for s in nb(t).split(' '):
        n = f.getlength(s)
        if X + n > w and X > ic: X = ic; y += lh
        L.append((X, y, s, f, c))
        if emir and EMIR.match(s): R.append((X, y + lh - px * .08, X + f.getlength(s.rstrip('.,')), y + lh))
        X += n + g
    im = Image.new('RGB', (int(w), y + lh + int(px * .22)), BEYAZ); d = ImageDraw.Draw(im)
    for x, yy, s, ff, cc in L: d.text((x, yy), s, font=ff, fill=cc)
    return im, R
def tablo(sat, en, px, w):
    px = int(px * .88); f, fb = B2(px, 500), B2(px, 700); W0 = min(w, sum(en) * px * 2.25); k = W0 / sum(en); g = [e * k for e in en]
    if any(max((fb if i == 0 or j == 0 else f).getlength(x) for x in nb(c).split(' ')) > g[j] - 22 for i, r in enumerate(sat) for j, c in enumerate(r)): return None
    lh = int(px * 1.18); hs = []; tx = []
    for i, r in enumerate(sat): z = [sar(nb(c), fb if i == 0 or j == 0 else f, g[j] - 22) for j, c in enumerate(r)]; tx.append(z); hs.append(max(map(len, z)) * lh + int(px * .5))
    im = Image.new('RGB', (int(W0) + 2, sum(hs) + 2), BEYAZ); d = ImageDraw.Draw(im); y = 0
    for i, z in enumerate(tx):
        x = 0
        for j, L in enumerate(z):
            d.rectangle((x, y, x + g[j], y + hs[i]), fill=ANA if i == 0 else ACIK if j == 0 else BEYAZ, outline=acik(GRI, .35), width=1); ff = fb if i == 0 or j == 0 else f; yy = y + (hs[i] - lh * len(L)) / 2 - px * .06
            for s in L: d.text((x + 11 if j == 0 or max(len(q[j]) for q in sat[1:]) > 13 else x + (g[j] - ff.getlength(s)) / 2, yy), s, font=ff, fill=BEYAZ if i == 0 else DK); yy += lh
            x += g[j]
        y += hs[i]
    return im
@lru_cache(None)
def resim(ad): return Image.open(f'{YO}/gorsel/{ad}.png').convert('RGB')
def govde(q, px, w, ih):
    B = []
    for x in q['govde']:
        if isinstance(x, str): B.append((*par(x, px, w), 0))
        elif x[0] == 'madde': B += [(*par(m, px, w - 14, bas='•', girinti=px * .75), 14) for m in x[1]]
        elif x[0] == 'roma': B += [(*par(m, px, w - 14, bas=r + '.', girinti=px * 1.5), 14) for r, m in zip(('I', 'II', 'III', 'IV', 'V', 'VI'), x[1])]
        elif x[0] == 'tablo':
            t = tablo(x[1], x[2], px, w)
            if t is None: return None
            B.append((t, [], 0))
        elif x[0] == 'resim': r = resim(x[1]); k = min(w / r.width, ih / r.height); B.append((r.resize((int(r.width * k), int(r.height * k)), Image.LANCZOS), 'resim', int((w - r.width * k) / 2)))
        elif x[0] == 'not': B.append((*par('Not: ' + x[1], int(px * .8), w, GRI), 0))
    return B
def kokler(p, px, w):
    B = [(*par(p['kok'], px, w, KOYU, 700, emir=True), 0)]; a = p['alan']
    if isinstance(a, tuple) and a[0] == 'iddia': B += [(*par(f'“{m}”', px, w - 14, bas=f'{i}. iddia:', emir=False), 14) for i, m in enumerate(a[1], 1)]
    if isinstance(a, tuple) and a[0] == 'tablo':
        t = tablo(a[1], a[2], int(px * .9), w)
        if t is None: return None
        B.append((t, [], 0))
    return B
def boy(B, ar): return sum(b[0].height for b in B) + ar * (len(B) - 1)
KW, KH, PAY = 1450, 905, 40
@lru_cache(None)
def soru_karti(i, j):
    """en büyük yazıyla sığan düzen: alt alta ya da (görsel/tablo solda, soru sağda) yan yana"""
    q = SOR[i]; p = q['parca'][j]; w = KW - 2 * PAY; h = KH - 2 * PAY; gr = any(not isinstance(x, str) and x[0] in ('resim', 'tablo') for x in q['govde'])
    for px in range(42, 21, -1):
        ar = int(px * .42)
        for ih in (430, 380, 340):
            G, K = govde(q, px, w, ih), kokler(p, px, w)
            if G and K and boy(G, ar) + boy(K, ar) + ar * 3 <= h: return ciz_kart(px, ar, [(PAY, PAY, G), (PAY, PAY + boy(G, ar) + ar * 3, K)], None, PAY + boy(G, ar) + int(ar * 1.5))
            if not any(not isinstance(x, str) and x[0] == 'resim' for x in q['govde']): break
        if gr:
            for o in (.56, .5, .62):
                a = int((w - 50) * o); b = w - 50 - a; G, K = govde(q, px, a, 470), kokler(p, px, b)
                if G and K and max(boy(G, ar), boy(K, ar)) <= h: return ciz_kart(px, ar, [(PAY, PAY, G), (PAY + a + 50, PAY, K)], PAY + a + 25, None)
    raise SystemExit(f'SIĞMIYOR {SIN} {SN} {no(i, j)}')
def ciz_kart(px, ar, blok, dik, yat):
    H1 = max(int(y + boy(B, ar) + PAY) for _, y, B in blok); im = Image.new('RGB', (KW, H1), BEYAZ); d = ImageDraw.Draw(im); R = []; rs = None
    for x, y, B in blok:
        for b, r, g in B:
            im.paste(b, (int(x + g), int(y)))
            if r == 'resim': rs = (int(x + g), int(y), b.width, b.height)
            else: R += [(x + g + a, y + c, x + g + e, y + f) for a, c, e, f in r]
            y += b.height + ar
    if dik: d.line((dik, PAY, dik, H1 - PAY), fill=acik(ANA, .7), width=3)
    if yat: d.line((PAY, yat, KW - PAY, yat), fill=acik(ANA, .7), width=3)
    return im, R, rs, px
@lru_cache(None)
def cevap_kartlari(i, j):
    p = SOR[i]['parca'][j]; O = p['ornek']; w = KW - 90
    kok = None
    for px in range(46, 23, -1):
        kp = min(32, px); kok = par(p['kok'], kp, KW - 40, KOYU, 650)[0]; ic = []
        for o in O:
            m = re.match(r'^([^:.!?]{1,46}):\s+(.+)$', o); ic.append(par(m[2], px, w, bas=m[1] + ':') [0] if m else par(o, px, w)[0])
        ic = [c for c in ic]; pay = int(px * .42); ara = 14; top = kok.height + 26 + sum(c.height + 2 * pay for c in ic) + ara * (len(ic) - 1)
        if top <= KH: break
    else: raise SystemExit(f'CEVAP SIĞMIYOR {SIN} {SN} {no(i, j)}')
    L = []; y = kok.height + 26; bos = min(26, (KH - top) // max(1, len(ic) + 1))
    for c in ic:
        k = kutu(KW, c.height + 2 * pay, 20, BEYAZ).copy(); d = ImageDraw.Draw(k); k.paste(c, (24 + 45, 24 + pay)); d.rounded_rectangle((24, 24 + 14, 24 + 12, 24 + c.height + 2 * pay - 14), 6, fill=ANA); L.append((k, y + (c.height + 2 * pay) / 2)); y += c.height + 2 * pay + ara + bos
    kz = Image.new('RGBA', kok.size, (*DK, 0)); a = ImageChops.invert(kok.convert('L')); kz.paste(Image.new('RGBA', kok.size, (*KOYU, 255)), (0, 0)); kz.putalpha(a.point(lambda q: min(255, int(q * 1.25)))); return kz, L, px

# ---------- sahneler
class YKapak(Kapak):
    def __init__(s, bas, alt, sure): super().__init__(bas, alt, None, WEB[0], sure)
class Liste(Sahne):
    def __init__(s):
        super().__init__(); s.sat = [(str(i + 1), q['kod'], Q.CIKTI[q['kod']][0], sum(p['puan'] for p in q['parca'])) for i, q in enumerate(SOR)]; s.sure = 4 + len(SOR) * .95; s.ses = [(.6 + i * .3, 'pop') for i in range(len(SOR))]; s.anlar = [s.sure - .1]
    def ciz(s, t):
        b = zemin('acik').copy(); d = ImageDraw.Draw(b); sol(b, yazi('Bu yazılıda neler var?', 72, KOYU, kal=800), 90, 30); h = min(116, 850 // len(s.sat))
        for i, (n, k, ad, pu) in enumerate(s.sat):
            u = cik(pr(t, .5 + i * .3, .45)); dx = int((1 - u) * 1900); y = 165 + i * h; o = y + (h - 14) / 2
            if u <= 0: continue
            d.rounded_rectangle((90 + dx, y, 1520 + dx, y + h - 14), 20, fill=BEYAZ); d.ellipse((108 + dx, o - 33, 174 + dx, o + 33), fill=ANA); yapis(b, yazi(n, 40, BEYAZ, kal=800), 141 + dx, o + 5)
            sol(b, yazi(k, 32, ANA, kal=800), 200 + dx, o - 26); e = yazi(ad, 30, DK, 960, 550, ar=1.08); sol(b, e, 335 + dx, o - e.height / 2 + 4); e = yazi(f'{pu} puan', 32, DK, kal=700); sol(b, e, 1495 - e.width + dx, o - 26)
        m_ciz(b, t, 1720, 850, 260, 'mutlu'); im = balon('100 puan', f'{len(SOR)} soru var. Soru sayıları MEB senaryosuna uygun.', SARI, DK, 340); yapis(b, im, 1712, 690 - im.height / 2, max(0, zip_(pr(t, 1.2 + len(SOR) * .3, .4)))); return b
class YSoru(Sahne):
    def __init__(s, i, j):
        super().__init__(); s.i, s.j = i, j; q = SOR[i]; p = s.p = q['parca'][j]; s.sira = PARCA.index((i, j)); s.giris = ('kaydir', 'yukari', 'yakin', 'iris')[i % 4] if j == 0 else 'yukari'; s.gel = ('dus', 'sag', 'pat')[i % 3] if j == 0 else None
        s.kart, s.R, s.rs, _ = soru_karti(i, j); s.kz, s.C, _ = cevap_kartlari(i, j)
        kel = lambda x: len(str(x).split()); g = sum(kel(x) if isinstance(x, str) else sum(map(kel, x[1])) if x[0] in ('madde', 'roma') else sum(kel(c) for r in x[1] for c in r) * .6 if x[0] == 'tablo' else 0 for x in q['govde'])
        t = 1.3; s.zm = None
        if j == 0:
            t += kis(g / 4.2, 2, 20)
            if s.rs: s.zm = (t, t + 5); s.ses += [(t, 'pop'), (t + 4.6, 'pop')]; s.anlar.append(t + 2.5); t += 5.3
        t += kis(kel(p['kok']) / 3.6, 2.5, 9); s.al = []
        for r in s.R: s.al.append((t, r)); s.ses.append((t, 'fosfor')); t += .7
        s.tu = t; s.ses.append((t, 'uyari')); s.anlar.append(t + 1); s.ts = t + 3; s.say = 5; s.ses += [(s.ts + k, 'tik') for k in range(5)]; s.tc = s.ts + 5.2; s.ses.append((s.tc - .1, 'ding')); t = s.tc + .6; s.ca = []; s.anlar.append(s.ts + 2)
        for o in p['ornek']: s.ca.append(t); s.ses.append((t, 'pop')); t += max(1.3, kel(o) / 3.3)
        s.tb = t + .3; s.ses += [(s.tb, 'damga'), (s.tb + .15, 'fanfar')]
        n = len(s.R) + p['kok'].count('?'); s.uy = f'{p["puan"]} puanlık soru. ' + (f'{SAYI.get(n, n)} görev var, hepsini cevapla.' if n > 1 else 'Senden isteneni tam yaz.')
        m = re.search(r'\(([^()]*puan)\)\s*$', p['tam']); s.pu = (m[1][0].upper().replace('I', 'I') + m[1][1:] + '.').replace(' puan.', ' puan.') if m else p['tam']
        if m and m[1][0] == 'i': s.pu = 'İ' + s.pu[1:]
        s.sure = s.tb + max(5, len(s.pu.split()) / 2.6 + 1.5); s.anlar.append(s.sure - .1); random.seed(s.sira); s.kon = [(random.uniform(-1, 1), random.uniform(-1.6, -.5), random.choice([SARI, YESIL, KIR, ANA]), random.uniform(8, 17), random.random() * 6) for _ in range(60)]; s.tab = {}
    def taban(s, ne):
        """değişmeyen zemin: s=soru (altı çizili sayısıyla), c=cevap (açılan kart sayısıyla)"""
        if ne in s.tab: return s.tab[ne]
        b = zemin('acik').copy(); d = ImageDraw.Draw(b); sol(b, etiket(f'SORU {no(s.i, s.j)}', 48, ANA, BEYAZ), 14, 0); e = etiket(SOR[s.i]['kod'], 34, SARI, DK); sol(b, e, W - e.width - 8, 12)
        d.rectangle((0, H - 10, W, H), fill=acik(ANA, .75)); sol(b, yazi(f'{SIN}. sınıf 1. dönem 2. yazılı örneği, Senaryo {SN}', 24, GRI, kal=500), 44, 1034); e = yazi(WEB[0], 26, ANA, kal=700); sol(b, e, 1486 - e.width, 1032)
        s.y = 118 + (KH - s.kart.height) // 2 if s.kart.height > 620 else 118 + (KH - s.kart.height) // 3
        if ne[0] == 's':
            k = kutu(KW, s.kart.height, 22, BEYAZ); b.paste(k, (36 - 24, s.y - 24), k); b.paste(s.kart.crop((8, 12, KW - 8, s.kart.height - 12)), (44, s.y + 12)); [s.cizgi(b, r, 1) for _, r in s.al[:ne[1]]]
        elif ne[0] == 'c':
            b.paste(s.kz, (56, 118), s.kz)
            for k, cy in s.C[:ne[1]]: b.paste(k, (36 - 24, int(118 + cy - k.height / 2)), k)
        s.tab = {q: z for q, z in s.tab.items() if q[0] != ne[0]} | {ne: b}; return b
    def cizgi(s, b, r, u):
        x0, _, x1, y1 = r; n = 30; pts = [(36 + x0 + (x1 - x0) * k / n, s.y + y1 + 3 + 2.5 * math.sin(k * .9)) for k in range(int(n * yum(u)) + 1)]
        if len(pts) > 1: ImageDraw.Draw(b).line(pts, fill=KIR, width=6, joint='curve')
        return pts[-1]
    def ciz(s, t):
        cx = 1706; hal, zp = 'dusun', False
        if t < s.tc:
            u = pr(t, .4, .75); n = sum(t >= a + .5 for a, _ in s.al)
            if s.gel and u < 1:
                b = s.taban(('bos',)).copy()
                if u > 0:
                    k = kutu(KW, s.kart.height, 22, BEYAZ).copy(); k.paste(s.kart.crop((8, 12, KW - 8, s.kart.height - 12)), (32, 36)); X, Y = 36 + KW / 2, s.y + s.kart.height / 2; z = zip_(u, 1.1)
                    if s.gel == 'dus': yapis(b, k, X, Y - (1 - z) * 1000, 1, (1 - z) * 9)
                    elif s.gel == 'sag': yapis(b, k, X + (1 - z) * 1700, Y, 1, (1 - z) * -10)
                    else: yapis(b, k, X, Y, max(.03, z), (1 - z) * 14)
            else:
                b = s.taban(('s', n)).copy()
                if n < len(s.al) and t >= s.al[n][0]: q = s.cizgi(b, s.al[n][1], pr(t, s.al[n][0], .5)); b.paste(kalem(), (int(q[0] - 2), int(q[1] - 106)), kalem())
        else:
            b = s.taban(('c', sum(t >= a + .45 for a in s.ca))).copy(); u = pr(t, s.tc, .45)
            if u < 1:
                e = s.taban(('s', len(s.al))); x = int((KW + 80) * yum(u)); b.paste(e.crop((x, 100, 1500, 1028)), (0, 100)) if x < 1500 else None
            for a, (k, cy) in zip(s.ca, s.C):
                if a <= t < a + .45: z = zip_(pr(t, a, .45), 1.2); yapis(b, k, 36 + KW / 2 + (1 - z) * 260, 118 + cy, .8 + .2 * z, 0, min(1, pr(t, a, .2)))
        d = ImageDraw.Draw(b); d.rectangle((0, H - 10, int(W * (s.sira + kis(t / s.sure)) / len(PARCA)), H), fill=ANA)
        def bal(t0, t1, *a):
            if t0 <= t < t1:
                im = balon(*a); u = max(0, zip_(pr(t, t0, .4))); sl = math.sin((t - t0) * 26) * 5 * max(0, 1 - (t - t0) / .9) if a[0] == 'Dikkat!' else 0; yapis(b, im, cx, 760 - im.height / 2, u, sl)
        bal(.9, s.zm[0] if s.zm else s.tu, 'Oku!', 'Önce metni ve verileri incele.' if s.j == 0 else 'Aynı bilgilerden yararlanarak cevapla.', BEYAZ, KOYU)
        if s.zm: bal(s.zm[1], s.tu, 'Şimdi soru', 'Senden isteneni altı çizili yerlerde bul.', BEYAZ, KOYU)
        bal(s.tu, s.ts, 'Dikkat!', s.uy, SARI, DK)
        if s.ts <= t < s.tc:
            sn = min(4.99, t - s.ts); R = 128 * max(.01, zip_(pr(t, s.ts, .4))) * (1 + .05 * max(0, 1 - (sn % 1) * 4)); c = KIR if sn > 3 else ANA; cy = 480
            d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=BEYAZ); d.arc((cx - R, cy - R, cx + R, cy + R), -90, -90 + 360 * (1 - sn / 5), fill=c, width=24); yapis(b, yazi(str(5 - int(sn)), 130, c, kal=800), cx, cy + 8, max(.01, R / 128)); yapis(b, yazi('Sıra sende!', 52, KOYU, kal=800), cx, 250, max(.01, zip_(pr(t, s.ts, .4)))); yapis(b, yazi('Durdur, cevabını yaz.', 34, KOYU, kal=550), cx, 675)
        bal(s.tc, s.tb, 'Örnek çözüm', 'Kendi cevabınla karşılaştır.', BEYAZ, KOYU)
        if t >= s.tb:
            hal = 'mutlu'; zp = t < s.tb + 2.2; bal(s.tb, 1e9, f'Tam puan: {s.p["puan"]}', s.pu, SARI, DK); u = pr(t, s.tb, .25); im = balon(f'Tam puan: {s.p["puan"]}', s.pu, SARI, DK)
            if 760 - im.height > 290: yapis(b, damga('ÖRNEK\nÇÖZÜM'), cx, 205, 2.2 - 1.2 * cik(u), 8, u)
            a = t - s.tb
            if a < 2.6:
                for vx, vy, c, r, f in s.kon: X = cx + vx * 620 * a * .8; Y = 800 + vy * 760 * a + 620 * a * a; w = abs(math.cos(f + a * 9)) * r + 2; d.rectangle((X - w / 2, Y - r / 2, X + w / 2, Y + r / 2), fill=c)
        m_ciz(b, t, cx, 905, 250, hal, zp)
        if s.zm and s.zm[0] <= t < s.zm[1]:       # görsele yaklaş
            a, e = s.zm; u = yum(min(pr(t, a, .5), 1 - pr(t, e - .5, .5))); r = resim(next(x[1] for x in SOR[s.i]['govde'] if not isinstance(x, str) and x[0] == 'resim')); x, y, w, h = s.rs; k = min(1660 / r.width, 880 / r.height); g = w + (r.width * k - w) * u; z = r.resize((max(2, int(g)), max(2, int(g * r.height / r.width))), Image.BILINEAR if u < 1 else Image.LANCZOS)
            b = Image.blend(b, Image.new('RGB', (W, H), KOYU), .72 * u); X = 36 + x + w / 2 + (W / 2 - 36 - x - w / 2) * u; Y = s.y + y + h / 2 + (H / 2 - s.y - y - h / 2) * u; kk = Image.new('RGB', (z.width + 48, z.height + 48), BEYAZ); kk.paste(z, (24, 24)); b.paste(kk, (int(X - kk.width / 2), int(Y - kk.height / 2)))
        return b
class Son(Sahne):
    giris = 'iris'
    def __init__(s): super().__init__(); s.sure = 8; s.ses = [(.3, 'fanfar')] + [(1.6 + i * .4, 'pop') for i in range(3)]; s.anlar = [7.9]
    def ciz(s, t):
        b = zemin('koyu').copy(); d = ImageDraw.Draw(b); r = 300 * max(0, zip_(pr(t, .2, .6))); d.ellipse((1500 - r, 480 - r, 1500 + r, 480 + r), fill=ACIK); yapis(b, maskot(390, 'mutlu', 0. if t % 3 < .13 else 1.), 1515, 480 - abs(math.sin(t * 4)) * 22, max(0, zip_(pr(t, .4, .5))), math.sin(t * 3) * 5)
        sol(b, yazi(f'Senaryo {SN} tamam!', 104, BEYAZ, kal=800), 110, 130, pr(t, .5, .4)); sol(b, yazi('Puanlarını topla, eksiklerini tekrar et.\nSınavda başarılar!', 44, ACIK, 950, 500, ar=1.35), 110, 290, pr(t, .9, .4))
        for i, (a, m) in enumerate((('WEB', WEB[0]), ('YOUTUBE', '@BiyoRehber'), ('INSTAGRAM', '@biyolojininrehberi'))):
            u = cik(pr(t, 1.6 + i * .4, .45)); dx = -900 * (1 - u); e = etiket(a, 34, SARI, DK); sol(b, e, 86 + dx, 560 + i * 110); sol(b, yazi(m, 50, BEYAZ, kal=700), 400 + dx, 566 + i * 110)
        sol(b, yazi('Sorular MEB örnek sorularına paralel hazırlanmıştır. MEB yayını değildir.', 26, ACIK, kal=500), 110, 1000, pr(t, 2.6, .5)); return b
def sahneler():
    return [YKapak(f'{SIN}. Sınıf Biyoloji', f'1. dönem 2. yazılı örneği\nSenaryo {SN}\n{len(SOR)} soru, 100 puan\nMEB örnek sorularına benzer, özgün sorular', 5.5), Liste(), Kartlar('Nasıl çalışacağız?', I.KURAL[:2] + [('Karşılaştır', 'Örnek çözüme bak, eksiklerini kendi kâğıdında tamamla.')])] + [YSoru(i, j) for i, j in PARCA] + [Son()]
if __name__ == '__main__':
    v.sahneler = sahneler; v.CIK = CIK = sys.argv[3]; tmp = CIK + '_parca'; os.makedirs(tmp, exist_ok=True); L = sahneler()
    if '--kare' in sys.argv:
        for i, s in enumerate(L):
            for j, t in enumerate(s.anlar): s.ciz(t).resize((960, 540), Image.LANCZOS).save(f'{tmp}/{i:02d}_{j}.png')
        print(SIN, SN, len(L), 'sahne', round(sum(s.sure for s in L) / 60, 1), 'dk', 'yazı', [soru_karti(*p)[3] for p in PARCA], [cevap_kartlari(*p)[2] for p in PARCA]); sys.exit()
    if '--pdf' in sys.argv:      # sunum PDF'i: her soru için soru ve çözüm slaytı
        import pymupdf, io
        U = ['https://biyolojirehberi.com', 'https://www.youtube.com/@BiyoRehber', 'https://www.instagram.com/biyolojininrehberi/']; D = pymupdf.open()
        def ekle(im, bag):
            b = io.BytesIO(); im.save(b, 'JPEG', quality=90, subsampling=0); g = D.new_page(width=960, height=540); g.insert_image(g.rect, stream=b.getvalue())
            for u, k in bag: g.insert_link({'kind': pymupdf.LINK_URI, 'uri': u, 'from': pymupdf.Rect(*[q / 2 for q in k])})
        for s in L:
            if isinstance(s, YSoru):
                a = s.ciz(s.tu + 1.2); ekle(a, [(U[0], (1200, 1025, 1500, 1068))]); s.kon = []; ekle(s.ciz(s.sure - .1), [(U[0], (1200, 1025, 1500, 1068))])
            else: ekle(s.ciz(s.sure - .1), [(U[i], (90, 550 + i * 110, 1000, 640 + i * 110)) for i in range(3)] if isinstance(s, Son) else [(U[0], (90, 850, 600, 940))] if isinstance(s, YKapak) else [])
        D.set_metadata({'title': f'Biyoloji {SIN} - 1. Dönem 2. Yazılı Örneği - Senaryo {SN} (sunum)', 'author': 'Biyoloji Rehberi'}); D.save(CIK, garbage=3, deflate=True); print('PDF', len(D), os.path.getsize(CIK) // 1024, 'KB'); os.rmdir(tmp); sys.exit()
    f = [f'{tmp}/{i:02d}.mp4' for i in range(len(L))]
    with ProcessPoolExecutor(os.cpu_count()) as ex: N = dict(ex.map(isle, [(i, f[i], 0) for i in sorted(range(len(L)), key=lambda i: -L[i].sure)]))
    sesyaz(L, [N[i] / FPS for i in range(len(L))], tmp + '/ses.wav'); open(tmp + '/liste.txt', 'w').write(''.join(f"file '{os.path.abspath(x)}'\n" for x in f))
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', tmp + '/liste.txt', '-i', tmp + '/ses.wav', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', '-shortest', CIK], check=True); print('Bitti', CIK, round(sum(N.values()) / FPS / 60, 1), 'dk')
