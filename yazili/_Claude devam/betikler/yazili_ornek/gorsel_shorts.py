"""Shorts için aynı grafikler, daha küçük tuvalde (telefonda yazılar büyük görünsün).  python gorsel_shorts.py -> gorsel_shorts/*.png"""
from gorsel import *
os.makedirs('gorsel_shorts', exist_ok=True); plt.rcParams['font.size'] = 11.5
for ad, b in dict(kiyi=(4.9, 2.5), guatr=(4.9, 2.4), sicaklik=(4.9, 2.6), laktoz=(5, 2.9), yogurt=(5, 2.6), ikinokta=(4.9, 2.5), tepki=(4.6, 2.6), atas=(5.3, 2), zar=(4.6, 2.3)).items():
    fn, s, _, _ = HEPSI[ad]; f, ax = plt.subplots(figsize=b); fn(f, ax, K[s], A[s]); ax.set_ylim(0, 50) if ad == 'kiyi' else None; [e.set_major_formatter(FuncFormatter(lambda v, _: tr(v))) for e in (ax.xaxis, ax.yaxis) if isinstance(e.get_major_formatter(), ScalarFormatter)]; f.savefig(f'gorsel_shorts/{ad}.png', dpi=260, bbox_inches='tight', pad_inches=.05); plt.close(f)
