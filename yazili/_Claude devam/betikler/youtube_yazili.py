"""Kendi yazılı örneklerimizin YouTube başlığı, açıklaması, etiketleri ve kapağı.  python youtube_yazili.py <sınıf> <senaryo> <çıktı klasörü>"""
import sys, os
S, N, CIK = sys.argv[1:4]; sys.argv = ['video.py', S, N, 'yok.mp4']
import video_yazili as y
v = y.v
KONU = {
'9_1': 'Çocuk felci aşısı|Akvaryum balıkları, bilimin doğası ve değişkenler|Köydeki gözlemler, canlıların ortak özellikleri|Kıyı ve iç kesimde sıcaklık|Üç kişi ve inorganik maddeler|Karanfil deneyi, suyun yükselmesi',
'9_2': 'El yıkama ve bilimsel araştırma|Sınıflandırma ile ilgili iddialar|Tütün mozaik virüsü|Ototrof ve heterotrof canlılar|Koşuda vücut sıcaklığı|Buzun yoğunluğu ve göller|Kalsiyum ve potasyum',
'9_3': 'Mikroskobun gelişimi|Karıncalar, gözlem ve çıkarım|Kutup tilkisi ve çöl tilkisi|Organizasyon basamakları|Suyun çözücü özelliği|Ataş deneyi, yüzey gerilimi|Kan tahlilinde mineral eksikliği',
'9_4': 'Pasteur ve pastörizasyon|Jane Goodall ve bilimin doğası|Sinekkapan bitkisi|Çilekte üreme|Büyüyen her şey canlı mıdır?|Su ve zeytinyağı, öz ısı|İyot ve guatr',
'10_1': 'Elodea deneyi, sıcaklık ve fotosentez|Dört canlıda sindirim|Yağların sindirimi|Nişastalı öğünden sonra|Bozayı ve depo yağ|Besinlerin solunuma katılması',
'10_2': 'Ateş böceği ve ATP|Sindirimin gerçekleştiği yer|Üç memelinin beslenme biçimi|Laktozun sindirimi|Amino asitlerin solunuma katılması|Mayalar ve balon deneyi',
'10_3': 'Engelmann deneyi|Güvercin ve şahin|Hücre içi ve hücre dışı sindirim|Protein sindirimi|İnce bağırsakta emilim yüzeyi|Besin gruplarından enerji|Yoğurt yapımı',
'11_1': 'Tropizma ve nasti|Çubuk ve koni reseptörleri|Hidra ve insanın sinir sistemi|Sözlü sınav heyecanı|Diz kapağı refleksi|Baldır ve kaval kasları|Kemik erimesi ile ilgili iddialar',
'11_2': 'Koleoptil deneyi ve oksin|Kulağın bölümleri|Planaryanın sinir sistemi|Uç beynin gelişimi|Beyin zarları|Göz bebeği refleksi|Eklem kıkırdağı ve eklem sıvısı|Kemikte mineral ve protein',
'11_3': 'Laleyle iki gözlem|Dokunma duyusu|Karıncanın sinir sistemi|Omurilik kökleri|Koşu ve beyin bölümleri|Uzayda kemik ve kas kaybı',
'11_4': 'Tat ve koku|Çekirgenin sinir sistemi|Beyin bölümlerinin görevleri|Sinir sisteminin bölümleri|Refleks süresi|Eklem çeşitleri|Kas krampı',
'11_5': 'Absisik asit ve stomalar|Reseptörlerle ilgili sorunlar|Ağ benzetmesi ve sinir sistemleri|Beyin damarı tıkanıklığı|Somatik ve otonom sinir sistemi|Kaşık ve yutkunma|Alçıdan sonra kaslar|Romatoid artrit'}[f'{S}_{N}'].split('|')
ANAHTAR = {'9': 'canlıların ortak özellikleri,bilimin doğası,suyun özellikleri,mineraller,inorganik moleküller', '10': 'fotosentez,fermantasyon,sindirim sistemi,atp,besinlerden enerji eldesi', '11': 'sinir sistemi,duyu organları,refleks,bitkisel hormonlar,eklem ve kaslar'}[S]
L = y.sahneler(); n = len(y.SOR); assert len(KONU) == n
dk = lambda t: f'{int(t + .999) // 60:02d}:{int(t + .999) % 60:02d}'; z = 0; bol = [(0, 'Giriş')]
for s in L:
    if isinstance(s, y.YSoru) and s.j == 0: bol.append((z, f'Soru {s.i + 1}: {KONU[s.i]}'))
    z += round(s.sure * v.FPS) / v.FPS
assert all(b[0] - a[0] >= 10 for a, b in zip(bol, bol[1:]))
BAS = f'MEB ÖRNEK SORULARINA BENZER YAZILI | Senaryo {N} | {S}. Sınıf Biyoloji 1. Dönem 2. Yazılı'
YED = [f'{S}. Sınıf Biyoloji 1. Dönem 2. Yazılı Örneği | Senaryo {N} | Çözümlü', f'{S}. Sınıf Biyoloji 2. Yazılıya Hazırlık | Senaryo {N} | {n} Açık Uçlu Soru']
kod = list(dict.fromkeys(q['kod'] for q in y.SOR))
AC = f'''{S}. sınıf biyoloji 1. dönem 2. yazılı örneği, Senaryo {N}. {n} açık uçlu soru, 100 puan, örnek çözüm ve puanlama.

Bu sorular MEB’in örnek soruları değildir. MEB örnek sorularına benzer biçimde hazırlanmış özgün sorulardır. Soru sayıları MEB’in Senaryo {N} dağılımına uygundur.

Nasıl çalışmalı?
1. Soruyu oku.
2. Süre başlayınca videoyu durdur, cevabını yaz.
3. Örnek çözümle karşılaştır, puanını ver.

ÖĞRENME ÇIKTILARI
''' + '\n'.join(f'• {k} {y.Q.CIKTI[k][0]}' for k in kod) + '\n\nBÖLÜMLER (istediğin soruya tıkla)\n' + '\n'.join(f'{dk(t)} {a}' for t, a in bol) + f'''

Web: https://biyolojirehberi.com
YouTube: https://www.youtube.com/@BiyoRehber
Instagram: https://www.instagram.com/biyolojininrehberi/

100 üzerinden kaç puan aldığını yorumlara yaz. Yazılıda başarılar!

#biyoloji #{S}sınıf #yazılıyahazırlık'''
ET = f'{S}. sınıf biyoloji,{S}. sınıf biyoloji 1. dönem 2. yazılı,{S}. sınıf biyoloji 2. yazılı soruları,{S}. sınıf biyoloji yazılıya hazırlık,{S}. sınıf biyoloji senaryo {N},biyoloji yazılı örneği,senaryo {N},açık uçlu sorular,ortak yazılı sınav,2026-2027 biyoloji,maarif modeli biyoloji,biyoloji rehberi,{ANAHTAR}'
e = sum(len(x) + (2 if ' ' in x else 0) + 1 for x in ET.split(',')); assert all(len(x) <= 100 for x in [BAS] + YED) and len(AC) <= 5000 and e <= 500, (len(BAS), len(AC), e)
ad = f'{CIK}/Biyoloji {S} - Senaryo {N} - YouTube'
open(ad + ' bilgileri.txt', 'w', encoding='utf-8-sig').write(f'BAŞLIK\n{BAS}\n\nYEDEK BAŞLIKLAR\n' + '\n'.join(YED) + f'\n\n==================== AÇIKLAMA ====================\n{AC}\n\n==================== ETİKETLER ====================\n{ET}\n\n==================== SABİT YORUM ====================\n100 üzerinden kaç puan aldın? En çok zorlandığın sorunun numarasını yaz.\n')
from PIL import Image, ImageDraw
b = v.zemin('koyu').copy(); d = ImageDraw.Draw(b); d.ellipse((1190, 110, 1890, 810), fill=v.ACIK); v.yapis(b, v.maskot(520, 'mutlu', 1.), 1550, 460, 1, 4)
v.sol(b, v.yazi(f'{S}. SINIF BİYOLOJİ', 128, v.BEYAZ, kal=800, ar=1), 80, 40); v.sol(b, v.yazi(f'SENARYO {N}', 205, v.SARI, kal=800, ar=1), 80, 190)
v.sol(b, v.etiket('1. DÖNEM 2. YAZILI', 92, v.ANA, v.BEYAZ, 46), 56, 480)
k = v.kutu(1800, 270, 60, v.SARI).copy(); v.sol(b, k, 36, 700); v.yapis(b, v.yazi('MEB SORULARINA BENZER', 132, v.DK, kal=800, ar=1), 960, 822); v.yapis(b, v.yazi('Özgün yazılı örneği, MEB yayını değildir', 60, v.DK, kal=650), 960, 930)
b.resize((1280, 720), Image.LANCZOS).save(ad + ' kapak.png', optimize=True); print(S, N, len(BAS), e, dk(z), len(bol))
