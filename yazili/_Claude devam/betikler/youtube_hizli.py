"""Hızlı Shorts YouTube metinleri.  python youtube_hizli.py <çıktı klasörü>   (<çıktı>/<sınıf>_<senaryo>/ içine yazar)"""
import sys, os
from shorts_sorular import METIN
KONU = {(9,1): ['bilimin doğası', 'virüsler', 'canlıların ortak özellikleri', 'suyun özellikleri', 'mineraller'], (9,2): ['bilimsel yöntem', 'ototrof beslenme', 'homeostazi', 'mineraller'], (9,3): ['hücre teorisi', 'gözlem ve çıkarım', 'suyun özellikleri', 'kohezyon ve adezyon'], (9,4): ['dna parmak izi', 'adaptasyon', 'organizasyon basamakları', 'mineraller'],
 (10,1): ['fotosentez', 'sindirim sistemi', 'oksijenli solunum', 'fermantasyon'], (10,2): ['atp', 'ışık şiddeti ve fotosentez', 'etçil ve otçul sindirimi', 'laktik asit fermantasyonu'], (10,3): ['ışık rengi ve fotosentez', 'hücre dışı sindirim', 'fermantasyon', 'emilim'],
 (11,1): ['duyu reseptörleri', 'sinir sistemi', 'refleks', 'eklemler'], (11,2): ['bitkisel hormonlar', 'tropizma ve nasti', 'nöron', 'antagonist kaslar'], (11,3): ['bitkisel hormonlar', 'kulak', 'eklem çeşitleri', 'sinir sistemi'], (11,4): ['kalp kası', 'beyincik', 'somatik ve otonom sinir sistemi', 'refleks'], (11,5): ['absisik asit', 'duyu reseptörleri', 'sinir sistemi', 'kas ve eklem']}
TOP = {9: 28, 10: 23, 11: 24}; YIL = {'26': '2026-2027', '24': '2024-2025', '23': '2023-2024'}
for (S, N), L in METIN.items():
    n = int(L[-1][0].split('.')[0]); ky = [m[4] for m in L]; meb = 'Ö' not in ky; oz = set(ky) == {'Ö'}
    ne = 'MEB örnek soruları' if meb else 'MEB örnek sorularına benzer özgün sorular' if oz else 'MEB örnek soruları ve MEB’e benzer özgün sorular'
    BAS = f'{n} soru 60 saniye | {S}. Sınıf Biyoloji 1. Dönem 2. Yazılı | Senaryo {N} #shorts'
    YED = [f'{S}. Sınıf Biyoloji 2. Yazılı | 60 Saniyede Tekrar | Senaryo {N} #shorts', f'{S}. Sınıf Biyoloji 2. Yazılı Hızlı Tekrar | Kaçını bileceksin? | Senaryo {N}']
    lst = '\n'.join(f'{m[0]}. {m[2]}' for m in L); k = ', '.join(KONU[S, N])
    if oz: d = 'Sorular MEB örnek sorularına benzer, özgün hazırlanmıştır. MEB yayını değildir.'
    else: y = ' ve '.join(YIL[a] for a in ('26', '24', '23') if a in ky); d = f'MEB örnek soruları ({y}) kısaltılarak kullanılmıştır.' + ('' if meb else ' “Özgün soru” yazan kartlar MEB sorularına benzer, kendi sorularımızdır.') + ' Video MEB yayını değildir.'
    UZ = f'MEB ÖRNEK SORULARINA BENZER YAZILI | Senaryo {N} | {S}. Sınıf Biyoloji 1. Dönem 2. Yazılı' if oz else f'MEB ÖRNEK YAZILI SORULARI | {TOP[S]} MEB Örnek Sorusu | {S}. Sınıf 1. Dönem 2. Yazılı'
    AC = f'{S}. sınıf biyoloji 1. dönem 2. yazılıya 60 saniyede hızlı tekrar. {ne[0].upper() + ne[1:]}: önce soru, hemen ardından kısa cevabı.\n\nKonular: {k}\n\nSorular\n{lst}\n\nCevaplar hızlı tekrar için kısaltılmıştır. Yazılıda gerekçesiyle yazın. Ayrıntılı çözümler kanalda.\n\n{d}\n\nWeb: biyolojirehberi.com\nYouTube: @BiyoRehber\nInstagram: @biyolojininrehberi\n\n#shorts #biyoloji #{S}sınıf'
    TA = [f'{S}. sınıf biyoloji', f'{S}. sınıf biyoloji 2. yazılı', f'{S}. sınıf biyoloji 1. dönem 2. yazılı', 'biyoloji yazılıya hazırlık', 'biyoloji hızlı tekrar'] + ([] if oz else ['meb örnek soruları']) + ['açık uçlu sorular', '2026-2027 biyoloji', 'biyoloji rehberi'] + KONU[S, N]
    e = sum(len(x) + (2 if ' ' in x else 0) + 1 for x in TA); assert len(BAS) <= 100 and all(len(b) <= 100 for b in YED) and e <= 500 and len(set(TA)) == len(TA) and len(AC) < 5000 and '<' not in AC, (S, N)
    o = f'{sys.argv[1]}/{S}_{N}'; os.makedirs(o, exist_ok=True)
    open(f'{o}/Biyoloji {S} - Shorts Senaryo {N} (hızlı tekrar) - YouTube metni.txt', 'w', encoding='utf-8-sig').write(f'BAŞLIK\n{BAS}\n\nYEDEK BAŞLIKLAR\n' + '\n'.join(YED) + f'\n\n==================== AÇIKLAMA ====================\n{AC}\n\n==================== ETİKETLER ====================\n{",".join(TA)}\n\n==================== SABİT YORUM ====================\nKaç doğru yaptın? En zorlandığın sorunun numarasını yaz, birlikte çözelim.\n\n==================== İLGİLİ VİDEO ====================\nYouTube Studio’da bu Shorts’un “İlgili video” alanından şunu seç:\n{UZ}\n')
    print(S, N, len(BAS), e, BAS)
