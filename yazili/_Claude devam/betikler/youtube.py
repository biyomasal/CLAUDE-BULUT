"""YouTube başlık, açıklama, etiket ve kapak görseli.  betikler klasöründe: python youtube.py <sınıf> <YAZILI klasörü> <çıktı klasörü>"""
import sys, os
S, KOKU, CIKTI = sys.argv[1:4]; sys.argv = ['video.py', S, KOKU, 'yok.mp4']; sys.path.insert(0, os.getcwd())
import video as v
KONU = {'9': '''Penisilin ve ölüm oranları grafiği|mRNA aşıları, birey ve toplum sağlığı|Hücre teorisi|DNA parmak izi|CRISPR-Cas9 teknolojisi|Yaprak sararması ve bilimsel bilginin özellikleri|Bilimsel yöntemle ilgili iddialar|Meyve sinekleri ve gözlem|Ülser araştırması ve bilimin doğası|Ülser araştırması, hipotez ve değişkenler|Ayçiçeği fidesi ve canlıların ortak özellikleri|Bakteriyofaj ve bakteri grafiği|Tavşan ve havuç, uyarılara tepki|K etkeni canlı mı, cansız mı?|Palyaço balığı, penguen ve denizanası|Virüslerin canlılardan ve cansızlardan farkı|Canlıların 5 ortak özelliği|Kan şekeri ve homeostazi|Adaptasyon, büyüme ve boşaltım|Organizasyon basamakları|Ototrof beslenme|Ördeklerde beslenme ve adaptasyon|Su yüzeyinde yürüyen böcekler, yüzey gerilimi|Göller neden dipten donmaz?|Magnezyum ve demirin önemi|Kan tahlilinde mineral eksikliği|Suyun öz ısısı|Kurutulan sebzeler neden bozulmaz?''',
'10': '''ATP neden gerekli? Maya deneyi|Karbondioksit ve fotosentez, değişkenler|Kabarcık sayısı neden artar?|Işık şiddeti deneyi, değişkenler|Karanlıkta ve mor ışıkta fotosentez|Yeşil ve kırmızı ışıkta fotosentez|Fare ve bitki deneyi|Memelilerde sindirim yapısı ölçütleri|Bozayı, kurt ve kızıl geyik|Sindirim sistemini sınıflandırma ölçütü|Etçil, geviş getiren ve kuş|Kaplan ve ineğin sindirim yapısı|Emilim azalırsa ne olur?|Sindirim, emilim ve taşıma|Sindirim süreçleri ve enerji eldesi|Amino asitlerin solunuma katılması|Besin gruplarından enerji eldesi, benzerlik ve fark|Fermantasyon deneyi tasarlama|Balon deneyi, iki fermantasyon çeşidi|Hamurun kabarması|Kireç suyu neden bulanır?|Yoğurt yapımı ve tepkimesi|Turşu yapımı''',
'11': '''Etilen ve giberellinin meyveye etkisi|Bitkisel hormonlar|Tropizma ve nasti|Koleoptil deneyi tasarlama|Oksin dağılımı ve yönelme|Gül reçeli ve duyu reseptörleri|Reseptörleri sınıflandırma|İşitme olayının sırası|Hayvanlarda sinir sistemi düzeyleri|Hayvanların sinir sistemlerini karşılaştırma|Nöron çeşitleri ve görevleri|Somatik ve otonom sinir sistemi|Beynin bölümleri ve görevleri|Basketbol atışında beynin görevleri|Miyelin kılıf ve impuls hızı|Refleks yayının yapıları|Refleksin oluş sırası|Refleks merkezleri|Kemik, kas ve eklem ilişkisi|Kıkırdak ve kas sakatlıkları|Kalecinin antrenmanı, tendon ve eklem|Eklem çeşitleri|Antagonist kaslar|Kalp kası, çizgili kas ve düz kas'''}[S].split('|')
ANAHTAR = {'9': 'canlıların ortak özellikleri,bilimin doğası,suyun özellikleri,mineraller,virüsler,inorganik moleküller', '10': 'fotosentez,fermantasyon,sindirim sistemi,atp,emilim,besinlerden enerji eldesi', '11': 'sinir sistemi,duyu organları,refleks,bitkisel hormonlar,iskelet kas sistemi,tropizma nasti'}[S]
HT = {'9': '#9sınıf', '10': '#10sınıf', '11': '#11sınıf'}[S]
L = v.sahneler(); n = len(KONU); assert n == sum(q['tip'] == 'soru' for q in v.I.SORULAR), n
def dk(t): t = int(t + .999); return f'{t // 60:02d}:{t % 60:02d}'
z = 0; bol = [(0, 'Giriş, sınavda ne çıkacak?')]; bek = None; no = 0; kontrol = []
for s in L:
    if isinstance(s, (v.Kisim, v.Soru)) and bek is None: bek = z
    if isinstance(s, v.Soru) and not s.oku: no += 1; bol.append((bek, f'Soru {no}: {KONU[no - 1]}')); bek = None; kontrol.append((no, s.q['kod'], KONU[no - 1], s.q['kok'][:1], ' '.join(m for c in s.q['cevap'] for m in c[1])[:70]))
    if isinstance(s, v.Kartlar) and not s.no: bol.append((z, 'Sınavdan önce 60 saniye, kısa tekrar'))
    z += round(s.sure * v.FPS) / v.FPS
assert all(b[0] - a[0] >= 10 for a, b in zip(bol, bol[1:])) and z - bol[-1][0] >= 10, 'bölüm 10 sn altında'
TAM = {'10.1.6': 'İnsanda enerji eldesi için sindirim, emilim ve taşıma süreçlerinin gerekliliği ile ilgili bilimsel çıkarım yapabilme', '11.1.4': 'Bitkilerde yönelme hareketlerini gözlemleyebileceği deney yapabilme', '11.1.5': 'Duyu reseptörlerini ve duyu reseptörlerinin bulunduğu duyu organlarını sınıflandırabilme', '11.1.6': 'Hayvanlardaki sinir sistemi farklılıkları ile ilgili analojik akıl yürütebilme', '11.1.9': 'Harekete dayalı tepkinin oluşmasında iskelet, kas ve eklemlerin eş güdümlü çalışmasıyla ilgili eleştirel düşünebilme'}   # videoda kısaltılan adların programdaki tam hâli
kod = [(c[0], TAM.get(c[0], c[1])) for c in v.I.CIKTI]; no = 0
BAS = f'MEB ÖRNEK YAZILI SORULARI | {n} MEB Örnek Sorusu | {S}. Sınıf 1. Dönem 2. Yazılı'
YED = [f'MEB ÖRNEK YAZILI SORULARI | {n} MEB Örnek Sorusu | {S}. Sınıf Biyoloji 1. Dönem 2. Yazılı', f'{S}. Sınıf Biyoloji 1. Dönem 2. Yazılı Soruları ve Cevapları | MEB Örnek Soruları 2026-2027', f'MEB’in {n} Örnek Sorusuyla {S}. Sınıf Biyoloji 2. Yazılıya Hazırlık']
AC = f'''{S}. sınıf biyoloji 1. dönem 2. yazılıya MEB’in yayımladığı {n} örnek soruyla hazırlanıyoruz. Bu yılın (2026-2027) örnek soruları ile geçmiş yılların bu sınava uyan soruları tek videoda.

Nasıl çalışmalı?
1. Soruyu oku.
2. Süre başlayınca videoyu durdur, cevabını deftere yaz.
3. Cevabını ekrandakiyle karşılaştır, eksiğini tamamla.

ÖĞRENME ÇIKTILARI
''' + '\n'.join(f'• {a} {b}' for a, b in kod) + '\n\nBÖLÜMLER (istediğin soruya tıkla)\n' + '\n'.join(f'{dk(t)} {a}' for t, a in bol) + f'''

CEVAPLAR HAKKINDA
“MEB çözümüne uygun” yazan cevaplar MEB’in 2026-2027 çözümlerinden kısaltıldı. “Önerilen cevap” yazanlar örnek cevaptır, farklı doğru ifadeler de olabilir.

Sorular: Millî Eğitim Bakanlığı örnek yazılı soruları. Bu video MEB’in resmî yayını değildir.

Zorlandığın sorunun numarasını yorumlara yaz. Yazılıda başarılar!

#biyoloji {HT} #yazılıyahazırlık'''
ET = f'{S}. sınıf biyoloji,{S}. sınıf biyoloji 1. dönem 2. yazılı,{S}. sınıf biyoloji 2. yazılı soruları,{S}. sınıf biyoloji yazılıya hazırlık,{S}. sınıf biyoloji genel tekrar,biyoloji 1. dönem 2. yazılı,meb örnek sorular,meb yazılı soruları,ortak yazılı sınav,açık uçlu sorular,2026-2027 biyoloji,maarif modeli biyoloji,{ANAHTAR}'
e = sum(len(x) + (2 if ' ' in x else 0) + 1 for x in ET.split(','))
assert all(len(x) <= 100 for x in [BAS] + YED) and len(AC) <= 5000 and e <= 500 and '<' not in AC and '>' not in AC, (len(BAS), len(AC), e)
YORUM = f'Kaç soruyu videoyu durdurup kendin çözebildin? {n} üzerinden sonucunu ve en çok zorlandığın sorunun numarasını yaz.'
open(f'{CIKTI}/Biyoloji {S} - YouTube bilgileri.txt', 'w', encoding='utf-8-sig').write(f'BAŞLIK\n{BAS}\n\nYEDEK BAŞLIKLAR\n' + '\n'.join(YED) + f'\n\n==================== AÇIKLAMA ====================\n{AC}\n\n==================== ETİKETLER ====================\n{ET}\n\n==================== SABİT YORUM ====================\n{YORUM}\n')
if '--liste' in os.environ.get('YT', ''): [print(*k, sep=' | ') for k in kontrol]
print(S, 'süre', dk(z), 'başlık', len(BAS), 'açıklama', len(AC), 'etiket', e, 'bölüm', len(bol))
# kapak görseli
from PIL import Image, ImageDraw
b = v.zemin('koyu').copy(); d = ImageDraw.Draw(b); d.ellipse((1160, 130, 1900, 870), fill=v.ACIK); v.yapis(b, v.maskot(560, 'mutlu', 1.), 1545, 500, 1, 4)
v.sol(b, v.yazi(f'{S}. SINIF', 215, v.SARI, kal=800, ar=1), 80, 30); v.sol(b, v.yazi('BİYOLOJİ', 190, v.BEYAZ, kal=800, ar=1), 80, 265)
k = v.etiket('1. DÖNEM 2. YAZILI', 98, v.ANA, v.BEYAZ, 48); v.sol(b, k, 56, 500); k = v.etiket(f'{n} MEB SORUSU', 128, v.SARI, v.DK, 54); v.sol(b, k, 56, 735)
b.resize((1280, 720), Image.LANCZOS).save(f'{CIKTI}/Biyoloji {S} - YouTube kapak.png', optimize=True)
