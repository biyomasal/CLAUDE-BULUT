"""Dikey Shorts (1080x1920): 1 soru ve cevabı, efekt + hafif müzik.  python shorts.py <sınıf> <0: MEB | senaryo no> <MEB YAZILI klasörü> <çıktı klasörü> [--kare]
Metinler sorular<sınıf>.py'den aynen alınır; MEB sorusunun metni ve şekli PDF'dekidir. Ekranın sağ kenarı ve altı YouTube düğmeleri için boş bırakılır."""
import sys, os
S0, N0, MEB, KLA = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4]; KARE = '--kare' in sys.argv
sys.argv = [sys.argv[0], str(S0), str(N0 or 1), 'x']
import video as v, video_yazili as vy
from video_yazili import *
import pymupdf
v.W, v.H = W, H = 1080, 1920; zemin.cache_clear()
X0, GW, PAY = 44, 912, 38          # kart sol kenarı, genişliği, iç boşluğu
vy.KW, vy.PAY = GW, PAY
# (senaryo: soru, alt soru, kanca)
SEC = {9: {1: (4, 1, 'Deniz kıyısında sıcaklık neden az değişir?'), 2: (6, 2, 'Buz suda batsaydı göle ne olurdu?'), 3: (6, 1, 'Metal ataş suyun üstünde nasıl durur?'), 4: (7, 1, 'Guatr hangi mineralin eksikliğinde görülür?')},
       10: {1: (1, 2, 'Sıcaklık arttıkça fotosentez hep hızlanır mı?'), 2: (4, 1, 'Laktoz herkeste kan şekerini yükseltir mi?'), 3: (7, 1, 'Süt nasıl yoğurda dönüşür?')},
       11: {1: (6, 2, 'Aşil tendonu koparsa ne olur?'), 2: (5, 1, 'Kask kırıldı, beyin nasıl korundu?'), 3: (2, 1, 'Parmak ucu neden sırttan daha duyarlı?'), 4: (5, 1, 'Refleks neden bu kadar hızlı?'), 5: (4, 1, 'Sağ kol güçsüzleştiyse beynin neresi zarar gördü?')}}
MS = {9: (35, 28, 'Kurutulan sebzeler neden uzun süre bozulmaz?', ['Zeynep yaz mevsiminde kışın tüketmek için patlıcan ve biber gibi sebzeleri kurutmuş ve sebzeleri daha uzun süre bozulmadan saklamıştır.'], None, 'Buna göre sebzelerin daha uzun sürede bozulmadan kalmasını sağlayan olayı açıklayınız.'),
      10: (8, 23, 'Yeşil ışıkta fotosentez neden yavaşlar?', ['Diğer tüm şartların aynı olduğu, ışık rengi bakımından farklı iki deney düzeneği hazırlanarak Elodea bitkisinden birim zamanda çıkan kabarcık sayısı not ediliyor.'], 'isik', 'Bu deneyin sonucunda II numaralı deney düzeneğindeki bitkiden çıkan kabarcık sayısının fazla olmasının nedenini fotosentez bağlamında açıklayınız.'),
      11: (21, 24, 'Hangi nöron daha hızlı iletir?', ['İnsan vücudundaki iki farklı nöronun mikroskobik görünümü verilmiştir.'], (205, 182, 405, 387), 'Buna göre impuls iletiminin hangi nöronda daha hızlı olduğunu nedeniyle birlikte yazınız.')}
if N0:
    a, b, KANCA = SEC[S0][N0]; q = SOR[a - 1]; p = q['parca'][b - 1]; ET = f'SENARYO {N0}'; KOD = q['kod']; ORN = p['ornek']; ALT = f'1. dönem 2. yazılı örneği\nSenaryo {N0}'; ROZET = 'MEB SORULARINA BENZER'
    m = re.search(r'\(([^()]*puan)\)\s*$', p['tam']); PUAN = f'{p["puan"]} puan'; IPUCU = p['tam']; SONB = f'Senaryo {N0} kanalda!'; SONA = f'{len(SOR)} soru, 100 puan\nHepsi örnek çözümlü'; NOT = 'Sorular MEB örnek sorularına benzer, özgün hazırlanmıştır.\nMEB yayını değildir.'; DAMGA = 'ÖRNEK\nÇÖZÜM'; KAY = 'Özgün soru, MEB yayını değildir'
else:
    IX, TOP, KANCA, gm, kl, kok = MS[S0]; iq = I.SORULAR[IX]; KOD = iq['kod']; ET = 'MEB ÖRNEK SORUSU'; ALT = '1. dönem 2. yazılıya\nMEB örnek sorularıyla hazırlık'; ROZET = 'MEB ÖRNEK SORUSU'
    ORN = [x.replace('*', '') for c in iq['cevap'] for x in c[1]]; q = {'govde': gm + ([('resim', '_meb')] if kl else []), 'kod': KOD}; p = {'kok': kok, 'alan': 0}; PUAN = None; IPUCU = iq['ipucu']; SONB = f'{TOP} MEB sorusu kanalda!'; SONA = '1. dönem 2. yazılıya\nhazırlık videosunu izle'; KAY = kaynak(iq['pdf']); NOT = f'Soru: {KAY}.\nCevap, önerilen cevaptır.'; DAMGA = 'ÖNERİLEN\nCEVAP'; assert not iq['resmi']
    pg = sayfa(MEB, S0, iq['pdf']); ham = lambda t: re.sub(r'[\s\u00ad\u200b]+', '', t); assert all(ham(t) in ham(pg.get_text()) for t in gm + [kok]), 'MEB metni PDF ile aynı değil'
    if kl == 'isik':       # MEB şekli aynen; altındaki yazılar okunsun diye aynı sözlerle büyütülür
        _mr = Image.new('RGB', (1672, 860), BEYAZ); ek = lambda t: ham(t) in ham(pg.get_text())
        for n_, (kx, bs, al) in enumerate((((93, 219, 299, 336), 'Yeşil ışık', ('Bitkiden çıkan kabarcık sayısı: X', 'I. deney düzeneği')), ((318, 219, 524, 336), 'Kırmızı ışık', ('Bitkiden çıkan kabarcık sayısı: 5X', 'II. deney düzeneği')))):
            assert all(map(ek, (bs, *al))); px = pg.get_pixmap(matrix=pymupdf.Matrix(4, 4), clip=pymupdf.Rect(kx), alpha=False); g_ = Image.frombytes('RGB', (px.width, px.height), px.samples); g_ = g_.resize((820, int(820 * g_.height / g_.width)), Image.LANCZOS); _mr.paste(g_, (5 + n_ * 840, 90)); y_ = 80 + g_.height + 30
            for t_, yy, kk in ((bs, 0, 700), (al[0], y_, 500), (al[1], y_ + 170, 700)): e_ = yazi(t_, 68, DK, 760, kk, 'orta', 1.12); _mr.paste(e_, (415 + n_ * 840 - e_.width // 2, yy), e_)
    elif kl:
        px = pg.get_pixmap(matrix=pymupdf.Matrix(5, 5), clip=pymupdf.Rect(kl), alpha=False); _mr = Image.frombytes('RGB', (px.width, px.height), px.samples)
    if kl: _r0 = vy.resim; vy.resim = lambda ad: _mr if ad == '_meb' else _r0(ad)
_r1 = vy.resim; vy.resim = lru_cache(None)(lambda ad: Image.open(f'{YO}/gorsel_shorts/{ad}.png').convert('RGB') if os.path.exists(f'{YO}/gorsel_shorts/{ad}.png') else _r1(ad))
kel = lambda x: len(str(x).split())
def olc(q): return sum(kel(x) if isinstance(x, str) else sum(map(kel, x[1])) if x[0] in ('madde', 'roma') else sum(kel(c) for r in x[1] for c in r) * .7 if x[0] == 'tablo' else 0 for x in q['govde'])
def kart():
    w = GW - 2 * PAY
    for px in range(54, 37, -1):
        ar = int(px * .42)
        for ih in (620, 520, 440):
            G, K = govde(q, px, w, ih), kokler(p, px, w)
            if G and K and boy(G, ar) + boy(K, ar) + ar * 3 + 2 * PAY <= 1190: return ciz_kart(px, ar, [(PAY, PAY, G), (PAY, PAY + boy(G, ar) + ar * 3, K)], None, PAY + boy(G, ar) + int(ar * 1.5))
    raise SystemExit(f'SIĞMIYOR {S0} {N0}')
def cevap():
    w = GW - 92
    for px in range(54, 37, -1):
        k = par(p['kok'], min(38, px), GW - 20, KOYU, 650)[0]; ic = []
        for o in ORN: m = re.match(r'^([^:.!?]{1,46}):\s+(.+)$', o); ic.append(par(m[2], px, w, bas=m[1] + ':')[0] if m and ':' not in m[2] else par(o.replace('M: ince zar', 'M:\u00a0ince\u00a0zar'), px, w)[0])
        pay = int(px * .42); top = k.height + 24 + sum(c.height + 2 * pay + 22 for c in ic)
        if top <= 1190: break
    else: raise SystemExit(f'CEVAP SIĞMIYOR {S0} {N0}')
    L = []; y = k.height + 24; bos = min(30, (1190 - top) // (len(ic) + 1))
    for c in ic:
        h = c.height + 2 * pay; z = kutu(GW, h, 24, BEYAZ).copy(); d = ImageDraw.Draw(z); z.paste(c, (24 + 48, 24 + pay)); d.rounded_rectangle((24, 38, 37, 24 + h - 14), 6, fill=ANA); L.append((z, y + h / 2)); y += h + 22 + bos
    a = ImageChops.invert(k.convert('L')).point(lambda q: min(255, int(q * 1.25))); kz = Image.new('RGBA', k.size, (*KOYU, 255)); kz.putalpha(a); return kz, L, px
KART, RED, _, PXS = kart(); KZ, CL, PXC = cevap()
Y0 = 214
def ust(b, koyu=False):
    e = etiket(f'{S0}. SINIF', 44, SARI if koyu else ANA, DK if koyu else BEYAZ); sol(b, e, 20, 84); f = etiket(ET, 44, BEYAZ if koyu else SARI, DK); sol(b, f, 20 + e.width - 34, 84)
def alt(b, t, hal, bas=None, yz=None, zem=BEYAZ, rk=KOYU, t0=0., zip2=False):
    m_ciz(b, t, 160, 1574, 236, hal, zip2)
    if bas:
        im = yan_balon(bas, yz, zem, rk); yapis(b, im, 300 + im.width / 2, 1566, max(0, zip_(pr(t, t0, .4))))
@lru_cache(None)
def yan_balon(bas, yz, zem, rk):
    w = 600; b = yazi(bas, 46, rk, w - 60, 800); y = yazi(yz, 37, rk, w - 60, 550, ar=1.16); h = b.height + y.height + 22; k = kutu(w, h, 30, zem); im = Image.new('RGBA', (k.width + 34, k.height), (0, 0, 0, 0)); im.alpha_composite(k, (34, 0)); c = k.height // 2
    ImageDraw.Draw(im).polygon([(60, c - 26), (60, c + 26), (16, c + 10)], fill=(*zem, 255)); im.alpha_composite(b, (88, 36)); im.alpha_composite(y, (88, 30 + b.height)); return im
class Kanca:
    sure = 3.8; ses = [(.15, 'pop'), (.8, 'pop'), (1.5, 'pop')]
    def __init__(s): random.seed(4); s.k = [(random.random() * W, random.random() * H, random.random() * 3, random.choice([SARI, YESIL, KIR, BEYAZ])) for _ in range(46)]; s.anlar = [3.6]
    def ciz(s, t):
        b = zemin('koyu').copy(); d = ImageDraw.Draw(b)
        for x, y, h, c in s.k: yy = (y + t * (30 + h * 25)) % (H + 40) - 20; r = 4 + h * 3; d.ellipse((x - r, yy - r, x + r, yy + r), fill=tuple(int(KOYU[i] * .65 + c[i] * .35) for i in range(3)))
        ust(b, True)
        for px in range(124, 80, -2):
            y = yazi(KANCA, px, BEYAZ, 900, 800, ar=1.04)
            if len(sar(KANCA, B2(px, 800), 900)) <= 4 and y.width <= 906 and y.height <= 500: break
        u = .85 + .15 * zip_(pr(t, 0, .45)); yapis(b, y, 60 + y.width / 2, 260 + y.height / 2, u)
        r = 300 * (.6 + .4 * zip_(pr(t, .1, .5))); d.ellipse((500 - r, 1060 - r, 500 + r, 1060 + r), fill=ACIK); yapis(b, maskot(400, 'dusun', 0. if t % 3 < .13 else 1.), 515, 1060 + math.sin(t * 3) * 12, 1, math.sin(t * 2.6) * 5)
        z = yazi(ALT, 52, ACIK, 900, 600, hiza='orta', ar=1.22); u = cik(pr(t, .7, .4)); yapis(b, z, 500, 1475, 1, 0, u); e = etiket(ROZET, 42, SARI, DK, 36); yapis(b, e, 500, 1620, max(0, zip_(pr(t, 1.4, .4)))); return b
class SoruS:
    def __init__(s):
        g = olc(q); t = .7 + kis(g / OKU, 3, 24) + (4 if any(not isinstance(x, str) and x[0] == 'resim' for x in q['govde']) else 0) + kis(kel(p['kok']) / OKU, 4, 12); s.ses = [(.1, 'pop')]; s.al = []
        for r in RED: s.al.append((t, r)); s.ses.append((t, 'fosfor')); t += .7
        s.ts = t + .4; s.sure = s.ts + SAY + .1; s.ses += [(s.ts + i, 'tik') for i in range(SAY)]; s.anlar = [1.5, s.ts + 2.3]; s.y = Y0 + max(0, (1210 - KART.height) // 3); s.tb = {}
    def taban(s, n):
        if n not in s.tb:
            b = zemin('acik').copy(); ust(b); k = kutu(GW, KART.height, 28, BEYAZ); b.paste(k, (X0 - 24, s.y - 24), k); b.paste(KART.crop((10, 14, GW - 10, KART.height - 14)), (X0 + 10, s.y + 14)); [s.ciz_(b, r, 1) for _, r in s.al[:n]]; k = yazi(KAY, 27, tuple(int(v * .7) for v in GRI), kal=600); sol(b, k, X0 + GW - k.width - 6, s.y + KART.height + 7); s.tb = {n: b}
        return s.tb[n]
    def ciz_(s, b, r, u):
        x0, _, x1, y1 = r; pts = [(X0 + x0 + (x1 - x0) * k / 30, s.y + y1 + 4 + 3 * math.sin(k * .9)) for k in range(int(30 * yum(u)) + 1)]
        if len(pts) > 1: ImageDraw.Draw(b).line(pts, fill=KIR, width=7, joint='curve')
        return pts[-1]
    def ciz(s, t):
        n = sum(t >= a + .5 for a, _ in s.al); b = s.taban(n).copy()
        if n < len(s.al) and t >= s.al[n][0]: z = s.ciz_(b, s.al[n][1], pr(t, s.al[n][0], .5)); b.paste(kalem(), (int(z[0] - 2), int(z[1] - 106)), kalem())
        if t < s.ts: alt(b, t, 'dusun', 'Oku, düşün!', 'Senden ne isteniyor?' if not PUAN else f'Bu soru {PUAN}. Senden ne isteniyor?', t0=.6)
        else:
            alt(b, t, 'dusun', 'Sıra sende!', 'Durdur,\ncevabını yaz.', SARI, DK, t0=s.ts); sn = min(SAY - .01, t - s.ts); d = ImageDraw.Draw(b); c = KIR if sn > SAY - 2 else ANA; R = 96 * max(.01, zip_(pr(t, s.ts, .3))) * (1 + .05 * max(0, 1 - (sn % 1) * 4)); cx, cy = 800, 1566
            d.ellipse((cx - R - 8, cy - R - 8, cx + R + 8, cy + R + 8), fill=BEYAZ); d.arc((cx - R, cy - R, cx + R, cy + R), -90, -90 + 360 * (1 - sn / SAY), fill=c, width=18); yapis(b, yazi(str(SAY - int(sn)), 104, c, kal=800), cx, cy + 6)
        return b
class CevapS:
    def __init__(s):
        t = .7; s.ca = []; s.ses = [(0, 'ding')]
        for o in ORN: s.ca.append(t); s.ses.append((t, 'pop')); t += max(2.2, kel(o) / (OKU - .1))
        s.tb = t + .2; s.ses += [(s.tb, 'damga'), (s.tb + .15, 'fanfar')]; s.sure = s.tb + max(4.5, kel(IPUCU) / OKU + 2); s.anlar = [s.sure - .1]; s.ta = {}; h = CL[-1][1] + CL[-1][0].height / 2; s.y = Y0 + 10 + max(0, int((1190 - h) // 3))
        random.seed(S0 * 10 + N0); s.kon = [(random.uniform(-1, 1), random.uniform(-1.7, -.6), random.choice([SARI, YESIL, KIR, ANA]), random.uniform(10, 20), random.random() * 6) for _ in range(60)]
    def taban(s, n):
        if n not in s.ta:
            b = zemin('acik').copy(); ust(b); b.paste(KZ, (X0 + 14, s.y), KZ)
            for k, cy in CL[:n]: b.paste(k, (X0 - 24, int(s.y + cy - k.height / 2)), k)
            s.ta = {n: b}
        return s.ta[n]
    def ciz(s, t):
        b = s.taban(sum(t >= a + .45 for a in s.ca)).copy()
        for a, (k, cy) in zip(s.ca, CL):
            if a <= t < a + .45: z = zip_(pr(t, a, .45), 1.2); yapis(b, k, X0 + GW / 2 + (1 - z) * 260, s.y + cy, .8 + .2 * z, 0, min(1, pr(t, a, .2)))
        if t < s.tb: alt(b, t, 'dusun', 'Cevap', 'Kendi cevabınla karşılaştır.', t0=.2)
        else:
            alt(b, t, 'mutlu', f'Tam puan: {PUAN.split()[0]}' if PUAN else 'Puanı kaçırma!', IPUCU, SARI, DK, s.tb, t < s.tb + 2); u = pr(t, s.tb, .25); yapis(b, damga(DAMGA), 850 if N0 else 872, 130, 2 - (1.1 if N0 else 1.25) * cik(u), 6, u); a = t - s.tb; d = ImageDraw.Draw(b)
            if a < 2.6:
                for vx, vy_, c, r, f in s.kon: X = 500 + vx * 700 * a * .8; Y = 1450 + vy_ * 1000 * a + 700 * a * a; w = abs(math.cos(f + a * 9)) * r + 2; d.rectangle((X - w / 2, Y - r / 2, X + w / 2, Y + r / 2), fill=c)
        return b
class SonS:
    sure = 5.5; ses = [(.2, 'fanfar'), (1.0, 'pop'), (1.4, 'pop')]; anlar = [5.3]
    def ciz(s, t):
        b = zemin('koyu').copy(); d = ImageDraw.Draw(b); ust(b, True); y = yazi(SONB, 108, BEYAZ, 900, 800, ar=1.05); yapis(b, y, 60 + y.width / 2, 250 + y.height / 2, max(0, zip_(pr(t, .1, .4)))); z = yazi(SONA, 56, ACIK, 900, 600, ar=1.25); sol(b, z, 62, 290 + y.height, pr(t, .5, .4))
        r = 250 * max(0, zip_(pr(t, .2, .5))); d.ellipse((500 - r, 960 - r, 500 + r, 960 + r), fill=ACIK); yapis(b, maskot(340, 'mutlu', 0. if t % 3 < .13 else 1.), 512, 960 - abs(math.sin(t * 4)) * 22, max(0, zip_(pr(t, .3, .5))), math.sin(t * 3) * 5)
        for i, (a, m) in enumerate((('YOUTUBE', '@BiyoRehber'), ('WEB', 'biyolojirehberi.com'))): u = cik(pr(t, 1. + i * .4, .4)); dx = -900 * (1 - u); e = etiket(a, 38, SARI, DK); sol(b, e, 36 + dx, 1270 + i * 104); sol(b, yazi(m, 58, BEYAZ, kal=700), 350 + dx, 1278 + i * 104)
        sol(b, yazi(NOT, 32, ACIK, 900, 500), 62, 1530, pr(t, 1.8, .4)); return b
def muzik(sn, sinif):
    """basit, telifsiz fon: yumuşak akorlar ve seyrek tını (betik üretir)"""
    bpm = {9: 88, 10: 92, 11: 84}[sinif]; kok = {9: 60, 10: 62, 11: 57}[sinif]; ak = {9: ((0, 4, 7, 11), (-3, 0, 4, 7), (5, 9, 12, 16), (-5, -1, 2, 5)), 10: ((0, 4, 7, 9), (5, 9, 12, 16), (-3, 0, 4, 7), (-5, -1, 2, 7)), 11: ((0, 3, 7, 10), (-4, 0, 3, 7), (3, 7, 10, 14), (-2, 2, 5, 9))}[sinif]
    v_ = 60 / bpm; n = int(sn * SR); a = np.zeros(n + 6 * SR); hz = lambda m: 440 * 2 ** ((m - 69) / 12)
    def ekle(t, f, d, g, son, at=.008): x = np.arange(int(d * SR)) / SR; w = (np.sin(2 * np.pi * f * x) + .35 * np.sin(4 * np.pi * f * x) * np.exp(-3 * x) + .12 * np.sin(6 * np.pi * f * x) * np.exp(-6 * x)) * np.exp(-son * x) * np.minimum(1, x / at) * np.minimum(1, (d - x) * 12); k = int(t * SR); a[k:k + len(w)] += (g * w)[:max(0, len(a) - k)]
    des = (0, 2, 1, 3, 2, 1, 3, 2); t = 0; i = 0
    while t < sn:
        A = ak[i % 4]; ekle(t, hz(kok + A[0] - 24 + (12 if kok + A[0] < 57 else 0)), 4 * v_, .5, .8, .03)
        for m in A: ekle(t, hz(kok + m), 4.3 * v_, .13, .35, .35)
        for j, k in enumerate(des):
            if (i + j) % 8 != 5: ekle(t + j * v_ / 2, hz(kok + 12 + A[k]), 1.3, .22, 3.6)
        t += 4 * v_; i += 1
    a = a[:n]; a /= np.abs(a).max(); x = np.arange(n) / SR; return a * np.minimum(1, x / .8) * np.minimum(1, (sn - x) / 1.8)
def kur():
    global OKU, SAY         # kısa sorularda okuma yavaşlar, düşünme süresi 5'ten 10 saniyeye çıkar
    for SAY, OKU in [(5, x) for x in (3.1, 2.9, 2.7, 2.5, 2.3)] + [(10, x) for x in (2.7, 2.5, 2.3, 2.1, 1.9, 1.8, 1.7, 1.6)]:
        L = [Kanca(), SoruS(), CevapS(), SonS()]
        if sum(s.sure for s in L) >= 63: break
    return L
L = kur(); SURE = sum(round(s.sure * FPS) for s in L) / FPS; AD = f'Biyoloji {S0} - Shorts ' + (f'Senaryo {N0}' if N0 else 'MEB örnek soruları')
if __name__ == '__main__':
    os.makedirs(KLA, exist_ok=True); print(AD, round(SURE, 1), 'sn, yazı', PXS, PXC, 'okuma', OKU, 'düşünme', SAY, flush=True); assert 60 <= SURE <= 90, SURE
    if KARE:
        for i, s in enumerate(L):
            for j, t in enumerate(s.anlar): s.ciz(t).save(f'{KLA}/{S0}_{N0}_{i}{j}.png')
        sys.exit()
    yol = f'{KLA}/{AD}.mp4'; wv = f'{KLA}/_{S0}_{N0}.wav'; n = int(SURE * SR); a = np.zeros(n + 3 * SR); z = 0
    for i, s in enumerate(L):
        for t0, ad in s.ses + ([(0, 'gec')] if i else []): e = efekt(ad); k = int((z + t0) * SR); a[k:k + len(e)] += e
        z += round(s.sure * FPS) / FPS
    a = np.clip(a[:n] * .9 + .13 * muzik(SURE, S0)[:n], -1, 1); w = wave.open(wv, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32000).astype('<i2').tobytes()); w.close()
    P = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', wv, '-c:v', 'libx264', '-preset', 'medium', '-tune', 'animation', '-crf', '22', '-threads', '1', '-pix_fmt', 'yuv420p', '-g', '90', '-af', 'volume=8dB,alimiter=limit=0.85:level=false', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', yol], stdin=subprocess.PIPE); onc = None
    for s in L:
        for k in range(round(s.sure * FPS)):
            t = k / FPS; im = s.ciz(t)
            if onc is not None and t < .45: y = int(H * (1 - yum(t / .45))); c = Image.new('RGB', (W, H)); c.paste(onc, (0, y - H)); c.paste(im, (0, y)); im = c
            P.stdin.write(im.tobytes())
        onc = s.ciz(s.sure)
    P.stdin.close(); assert P.wait() == 0; os.remove(wv); print('Bitti', yol, flush=True)
