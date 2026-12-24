"""Yazılı örneklerinin grafik ve şemaları.  python gorsel.py -> gorsel/*.png"""
import os, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, ScalarFormatter
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, Circle, Ellipse, FancyArrowPatch, FancyBboxPatch, Polygon
[fm.fontManager.addfont(f) for f in fm.findSystemFonts() if 'LiberationSans' in f]
plt.rcParams.update({'font.family': 'Liberation Sans', 'font.size': 11, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.edgecolor': '#444'})
K = {9: '#6A3FC4', 10: '#147A55', 11: '#B3246A'}; A = {9: '#C9B8F0', 10: '#A9D8C3', 11: '#EDB3CF'}; Y = '#222'
os.makedirs('gorsel', exist_ok=True); HEPSI = {}
def gor(s, w, h):
    def d(f): HEPSI[f.__name__] = (f, s, w, h); return f
    return d
def tr(v): return f'{v:g}'.replace('.', ',')
def cizgi(ax, x, y, c, ek=0, birim='', **k):
    ax.plot(x, y, '-o', color=c, lw=2.4, ms=6, **k); r = max(y) - min(y)
    for a, b in zip(x, y): ax.annotate(birim + tr(b), (a, b), (0, 8 + ek), textcoords='offset points', ha='center', weight='bold', fontsize=10)
def cubuk(ax, ad, deg, c, birim='', w=.55):
    b = ax.bar(ad, deg, color=c, width=w, edgecolor='#444', lw=.6)
    for r, v in zip(b, deg): ax.text(r.get_x() + r.get_width() / 2, v, birim + tr(v), ha='center', va='bottom', weight='bold', fontsize=10)
def izgara(ax): ax.grid(axis='y', color='#ddd', lw=.8); ax.set_axisbelow(True)
def bos(ax, x, y): ax.set_xlim(0, x); ax.set_ylim(0, y); ax.set_aspect('equal'); ax.axis('off')

@gor(9, 7.4, 3.5)
def felc(f, ax, c, a):
    x = [1945, 1950, 1952, 1955, 1957, 1961, 1970]; y = [10, 22, 37, 18, 3, 1, 0]; cizgi(ax, x, y, c); izgara(ax); ax.axvline(1955, color='#444', ls=':', ymax=.93); ax.text(1955.4, 41, '1955 Aşının kullanıma girmesi', fontsize=10); ax.set_ylim(0, 45); ax.set_xticks(range(1945, 1971, 5)); ax.set_xlabel('Yıl'); ax.set_ylabel('Vaka sayısı (100.000 kişide)')
@gor(9, 6.4, 3.2)
def kiyi(f, ax, c, a):
    for i, (v, r, l) in enumerate((((28, 36), a, 'Gündüz'), ((22, 16), c, 'Gece'))):
        b = ax.bar([k + (i - .5) * .34 for k in (0, 1)], v, .32, color=r, label=l, edgecolor='#444', lw=.6); [ax.text(p.get_x() + .16, p.get_height(), tr(p.get_height()), ha='center', va='bottom', weight='bold') for p in b]
    ax.set_xticks([0, 1], ['Kıyı', 'İç kesim']); ax.set_ylabel('Sıcaklık (°C)'); ax.set_ylim(0, 42); izgara(ax); ax.legend(frameon=False, loc='upper left', ncol=2)
@gor(9, 6, 3.2)
def kilcal(f, ax, c, a):
    bos(ax, 12, 6.4); su = '#9CCBEE'; ax.add_patch(Rectangle((1, .4), 10, 1.8, fc=su, ec='none')); ax.plot([1, 1, 11, 11], [3, .4, .4, 3], color=Y, lw=2)
    for x, g, h, t in ((2.7, 1.1, 2.9, 'Kalın boru'), (6, .6, 3.9, 'Orta boru'), (9.1, .26, 5.3, 'İnce boru')):
        ax.add_patch(Rectangle((x - g / 2, 1), g, h - 1, fc=su, ec='none')); ax.plot([x - g / 2] * 2, [1, 5.8], color=Y, lw=1.4); ax.plot([x + g / 2] * 2, [1, 5.8], color=Y, lw=1.4); ax.text(x, 6, t, ha='center')
    ax.text(1.3, .75, 'Su', color='#1C4E78')
@gor(9, 6.4, 3.2)
def semmel(f, ax, c, a):
    cubuk(ax, ['Nisan', 'Mayıs', 'Haziran', 'Temmuz', 'Ağustos'], [18.3, 12.2, 2.2, 1.2, 1.9], [a, a, c, c, c], '%'); ax.set_ylabel('Ölüm oranı (%)'); ax.set_ylim(0, 22); izgara(ax); ax.axvline(1, color='#444', ls=':', ymax=.86); ax.text(1.08, 19, 'Mayıs ortası: El yıkama başladı', fontsize=10)
@gor(9, 6.6, 3.2)
def kosu(f, ax, c, a):
    ax.axvspan(10, 30, color=a, alpha=.45, lw=0); ax.text(20, 38.75, 'Koşu', ha='center', weight='bold'); cizgi(ax, [0, 10, 20, 30, 40, 50, 60], [36.7, 36.7, 37.8, 38.3, 37.6, 37, 36.8], c); ax.set_ylim(36, 39); ax.set_xlabel('Süre (dakika)'); ax.set_ylabel('Vücut sıcaklığı (°C)'); izgara(ax)
@gor(9, 10, 2.5)
def cizelge(f, ax, c, a):
    ax.set_xlim(0, 100); ax.set_ylim(0, 25); ax.axis('off'); ax.annotate('', (99, 17), (1, 17), arrowprops=dict(arrowstyle='-|>', color=c, lw=4))
    for x, y, t in ((10, '1665', 'Hooke, mantar\ndokusunda hücreleri\ngözlemledi.'), (30, '1670’ler', 'Leeuwenhoek,\nmikroorganizmaları\ngördü.'), (50, '1882', 'Koch, verem\nhastalığının etkeni olan\nbakteriyi gösterdi.'), (70, '1931', 'Elektron\nmikroskobu\ngeliştirildi.'), (90, '1939', 'Bir virüs ilk kez\nelektron mikroskobuyla\ngörüntülendi.')):
        ax.plot(x, 17, 'o', ms=13, color='white', mec=c, mew=3); ax.text(x, 21, y, ha='center', weight='bold', fontsize=13); ax.text(x, 13, t, ha='center', va='top', fontsize=11)
@gor(9, 7, 2.6)
def atas(f, ax, c, a):
    bos(ax, 14, 5.2)
    for x, y, t in ((.6, 3.02, '1. aşama: Saf su'), (7.8, .72, '2. aşama: Su + deterjan')):
        ax.add_patch(Rectangle((x, .5), 5.6, 2.45, fc='#9CCBEE' if x < 5 else '#BFE3DC', ec='none')); ax.plot([x, x, x + 5.6, x + 5.6], [3.8, .5, .5, 3.8], color=Y, lw=2)
        for d in (0, .14): ax.add_patch(FancyBboxPatch((x + 1.9 + d, y + d * .3), 1.8 - 2 * d, .12, boxstyle='round,pad=.05', fc='none', ec='#444', lw=1.6))
        ax.text(x + 2.8, 4.3, t, ha='center', weight='bold')
    ax.annotate('Ataş', (3.4, 3.2), (4.6, 3.75), arrowprops=dict(arrowstyle='-', lw=1)); ax.annotate('Ataş', (10.8, .95), (11.7, 1.7), arrowprops=dict(arrowstyle='-', lw=1))
@gor(9, 7.6, 3)
def pastor(f, ax, c, a):
    import numpy as np; bos(ax, 15.2, 6)
    for x, k in ((2.6, 0), (10, 1)):
        ax.add_patch(Circle((x, 2), 1.55, fc='white', ec=Y, lw=2)); th = np.linspace(np.pi, 2 * np.pi, 60); ax.add_patch(Polygon([(x + 1.48 * np.cos(q), 2 + 1.48 * np.sin(q)) for q in th], fc='#E8C98A' if not k else '#C9A463', ec='none'))
        if k:
            rg = np.random.default_rng(3); [ax.add_patch(Ellipse((x + p * np.cos(q), 2 + p * np.sin(q)), .2, .09, angle=q * 40, fc='#5B3A12')) for p, q in zip(rg.uniform(.2, 1.3, 34), rg.uniform(3.35, 6.1, 34))]
            for s in (-.25, .25): ax.plot([x + s, x + s], [3.52, 4.5], color=Y, lw=2)
        else:
            t = np.linspace(0, 1, 80); X = x + .0 + 4.2 * t; Z = 3.9 + 1.3 * np.sin(np.pi * 1.0 * np.minimum(t * 1.9, 1)) * (t < .53) - 1.0 * np.sin(np.pi * np.clip((t - .53) / .47, 0, 1)) * (t >= .53); ax.plot([x, x], [3.55, 3.9], color=Y, lw=9, solid_capstyle='butt'); ax.plot(X, Z, color=Y, lw=9); ax.plot([x, x], [3.4, 3.95], color='white', lw=5, solid_capstyle='butt'); ax.plot(X, Z, color='white', lw=5)
        ax.text(x, -.02, ('Kıvrımlı boyun: Et suyu berrak kaldı.', 'Kırık boyun: Mikroorganizma üredi.')[k], ha='center', fontsize=10.5)
    ax.set_ylim(-.5, 6); ax.set_xlim(-1.6, 14)
@gor(9, 6.4, 3.1)
def guatr(f, ax, c, a):
    cubuk(ax, ['Başlangıç', '5. yıl', '10. yıl', '15. yıl'], [30, 17, 8, 4], [a, c, c, c], '%'); ax.set_ylabel('Guatr görülme oranı (%)'); ax.set_ylim(0, 35); izgara(ax)

if os.path.exists('gorsel_ek.py'): exec(open('gorsel_ek.py').read())
if __name__ == '__main__':
    for ad, (fn, s, w, h) in HEPSI.items():
        f, ax = plt.subplots(figsize=(w, h)); fn(f, ax, K[s], A[s]); [e.set_major_formatter(FuncFormatter(lambda v, _: tr(v))) for e in (ax.xaxis, ax.yaxis) if isinstance(e.get_major_formatter(), ScalarFormatter)]; f.savefig(f'gorsel/{ad}.png', dpi=220, bbox_inches='tight', pad_inches=.05); plt.close(f)
    print(len(HEPSI), 'görsel')
