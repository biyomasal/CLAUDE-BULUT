"""Hareketli hazırlık videosu.  python video.py <sınıf> <YAZILI klasörü> <çıktı.mp4> [--kare]
--kare: video yerine her sahnenin önemli anlarından kare üretir (kontrol için)."""
import sys, os, math, random, subprocess, importlib, wave
from functools import lru_cache
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from PIL import Image, ImageDraw, ImageChops, ImageFilter
from ortak import *
W, H, FPS = 1920, 1080, 30
SIN = int(sys.argv[1]); KOK = sys.argv[2]; CIK = sys.argv[3]
I = importlib.import_module(f'icerik{SIN}')
hx = lambda s: tuple(int(s[i:i+2], 16) for i in (0, 2, 4))
KOYU, ACIK, ANA, SARI, YESIL, GRI, KIR, DK = [hx(I.RENK[k]) for k in ('dk2', 'lt2', 'accent1', 'accent2', 'accent3', 'accent4', 'accent5', 'dk1')]
BEYAZ = (255, 255, 255); MUREKKEP = (24, 58, 158); VURGU = (208, 32, 72)
EL = 'ElYazisi.ttf'
B2 = lambda px, w=700: font('Baloo2.ttf', px, w)
kis = lambda x, a=0., b=1.: max(a, min(b, x))
pr = lambda t, a, d: kis((t - a) / d)
yum = lambda x: x * x * (3 - 2 * x)
cik = lambda x: 1 - (1 - x) ** 3
def zip_(x, s=1.7): x -= 1; return 1 + (s + 1) * x ** 3 + s * x * x
def acik(c, o): return tuple(int(v + (255 - v) * o) for v in c)

# ---------- maskotlar
@lru_cache(None)
def maskot(k, hal, goz=1.):
    q = 3; K = k * q; im = Image.new('RGBA', (int(K * 1.25), int(K * 1.2)), 0); d = ImageDraw.Draw(im); ox, oy = K * .08, K * .06
    def bx(x, y, w, h): return [ox + x * K, oy + y * K, ox + (x + w) * K, oy + (y + h) * K]
    o = lambda x, y, w, h, c: d.ellipse(bx(x, y, w, h), fill=c)
    r = lambda x, y, w, h, c, rr=.02: d.rounded_rectangle(bx(x, y, w, h), rr * K, fill=c)
    def cizgi(x0, y0, x1, y1, w, c):
        d.line([ox + x0 * K, oy + y0 * K, ox + x1 * K, oy + y1 * K], fill=c, width=int(w * K))
        for x, y in ((x0, y0), (x1, y1)): o(x - w / 2, y - w / 2, w, w, c)
    def yuz(cx, cy):
        for sg in (-1, 1):
            ex = cx + sg * .13
            if goz < .3: r(ex - .08, cy - .015, .16, .03, DK, .015); continue
            o(ex - .085, cy - .1, .17, .2, BEYAZ)
            o(ex - .045 + (.02 if hal == 'dusun' else 0), cy - (.075 if hal == 'dusun' else .045), .09, .11, DK)
            o(ex - .015 + (.02 if hal == 'dusun' else 0), cy - (.06 if hal == 'dusun' else .03), .03, .035, BEYAZ)
        if hal == 'mutlu': d.pieslice(bx(cx - .12, cy, .24, .28), 0, 180, fill=DK); d.pieslice(bx(cx - .07, cy + .09, .14, .16), 0, 180, fill=KIR)
        else: o(cx - .04, cy + .16, .08, .07, DK)
    if I.MASKOT == 'dedektif':
        o(.1, .22, .8, .76, YESIL); o(.16, .28, .68, .64, acik(YESIL, .35))
        for X, Y in ((.24, .72), (.68, .74), (.7, .4)): o(X, Y, .09, .07, YESIL)
        yuz(.5, .56)
        d.polygon([ox + .32 * K, oy + .06 * K, ox + .68 * K, oy + .06 * K, ox + .74 * K, oy + .3 * K, ox + .26 * K, oy + .3 * K], fill=ANA)
        r(.265, .235, .47, .06, SARI, 0); r(.12, .285, .76, .07, ANA, .035)
        cizgi(1.0, .8, 1.09, .95, .07, SARI); d.ellipse(bx(.8, .56, .28, .28), fill=(255, 255, 255, 90), outline=SARI, width=int(.045 * K))
    elif I.MASKOT == 'pil':
        r(.37, .02, .26, .12, GRI, .03); r(.17, .1, .66, .88, SARI, .12); r(.23, .16, .54, .76, acik(SARI, .45), .09); yuz(.5, .4)
        d.polygon([(ox + a * K, oy + b * K) for a, b in ((.53, .68), (.4, .81), (.49, .81), (.45, .91), (.6, .77), (.51, .77))], fill=ANA)
        if hal == 'mutlu': cizgi(.17, .5, .04, .36, .065, SARI); cizgi(.83, .5, .96, .36, .065, SARI)
        else: cizgi(.17, .52, .04, .62, .065, SARI); cizgi(.83, .52, .96, .62, .065, SARI)
    else:
        r(.455, .75, .07, .28, ANA)
        for i in range(3): r(.43, .8 + i * .085, .12, .065, SARI, .03)
        for X in (.32, .455, .59): o(X, 1.03, .07, .07, ANA)
        pts = []
        for i in range(20):
            a = math.pi * i / 10; R = .47 if i % 2 == 0 else .36
            pts.append((ox + (.49 + R * math.sin(a)) * K, oy + (.44 - R * .94 * math.cos(a)) * K))
        d.polygon(pts, fill=ANA); o(.2, .16, .58, .56, acik(YESIL, .35)); yuz(.49, .41)
    return im.resize((im.width // q, im.height // q), Image.LANCZOS)
def yapis(b, im, cx, cy, olc=1., don=0., alfa=1.):
    if olc < .02 or alfa < .01: return
    if olc != 1: im = im.resize((max(1, int(im.width * olc)), max(1, int(im.height * olc))), Image.BILINEAR)
    if don: im = im.rotate(don, Image.BICUBIC, expand=True)
    if alfa < 1: im = im.copy(); im.putalpha(im.getchannel('A').point(lambda v: int(v * alfa)))
    b.paste(im, (int(cx - im.width / 2), int(cy - im.height / 2)), im)
def m_ciz(b, t, cx, cy, k, hal, zipla=False):
    g = 0. if (t % 3.1) < .13 else 1.
    dy = -abs(math.sin(t * 7)) * k * .16 if zipla else math.sin(t * 2.2) * k * .02
    don = math.sin(t * 7) * 6 if zipla else math.sin(t * 1.4) * 2.5
    yapis(b, maskot(k, hal, g), cx + k * .04, cy + dy, 1, don)

# ---------- yazı ve kutular
def sar(t, f, w):
    out = []
    for p in t.split('\n'):
        cur = ''
        for x in p.split(' '):
            n = (cur + ' ' + x).strip()
            if f.getlength(n) > w and cur: out.append(cur); cur = x
            else: cur = n
        out.append(cur)
    return out
@lru_cache(300)
def yazi(t, px, c, w=5000, kal=700, hiza='sol', ar=1.22):
    f = B2(px, kal); L = sar(t, f, w); lh = int(px * ar); ww = int(max(f.getlength(l) for l in L)) + 6
    im = Image.new('RGBA', (ww, lh * len(L) + int(px * .35)), (*c, 0)); d = ImageDraw.Draw(im)
    for i, l in enumerate(L): d.text(((ww - f.getlength(l)) / 2 if hiza == 'orta' else 2, i * lh), l, font=f, fill=(*c, 255))
    return im
def sol(b, im, x, y, alfa=1.): yapis(b, im, x + im.width / 2, y + im.height / 2, 1, 0, alfa)
@lru_cache(300)
def kutu(w, h, r, c, golge=True):
    p = 24; q = 2; im = Image.new('RGBA', (w + 2 * p, h + 2 * p), (*DK, 0))
    if golge:
        m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle((p, p + 7, p + w, p + h + 7), r, fill=70); im.putalpha(m.filter(ImageFilter.GaussianBlur(8)))
    s = Image.new('L', (w * q, h * q), 0); ImageDraw.Draw(s).rounded_rectangle((0, 0, w * q - 1, h * q - 1), r * q, fill=255); s = s.resize((w, h), Image.LANCZOS)
    k = Image.new('RGBA', (w, h), (*c, 255)); k.putalpha(s); t = Image.new('RGBA', im.size, (0, 0, 0, 0)); t.paste(k, (p, p)); im = Image.alpha_composite(im, t)
    return im
@lru_cache(300)
def etiket(t, px, c, f, pad=26):
    y = yazi(t, px, f); w, h = y.width + 2 * pad, int(px * 1.55); k = kutu(w, h, h // 2, c).copy(); k.alpha_composite(y, (24 + pad, 24 + int(h * .5 - px * .8))); return k
@lru_cache(300)
def balon(bas, t, zemin, renk, w=372):
    b = yazi(bas, 34, renk, w - 44, 800); y = yazi(t, 33, renk, w - 44, 550); h = 26 + b.height + y.height + 14
    k = kutu(w, h, 26, zemin); im = Image.new('RGBA', (k.width, k.height + 26), (0, 0, 0, 0)); im.alpha_composite(k, (0, 0))
    d = ImageDraw.Draw(im); cx = w // 2 + 44; d.polygon([(cx, 24 + h - 2), (cx + 52, 24 + h - 2), (cx + 6, 24 + h + 34)], fill=(*zemin, 255))
    im.alpha_composite(b, (46, 24 + 16)); im.alpha_composite(y, (46, 24 + 16 + b.height - 6)); return im
@lru_cache(None)
def zemin(tip):
    if tip == 'acik':
        im = Image.new('RGB', (W, H), ACIK); d = ImageDraw.Draw(im); c = tuple(int(v * .93) for v in ACIK)
        for x in range(20, W, 40):
            for y in range(20, H, 40): d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=c)
        return im
    return Image.new('RGB', (W, H), KOYU if tip == 'koyu' else ANA)
@lru_cache(None)
def kalem():
    q = 4; im = Image.new('RGBA', (110 * q, 110 * q), 0); d = ImageDraw.Draw(im)
    P = lambda *p: [(x * q, y * q) for x, y in p]
    d.polygon(P((4, 106), (12, 80), (30, 98)), fill=(245, 214, 170)); d.polygon(P((4, 106), (7, 97), (13, 103)), fill=MUREKKEP)
    d.polygon(P((12, 80), (78, 14), (96, 32), (30, 98)), fill=SARI); d.polygon(P((18, 86), (84, 20), (90, 26), (24, 92)), fill=acik(SARI, .5))
    d.polygon(P((78, 14), (84, 8), (102, 26), (96, 32)), fill=GRI); d.polygon(P((84, 8), (90, 2), (108, 20), (102, 26)), fill=KIR)
    return im.resize((110, 110), Image.LANCZOS)

# ---------- sahneler
class Sahne:
    ad = ''; giris = 'kaydir'
    def __init__(s): s.ses = []; s.anlar = []
class Kapak(Sahne):
    def __init__(s, bas, alt, ust=None, dugme=None, sure=5.5):
        super().__init__(); s.bas, s.alt, s.ust, s.dugme, s.sure = bas, alt, ust, dugme, sure; s.giris = 'iris'
        s.ses = [(.5, 'pop'), (1.0, 'pop'), (1.9, 'pop'), (.3, 'fanfar')]; s.anlar = [sure - .1]
        random.seed(4); s.k = [(random.random() * W, random.random() * H, random.random() * 3, random.choice([SARI, YESIL, KIR, BEYAZ])) for _ in range(46)]
    def ciz(s, t):
        b = zemin('koyu').copy(); d = ImageDraw.Draw(b)
        for x, y, h, c in s.k:
            yy = (y + t * (30 + h * 25)) % (H + 40) - 20; r = 4 + h * 3; d.ellipse((x - r, yy - r, x + r, yy + r), fill=tuple(int(KOYU[i] * .65 + c[i] * .35) for i in range(3)))
        r = 330 * max(0, zip_(pr(t, .2, .7))); d.ellipse((1450 - r, 520 - r, 1450 + r, 520 + r), fill=ACIK)
        yapis(b, maskot(430, 'mutlu', 0. if t % 3 < .13 else 1.), 1465, 520 - abs(math.sin(t * 4)) * 26, max(0, zip_(pr(t, .45, .6))), math.sin(t * 3) * 5)
        if s.ust: sol(b, yazi(s.ust, 42, SARI), 110, 110, pr(t, .4, .4))
        y = yazi(s.bas, 118, BEYAZ, 1000, 800, ar=1.05); u = cik(pr(t, .7, .6)); sol(b, y, 110 - 500 * (1 - u), 290, u)
        z = yazi(s.alt, 48, ACIK, 950, 500, ar=1.35); u = cik(pr(t, 1.2, .6)); sol(b, z, 110 - 400 * (1 - u), 300 + y.height, u)
        if s.dugme:
            e = etiket(s.dugme, 42, SARI, DK, 44); yapis(b, e, 90 + e.width / 2, 900, max(0, zip_(pr(t, 1.8, .5))) * (1 + .02 * math.sin(t * 5)))
        return b
class Senaryo(Sahne):
    def __init__(s): super().__init__(); s.n = len(I.CIKTI); s.sure = 4.5 + s.n * .75 + 3; s.ses = [(.8 + i * .45, 'pop') for i in range(s.n + 1)]; s.anlar = [s.sure - .1]
    def ciz(s, t):
        b = zemin('acik').copy(); d = ImageDraw.Draw(b); sol(b, yazi('Sınavda ne çıkacak?', 76, KOYU, kal=800), 90, 40)
        ns = len(I.CIKTI[0][2]); cw = 158; x0 = 90; x1 = 1830; h = min(112, 690 // (s.n + 1)); y = 180
        def satir(i, a, m, sy, zem, bas=False):
            u = cik(pr(t, .5 + i * .45, .45))
            if u <= 0: return
            dx = int((1 - u) * 1900); yy = y + i * h
            d.rounded_rectangle((x0 + dx, yy, x1 + dx, yy + h - 10), 18, fill=zem); f = BEYAZ if bas else DK; oy = (h - 10) / 2
            e = yazi(a, 34, SARI if bas else ANA, kal=800); sol(b, e, x0 + 28 + dx, yy + oy - 27)
            e = yazi(m, 30 if h > 90 else 26, f, x1 - x0 - 230 - ns * cw, 550, ar=1.1); sol(b, e, x0 + 190 + dx, yy + oy - e.height / 2 + 2)
            for j, v in enumerate(sy):
                cx = x1 - (ns - j - .5) * cw + dx
                if bas: yapis(b, yazi(v, 30, f), cx, yy + oy + 3); continue
                g = max(0, zip_(pr(t, .9 + i * .45 + j * .08, .35)))
                if v and g > .1: R = 32 * g; d.ellipse((cx - R, yy + oy - R, cx + R, yy + oy + R), fill=SARI)
                yapis(b, yazi(str(v) if v else '–', 36, DK if v else GRI), cx, yy + oy + 4)
        satir(0, 'Kod', 'Ne isteniyor?', [f'Senaryo {j+1}' for j in range(ns)], KOYU, True)
        for i, (a, m, sy) in enumerate(I.CIKTI, 1): satir(i, a, m, sy, BEYAZ)
        t0 = .9 + s.n * .45 + .3; u = max(0, zip_(pr(t, t0, .5)))
        if u:
            m_ciz(b, t, 170, 965, 190 if s.n < 5 else 165, 'mutlu'); e = yazi(I.SENARYO_NOT, 38, DK, 1420, 600); k = kutu(1500, e.height + 34, 26, SARI).copy(); k.alpha_composite(e, (60, 40)); yapis(b, k, 1060, 955, u)
        return b
class Kartlar(Sahne):
    def __init__(s, bas, kart, no=True, sut=3, sure=None):
        super().__init__(); s.bas, s.kart, s.no, s.sut = bas, kart, no, sut; s.ara = .55 if no else 1.1; s.sure = sure or 3.5 + len(kart) * (s.ara + .7); s.ses = [(.6 + i * s.ara, 'pop') for i in range(len(kart))]; s.anlar = [s.sure - .1]
    def ciz(s, t):
        b = zemin('acik').copy(); sol(b, yazi(s.bas, 76, KOYU, kal=800), 90, 50); n = len(s.kart); r = math.ceil(n / s.sut); w = (1740 - 40 * (s.sut - 1)) // s.sut; h = 420 if r == 1 else 270 if r == 2 else 210; y0 = 250 if r == 1 else 210
        for i, (a, m) in enumerate(s.kart):
            u = max(0, zip_(pr(t, .5 + i * s.ara, .5)))
            if not u: continue
            k = kutu(w, h, 30, BEYAZ).copy()
            if s.no:
                q = kutu(84, 84, 42, ANA, False); k.alpha_composite(q, (40, 34)); e = yazi(str(i + 1), 48, BEYAZ); k.alpha_composite(e, (24 + 40 + 42 - e.width // 2, 64))
                k.alpha_composite(yazi(a, 48, ANA, w - 80, 800), (64, 170)); k.alpha_composite(yazi(m, 38, DK, w - 80, 500), (64, 246))
            else: k.alpha_composite(yazi(a, 40, ANA, kal=800), (56, 44)); k.alpha_composite(yazi(m, 38 if h > 210 else 34, DK, w - 64, 550, ar=1.15), (56, 104))
            yapis(b, k, 90 + w / 2 + (i % s.sut) * (w + 40), y0 + h / 2 + (i // s.sut) * (h + 34), u, (1 - min(1, u)) * 12)
        m_ciz(b, t, 960, 900 if s.no else 940, 230 if s.no else 200, 'mutlu', t > s.sure - 2.2); return b
class Kisim(Sahne):
    giris = 'perde'
    def __init__(s, i): super().__init__(); s.i = i; s.sure = 4.6; s.ses = [(.5, 'pop')] + [(1.5 + j * .18, 'pop') for j in range(len(I.CIKTI[i][2]))]; s.anlar = [4.4]
    def ciz(s, t):
        k, ad, sy = I.CIKTI[s.i]; b = zemin('ana').copy(); d = ImageDraw.Draw(b)
        r = 300 * max(0, zip_(pr(t, .3, .6))); d.ellipse((1500 - r, 480 - r, 1500 + r, 480 + r), fill=ACIK); yapis(b, maskot(380, 'dusun' if t < 2.4 else 'mutlu', 0. if t % 3 < .13 else 1.), 1515, 480 + math.sin(t * 3) * 10, max(0, zip_(pr(t, .5, .5))), math.sin(t * 2.4) * 5)
        yapis(b, yazi(k, 150, SARI, kal=800), 110 + yazi(k, 150, SARI, kal=800).width / 2, 210, max(0, zip_(pr(t, .4, .5))))
        u = cik(pr(t, .8, .6)); sol(b, yazi(ad, 66, BEYAZ, 1020, 700), 110 - 400 * (1 - u), 330, u)
        sol(b, yazi('Senaryolara göre soru sayısı', 34, ACIK, kal=500), 110, 760, pr(t, 1.3, .4))
        for j, v in enumerate(sy):
            c = SARI if v else KOYU; q = kutu(200, 130, 24, c).copy(); e = yazi(f'Senaryo {j+1}\n{v or "–"}', 36, DK if v else BEYAZ, hiza='orta', ar=1.15); q.alpha_composite(e, (24 + 100 - e.width // 2, 24 + 14)); yapis(b, q, 210 + j * 225, 890, max(0, zip_(pr(t, 1.5 + j * .18, .4))))
        return b

PX0, PY0, PW, PH = 36, 120, 1440, 900
class Soru(Sahne):
    def __init__(s, i):
        super().__init__(); q = s.q = I.SORULAR[i]; s.i = i; s.oku = q['tip'] == 'oku'
        s.no = sum(1 for z in I.SORULAR[:i + 1] if z['tip'] == 'soru') + (1 if s.oku else 0); s.top = sum(1 for z in I.SORULAR if z['tip'] == 'soru')
        s.giris = ('kaydir', 'yukari', 'yakin', 'iris')[i % 4]; s.gel = ('dus', 'sag', 'pat')[i % 3]
        s.pg = pg = sayfa(KOK, SIN, q['pdf']); K = q['kirp']; s.s = min(PW / (K[2] - K[0]), PH / (K[3] - K[1])); s.kagit = None; s.bit = 0
        # zaman çizelgesi
        t = 1.7; s.ol = []
        kel = len(pg.get_text(clip=pymupdf.Rect(K)).split()); oku = kis(kel / 5.5, 4, 14 if not s.oku else 20)
        n = len(q['sari']); ad = oku / max(1, n + 1)
        for m in q['sari']: s.ol.append((t, .6, 'sari', bul(pg, m, K)[0])); s.ses.append((t, 'fosfor')); t += ad
        if not n: t += oku * .6
        for r in q.get('daire', ()): s.ol.append((t, .8, 'daire', r)); s.ses.append((t, 'fosfor')); t += 1.2
        for m in q['kok']: s.ol.append((t, .55, 'alt', bul(pg, m, K)[0])); s.ses.append((t, 'fosfor')); t += .75
        s.tu = t + .2; s.ses.append((s.tu, 'uyari')); s.anlar.append(s.tu - .1 if s.oku else s.tu + 1)
        if s.oku: s.sure = s.tu + 5.5; s.anlar = [s.sure - .1]; s.ts = s.tc = s.tb = 1e9; return
        s.ts = s.tu + 3.4; s.say = 5; s.ses += [(s.ts + j, 'tik') for j in range(5)]; s.anlar.append(s.ts + 2.3)
        t = s.tc = s.tk = s.ts + s.say + .3; s.ses.append((t - .3, 'ding'))
        if 'bilgi' in q: s.ses.append((t, 'pop')); t = s.tc = t + len(q['bilgi'][1].split()) / 3.6; s.anlar.append(t - .5)      # kutuyu okuma süresi
        for kt, md, en in q['cevap']:
            sz, L, ys, lh = yerlesim(kt, md, en, EL)
            for m, y in zip(L, ys):
                for sat in m:
                    c = len(' '.join(w for w, _, _ in sat)); du = max(.35, c / 34); s.ol.append((t, du, 'yaz', (kt[0], y, sz, sat, lh))); s.ses.append((t, 'kalem', du)); t += du + .05; y += lh
                t += .3
        s.tb = t + .2; s.ses += [(s.tb, 'damga'), (s.tb + .15, 'fanfar')]; s.sure = s.tb + max(5, len(q['ipucu'].split()) / 2.6 + 1.5); s.anlar += [(s.tc + s.tb) / 2, s.sure - .1]
        random.seed(i); s.kon = [(random.uniform(-1, 1), random.uniform(-1.6, -.5), random.choice([SARI, YESIL, KIR, ANA]), random.uniform(8, 17), random.random() * 6) for _ in range(60)]
    def hazirla(s):
        K = s.q['kirp']; p = s.pg.get_pixmap(matrix=pymupdf.Matrix(s.s, s.s), clip=pymupdf.Rect(K), alpha=False)
        s.kagit = Image.frombytes('RGB', (p.width, p.height), p.samples); d = ImageDraw.Draw(s.kagit); [d.rectangle(s.P(r), fill=BEYAZ) for r in numaralar(s.pg, K)]; s.x = PX0 + (0 if 'bilgi' in s.q else (PW - p.width) // 2); s.y = PY0 + (PH - p.height) // 2
        s.golge = kutu(p.width + 16, p.height + 16, 14, BEYAZ); s.tam = None
    def P(s, r): K = s.q['kirp']; return [(r[0] - K[0]) * s.s, (r[1] - K[1]) * s.s, (r[2] - K[0]) * s.s, (r[3] - K[1]) * s.s]
    def oge(s, im, o, u):
        """işareti kâğıdın üstüne u oranında çizer; kalem ucunun yerini döndürür"""
        _, _, tip, v = o
        if tip == 'sari':
            x0, y0, x1, y1 = s.P(v); x1 = x0 - 4 + (x1 - x0 + 8) * yum(u); bx = [int(x0 - 4), int(y0 + 3), int(x1), int(y1 - 1)]
            if bx[2] > bx[0] + 1: im.paste(ImageChops.multiply(im.crop(bx), Image.new('RGB', (bx[2] - bx[0], bx[3] - bx[1]), (255, 228, 92))), bx[:2])
            return x1, y1
        d = ImageDraw.Draw(im)
        if tip == 'alt':
            x0, y0, x1, y1 = s.P(v); n = 40; pts = [(x0 + (x1 - x0) * j / n, y1 + 1 + 2.5 * math.sin(j * .9)) for j in range(int(n * yum(u)) + 1)]
            if len(pts) > 1: d.line(pts, fill=KIR, width=6, joint='curve')
            return pts[-1]
        if tip == 'daire':
            x0, y0, x1, y1 = s.P(v); cx, cy, a, b = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, (y1 - y0) / 2; pts = [(cx + a * (1 + .02 * j / 60) * math.cos(-2 + j / 60 * 6.6), cy + b * (1.05 + .1 * j / 60) * math.sin(-2 + j / 60 * 6.6)) for j in range(int(60 * yum(u)) + 1)]
            if len(pts) > 1: d.line(pts, fill=KIR, width=7, joint='curve')
            return pts[-1]
        x, y, sz, sat, lh = v; f = font(EL, round(sz * s.s)); K = s.q['kirp']; X = (x - K[0]) * s.s; Y = (y - K[1]) * s.s; son = max(bx * s.s + f.getlength(w) for w, _, bx in sat)
        ly = Image.new('RGBA', (int(son) + 12, int(lh * s.s) + 14), (0, 0, 0, 0)); e = ImageDraw.Draw(ly)
        for w, vr, bx in sat:
            e.text((bx * s.s, 0), w, font=f, fill=(*(VURGU if vr else MUREKKEP), 255), stroke_width=1 if vr else 0, stroke_fill=(*VURGU, 255))
        g = max(1, int(ly.width * u)); ly = ly.crop((0, 0, g, ly.height)); im.paste(ly, (int(X), int(Y)), ly); return X + g - 6, Y + lh * s.s * .78
    def ciz(s, t):
        if s.kagit is None: s.hazirla()
        q = s.q; b = zemin('acik').copy(); d = ImageDraw.Draw(b)
        # üst şerit
        e = etiket('METİN' if s.oku else f'SORU {s.no}', 48, ANA, BEYAZ); sol(b, e, 14, 0)
        e = etiket(q['kod'], 34, SARI, DK); sol(b, e, W - e.width - 8, 12)
        g = (s.no - (1 if s.oku else 0) - (0 if s.oku else 1) + (0 if s.oku else kis(t / s.sure))) / s.top
        d.rectangle((0, H - 10, W, H), fill=acik(ANA, .75)); d.rectangle((0, H - 10, int(W * g), H), fill=ANA)
        k = kaynak(q['pdf'])
        sol(b, yazi(k, 24, GRI, kal=500), 44, 1036)
        # biten işaretleri kâğıda işle
        while s.bit < len(s.ol) and t >= s.ol[s.bit][0] + s.ol[s.bit][1]: s.oge(s.kagit, s.ol[s.bit], 1); s.bit += 1
        im = s.kagit; uc = None
        if s.bit < len(s.ol) and t >= s.ol[s.bit][0]: o = s.ol[s.bit]; im = im.copy(); uc = s.oge(im, o, pr(t, o[0], o[1]))
        u = pr(t, .45, .75)
        if u < 1:
            if u > 0:
                if s.tam is None: s.tam = s.golge.copy(); s.tam.paste(s.kagit, (32, 32))
                cx, cy = s.x + im.width / 2, s.y + im.height / 2; v = zip_(u, 1.1)
                if s.gel == 'dus': yapis(b, s.tam, cx, cy - (1 - v) * 1000, 1, (1 - v) * 9)
                elif s.gel == 'sag': yapis(b, s.tam, cx + (1 - v) * 1700, cy, 1, (1 - v) * -10)
                else: yapis(b, s.tam, cx, cy, max(.03, v), (1 - v) * 14)
        else:
            b.paste(s.golge, (s.x - 32, s.y - 32), s.golge); b.paste(im, (s.x, s.y))
            if uc:
                o = s.ol[s.bit]; k = kalem(); jx = math.sin(t * 40) * 3 if o[2] == 'yaz' else 0; b.paste(k, (int(s.x + uc[0] - 2 + jx), int(s.y + uc[1] - 106 + jx)), k)
        # yan panel
        cx = 1696; my = 905
        def bal(t0, t1, *a):
            if t0 <= t < t1:
                im = balon(*a); u = max(0, zip_(pr(t, t0, .4))); sl = math.sin((t - t0) * 26) * 5 * max(0, 1 - (t - t0) / .9) if a[0] == 'Dikkat!' else math.sin(t * 2) * .7; yapis(b, im, cx, 760 - im.height / 2, u, sl)
        bal(1.0, s.tu, 'Oku!' if s.oku else 'İpucunu ara!', 'Metindeki önemli yerleri işaretliyorum.' if q['sari'] else 'Görseli ve soruyu dikkatle incele.', BEYAZ, KOYU)
        bal(s.tu, s.ts, 'Dikkat!', q['uyari'], SARI, DK); hal, zp = 'dusun', False
        if s.ts <= t < s.tk - .3:
            sn = t - s.ts; R = 128 * max(.01, zip_(pr(t, s.ts, .4))) * (1 + .05 * max(0, 1 - (sn % 1) * 4)); c = KIR if sn > 3 else ANA; cy = 480
            d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=BEYAZ); d.arc((cx - R, cy - R, cx + R, cy + R), -90, -90 + 360 * (1 - sn / s.say), fill=c, width=24)
            yapis(b, yazi(str(s.say - int(sn)), 130, c, kal=800), cx, cy + 8, max(.01, R / 128)); yapis(b, yazi('Sıra sende!', 52, KOYU, kal=800), cx, 250, max(.01, zip_(pr(t, s.ts, .4))))
            yapis(b, yazi('Durdur, cevabını yaz.', 34, KOYU, kal=550), cx, 675)
        if 'bilgi' in q:
            bal(s.tk - .1, s.tc - .1, 'Oku!', 'Bilgi kutusu ilk alan için ipucu veriyor.', BEYAZ, KOYU)
            if t >= s.tk: k = bilgi_kutusu(*q['bilgi'], PX0 + PW - s.x - s.kagit.width - 22); yapis(b, k, s.x + s.kagit.width + 22 + (k.width - 48) / 2, 560, max(0, zip_(pr(t, s.tk, .45), 1.1)))
        bal(s.tc - .1, s.tb, 'Cevap geliyor!', 'Kendi cevabınla karşılaştır.', BEYAZ, KOYU)
        if t >= s.tb:
            hal = 'mutlu'; zp = t < s.tb + 2.2; bal(s.tb, 1e9, 'Puanı kaçırma!', q['ipucu'], SARI, DK)
            e = damga('MEB ÇÖZÜMÜNE\nUYGUN' if q['resmi'] else 'ÖNERİLEN\nCEVAP'); u = pr(t, s.tb, .25); yapis(b, e, cx, 215, 2.2 - 1.2 * cik(u), 8, u)
            a = t - s.tb
            if a < 2.6:
                for vx, vy, c, r, f in s.kon:
                    X = cx + vx * 620 * a * .8; Y = 800 + vy * 760 * a + 620 * a * a; w = abs(math.cos(f + a * 9)) * r + 2; d.rectangle((X - w / 2, Y - r / 2, X + w / 2, Y + r / 2), fill=c)
        elif t >= s.tu and s.oku: hal = 'mutlu'
        m_ciz(b, t, cx, my, 250, hal, zp); return b
@lru_cache(None)
def bilgi_kutusu(bas, t, w):
    a = yazi(bas, 38, DK, kal=800); y = yazi(t, 30, DK, w - 40, 500, ar=1.27); h = a.height + y.height + 40; k = kutu(w, h, 10, (220, 236, 250)).copy()
    k.alpha_composite(a, (24 + (w - a.width) // 2, 40)); k.alpha_composite(y, (44, 40 + a.height + 4)); return k
@lru_cache(None)
def damga(t):
    y = yazi(t, 44, tuple(int(v * .62) for v in YESIL), kal=800, hiza='orta', ar=1.05); w, h = y.width + 60, y.height + 26; im = Image.new('RGBA', (w * 2, h * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((4, 4, w * 2 - 5, h * 2 - 5), 34, fill=(*acik(YESIL, .8), 255), outline=(*tuple(int(v * .7) for v in YESIL), 255), width=10); im = im.resize((w, h), Image.LANCZOS); im.alpha_composite(y, (30, 18)); return im

def sahneler():
    n = sum(1 for q in I.SORULAR if q['tip'] == 'soru'); L = [Kapak(I.AD, I.ALT), Senaryo(), Kartlar('Nasıl çalışacağız?', I.KURAL)]
    kod = None
    for i, q in enumerate(I.SORULAR):
        if q['kod'] != kod: kod = q['kod']; L.append(Kisim([c[0] for c in I.CIKTI].index(kod)))
        L.append(Soru(i))
    L += [Kartlar('Sınavdan önce 60 saniye', I.TEKRAR, False), Kapak(*I.KAPANIS, sure=6)]; return L
GS = .6
def gecis(tip, a, b, u):
    v = yum(u)
    if tip == 'kaydir': c = a.copy(); x = int(W * (1 - v)); c.paste(a, (x - W, 0)); c.paste(b, (x, 0)); return c
    if tip == 'yukari': c = a.copy(); y = int(H * (1 - v)); c.paste(a, (0, y - H)); c.paste(b, (0, y)); return c
    if tip == 'yakin':
        k = 1 + .5 * v; w, h = int(W / k), int(H / k); x, y = (W - w) // 2, (H - h) // 2; return Image.blend(a.resize((W, H), Image.BILINEAR, (x, y, x + w, y + h)), b, v)
    m = Image.new('L', (W // 2, H // 2), 0); d = ImageDraw.Draw(m); c = a.copy()
    if tip == 'iris':
        def dai(r): d.ellipse((848 - r, 452 - r, 848 + r, 452 + r), fill=255)
        dai(1040 * v); m2 = m.resize((W, H), Image.BILINEAR); m.paste(0, (0, 0, *m.size)); d = ImageDraw.Draw(m); dai(1040 * v + 40 * (1 - v) + 6); c.paste(Image.new('RGB', (W, H), SARI), (0, 0), m.resize((W, H), Image.BILINEAR)); c.paste(b, (0, 0), m2); return c
    for j, (cc, g) in enumerate(((SARI, 0), (YESIL, .1), (b, .2))):       # perde
        x = (W // 2 + 340) * kis(v * 1.2 - g + (0 if j < 2 else 0)) / 1.0; m = Image.new('L', (W // 2, H // 2), 0); ImageDraw.Draw(m).polygon([(0, 0), (x, 0), (x - 300, H // 2), (0, H // 2)], fill=255); c.paste(cc if j == 2 else Image.new('RGB', (W, H), cc), (0, 0), m.resize((W, H), Image.BILINEAR))
    return c
def isle(a):
    i, yol, sinir = a; L = sahneler(); s = L[i]; n = round(s.sure * FPS); onc = L[i - 1].ciz(L[i - 1].sure) if i else None
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-tune', 'animation', '-crf', '27', '-threads', '1', '-pix_fmt', 'yuv420p', '-g', '150', yol], stdin=subprocess.PIPE)
    for k in range(n):
        t = k / FPS; im = s.ciz(t)
        if onc is not None and t < GS: im = gecis(s.giris, onc, im, t / GS)
        p.stdin.write(im.tobytes())
    p.stdin.close(); assert p.wait() == 0; return i, n

# ---------- ses efektleri (konuşma yok)
SR = 44100
def efekt(ad, du=.5):
    t = lambda d: np.arange(int(SR * d)) / SR; rg = np.random.default_rng(len(ad))
    if ad == 'pop': x = t(.13); return .30 * np.sin(2 * np.pi * (380 * x + 1900 * x * x)) * np.exp(-x * 30)
    if ad == 'tik': x = t(.09); return .28 * np.sin(2 * np.pi * 1150 * x) * np.exp(-x * 60)
    if ad == 'ding': x = t(.9); return .22 * (np.sin(2 * np.pi * 988 * x) + .5 * np.sin(2 * np.pi * 1976 * x)) * np.exp(-x * 5)
    if ad == 'uyari': x = t(.42); return .16 * np.sign(np.sin(2 * np.pi * np.where(x < .16, 523, 784) * x)) * np.exp(-((x % .16 if False else x) * 5)) * .6
    if ad == 'damga': x = t(.3); return .6 * np.sin(2 * np.pi * (95 * x - 90 * x * x)) * np.exp(-x * 16)
    if ad == 'fanfar':
        o = np.zeros(int(SR * 1.3))
        for i, f in enumerate((523, 659, 784, 1047)): x = t(.7); k = int(i * .1 * SR); o[k:k + len(x)] += .13 * (np.sin(2 * np.pi * f * x) + .3 * np.sin(4 * np.pi * f * x)) * np.exp(-x * 6)
        return o
    n = int(SR * {'fosfor': .5, 'gec': .5}.get(ad, du)); g = rg.normal(size=n + 40); g = np.convolve(g, np.ones(9) / 9, 'same')[:n] - np.convolve(g, np.ones(41) / 41, 'same')[:n]; x = np.arange(n) / SR
    if ad == 'kalem': return .11 * g * (.35 + .65 * np.abs(np.sin(2 * np.pi * 5.5 * x))) * np.minimum(1, (n / SR - x) * 20)
    return (.16 if ad == 'fosfor' else .5) * g * np.sin(np.pi * x / x[-1]) ** 2
def sesyaz(L, sureler, yol):
    top = sum(sureler); a = np.zeros(int(top * SR) + 3 * SR); z = 0
    for i, (s, d) in enumerate(zip(L, sureler)):
        for t0, ad, *r in s.ses + ([(0, 'gec')] if i else []):
            e = efekt(ad, *r); k = int((z + t0) * SR); a[k:k + len(e)] += e
        z += d
    a = np.clip(a[:int(top * SR)], -1, 1); w = wave.open(yol, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32000).astype('<i2').tobytes()); w.close()

if __name__ == '__main__':
    L = sahneler(); tmp = CIK + '_parca'; os.makedirs(tmp, exist_ok=True)
    if '--kare' in sys.argv:
        for i, s in enumerate(L):
            for j, t in enumerate(s.anlar): s.ciz(t).resize((960, 540), Image.LANCZOS).save(f'{tmp}/{i:02d}_{j}.png')
        print(len(L), 'sahne', round(sum(s.sure for s in L) / 60, 1), 'dk'); sys.exit()
    yen = [int(x) for x in sys.argv[sys.argv.index('--yenile') + 1].split(',')] if '--yenile' in sys.argv else range(len(L))      # --yenile 7,8: yalnız bu sahneler, kalanı _parca klasöründen
    sira = sorted(yen, key=lambda i: -L[i].sure); f = [f'{tmp}/{i:02d}.mp4' for i in range(len(L))]
    with ProcessPoolExecutor(os.cpu_count()) as ex: N = {i: round(s.sure * FPS) for i, s in enumerate(L)} | dict(ex.map(isle, [(i, f[i], 0) for i in sira]))
    sesyaz(L, [N[i] / FPS for i in range(len(L))], tmp + '/ses.wav'); open(tmp + '/liste.txt', 'w').write(''.join(f"file '{os.path.abspath(x)}'\n" for x in f))
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', tmp + '/liste.txt', '-i', tmp + '/ses.wav', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', '-shortest', CIK], check=True)
    print('Bitti', CIK, round(sum(N.values()) / FPS / 60, 1), 'dk')
