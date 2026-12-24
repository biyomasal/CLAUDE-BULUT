@gor(10, 6.6, 3.1)
def sicaklik(f, ax, c, a): cizgi(ax, [10, 20, 30, 40, 50], [8, 20, 34, 22, 3], c); ax.set_ylim(0, 40); ax.set_xticks([10, 20, 30, 40, 50]); ax.set_xlabel('Sıcaklık (°C)'); ax.set_ylabel('Kabarcık sayısı (5 dakika)'); izgara(ax)
@gor(10, 8.6, 4.6)
def solunum(f, ax, c, a):
    bos(ax, 17.2, 9.2)
    def kutu(x, y, t, d='white', w=3.1, h=.95, r=Y): ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle='round,pad=.04,rounding_size=.2', fc=d, ec=c, lw=1.6)); ax.text(x, y, t, ha='center', va='center', weight='bold', color=r, fontsize=11)
    def ok(x, y, u, v, k=None): ax.annotate('', (u, v), (x, y), arrowprops=dict(arrowstyle='-|>', color='#444', lw=1.6, connectionstyle=f'arc3,rad={k or 0}'))
    kutu(2.6, 8.4, 'Protein', c, r='white'); kutu(8.4, 8.4, 'Karbohidrat', c, r='white'); kutu(14.2, 8.4, 'Yağ', c, r='white')
    kutu(2.6, 6.6, 'K', '#FFE08A'); kutu(8.4, 6.6, 'Glikoz'); kutu(12.4, 6.6, 'Gliserol', w=2.7); kutu(15.6, 6.6, 'M', '#FFE08A', w=2.6)
    kutu(8.4, 4.8, 'L', '#FFE08A'); kutu(8.4, 3.1, 'Asetil-CoA'); kutu(8.4, 1.4, 'N', '#FFE08A'); kutu(14.2, 1.4, 'ETS', w=2.4)
    for q in ((2.6, 7.88, 2.6, 7.12), (8.4, 7.88, 8.4, 7.12), (13.6, 7.88, 12.6, 7.12), (14.8, 7.88, 15.5, 7.12), (8.4, 6.08, 8.4, 5.32), (8.4, 4.28, 8.4, 3.62), (8.4, 2.58, 8.4, 1.92), (12.2, 6.08, 8.52, 5.55), (15.6, 6.08, 10.05, 3.2), (4.2, 6.3, 6.8, 4.9), (3.8, 6.08, 6.8, 3.2), (3.0, 6.08, 6.8, 1.5), (10, 1.4, 12.95, 1.4)): ok(*q)
    ok(2.2, 6.08, 1.2, 4.7); ax.text(1.1, 4.3, 'NH₃', ha='center', weight='bold'); ax.text(8.2, 5.72, 'Glikoliz', fontsize=9.5, style='italic', va='center', ha='right')
    ax.text(14.2, .5, 'ATP + H₂O', ha='center', weight='bold')
@gor(10, 6.8, 3.2)
def laktoz(f, ax, c, a):
    x = [0, 30, 60, 90, 120]; cizgi(ax, x, [85, 118, 128, 108, 92], c, label='K kişisi'); ax.plot(x, [84, 88, 90, 87, 85], '--s', color='#D98200', lw=2.2, label='L kişisi'); [ax.annotate(str(v), (p, v), (0, -15), textcoords='offset points', ha='center', fontsize=10, weight='bold', color='#9A5C00') for p, v in zip(x, (84, 88, 90, 87, 85))]
    ax.set_ylim(70, 140); ax.set_xticks(x); ax.set_xlabel('Süre (dakika)'); ax.set_ylabel('Kan glikozu (mg/dL)'); izgara(ax); ax.legend(frameon=False, loc='upper right')
@gor(10, 6.8, 3.1)
def engel(f, ax, c, a): cubuk(ax, ['Mor-mavi', 'Yeşil', 'Sarı', 'Turuncu', 'Kırmızı'], [180, 14, 30, 72, 145], ['#5B5BD6', '#4CAF50', '#F2D13B', '#F39A2E', '#D93A3A']); ax.set_ylabel('Bakteri sayısı'); ax.set_xlabel('Işık rengi'); ax.set_ylim(0, 205); izgara(ax)
@gor(10, 6.8, 3.2)
def yogurt(f, ax, c, a):
    x = [0, 1, 2, 3, 4, 5]; y = [6.6, 6.3, 5.8, 5.2, 4.7, 4.5]; z = [6.6, 6.6, 6.6, 6.5, 6.5, 6.5]; ax.plot(x, y, '-o', color=c, lw=2.4, label='1. kavanoz (43 °C)'); ax.plot(x, z, '--s', color='#D98200', lw=2.2, label='2. kavanoz (4 °C)')
    for p, v in zip(x, y): ax.annotate(tr(v), (p, v), (0, -16), textcoords='offset points', ha='center', fontsize=10, weight='bold')
    ax.annotate('6,5', (5, 6.5), (0, 7), textcoords='offset points', ha='center', fontsize=10, weight='bold'); ax.set_ylim(4, 7.6); ax.set_xlabel('Süre (saat)'); ax.set_ylabel('pH'); izgara(ax); ax.legend(frameon=False, loc='upper center', ncol=2)
def kutu_(ax, x, y, t, w, h, fc, ec, tc=Y, fs=11): ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle='round,pad=.03,rounding_size=.18', fc=fc, ec=ec, lw=1.6)); ax.text(x, y, t, ha='center', va='center', color=tc, weight='bold', fontsize=fs)
def ok_(ax, a, b, **k): ax.annotate('', b, a, arrowprops=dict(arrowstyle='-|>', color='#444', lw=1.8, **k))
@gor(11, 10, 1.9)
def diz(f, ax, c, a):
    bos(ax, 20, 3.4)
    for i, (n, t) in enumerate((('1', 'Kas iğciği\n(reseptör)'), ('2', ''), ('3', ''), ('4', ''), ('5', ''))):
        x = 2 + i * 4; kutu_(ax, x, 1.6, t or '?', 2.7, 1.5, a if not i else '#FFE08A', c, fs=10.5 if t else 15); ax.add_patch(Circle((x, 2.85), .38, fc=c, ec='none')); ax.text(x, 2.83, n, ha='center', va='center', color='white', weight='bold')
        if i: ok_(ax, (x - 2.6, 1.6), (x - 1.42, 1.6))
    ax.text(2, .35, 'Uyaran: kirişe vurma', ha='center', fontsize=10); ax.text(18, .35, 'Bacak öne kalkar.', ha='center', fontsize=10)
@gor(11, 10, 3.7)
def kolop(f, ax, c, a):
    import numpy as np; bos(ax, 20, 7.2)
    for i, (t, s) in enumerate((('Uç açık', 'Eğildi'), ('Uç kesilmiş', 'Eğilmedi'), ('Uç opak\nbaşlıkla kapalı', 'Eğilmedi'), ('Alt bölüm opak\nkılıfla kapalı', 'Eğildi'))):
        x = 1.9 + i * 4.9; eg = i in (0, 3); h = 2.4 if i == 1 else 3; q = np.linspace(0, 1, 40); X = x + (1.25 * q ** 2.4 if eg else 0 * q); Z = 1.7 + h * q * (1 - (.1 * q if eg else 0))
        ax.plot(X, Z, color='#6DB65B', lw=15, solid_capstyle='butt' if i == 1 else 'round')
        if i == 2: ax.plot(X[-8:], Z[-8:] + .12, color='#333', lw=19, solid_capstyle='round')
        if i == 3: ax.plot(X[3:24], Z[3:24], color='#333', lw=19, solid_capstyle='butt')
        ax.add_patch(Rectangle((x - 1.1, 1.25), 2.2, .4, fc='#8A5A33', ec='none')); [ok_(ax, (x + 2.9, y), (x + 1.95, y)) for y in (3.6, 4.2, 4.8)]; ax.text(x + 2.45, 5.15, 'Işık', ha='center', fontsize=10, color='#8A6100', weight='bold')
        ax.text(x + .3, 6.95, f'{i + 1}. düzenek', ha='center', va='top', weight='bold', color=c); ax.text(x + .3, 6.35, t, ha='center', va='top', fontsize=10, linespacing=1.05); ax.text(x + .3, .35, f'Sonuç: {s}', ha='center', weight='bold')
@gor(11, 6.6, 3)
def ucbeyin(f, ax, c, a): cubuk(ax, ['Balık', 'Kurbağa', 'Sürüngen', 'Kuş', 'Memeli'], [18, 25, 33, 55, 70], [a, a, a, a, c], '%'); ax.set_ylabel('Uç beynin payı (%)'); ax.set_ylim(0, 82); izgara(ax)
@gor(11, 6.6, 3.3)
def zar(f, ax, c, a):
    bos(ax, 13, 6.4)
    for y, h, fc, t in ((5.2, .9, '#E9DEC4', 'Kafatası kemiği'), (4.55, .55, '#C98A8A', 'K'), (4.0, .35, '#E8B94A', 'L'), (2.75, 1.1, '#BFE0F5', 'Sıvı'), (2.4, .25, '#B3246A', 'M'), (.4, 1.9, '#F3C9C0', 'Beyin dokusu')):
        ax.add_patch(Rectangle((.4, y), 8, h, fc=fc, ec='#555', lw=.8)); ax.plot([8.4, 9.3], [y + h / 2] * 2, color='#444', lw=1); ax.text(9.45, y + h / 2, t, va='center', weight='bold')
@gor(11, 6.6, 3)
def ikinokta(f, ax, c, a): cubuk(ax, ['Parmak ucu', 'Avuç içi', 'Ön kol', 'Sırt'], [2, 10, 35, 40], [c, a, a, a]); ax.set_ylabel('En kısa uzaklık (mm)'); ax.set_ylim(0, 47); izgara(ax)
@gor(11, 6.8, 3)
def kalp(f, ax, c, a): cubuk(ax, ['İlaç yok', 'Parasempatik\netki engellendi', 'Sempatik\netki engellendi'], [72, 104, 62], [a, c, c], w=.5); ax.set_ylabel('Kalp atışı (dakikada)'); ax.set_ylim(0, 122); izgara(ax)
@gor(11, 7, 3.2)
def astro(f, ax, c, a):
    x = [0, 2, 4, 6]; cizgi(ax, x, [100, 97, 94, 91], c, label='Uyluk kemiği yoğunluğu'); ax.plot(x, [100, 92, 85, 80], '--s', color='#D98200', lw=2.2, label='Baldır kası hacmi'); [ax.annotate(str(v), (p, v), (0, -16), textcoords='offset points', ha='center', fontsize=10, weight='bold', color='#9A5C00') for p, v in zip(x, (100, 92, 85, 80)) if p]
    ax.set_ylim(70, 112); ax.set_xticks(x); ax.set_xlabel('Uzayda geçen süre (ay)'); ax.set_ylabel('Değer (uçuş öncesi = 100)'); izgara(ax); ax.legend(frameon=False, loc='upper right', ncol=2)
@gor(11, 9, 3.6)
def sinirsema(f, ax, c, a):
    bos(ax, 20, 8); g = '#FFE08A'
    for q in ((10, 7.3, 'Sinir sistemi', 4.4, c, 'white'), (4.4, 5.3, 'Merkezî sinir sistemi', 5.4, a, Y), (14.2, 5.3, 'Çevresel sinir sistemi', 5.6, a, Y), (2.4, 3.3, 'Beyin', 2.8, 'white', Y), (6.4, 3.3, 'K', 2.8, g, Y), (11.4, 3.3, 'L', 2.8, g, Y), (16.9, 3.3, 'M', 2.8, g, Y), (14.7, 1, 'Sempatik\nsinirler', 3.2, 'white', Y), (18.5, 1, 'N', 2.4, g, Y)): kutu_(ax, q[0], q[1], q[2], q[3], 1.05 if '\n' not in q[2] else 1.3, q[4], c, q[5])
    for p in (((9, 6.75), (5, 5.87)), ((11, 6.75), (13.6, 5.87)), ((3.8, 4.75), (2.7, 3.87)), ((5, 4.75), (6.1, 3.87)), ((13.6, 4.75), (11.8, 3.87)), ((14.9, 4.75), (16.5, 3.87)), ((16.4, 2.75), (15.1, 1.7)), ((17.4, 2.75), (18.3, 1.57))): ok_(ax, *p)
@gor(11, 8.2, 2.4)
def tepki(f, ax, c, a):
    ad = ['Işığın rengine göre\nfarklı düğmeye basma', 'Işık yanınca\ndüğmeye basma', 'Diz kapağı\nrefleksi']; v = [420, 230, 40]; b = ax.barh(ad, v, color=[a, a, c], height=.6, edgecolor='#444', lw=.6); [ax.text(k + 5, i, str(k), va='center', weight='bold') for i, k in enumerate(v)]; ax.set_xlabel('Süre (milisaniye)'); ax.set_xlim(0, 480); ax.grid(axis='x', color='#ddd'); ax.set_axisbelow(True)
@gor(11, 6.6, 3)
def alci(f, ax, c, a): cubuk(ax, ['Alçıdan önce', 'Alçı çıkarıldığında\n(6. hafta)', 'Egzersizden sonra\n(14. hafta)'], [48, 43, 47], [a, c, a], w=.5); ax.set_ylabel('Uyluk çevresi (cm)'); ax.set_ylim(0, 56); izgara(ax)
