"""10. sınıf, 1. dönem 2. yazılı. Biçim için icerik9.py'ye bak. Bazı sorular 11 ve 12. sınıf PDF'lerinden: pdf'nin 5. ögesi kaynak sınıf."""
from icerik9 import S, O, A, B, C, KURAL
from ortak import birles, ek
SINIF, MASKOT, AD = 10, 'pil', '10. Sınıf Biyoloji'
RENK = dict(dk1='10261E', lt1='FFFFFF', dk2='0F4A38', lt2='E9F6EF', accent1='147A55', accent2='FFB52E', accent3='8ADB5A', accent4='5A7268', accent5='E8553D', accent6='2A8FA8', hlink='147A55', folHlink='5A7268')
CIKTI = [
    ('10.1.1', 'Canlıların yaşamına devam edebilmesi için enerjinin gerekliliğini sorgulayabilme', [0, 1, 0]),
    ('10.1.3', 'Fotosentezde kullanılan ve üretilen maddelerle ilgili deney yapabilme', [1, 0, 1]),
    ('10.1.5', 'Canlılarda sindirim çeşitlerini ve yapılarını sınıflandırabilme', [1, 2, 2]),
    ('10.1.6', 'İnsanda sindirim, emilim ve taşımanın gerekliliği ile ilgili bilimsel çıkarım yapabilme', [2, 1, 2]),
    ('10.1.8', 'Farklı besin gruplarından enerji eldesi süreçlerini karşılaştırabilme', [2, 1, 1]),
    ('10.1.9', 'Fermantasyon ile ilgili deney yapabilme', [0, 1, 1])]
SENARYO_NOT = '10.1.5, 10.1.6 ve 10.1.8 her senaryoda var. En çok soru 10.1.5 ve 10.1.6’dan geliyor.'
ALT = '1. dönem 2. yazılıya hazırlık\nMEB’in yayımladığı 29 örnek soru, 2 ek soru\n6 öğrenme çıktısı'
TEKRAR = [('10.1.1', 'ATP yoksa bölünme, aktif taşıma ve sentez durur.'), ('10.1.3', 'Kabarcık oksijendir, kaynağı sudur.'),
          ('10.1.5', 'Otçul: uzun bağırsak. Etçil: kısa bağırsak.'), ('10.1.6', 'Safra yağları küçük damlalara ayırır, enzim değildir.'),
          ('10.1.8', 'Yağ asidi solunuma asetil-CoA’dan katılır.'), ('10.1.9', 'Hamurda CO₂ çıkar, yoğurtta çıkmaz.')]
KAPANIS = ('Tüm soruları tamamladın!', 'Zorlandığın soruları işaretle,\nyarın yalnızca onlara dön.\nSınavda başarılar!')
s1, s2, s3 = (C, 1, 1, 1), (C, 1, 1, 2), (C, 1, 1, 3)
kart = (s3, (62, 102, 485, 343), (109, 4), .8)          # bilgi kartı, küçültülmüş
abes = (B, 1, 2, 4, 11)

def ek1(k):
    k.yaz(20, 22, 'Oksijenli solunumda glikoz, gliserol, yağ asidi ve amino asit tepkimelere farklı'); k.yaz(20, 37, 'basamaklardan katılır.')
    k.yaz(20, 60, 'Bu moleküllerin oksijenli solunuma hangi basamaktan katıldığını tabloya yazınız.', b=True)
    k.kutu(20, 74, 480, 96, dolgu=(.86, .94, .89)); k.yaz(75, 89, 'Molekül', b=True, orta=True); k.yaz(305, 89, 'Solunuma katıldığı basamak', b=True, orta=True)
    for i, a in enumerate(('Glikoz', 'Gliserol', 'Yağ asidi', 'Amino asit')): y = 96 + i * 40; k.kutu(20, y, 130, y + 40); k.kutu(130, y, 480, y + 40); k.yaz(30, y + 24, a)
    k.yaz(20, 280, 'Bu moleküllerden hangisinin parçalanmasında amonyak oluşur?', b=True)
def ek2(k):
    k.yaz(20, 22, '1 gram besinin oksijenli solunumuyla elde edilen yaklaşık enerji grafikte verilmiştir.')
    k.pg.draw_line((90, 34), (90, 132), color=(.2, .2, .2)); k.pg.draw_line((90, 132), (410, 132), color=(.2, .2, .2)); k.yaz(20, 80, 'Enerji (kcal)', 9)
    for i, (a, v, c) in enumerate((('Karbonhidrat', 4, (.55, .65, .6)), ('Protein', 4, (.55, .65, .6)), ('Yağ', 9, (.08, .48, .33)))):
        x = 125 + i * 100; k.kutu(x, 132 - v * 9.2, x + 60, 132, dolgu=c, renk=c); k.yaz(x + 30, 128 - v * 9.2, str(v), 11, True, True); k.yaz(x + 30, 146, a, 10, orta=True)
    k.yaz(20, 170, 'Yağların daha çok enerji vermesinin ve hücrenin yine de önce karbonhidratı', b=True); k.yaz(20, 185, 'kullanmasının nedenini açıklayınız.', b=True)

SORULAR = [
 O('10.1.1', '', s1, 1, (30, 94, 526, 420), ['ATP üretimi engellenen bir', 'sağlıklı maya hücreleri ve ATP üretimini'], 'Sonraki soru bu deneyden. İki kabın farkını bul!'),
 S('10.1.1', '', s1, 1, (30, 430, 526, 738), ['çoğalma görülmüştür', 'çoğalma gözlenmemiştir'], ['yaşamsal önemini'], 'Yalnızca deneyi ya da yalnızca ATP’yi anlatmak kısmi puandır!',
   [((58, 634, 455, 102), ['Hücreler yaşamsal faaliyetleri için sürekli *ATP* kullanır. ATP üretimi durunca hücreler *bölünemez* (2. kapta çoğalma yok), *aktif taşıma* ve *sentez* yapamaz.', '*Sonuç:* Hücre ölür. Enerji canlılık için zorunludur.'], 15)],
   'Deney bulgusunu ATP’nin önemine bağla: “Çoğalma olmadı, çünkü ATP yok.”', True),
 O('10.1.3', '', s2, 2, (30, 42, 526, 396), ['karanlık ortamda 10 dakika bekletildiğinde gaz kabarcığı oluşmadığı', 'diğer koşulların sabit tutulduğu'], 'Sonraki iki soru bu deneyden. Neyin değiştiğine dikkat et!'),
 S('10.1.3', '', s2, '2.1', (30, 316, 526, 612), [], ['deneyin amacını, bağımlı ve bağımsız değişkenlerini'], 'Neyi değiştirdiler, neyi saydılar?',
   [((78, 449, 435, 44), ['*Işık şiddetinin fotosentez hızına etkisini* araştırmak'], 15), ((78, 510, 435, 44), ['Bitkinin belirtilen sürede oluşturduğu *gaz kabarcığı sayısı*'], 15), ((78, 571, 435, 40), ['Işık kaynağının *bitkiye uzaklığı* (ışık şiddeti)'], 15)],
   'Değiştirdiğin bağımsız, saydığın bağımlıdır. Yerlerini karıştırma.', True),
 S('10.1.3', '', birles(C, 10, 540, 330, (s2, (40, 144, 520, 312), (70, 2), .85), (s2, (30, 612, 526, 648), (30, 150), 1)), '2.2', (30, 0, 526, 320), [], ['gaz kabarcığı oluşmazken', 'görülmesinin nedenini açıklayınız'], 'Kabarcığın içindeki gazın adını yaz!',
   [((78, 192, 435, 124), ['*Karanlıkta* ışık olmadığı için fotosentez gerçekleşmez, kabarcık oluşmaz.', '*Mor ışık*, klorofilin en iyi soğurduğu ışıktır. Fotosentez hızlanır.', 'Kabarcıklar, fotosentezde üretilen *oksijen* gazıdır.'], 15)],
   '“Gaz çıkar” deme, gazın adını yaz: oksijen.', True),
 S('10.1.3', '', (A, 2, 1, 6, 12), 3, (48, 158, 552, 498), ['ışık rengi bakımından farklı iki deney düzeneği'], ['fotosentez bağlamında açıklayınız'], 'Klorofil hangi rengi az soğurur?',
   [((72, 412, 470, 84), ['Klorofil *yeşil ışığın çoğunu yansıtır*, kırmızı ışığı ise *çok soğurur.*', 'Bu yüzden kırmızı ışıkta fotosentez hızlanır, daha çok *oksijen* oluşur ve kabarcık sayısı artar.'], 15)],
   'Zinciri kur: soğurulma arttı, fotosentez hızlandı, oksijen arttı.', sen=1),
 S('10.1.3', '', (A, 2, 1, 8, 12), 8, (48, 458, 552, 775), [], ['yönünde hareket eden gazların', 'Bu gazların nasıl oluştuklarını açıklayınız'], 'Gazın adı VE nasıl oluştuğu isteniyor!',
   [((72, 632, 470, 138), ['*1. Oksijen (O₂):* Bitkinin fotosentezinde suyun parçalanmasıyla oluşur, fareye gider.', '*2. Karbondioksit (CO₂):* Farenin oksijenli solunumunda besinin parçalanmasıyla oluşur, bitkiye gider.'], 16)],
   'Oksijenin kaynağı karbondioksit değil, sudur.', sen=1),
 O('10.1.5', '', s3, 3, (30, 42, 526, 346), ['tükettikleri besinlere uygun adaptasyonlar'], 'Sonraki iki soru bu karttan. Diş, mide ve bağırsağa bak!'),
 S('10.1.5', '', birles(C, 10, 540, 340, kart, (s3, (30, 364, 526, 400), (30, 200), 1)), '3.1', (30, 0, 526, 340), [], ['kartta kullanılan ölçütleri', 'göre görseldeki omurgalıları sınıflandırınız'], 'Önce ölçütleri yaz, sonra hayvanları ayır!',
   [((78, 240, 435, 97), ['*Ölçütler:* diş yapısı, midenin bölme sayısı, bağırsak uzunluğu', '*Kaplan ve köpek:* kesici ve sivri köpek dişleri gelişmiş, mide tek bölmeli, bağırsak kısa', '*İnek ve koyun:* öğütücü azı dişleri, 4 bölmeli mide, uzun bağırsak'], 14)],
   'Bağırsak uzunluğunu unutma. Eksik ölçüt kısmi puandır.', True),
 S('10.1.5', '', birles(C, 10, 540, 340, kart, (s3, (30, 561, 526, 597), (30, 200), 1)), '3.2', (30, 0, 526, 340), [], ['beslenme biçimleriyle ilişkilendirerek açıklayınız'], 'Yapıyı yaz, sonra “bu yüzden” diyerek besine bağla!',
   [((78, 240, 435, 97), ['*Kaplan etçildir:* Sivri köpek dişleri avını yakalayıp eti koparır. Tek bölmeli mide ve kısa bağırsak hızlı sindirime uygundur.', '*İnek otçuldur:* Geniş azı dişleri bitkiyi öğütür. Dört bölmeli mide ve uzun bağırsak lifli besinin uzun sürede sindirilmesini sağlar.'], 14)],
   'Etçil ve otçul yazıp bırakma. Diş, mide ve bağırsağı da açıkla.', True),
 S('10.1.5', '', (A, 2, 2, 16, 10), 4, (48, 458, 552, 775), [], ['besin kaynaklarını ve sindirim özelliklerini'], 'Ayıyı etçil yazma!',
   [((72, 640, 470, 132), ['*1. Deve (otçul):* Bitkiyle beslenir. Öğütücü azı dişleri, bölmeli midesi ve uzun bağırsağı vardır.', '*2. Kaplan (etçil):* Hayvanla beslenir. Sivri köpek dişleri, tek bölmeli midesi ve kısa bağırsağı vardır.', '*3. Ayı (hepçil):* Bitki ve hayvanla beslenir. Hem kesici hem öğütücü dişleri, tek bölmeli midesi vardır.'], 14.5)],
   'Ayı meyve, bal, balık ve et yer; yani hepçildir.', sen=1),
 S('10.1.6', '', (A, 1, 2, 5, 11), 3, (48, 516, 552, 780), ['bikarbonat iyonları', 'yağları küçük damlacıklarına', 'bir kanal aracılığıyla onikiparmak bağırsağına dökülür'], ['Vater kabarcığında', 'olası sonuçları'], 'Tıkanıklık iki salgıyı birden durdurur!',
   [((72, 666, 470, 110), ['*Yağ sindirimi bozulur:* Safra ve lipaz bağırsağa ulaşamaz.', '*Karbonhidrat, protein ve nükleik asit sindirimi* aksar.', '*Bikarbonat gelmez:* Mideden gelen asitli besin nötrleşemez.', '*Birikme olur:* Sarılık ve pankreas iltihabı görülebilir.'], 15)],
   'Hem safrayı hem pankreas öz suyunu yaz.', sen=1),
 S('10.1.6', '', (A, 1, 2, 19, 11), 8, (48, 350, 552, 508), [], ['görev alan organları ve enzimlerini'], 'Organ VE enzim isteniyor. Mideyi unutma!',
   [((72, 370, 470, 134), ['*Mide:* Pepsin, proteinleri daha küçük polipeptitlere ayırır. HCl, pepsinojeni pepsine çevirir.', '*Pankreas:* Tripsin ve kimotripsin salgısı ince bağırsağa dökülür, polipeptitleri küçük peptitlere ayırır.', '*İnce bağırsak:* Peptidazlar, peptitleri amino asitlere parçalar.'], 15)],
   'Pankreas enzimi üretir ama sindirim ince bağırsakta olur.', sen=3),
 S('10.1.6', '', (A, 1, 2, 19, 11), 9, (48, 543, 552, 756), [], ['uygun cevapları yazınız'], 'Tabloda altı boşluk var. Hepsini doldur!',
   [((171, 611, 95, 24), ['*Mide*'], 15), ((285, 601, 255, 35), ['Mide öz suyunun salgılanmasını uyarır.'], 14), ((68, 656, 95, 24), ['*Kolesistokinin*'], 14), ((285, 669, 255, 24), ['Safra kesesini kasarak safrayı boşaltır.'], 14),
    ((171, 713, 95, 24), ['*İnce bağırsak*'], 14), ((285, 696, 257, 19), ['Pankreastan bikarbonat salgılanmasını uyarır.'], 13)],
   'Safrayı üreten karaciğer, depolayan safra kesesidir.', sen=3),
 S('10.1.6', '', birles(B, 10, 595, 345, (abes, (40, 182, 560, 343), (40, 0), 1), (abes, (40, 562, 560, 595), (40, 243), 1)), 4, (48, 0, 552, 345), [], ['görev alan enzimlerin işlevlerini', 'dolaşıma katılması sırasında'], 'Ağızda var, midede yok. Bu hangi besin?',
   [((98, 163, 445, 78), ['*A besini karbonhidrattır (nişasta).* Midede amilaz çalışmaz.', '*Ağız:* Tükürük amilazı nişastayı parçalamaya başlar.', '*İnce bağırsak:* Pankreas amilazı sürdürür; maltaz, sükraz ve laktaz monomerleri oluşturur.'], 14),
    ((98, 279, 445, 64), ['*Glikoz*, villuslardaki *kılcal damarlara* geçer. Sonra kapı toplardamarı, karaciğer, karaciğer üstü toplardamarı ve alt ana toplardamar yoluyla kalbe gelir.'], 14)],
   'Mide asidik olduğu için amilaz orada çalışmaz. Tablodaki (–) bunu gösterir.'),
 S('10.1.8', '', ek(500, 325, ek1), 'ek', (0, 0, 500, 325), [], ['hangi basamaktan katıldığını', 'amonyak oluşur'], 'Yağ asidi glikolize uğramaz!',
   [((140, 106, 330, 24), ['*Glikolizin başlangıcı*'], 15), ((140, 146, 330, 24), ['*Glikolizin ara basamağı*'], 15), ((140, 186, 330, 24), ['*Asetil-CoA*'], 15), ((140, 226, 330, 24), ['*Pirüvat, asetil-CoA* ya da *Krebs döngüsü*'], 15),
    ((20, 287, 460, 34), ['*Amino asit.* Yapısında azot vardır; önce amino grubu ayrılır.'], 15)],
   'Azot yalnızca amino asitte var. Amonyak bu yüzden ondan oluşur.'),
 S('10.1.8', '', ek(500, 320, ek2), 'ek', (0, 0, 500, 320), [], ['daha çok enerji vermesinin', 'kullanmasının nedenini'], 'İki ayrı neden isteniyor: “çok” ve “önce”!',
   [((20, 194, 460, 122), ['*Yağ neden çok enerji verir?* Yapısında daha çok hidrojen vardır. Elektron taşıma sisteminde daha çok ATP üretilir.', '*Neden önce karbonhidrat?* Glikoz kolay taşınır, doğrudan glikolize girer ve hızla parçalanır. Yağın parçalanması için daha çok oksijen gerekir.'], 15)],
   '“Çok enerji” ile “hızlı enerji” farklı şeylerdir. İkisini de açıkla.'),
 S('10.1.9', '', (A, 2, 1, 7, 12), 5, (48, 163, 552, 440), ['hamurun kabardığını', 'farklı bir kokunun geldiğini', 'soğumadığını'], ['gerçekleştirdiği olayı açıklayarak'], 'Üç gözlem var: kabarma, koku, sıcaklık!',
   [((72, 236, 470, 200), ['*Etil alkol fermantasyonu*', 'Mayalar, oksijensiz ortamda glikozu parçalayarak ATP üretir.', '*Kabarma:* Açığa çıkan CO₂ hamurda birikir.', '*Koku:* Oluşan etil alkolden kaynaklanır.', '*Sıcaklık:* Enerjinin bir kısmı ısı olarak yayılır.'], 16)],
   'Üç gözlemin her birini fermantasyonun bir ürününe bağla.', sen=1),
 S('10.1.9', '', (A, 2, 1, 20, 12), 5, (48, 160, 552, 476), ['karbondioksit tutucu', 'kireç suyunun bulandığı'], ['nasıl bir etkisinin olabileceğini'], 'Ortamın havası alınmış. Oksijen yok!',
   [((72, 344, 470, 128), ['K bölmesinde oksijen yoktur. Mikroorganizmalar *etil alkol fermantasyonu* yapar.', 'Glikozun parçalanmasıyla etil alkol ve *CO₂* oluşur.', 'CO₂ borudan L bölmesine geçer ve *kireç suyunu bulandırır.*'], 16)],
   'Laktik asit fermantasyonu olsaydı CO₂ çıkmaz, kireç suyu bulanmazdı.', sen=1),
 S('10.1.9', '', (A, 2, 1, 27, 12), 5, (48, 550, 552, 778), ['parmağı yakmayacak kadar soğutulur', 'katılaşarak yoğurda dönüşür'], ['olayın adını ve bu olaya', 'ilişkin tepkimeyi'], 'Olayın adı VE tepkimesi isteniyor!',
   [((72, 646, 470, 128), ['*Laktik asit fermantasyonu*', 'Glikoz → 2 Laktik asit + 2 ATP (net) + ısı', 'C₆H₁₂O₆ → 2 C₃H₆O₃'], 18)],
   'Tepkimede CO₂ yazma. Laktik asit fermantasyonunda karbondioksit çıkmaz.', sen=2),
 S('10.1.9', '', (B, 2, 1, 2, 12), 2, (48, 410, 552, 700), ['hava almayacak şekilde', 'fermantasyon sürecine girer'], ['fermantasyon çeşidini', 'sağladığı katkıları açıklayınız'], 'Hem çeşidi hem katkıları yaz!',
   [((72, 520, 470, 176), ['*Çeşidi:* Laktik asit fermantasyonu. Bakteriler sebzedeki şekeri laktik aside dönüştürür.', '*Koruma:* Ortam asidik olur, pH düşer. Zararlı mikroorganizmaların çoğalması engellenir.', '*Lezzet:* Turşunun ekşi tadı laktik asitten gelir.'], 16)],
   'Kabın kapalı olması oksijensiz ortam sağlar. Bunu da yaz.'),
]

# 2026-2027, 1. dönem 2. yazılı PDF'i (çözümleri aynı PDF'te)
n1, n2, n3, n4, n5, n6 = [(C, 1, 2, i) for i in range(1, 7)]
nb = lambda H, *par: birles(C, 10, 553, H, *par)
NK = lambda H: (40, 0, 522, H)
duz = (n1, (54, 224, 516, 400), (145, 2), .6)
nkart = lambda x, o: (n2, (74, 94, 478, 488), (x, 2), o)
YENI = [
 O('10.1.3', '', n1, 1, (30, 90, 526, 402), ['farklı derişimlerde çözeltiler', 'karbondioksit miktarını artırır'], 'Sonraki iki soru bu deneyden. Kaplarda yalnızca ne farklı?'),
 S('10.1.3', '', nb(215, duz, (n1, (50, 431, 520, 522), (50, 112), 1)), '1.1', NK(215), [], ['bağımsız değişkenini ve bağımlı değişkenini'], 'Neyi değiştirdiler, neyi saydılar?',
   [((112, 141, 402, 19), ['*CO₂ miktarının* üretilen *oksijen miktarına* etkisini belirlemek'], 14), ((168, 162, 346, 19), ['*CO₂ miktarı* (sodyum bikarbonat derişimi)'], 14), ((161, 182, 353, 19), ['*Oksijen miktarı* (5 dakikadaki kabarcık sayısı)'], 14)],
   '“CO₂ miktarının fotosentez hızına etkisi” de doğru kabul edilir.', True),
 S('10.1.3', '', nb(305, duz, (n1, (50, 545, 520, 575), (50, 112), 1)), '1.2', NK(305), [], ['kabarcık sayısındaki değişimin', 'nedenini fotosentez olayı ile'], 'Önce değişimi sayıyla yaz, sonra nedenini!',
   [((79, 146, 435, 156), ['*Değişim:* Kabarcık sayısı artmıştır: 0, 12, 24, 35.', '*Neden:* Derişim arttıkça ortamdaki *CO₂* artar. CO₂ fotosentezde kullanıldığı için fotosentez hızlanır, daha çok *oksijen* çıkar.', '*Düzenek 1:* Yeterli CO₂ olmadığından kabarcık görülmemiştir.'], 16)],
   'CO₂ artışı fotosentezi belirli bir düzeye kadar hızlandırır.', True),
 O('10.1.5', '', n2, 2, (30, 42, 526, 490), ['beslenme biçimlerine bağlı sindirim adaptasyonlarını'], 'Sonraki iki soru bu karttan. Diş, mide ve bağırsağı karşılaştır!'),
 S('10.1.5', '', nb(345, nkart(155, .62), (n2, (50, 497, 520, 527), (50, 250), 1)), '2.1', NK(345), [], ['kartta kullanılan üç yapısal ölçütü'], 'Üç ölçüt, her biri ayrı puan!',
   [((79, 283, 435, 60), ['*1.* Diş yapısı', '*2.* Mide yapısı (bölme sayısı)', '*3.* Bağırsak uzunluğu'], 15)],
   'Beslenme biçimi yapısal bir ölçüt değildir. Onu yazma.', True),
 S('10.1.5', '', nb(345, nkart(180, .47), (n2, (50, 611, 520, 641), (50, 191), 1)), '2.2', NK(345), [], ['belirlediğiniz ölçütlere göre'], 'Her hayvan için diş, mide ve bağırsak!',
   [((79, 224, 435, 119), ['*Bozayı (hepçil):* Kesici, sivri köpek ve geniş öğütücü azı dişleri; tek bölmeli mide; orta uzunlukta bağırsak', '*Kurt (etçil):* Kesici, sivri köpek ve keskin parçalayıcı azı dişleri; tek bölmeli mide; kısa bağırsak', '*Kızıl geyik (otçul):* Öğütücü azı dişleri, üst çenede diş yastığı; dört bölmeli mide; uzun bağırsak'], 14)],
   'Beslenme biçimi de puanlanıyor: hepçil, etçil, otçul.', True),
 S('10.1.5', '', n3, '3.1', (40, 42, 522, 265), ['besinleri koparıp parçalayarak alır', 'Dişleri yoktur'], ['ağız ve diş yapısı dışında'], 'Diş yapısını yazma, soru onu dışarıda bırakıyor!',
   [((79, 188, 435, 74), ['*Mide yapısı* (bölme sayısı)', 'ya da *bağırsak uzunluğu*'], 18)],
   'Yalnızca “bağırsak” yazmak yetmez, neyini karşılaştırdığını belirt.', True),
 S('10.1.5', '', nb(275, (n3, (50, 75, 520, 139), (50, 2), 1), (n3, (50, 267, 520, 285), (50, 74), 1)), '3.2', NK(275), ['geviş getirir', 'besinleri gagasıyla alır'], ['belirlediğiniz ölçüte göre gruplandırınız'], 'Önce tanı: etçil, geviş getiren, kuş!',
   [((79, 97, 435, 175), ['*K (etçil):* Mide tek bölmeli, bağırsak kısa', '*L (geviş getiren otçul):* Mide dört bölmeli (işkembe, börkenek, kırkbayır, şirden), bağırsak uzun', '*M (kuş):* Kursak, bezli mide ve taşlık vardır. Diş olmadığı için besin taşlıkta ezilir. Bağırsağın sonunda kloak bulunur.'], 16)],
   'Üç canlıyı da aynı ölçüte göre yaz.', True),
 S('10.1.6', '', n3, 4, (40, 369, 522, 738), ['ince bağırsağının yaklaşık %60', 'çok yemesine rağmen kilo vermesi'], ['kilo kaybı ile yorgunluğun', 'sindirim, emilim ve taşıma süreçleriyle'], 'Tablodan hesap yap: aldığı, attığı, harcadığı!',
   [((56, 622, 460, 114), ['*Emilim:* Villus ve mikrovillus yüzeyi azalır, kana geçen besin düşer.', '*Kilo kaybı:* Kazanılan enerji 2400 - 960 = 1440 kcal. Açık 2200 - 1440 = *760 kcal*. Açığı kapatmak için depo maddeleri yıkılır.', '*Yorgunluk:* Demir ve vitamin emilimi azalır, hemoglobin düşer. Dokulara az oksijen taşınır, ATP üretimi azalır.'], 15)],
   '760 kcal’lik açığı hesaplayıp yaz, ayrı puanı var.', True),
 S('10.1.6', '', n4, '5.1', (40, 42, 522, 404), ['yeterli oksijen ulaşmaktadır'], ['hangi biyolojik süreçleri ifade ettiğini'], 'Tablo başlıkları ipucu veriyor!',
   [((79, 302, 440, 100), ['*I. Kimyasal sindirim:* Karbonhidrat, yağ ve protein enzimlerle yapı taşlarına parçalanır. Kerem’de aksamıştır.', '*II. Emilim:* Yapı taşları villus ve mikrovilluslardan kana veya lenfe geçer. Yiğit’te aksamıştır.', '*III. Taşıma:* Yapı taşları dolaşımla kas hücrelerine iletilir. Elif’te aksamıştır.'], 14.5)],
   'Sürecin adını yaz, tanımla, tablodaki kişiyle eşleştir.', True),
 S('10.1.6', '', nb(305, (n4, (54, 96, 497, 264), (145, 2), .6), (n4, (50, 406, 520, 436), (50, 107), 1)), '5.2', NK(305), [], ['Ayberk ile karşılaştırarak', 'enerji eldesini nasıl etkilediğini'], 'Ayberk’te üç aşama da normal. Diğerlerinde ne farklı?',
   [((79, 141, 435, 161), ['*Ayberk:* Üç aşama da normaldir, yeterli ATP üretilir.', '*Kerem* sindirimde, *Yiğit* emilimde, *Elif* taşımada aksaklık yaşar.', 'Üçünde de yapı taşları kas hücresine yeterince ulaşamaz. Oksijen yeterli olsa da ATP üretimi düşer.', '*Sonuç:* Bu süreçler birbirine bağlıdır, biri aksarsa enerji eldesi azalır.'], 16)],
   'Neden-sonuç kur: besin ulaşmaz, ATP azalır, kas güçsüzleşir.', True),
 O('10.1.8', '', n5, 6, (30, 42, 526, 450), ['hangi basamaktan dâhil olduğuna'], 'Sonraki iki soru bu şemadan. Okların nereye girdiğine bak!'),
 S('10.1.8', '', nb(325, (n5, (105, 70, 445, 421), (185, 2), .5), (n5, (50, 455, 520, 485), (50, 181), 1)), '6.1', NK(325), [], ['farklı basamaklarından sürece katılmasının'], 'Şemadaki 2C, 3C ve 4C ne anlatıyor?',
   [((79, 215, 435, 107), ['*Karbon iskeletleri farklıdır.* Amino asitlerin karbon atomu sayıları değişir.', 'Bu yüzden karbon sayısına göre *pirüvat*, *asetil-CoA* ya da *Krebs döngüsü* basamağından solunuma katılırlar.'], 16)],
   '“Yapıları farklıdır” yetmez, “karbon atomu sayısı” demelisin.', True),
 S('10.1.8', '', nb(316, (n5, (105, 70, 445, 421), (185, 2), .5), (n5, (50, 570, 520, 702), (50, 181), 1)), '6.2', NK(316), [], ['benzerlik ve farklılıklarını'], 'Üç benzerlik, üç farklılık!',
   [((91, 240, 198, 24), ['*Krebs döngüsü* ortaktır.'], 14), ((91, 265, 198, 21), ['*ETS* evresi ortaktır.'], 14), ((91, 286, 198, 24), ['*CO₂, H₂O ve ATP* oluşur.'], 14),
    ((304, 240, 204, 24), ['*Yapı birimleri* farklıdır.'], 14), ((304, 265, 204, 21), ['Katıldıkları *basamak* farklıdır.'], 14), ((304, 286, 204, 24), ['*Azotlu atık* yalnızca proteinde oluşur.'], 14)],
   'Azotlu atık amonyaktır. Karbonhidrat ve yağda azot yoktur.', True),
 O('10.1.9', '', n6, 7, (30, 42, 526, 308), ['kullanabileceğiniz'], 'Sonraki soru bu malzemelerden. Hangisi gereksiz?'),
 S('10.1.9', '', nb(345, (n6, (54, 90, 480, 306), (175, 2), .5), (n6, (50, 312, 520, 342), (50, 112), 1), (n6, (50, 346, 520, 362), (50, 144), 1), (n6, (50, 407, 520, 423), (50, 194), 1)), '7.1', NK(345), [], ['basit bir', 'deney düzeneği tasarlayınız'], 'Kontrol grubu kurmayı unutma!',
   [((79, 162, 435, 30), ['Cam şişe, ılık su, maya, toz şeker, balon, termometre'], 16),
    ((79, 212, 435, 131), ['*1.* İki şişeye 200’er mL ılık su konur.', '*2.* Birinciye yalnızca maya eklenir *(kontrol grubu).*', '*3.* İkinciye maya ve 2 çay kaşığı şeker eklenir *(deney grubu).*', '*4.* Sıcaklıkların eşit olduğu termometreyle ölçülür, termometre çıkarılır.', '*5.* Ağızlarına balon takılır, aynı sıcaklıkta bekletilir.', '*6.* Balonların şişmesi 10 dakikada bir not edilir.'], 14)],
   'İki şişe arasındaki tek fark şeker olmalı.', True),
 S('10.1.9', '', nb(348, (n6, (50, 462, 520, 567.4), (50, 2), 1), (n6, (78, 568, 520, 585), (78, 107), 1), (n6, (79, 588, 255, 678), (185, 125), .9), (n6, (78, 680, 520, 710), (78, 208), 1)), '7.2', NK(348), ['oksijensiz ortamda'], ['gerçekleştirdiği fermantasyon olaylarını'], 'Balonu yalnızca CO₂ şişirir!',
   [((79, 241, 435, 104), ['*A (L düzeneği): laktik asit fermantasyonu.* CO₂ çıkmaz, balon şişmez.', '*B (M düzeneği): etil alkol fermantasyonu.* Etil alkolün yanında CO₂ çıkar, balon şişer.', '*K (kontrol):* Şeker tek başına gaz oluşturmaz.'], 15)],
   'L şişmedi diye “fermantasyon yok” deme. Soruda yaptığı söyleniyor.', True),
]
SORULAR = [q for k in CIKTI for q in YENI + SORULAR if q['kod'] == k[0]]      # her çıktıda önce yeni sorular
