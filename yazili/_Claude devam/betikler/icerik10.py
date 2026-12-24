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
ALT = '1. dönem 2. yazılıya hazırlık\nMEB’in yayımladığı 16 örnek soru, 2 ek soru\n6 öğrenme çıktısı'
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
