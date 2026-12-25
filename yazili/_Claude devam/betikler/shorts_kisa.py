"""Kısa Shorts denemesi: uzun metin ve geri sayım yok, deney ekranda canlanır.  python shorts_kisa.py <çıktı klasörü> [--kare]"""
import sys, ast
KLA = sys.argv[1]; KARE = '--kare' in sys.argv; sys.argv = ['x', '10', '1', 'x']
import video as v, video_yazili as vy
from video_yazili import *
v.W, v.H = W, H = 1080, 1920; zemin.cache_clear()
_k = open(__file__.replace('shorts_kisa', 'shorts')).read(); _f = next(n for n in ast.parse(_k).body if isinstance(n, ast.FunctionDef) and n.name == 'muzik'); exec(ast.get_source_segment(_k, _f).replace('10: 92', '10: 112'))
YE, KZL = (70, 190, 80), (232, 62, 58); CX = (262, 742); T1, T2, T3, T4, SON = 2.6, 6.6, 12.4, 19.6, 24.4
def yum_(im): return im.resize((im.width // 2, im.height // 2), Image.LANCZOS)
@lru_cache(None)
def duzenek(i):
    """lamba, ışık demeti, su dolu beher ve Elodea dalı (440x720)"""
    r = (YE, KZL)[i]; im = Image.new('RGBA', (880, 1440), (0, 0, 0, 0)); is_ = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(is_)
    d.polygon([(350, 250), (530, 250), (800, 1330), (80, 1330)], fill=(*r, 90)); im.alpha_composite(is_); d = ImageDraw.Draw(im)
    d.rounded_rectangle((420, 0, 460, 120), 12, fill=(150, 165, 160)); d.polygon([(380, 100), (500, 100), (570, 240), (310, 240)], fill=(235, 240, 238)); d.ellipse((365, 205, 515, 290), fill=r)
    su = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(su).rounded_rectangle((130, 640, 750, 1360), 50, fill=(150, 215, 245, 150)); im.alpha_composite(su)
    d.line([(440, 1350), (430, 1180), (450, 1010), (440, 860)], fill=(30, 110, 50), width=20, joint='curve')
    for k in range(9):
        y = 1300 - k * 52; u = 130 - k * 7
        for s in (-1, 1): yp = Image.new('RGBA', (u * 2, 70), (0, 0, 0, 0)); ImageDraw.Draw(yp).ellipse((u, 12, 2 * u - 2, 58), fill=(52, 160 + k * 5, 72)); yp = yp.rotate(28, Image.BICUBIC, expand=True); yp = yp if s > 0 else yp.transpose(Image.FLIP_LEFT_RIGHT); im.alpha_composite(yp, (440 - yp.width // 2, y - yp.height // 2))
    d.line([(120, 540), (120, 1320), (160, 1370), (720, 1370), (760, 1320), (760, 540)], fill=(240, 250, 250), width=18, joint='curve'); return yum_(im)
@lru_cache(None)
def kabarcik(r): im = Image.new('RGBA', (r * 4, r * 4), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.ellipse((2, 2, r * 4 - 3, r * 4 - 3), fill=(255, 255, 255, 120), outline=(255, 255, 255, 255), width=5); d.ellipse((r, int(r * .8), int(r * 1.8), int(r * 1.6)), fill=(255, 255, 255, 255)); return yum_(im)
random.seed(3)
def _dizi(n): return [(T2 + .25 + k * (2.3 / n) + random.uniform(0, .1), random.uniform(-85, 85), random.choice((11, 14, 17)), random.random() * 6) for k in range(n)]
KB = (_dizi(6), _dizi(30))
def saha(b, t, sec=None):
    for i, cx in enumerate(CX):
        g = duzenek(i); u = zip_(pr(t, .05 + i * .15, .4)) if t < 1 else 1; b.paste(g, (cx - 220, int(560 + (1 - u) * 160)), g)
        for a, dx, r, f in KB[i]:
            s = (t - a) / 1.5
            if 0 <= s < 1: k = kabarcik(r); b.paste(k, (int(cx + dx * .8 + 9 * math.sin(f + t * 5) - r), int(1210 - s * 330 - r)), k)
def baslik(b, t, a, m, px=96, renk=BEYAZ): y = yazi(m, px, renk, 910, 800, ar=1.06); yapis(b, y, 50 + y.width / 2, 200 + y.height / 2, .8 + .2 * max(0, zip_(pr(t, a, .35))), 0, min(1, pr(t, a, .15)))
def ust(b): sol(b, etiket('10. SINIF', 44, SARI, DK), 20, 84); sol(b, etiket('BİYOLOJİ', 44, BEYAZ, DK), 262, 84)
def ok(d, p, q, r, w=16):
    a = math.atan2(q[1] - p[1], q[0] - p[0]); d.line((*p, *q), fill=r, width=w); d.polygon([(q[0] + 30 * math.cos(a), q[1] + 30 * math.sin(a))] + [(q[0] + 30 * math.cos(a + s), q[1] + 30 * math.sin(a + s)) for s in (2.2, -2.2)], fill=r)
def yaprak(b, i, cy, t, a, m):
    """ışınlar yaprağa gider: yeşil geri döner, kırmızı içeride kalır"""
    r = (YE, KZL)[i]; u = max(0, zip_(pr(t, a, .4))); c = Image.new('RGBA', (912, 400), (0, 0, 0, 0)); d = ImageDraw.Draw(c); d.rounded_rectangle((0, 0, 911, 399), 34, fill=(20, 92, 68)); par_ = .35 + .65 * pr(t, a + 1, .6) if i else 0
    if i: d.ellipse((92, 172, 428, 378), fill=tuple(int(o + (p - o) * par_ * .8) for o, p in zip((20, 92, 68), SARI)))
    d.ellipse((110, 190, 410, 360), fill=(48, 158, 72)); d.line((130, 275, 390, 275), fill=(30, 110, 50), width=8); [d.ellipse((x - 17, y - 11, x + 17, y + 11), fill=(120, 215, 110)) for x, y in ((180, 240), (260, 225), (335, 245), (200, 315), (285, 325), (350, 305))]
    for k in range(3):
        f = ((t - a) * .9 + k / 3) % 1; x = 130 + k * 65
        if t < a + .3: continue
        if f < .5 or i: s = f / .5 if not i else f; e = 205 if not i else 270; y1 = 20 + s * (e - 20); d.line((x + s * 40, max(10, y1 - 70), x + s * 40 + 12, y1), fill=r, width=15) if not i or f < .92 else None
        else: s = (f - .5) / .5; y1 = 205 - s * 185; d.line((x + 52 + s * 120, y1, x + 40 + s * 110, min(210, y1 + 70)), fill=r, width=15)
    y = yazi(m, 58, BEYAZ, 430, 750, ar=1.1); c.alpha_composite(y, (460, 200 - y.height // 2)); yapis(b, c, 500, cy, .8 + .2 * u, 0, min(1, pr(t, a, .2)))
def ciz(t):
    b = zemin('koyu').copy(); ust(b); d = ImageDraw.Draw(b)
    if t < T3:
        if t < T1: baslik(b, t + .3, 0, 'Aynı bitki, aynı su. Tek fark ışığın rengi!')
        elif t < T2: baslik(b, t, T1, 'Hangisinde daha çok kabarcık çıkar?')
        else: baslik(b, t, T2 + .1, 'Kırmızı ışıkta 5\u00a0katı!' if t > T2 + 4.0 else 'Bakalım…')
        saha(b, t)
        for i, (cx, m) in enumerate(zip(CX, ('A  Yeşil', 'B  Kırmızı'))):
            if t < T2 + .1:
                if t >= T1: z = 1 + .05 * math.sin((t - T1) * 6 + i * 3.1); yapis(b, etiket(m, 58, BEYAZ, DK), cx, 1345, z * max(0, zip_(pr(t, T1 + .3 + i * .2, .35))))
            else:
                n = sum(a + 1.4 <= t for a, *_ in KB[i]); mx = len(KB[i]); w = 390 * n / 30; buy = i and t > T2 + 4.0; yapis(b, yazi(str(n), 120, SARI if i else BEYAZ, kal=800), cx, 1350, 1 + (.12 * abs(math.sin(t * 5)) if buy else 0)); d.rounded_rectangle((cx - 195, 1430, cx + 195, 1460), 15, fill=(20, 92, 68)); n and d.rounded_rectangle((cx - 195, 1430, cx - 195 + max(30, w), 1460), 15, fill=(YE, KZL)[i])
        if T1 + 1 <= t < T2: yapis(b, etiket('Tahminini yorumlara yaz', 50, SARI, DK, 36), 500, 1500, max(0, zip_(pr(t, T1 + 1, .35))))
        elif t >= T2 + .1: yapis(b, yazi('kabarcık = oksijen', 46, ACIK, 700, 600), 500, 1520, 1, 0, pr(t, T2 + .4, .3))
    elif t < T4:
        baslik(b, t, T3, 'Neden? Cevap klorofilde.'); yaprak(b, 0, 680, t, T3 + .5, 'Yeşil ışığın çoğunu yansıtır.'); yaprak(b, 1, 1100, t, T3 + 2.4, 'Kırmızı ışığı ise çok soğurur.')
        for k, m in enumerate(('Çok soğurma', 'Hızlı fotosentez', 'Çok oksijen')): a = T3 + 4.3 + k * .6; x = (150, 500, 850)[k]; im = yazi(m, 50, SARI if k == 2 else BEYAZ, 240, 800, hiza='orta', ar=1.05); yapis(b, im, x, 1420, max(0, zip_(pr(t, a, .35)))); (ok(d, (x - (205, 205, 188)[k], 1420), (x - (183, 183, 172)[k], 1420), SARI, 12) if k and t > a else None)
        yapis(b, maskot(170, 'mutlu', 1.), 500, 1610 - abs(math.sin(t * 4)) * 14, max(0, zip_(pr(t, T3 + 5.6, .4))))
    else:
        a = T4; baslik(b, t, a, 'Bu soru yazılıda çıksa yapar mıydın?', 104); r = 250 * max(0, zip_(pr(t, a + .1, .4))); d.ellipse((500 - r, 900 - r, 500 + r, 900 + r), fill=ACIK); yapis(b, maskot(340, 'mutlu', 1.), 512, 900 - abs(math.sin(t * 4)) * 22, max(0, zip_(pr(t, a + .2, .4))), math.sin(t * 3) * 5)
        yapis(b, etiket('23 MEB örnek sorusu kanalda', 54, SARI, DK, 36), 500, 1260, max(0, zip_(pr(t, a + .7, .35)))); yapis(b, yazi('@BiyoRehber\nbiyolojirehberi.com', 58, BEYAZ, 900, 700, hiza='orta', ar=1.25), 500, 1410, 1, 0, pr(t, a + 1.1, .3)); yapis(b, yazi('MEB örnek sorusundan uyarlanmıştır (2023-2024).', 34, ACIK, 900, 500), 500, 1550, 1, 0, pr(t, a + 1.4, .3))
    return b
SES = [(.05, 'pop'), (T1, 'gec'), (T1 + .3, 'pop'), (T1 + .5, 'pop'), (T1 + 1, 'ding'), (T2, 'gec'), (T2 + 4.0, 'fanfar'), (T3, 'gec'), (T3 + .5, 'pop'), (T3 + 2.4, 'pop'), (T3 + 4.3, 'pop'), (T3 + 4.9, 'pop'), (T3 + 5.5, 'ding'), (T4, 'gec'), (T4 + .7, 'fanfar')] + [(a, 'tik') for a, *_ in KB[1][:12:2]]
os.makedirs(KLA, exist_ok=True)
if KARE:
    for i, t in enumerate((0, 1.6, 5.5, 8.5, 11.8, 14, 18.8, 23.5)): ciz(t).save(f'{KLA}/k{i}.png')
    sys.exit()
yol = f'{KLA}/Biyoloji 10 - Shorts deneme (kısa).mp4'; wv = f'{KLA}/ses.wav'; n = int(SON * SR); a = np.zeros(n + 3 * SR)
for t0, ad in SES: e = efekt(ad); k = int(t0 * SR); a[k:k + len(e)] += e
a = np.clip(a[:n] * .9 + .16 * muzik(SON, 10)[:n], -1, 1); w = wave.open(wv, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32000).astype('<i2').tobytes()); w.close()
P = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', wv, '-c:v', 'libx264', '-preset', 'medium', '-crf', '21', '-pix_fmt', 'yuv420p', '-af', 'volume=8dB,alimiter=limit=0.85:level=false', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', yol], stdin=subprocess.PIPE)
for k in range(int(SON * FPS)): P.stdin.write(ciz(k / FPS).convert('RGB').tobytes())
P.stdin.close(); assert P.wait() == 0; print('Bitti', yol)
