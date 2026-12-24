"""Soru yazım yardımcıları"""
def S(kod, govde, parca): return dict(kod=kod, govde=govde, parca=parca)
def P(puan, kok, alan, tam, ornek, kismi): return dict(puan=puan, kok=kok, alan=alan, tam=tam, ornek=ornek, kismi=kismi)
def M(*m): return ('madde', m)
def T(satir, en, bos=0): return ('tablo', satir, en, bos)
def R(ad, en, alt): return ('resim', ad, en, alt)
def N(t): return ('not', t)

def denetle(senaryo, cikti, dagilim):
    for n, L in senaryo.items():
        assert tuple(sum(q['kod'] == k for q in L) for k in cikti) == dagilim[n], ('dağılım', n, [q['kod'] for q in L])
        t = sum(p['puan'] for q in L for p in q['parca']); assert t == 100, ('puan', n, t, [[p['puan'] for p in q['parca']] for q in L])
    return {n: len(L) for n, L in senaryo.items()}
