"""Hızlı Shorts: bir senaryonun bütün soruları, önce soru sonra cevabı (~60 sn).  python shorts_hizli.py <sınıf> <senaryo> <çıktı klasörü> [--kare]
Metinler sorular<sınıf>.py'deki soru ve cevapların kısaltılmışıdır. (no, simge ya da görsel adı, soru, cevap)"""
import sys, ast
S0, N0, KLA = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]; KARE = '--kare' in sys.argv; SES = '--ses' in sys.argv      # --ses: var olan videonun yalnız sesini yeniler
sys.argv = ['x', str(S0), str(N0), 'x']
import video as v, video_yazili as vy
from video_yazili import *
v.W, v.H = W, H = 1080, 1920; zemin.cache_clear()
_k = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'shorts.py')).read(); _f = next(n for n in ast.parse(_k).body if isinstance(n, ast.FunctionDef) and n.name == 'muzik'); exec(ast.get_source_segment(_k, _f).replace('9: 88, 10: 92, 11: 84', '9: 116, 10: 118, 11: 112'))
from shorts_sorular import METIN
from ortak import sayfa
import pymupdf
MEB = os.environ['MEB_YAZILI']      # MEB PDF'lerinin bulunduğu YAZILI klasörü (depoda yok)
SOR_ = METIN[S0, N0]; NS = int(SOR_[-1][0].split('.')[0]); HIZ = 1.; YIL = {'26': '2026-2027', '24': '2024-2025', '23': '2023-2024'}; KIRMIZI = (208, 0, 0); X, G = 40, 920; EF = ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', 109); GIR, BIT = 2.0, 3.2
kel = lambda t: len(t.split())
def paramesyum():
    im = Image.new('RGBA', (1300, 700), (0, 0, 0, 0)); d = ImageDraw.Draw(im); P = []
    for k in range(120): a = 2 * math.pi * k / 120; x = math.cos(a); y = math.sin(a) * (.92 + .16 * x); y -= .16 * math.exp(-((x + .1) / .3) ** 2) if y > 0 else 0; P.append((650 + 560 * x, 350 + 240 * y))
    for k, (x, y) in enumerate(P): u = math.hypot(x - 650, (y - 350) * 2.2); d.line((x, y, x + (x - 650) / u * 60 + 10, y + (y - 350) * 2.2 / u * 60), fill=(60, 140, 120), width=8)
    d.polygon(P, fill=(150, 220, 195)); d.line(P + P[:2], fill=(40, 130, 105), width=16, joint='curve'); d.ellipse((560, 270, 800, 410), fill=(120, 80, 170)); d.ellipse((800, 370, 860, 425), fill=(160, 120, 205))
    for cx in (290, 1010):
        for a in range(8): d.line((cx, 340, cx + 72 * math.cos(a * math.pi / 4), 340 + 72 * math.sin(a * math.pi / 4)), fill=(60, 150, 200), width=9)
        d.ellipse((cx - 36, 304, cx + 36, 376), fill=(190, 230, 250), outline=(60, 150, 200), width=7)
    for x, y in ((430, 250), (470, 430), (890, 270)): d.ellipse((x - 26, y - 26, x + 26, y + 26), fill=(235, 170, 80))
    return im.rotate(12, Image.BICUBIC, expand=True)
def faj():
    im = Image.new('RGBA', (700, 1000), (0, 0, 0, 0)); d = ImageDraw.Draw(im); m = (110, 80, 180); k = (60, 40, 120)
    d.polygon([(350, 40), (510, 130), (510, 320), (350, 410), (190, 320), (190, 130)], fill=m); d.line([(350, 40), (510, 130), (510, 320), (350, 410), (190, 320), (190, 130), (350, 40), (350, 410)], fill=k, width=14, joint='curve'); d.line([(190, 130), (350, 215), (510, 130)], fill=k, width=10)
    d.rectangle((315, 405, 385, 720), fill=(150, 125, 210)); [d.line((315, y, 385, y), fill=k, width=8) for y in range(430, 720, 34)]; d.rounded_rectangle((265, 715, 435, 755), 12, fill=k)
    for s in (-1, 1):
        for x, y in ((290, 560), (190, 610)): d.line([(350 + s * 70, 735), (350 + s * x * .7, y), (350 + s * (x + 20), 940)], fill=k, width=16, joint='curve')
    return im
def virus():
    im = Image.new('RGBA', (900, 900), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for k in range(14): a = k * math.pi / 7; x, y = 450 + 390 * math.cos(a), 450 + 390 * math.sin(a); d.line((450, 450, x, y), fill=(190, 60, 60), width=22); d.ellipse((x - 34, y - 34, x + 34, y + 34), fill=(220, 90, 80))
    d.ellipse((160, 160, 740, 740), fill=(240, 140, 120), outline=(190, 60, 60), width=18); d.line([(270 + k * 12, 450 + 90 * math.sin(k * .42)) for k in range(31)], fill=(90, 60, 150), width=20, joint='curve'); return im
def kesit(g): *p, r = g; px = sayfa(MEB, S0, tuple(p)).get_pixmap(matrix=pymupdf.Matrix(5, 5), clip=pymupdf.Rect(r), alpha=False); return Image.frombytes('RGB', (px.width, px.height), px.samples)
def isik():
    im = Image.new('RGB', (1640, 720), BEYAZ); pg = sayfa(MEB, 10, ('2023-2024', 2, 1, 6, 12))
    for n, (kx, ad, kb) in enumerate((((93, 219, 299, 336), 'Yeşil ışık', 'Kabarcık: X'), ((318, 219, 524, 336), 'Kırmızı ışık', 'Kabarcık: 5X'))):
        px = pg.get_pixmap(matrix=pymupdf.Matrix(4, 4), clip=pymupdf.Rect(kx), alpha=False); r = Image.frombytes('RGB', (px.width, px.height), px.samples); r = r.resize((800, int(800 * r.height / r.width)), Image.LANCZOS); im.paste(r, (10 + n * 820, 100))
        for m, y in ((ad, 0), (kb, 600)): e = yazi(m, 80, DK, 800, 700); im.paste(e, (410 + n * 820 - e.width // 2, y), e)
    return im
@lru_cache(None)
def simge(c, px):
    if c[0] == '§': im = globals()[c[1:]](); im = im.crop(im.getbbox()); return im.resize((int(px * im.width / im.height), px), Image.LANCZOS)
    im = Image.new('RGBA', (170, 150), (0, 0, 0, 0)); ImageDraw.Draw(im).text((10, 8), c, font=EF, embedded_color=True); bb = im.getbbox(); assert bb, c; im = im.crop(bb); return im.resize((int(px * im.width / im.height), px), Image.LANCZOS)
def sigdir(t, r, w, h, px, hiza='sol'):
    while True:
        im = yazi(t, px, r, w, 800, hiza=hiza, ar=1.1)
        if im.height <= h and im.width <= w: return im
        px -= 2; assert px > 50, t
class Kart:
    def __init__(s, i, m):
        s.i = i; s.no, g, so, ce, ky = m; res = isinstance(g, tuple) or g.isascii() or g == '§isik'; s.ts = (max(2.0, .5 + kel(so) / 4.2) + (.4 if res else 0)) * HIZ; s.sure = s.ts + max(1.8, .7 + kel(ce) / 3.6) * HIZ
        if res: r = kesit(g) if isinstance(g, tuple) else isik() if g == '§isik' else vy.resim(g).convert('RGB'); o = min(820 / r.width, 370 / r.height); s.g = r.resize((int(r.width * o), int(r.height * o)), Image.LANCZOS).convert('RGBA')
        else: s.g = simge(g, 270)
        q = sigdir(so, DK, G - 90, 330, 78); k_ = yazi(f'MEB örnek sorusu, {YIL[ky]} (kısaltıldı)' if ky != 'Ö' else 'Özgün soru', 30, tuple(int(v * .75) for v in GRI), kal=600); hq = 60 + s.g.height + 40 + q.height + 82; s.k = kutu(G, hq, 34, BEYAZ).copy(); s.k.alpha_composite(s.g, (24 + (G - s.g.width) // 2, 24 + 60)); s.k.alpha_composite(q, (24 + 45, 24 + 100 + s.g.height)); s.k.alpha_composite(k_, (24 + G - 40 - k_.width, 24 + hq - 24 - k_.height)); s.hq = hq
        c = sigdir(ce, KIRMIZI, G - 90, 300, 80); hc = c.height + 110; s.c = kutu(G, hc, 34, BEYAZ).copy(); d = ImageDraw.Draw(s.c); d.rounded_rectangle((24, 24, 24 + G - 1, 24 + hc - 1), 34, outline=KIRMIZI, width=7); s.c.alpha_composite(c, (24 + 45, 24 + 62)); s.hc = hc; s.y = 250 + max(0, (1290 - hq - hc - 40) // 3); s.top = s.y + hq + 50; assert s.top + hc < 1590, (s.no, s.top + hc)
        s.ses = [(0, 'gec'), (s.ts, 'ding')]
    def ciz(s, t):
        b = zemin('koyu').copy(); d = ImageDraw.Draw(b); sol(b, etiket(f'{S0}. SINIF', 44, SARI, DK), 20, 70); sol(b, etiket(f'SENARYO {N0}', 44, BEYAZ, DK), 252, 70)
        n = NS; w = (G - (n - 1) * 8) / n; no_ = int(s.no.split('.')[0]) - 1; gr = [j for j, m in enumerate(SOR_) if int(m[0].split('.')[0]) - 1 == no_]; or_ = (s.i - gr[0] + min(1, t / s.sure)) / len(gr)
        for k in range(n): x = X + k * (w + 8); d.rounded_rectangle((x, 186, x + w, 200), 7, fill=tuple(int(a * .75 + c * .25) for a, c in zip(KOYU, BEYAZ)));  k <= no_ and d.rounded_rectangle((x, 186, x + max(14, w * (or_ if k == no_ else 1)), 200), 7, fill=SARI)
        u = yum(pr(t, 0, .3)); dx = int((1 - u) * 1000); b.paste(s.k, (X - 24 + dx, s.y - 24), s.k); sol(b, etiket(f'SORU {s.no}', 46, SARI, DK), X + 12 + dx, s.y - 60)
        if t < s.ts:
            for k in range(3): r = 13 + 6 * math.sin(t * 8 - k); d.ellipse((440 + k * 60 - r, s.top + 90 - r, 440 + k * 60 + r, s.top + 90 + r), fill=ACIK)
        else: z = zip_(pr(t, s.ts, .3)); yapis(b, s.c, X + G / 2, s.top + s.hc / 2, .7 + .3 * z, 0, min(1, pr(t, s.ts, .12))); e = etiket('CEVAP', 46, KIRMIZI, BEYAZ); yapis(b, e, X + 12 + e.width / 2, s.top - 4, max(0, z))
        return b
class Giris:
    sure = GIR; ses = [(.05, 'pop'), (.5, 'pop')]
    def ciz(s, t):
        b = zemin('koyu').copy(); d = ImageDraw.Draw(b); sol(b, etiket(f'{S0}. SINIF BİYOLOJİ', 52, SARI, DK), 20, 150); y = yazi(f'{NS} soru\n60 saniye', 180, BEYAZ, 940, 800, ar=1.); yapis(b, y, 50 + y.width / 2, 290 + y.height / 2, 1 + .04 * math.sin(t * 7)); z = yazi(f'1. dönem 2. yazılı\nSenaryo {N0}', 68, ACIK, 900, 700, ar=1.15); sol(b, z, 50, 720)
        d.ellipse((250, 930, 750, 1430), fill=ACIK); yapis(b, maskot(340, 'mutlu', 1.), 512, 1180 - abs(math.sin(t * 5)) * 24, 1, math.sin(t * 4) * 6); yapis(b, etiket('Kaçını bileceksin?', 62, SARI, DK, 36), 500, 1510, max(0, zip_(pr(t, .4, .35)))); return b
class Bitis:
    sure = BIT; ses = [(0, 'gec'), (.2, 'fanfar')]
    def ciz(s, t):
        b = zemin('koyu').copy(); d = ImageDraw.Draw(b); y = yazi('Kaç doğru yaptın? Yorumlara yaz!', 124, BEYAZ, 920, 800, ar=1.04); yapis(b, y, 50 + y.width / 2, 170 + y.height / 2, .8 + .2 * zip_(pr(t, 0, .35))); d.ellipse((290, 720, 710, 1140), fill=ACIK); yapis(b, maskot(290, 'mutlu', 1.), 510, 930 - abs(math.sin(t * 5)) * 22, 1, math.sin(t * 4) * 6)
        yapis(b, etiket('Ayrıntılı çözümler kanalda', 56, SARI, DK, 36), 500, 1240, max(0, zip_(pr(t, .4, .35)))); yapis(b, yazi('@BiyoRehber\nbiyolojirehberi.com', 60, BEYAZ, 900, 700, hiza='orta', ar=1.2), 500, 1390); yapis(b, yazi(NOT, 32, ACIK, 920, 500, hiza='orta'), 500, 1530); return b
MK = {m[4] for m in SOR_}; NOT = 'Özgün sorular MEB örnek sorularına benzer hazırlanmıştır.\nMEB yayını değildir.' if MK == {'Ö'} else 'MEB örnek soruları kısaltılarak kullanılmıştır.\nVideo MEB yayını değildir.' if 'Ö' not in MK else 'MEB örnek soruları kısaltılarak, kendi sorularımızla birlikte\nkullanılmıştır. Video MEB yayını değildir.'
_h = sum(Kart(i, m).sure for i, m in enumerate(SOR_)); HIZ = min(1.5, max(.9, (60 - GIR - BIT) / _h)); print('HIZ', round(HIZ, 2))
L = [Giris()] + [Kart(i, m) for i, m in enumerate(SOR_)] + [Bitis()]; SURE = sum(round(s.sure * FPS) for s in L) / FPS; print('süre', SURE, [round(s.sure, 1) for s in L]); os.makedirs(KLA, exist_ok=True)
if KARE:
    for i, s in enumerate(L): s.ciz(s.sure - .1).save(f'{KLA}/k{i:02}.png')
    sys.exit()
yol = f'{KLA}/Biyoloji {S0} - Shorts Senaryo {N0} (hızlı tekrar).mp4'; wv = f'{KLA}/ses.wav'; n = int(SURE * SR); a = np.zeros(n + 3 * SR); z = 0
for s in L:
    for t0, ad in s.ses: e = efekt(ad); k = int((z + t0) * SR); a[k:k + len(e)] += e
    z += round(s.sure * FPS) / FPS
a = np.clip(a[:n] * .3 + .09 * muzik(SURE, S0)[:n], -1, 1); w = wave.open(wv, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32000).astype('<i2').tobytes()); w.close()
if SES:
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', yol, '-i', wv, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', 'volume=8dB,alimiter=limit=0.85:level=false', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', yol + '.yeni.mp4'], check=True); os.replace(yol + '.yeni.mp4', yol); print('Ses yenilendi', yol); sys.exit()
P = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', wv, '-c:v', 'libx264', '-preset', 'medium', '-crf', '21', '-pix_fmt', 'yuv420p', '-af', 'volume=8dB,alimiter=limit=0.85:level=false', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', yol], stdin=subprocess.PIPE)
for s in L:
    for k in range(round(s.sure * FPS)): P.stdin.write(s.ciz(k / FPS).convert('RGB').tobytes())
P.stdin.close(); assert P.wait() == 0; print('Bitti', yol)
