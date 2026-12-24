"""9. sınıf, 1. dönem 2. yazılı: MEB sorularının PDF konumları, işaretler ve cevaplar.
Koordinatlar PDF noktasıdır (x0, y0, x1, y1). Cevap kutuları (x, y, genişlik, yükseklik).
*yıldız içi* metin vurgu rengiyle yazılır."""
A, B, C = '2023-2024', '2024-2025', '2026-2027'
SINIF, MASKOT, AD = 9, 'dedektif', '9. Sınıf Biyoloji'
RENK = dict(dk1='1F1633', lt1='FFFFFF', dk2='35206B', lt2='F1ECFB', accent1='6A3FC4', accent2='FFC93C', accent3='3CCB9B', accent4='6F6885', accent5='F26B5E', accent6='2D8FBF', hlink='6A3FC4', folHlink='6F6885')
CIKTI = [
    ('9.1.1', 'Biyolojideki dönüm noktalarının insan hayatına katkılarını sorgulayabilme', [1, 0, 1, 1]),
    ('9.1.2', 'Bilimsel araştırma süreçlerinde bilimin doğasını yorumlayabilme', [1, 2, 1, 1]),
    ('9.1.4', 'Çevresindeki canlıların özelliklerini bilimsel olarak gözlemleyebilme', [1, 3, 2, 3]),
    ('9.1.5', 'İnorganik moleküllerin önemi hakkında bilimsel çıkarım yapabilme', [3, 2, 3, 2])]
SENARYO_NOT = '9.1.2, 9.1.4 ve 9.1.5 her senaryoda var. En çok soru 9.1.4 ve 9.1.5’ten geliyor.'
KURAL = [('Soruyu oku', 'Soru ekrana gelince metni ve görseli dikkatle incele.'),
         ('Cevabını yaz', 'Süre başlayınca durdur, cevabını deftere yaz.'),
         ('Karşılaştır', 'Cevap yazılırken eksiklerini kendi kâğıdında tamamla.')]
ALT = '1. dönem 2. yazılıya hazırlık\nMEB’in yayımladığı 28 örnek soru\n4 öğrenme çıktısı'
TEKRAR = [('9.1.1', 'Katkıyı “çünkü” ile gerekçelendir.'), ('9.1.2', 'Bilgi değişebilir, bilimin tek yöntemi yoktur.'),
          ('9.1.2', 'Bağımsız: değiştirdiğin. Bağımlı: ölçtüğün.'), ('9.1.4', 'Dengeliyorsa homeostazi, atıyorsa boşaltım.'),
          ('9.1.4', 'Virüs hücresizdir ama kalıtsal materyali vardır.'), ('9.1.5', 'Suyun öz ısısı yüksektir, molekülleri birbirini çeker.')]
KAPANIS = ('Tüm soruları tamamladın!', 'Zorlandığın soruları işaretle,\nyarın yalnızca onlara dön.\nSınavda başarılar!')

def S(kod, baslik, pdf, soru, kirp, sari, kok, uyari, cevap, ipucu, resmi=False, daire=(), sen=None):
    return dict(tip='soru', kod=kod, baslik=baslik, pdf=pdf, soru=soru, kirp=kirp, sari=sari, kok=kok, uyari=uyari,
                cevap=[c if len(c) == 3 else (*c, 14) for c in cevap], ipucu=ipucu, resmi=resmi, daire=daire, sen=sen)
def O(kod, baslik, pdf, soru, kirp, sari, uyari):
    return dict(tip='oku', kod=kod, baslik=baslik, pdf=pdf, soru=soru, kirp=kirp, sari=sari, kok=[], uyari=uyari, sen=None)

SORULAR = [
 S('9.1.1', 'Beş bilim insanı, tek teori', (A, 1, 2, 8), 9, (48, 462, 552, 772),
   ['hücre adını vermiştir', 'tüm bitkilerin ve dokuların hücrelerden oluştuğunu', 'hayvanların da hücrelerden oluştuğunu', 'savunan teoriyi çürütmüştür'],
   ['çıkarılabilecek sonuçları yazınız'], 'Beş çalışmanın ortak sonucunu ara!',
   [((72, 648, 470, 118), ['*Hücre teorisi ortaya çıkmıştır:*', '*1.* Bütün canlılar bir ya da daha fazla hücreden oluşur.', '*2.* Hücre, canlının temel yapı ve işlev birimidir.', '*3.* Yeni hücreler, var olan hücrelerin bölünmesiyle oluşur.'])],
   'Mikroskobun gelişmesi bu keşiflerin yolunu açtı. Bunu da eklersen cevabın güçlenir.', sen=1),
 S('9.1.1', 'Suçluyu ele veren jel', (B, 1, 1, 2), 1, (48, 176, 552, 448),
   ['çok az miktardaki kandan', 'her bireyde kendine'], ['faydalardan ikisini gerekçeleriyle', 'birlikte açıklayınız'],
   'İki fayda VE iki gerekçe isteniyor!',
   [((72, 304, 470, 140), ['*1. Suçların aydınlatılması:* Olay yerindeki kan veya saçtan şüpheli belirlenir. Çünkü bant düzeni kişiye özgüdür.', '*2. Akrabalık tespiti:* Annelik ve babalık belirlenir. Çünkü çocuk DNA’sını anne ve babasından alır.'])],
   'Üçüncü örnek: Afetlerde yaşamını yitirenlerin kimliği de DNA ile belirlenir.'),
 S('9.1.1', 'Genlerin metin editörü', (C, 1, 1, 1), 1, (30, 92, 526, 362),
   ['gen düzenleme teknolojisidir', 'kesim yapılarak', 'metin editörünün'], ['faydalardan ikisini gerekçeleriyle', 'açıklayınız'],
   'Yalnızca faydanın adını yazarsan kısmi puan alırsın!',
   [((58, 204, 455, 152), ['*1. Kalıtsal hastalıkların tedavisi:* Hastalığa neden olan mutasyonlar düzeltilebilir. Böylece hastalığın kaynağı ortadan kaldırılabilir.', '*2. Tarım:* Kuraklığa ve hastalıklara dayanıklı, besin değeri yüksek bitkiler geliştirilebilir.'])],
   'Kanser tedavisi, organ nakli ve biyoteknoloji de MEB çözümünde kabul ediliyor.', True),
 S('9.1.2', 'Mutfaktaki davetsiz misafirler', (C, 1, 1, 1), '2.1 ve 2.2', (30, 362, 526, 690),
   ['üzerinde meyve sinekleri', 'meyve sineklerini çekebilir'], ['hangi özellikler belirlenebilir', 'basamaklarından hangisi uygulanmıştır'],
   'Metinde deney var mı? Yoksa yalnızca izleniyor mu?',
   [((80, 462, 435, 95), ['Bilimsel bilgi *özgündür.*', 'Bilimsel bilgi *gözleme ve çıkarıma* dayalıdır.'], 16), ((80, 586, 435, 95), ['*Gözlem yapma* basamağı uygulanmıştır.'], 16)],
   'Deney olsaydı değiştirilen bir koşul ve kontrol grubu görürdük.', True),
 O('9.1.2', 'Kimsenin inanmadığı bakteri', (C, 1, 1, 2), 3, (30, 38, 526, 410),
   ['aldıkları tıp eğitimi ve benimsedikleri yerleşik görüşler', 'kuşkuyla karşılandı', 'hastalar iki gruba ayrıldı'],
   'Uzun metin! Sonraki iki soru buradan geliyor. Durdur ve oku.'),
 S('9.1.2', 'Kimsenin inanmadığı bakteri', (C, 1, 1, 2), '3.1', (30, 408, 526, 674),
   ['yerleşik görüşün yerini yeni bir', 'açıklamaya bırakmasını'], ['öne çıkan özelliği gerekçesiyle yazınız'],
   '(I) kuşkuyla ilgiliydi, (II) yeni kanıtla. Özellikleri farklı!',
   [((123, 543, 82, 58), ['*Öznellik*'], 15), ((211, 543, 286, 58), ['Hekimlerin aldığı eğitim ve yerleşik görüşleri, bulguları değerlendirmelerini etkilemiş ve kuşkuya yol açmıştır.'], 13.5),
    ((123, 606, 82, 58), ['*Bilimsel bilginin değişebilir olması*'], 14), ((211, 606, 286, 58), ['Eski görüş yeni kanıtlarla yeniden ele alınmış, bugün tedaviye antibiyotikler eklenmiştir.'], 13.5)],
   '“Kuşkuculuk” ya da “kanıta dayalılık” yakın cevaplardır ama kısmi puan alır.', True),
 S('9.1.2', 'Grafik konuşuyor: 74’e karşı 13', (C, 1, 1, 3), '3.2', (44, 38, 520, 350),
   [], ['problem durumunu, hipotezini, değişkenlerini ve sonucunu'], 'Dört öge, dört ayrı puan. Sonuçta sayı kullan!',
   [((201, 129, 296, 50), ['Ülserin nedeni stres ve asit sanılırken hastaların mide dokusunda bakteri görülmesi'], 13.5),
    ((201, 183, 296, 50), ['Bakteriyi yok eden ilaçlar, ülserin yeniden oluşmasını azaltır.'], 13.5),
    ((201, 237, 296, 50), ['*Bağımsız:* bakteriyi yok eden ilacın verilip verilmemesi', '*Bağımlı:* ülserin yeniden oluşma oranı'], 13.5),
    ((201, 291, 296, 50), ['Oran *%74’ten %13’e* düşmüştür. Hipotez desteklenmiştir.'], 13.5)],
   'Bağımsız değişkeni araştırmacı değiştirir, bağımlı değişkeni ölçer.', True),
 S('9.1.2', 'Zeynep’e nasıl anlatırsın?', (C, 1, 1, 3), '3.3', (44, 360, 520, 672),
   ['bilimsel bilgi yalnızca deneyle elde edilir', 'bilimin tek bir yolu vardır'], ['yöntemlerden örnekler vererek'],
   'En az iki yöntem örneği ver!',
   [((62, 494, 442, 172), ['Bilimsel bilgi yalnızca deneyle elde edilmez. Warren ve Marshall önce mide dokusunu mikroskopla *gözlemledi.*', 'Sonra bakteriyi *laboratuvarda üretti.*', 'Ardından farklı ilaç alan hasta gruplarını *karşılaştırdı.*', '*Sonuç:* Bilimde izlenmesi gereken tek bir yöntem yoktur.'])],
   'Örnekleri yazıp bırakma, “tek bir yöntem yoktur” sonucuna bağla.', True),
 S('9.1.4', 'Dört farklı canlı, ortak sırlar', (A, 1, 2, 8), 8, (48, 155, 552, 432),
   [], ['ortak özelliklerinden 5 tanesini yazınız'], '“Aktif hareket” tuzağına düşme! Ayçiçeği yer değiştirmez.',
   [((72, 315, 470, 114), ['*1. Hücresel yapı:* Hepsi bir ya da çok sayıda hücreden oluşur.', '*2. Beslenme:* Ayçiçeği besinini üretir, ayı hazır alır.', '*3. Enerji üretimi:* Hepsi solunumla ATP üretir.', '*4. Üreme:* Kendilerine benzer bireyler oluştururlar.', '*5. Boşaltım:* Atık maddeleri uzaklaştırırlar.'])],
   'Uyarılara tepki, büyüme, homeostazi ve adaptasyon da yazılabilir.', sen=1),
 S('9.1.4', 'Tatlı krizi, sakin vücut', (A, 1, 1, 4), 1, (48, 168, 552, 420),
   ['kandaki şeker miktarı yükselir', 'kan şekeri miktarını dengeler'], ['ortak özelliklerinden hangisi'], '“Dengeler” kelimesini gördün mü? İpucu orada!',
   [((72, 234, 470, 180), ['*Homeostazi* (iç dengenin korunması)', 'Kan şekeri normal düzeyin üstüne çıkınca fazla glikoz, karaciğer ve kas hücrelerinde glikojen olarak depolanır. Böylece kan şekeri yeniden dengelenir.'], 16)],
   'Metinde “dengeler” geçiyorsa aklına homeostazi gelsin.', sen=1),
 S('9.1.4', 'Üç ipucu, üç özellik', (A, 1, 1, 4), 2, (48, 458, 552, 660),
   ['beyaz renkli, kalın kürklü', 'yaprak sayısı arttığında', 'fotosentez', 'dışına atar'], ['ortak özelliklerinden hangileriyle'], 'II. maddede iki özellik birden gizli!',
   [((90, 567, 450, 19), ['*Adaptasyon:* Soğukta yaşama şansını artırır.'], 14), ((90, 587, 450, 19), ['*Büyüme ve beslenme:* Yaprak artışı büyüme, fotosentez beslenmedir.'], 14), ((90, 606, 450, 19), ['*Boşaltım:* Metabolik atık olan karbondioksit uzaklaştırılır.'], 14)],
   'Fiile bak: “atar” boşaltım, “dengeler” homeostazi demektir.', sen=1),
 S('9.1.4', 'Büyükten küçüğe diz bakalım', (A, 1, 1, 5), 3, (48, 155, 552, 490),
   [], ['büyükten', 'küçüğe doğru sıralayınız'], 'Önce adlarını yaz, sonra BÜYÜKTEN küçüğe sırala!',
   [((146, 262, 62, 18), ['*organ*'], 14), ((225, 262, 62, 18), ['*hücre*'], 14), ((308, 262, 62, 18), ['*organel*'], 14), ((402, 367, 62, 18), ['*sistem*'], 14),
    ((72, 436, 470, 50), ['*Sıralama: IV, I, II, III*', 'Sistem (dolaşım), organ (kalp), hücre, organel (mitokondri)'], 16)],
   'Organ ile hücre arasında doku da var ama görselde verilmemiş.', sen=1),
 O('9.1.4', 'Ördekler işe koyuldu', (C, 1, 1, 4), 4, (30, 38, 526, 290),
   ['bahçelerde elma, çeltik tarlalarında pirinç', 'perdeli ayaklarıyla', 'zarar veren parazitler ve çeşitli hayvanlarla'],
   'Sonraki iki soru bu metinden. Canlıları tek tek bul!'),
 S('9.1.4', 'Ördekler işe koyuldu', (C, 1, 1, 4), '4.1', (30, 148, 526, 446),
   [], ['ototrof beslenenleri belirleyiniz', 'Ototrof beslenme biçimini kısaca'], 'İki ototrof var. İkisini de bul!',
   [((80, 322, 435, 120), ['*Pirinç bitkileri ve elma ağaçları* ototroftur.', 'Ototroflar, dışarıdan aldıkları inorganik maddelerden kendi besinlerini üretir. Bu canlılar bunu *fotosentezle* yapar.'], 15)],
   'Yalnızca pirinci ya da yalnızca elmayı yazmak kısmi puan getirir.', True),
 S('9.1.4', 'Ördeklerin iki sırrı', (C, 1, 1, 4), '4.2', (30, 442, 526, 690),
   [], ['ortak özelliklerinden hangileriyle ilişkili olduğunu', 'belirterek bu özellikleri açıklayınız'], 'Perdeli ayak bir özellik, parazit yemek başka bir özellik!',
   [((80, 482, 435, 190), ['*Beslenme:* Ördekler parazitlerle ve çeşitli hayvanlarla beslenir. Besinini dışarıdan hazır aldığı için heterotroftur.', '*Adaptasyon (uyum):* Perdeli ayaklar, sulu ortamda hayatta kalma ve üreme şansını artıran kalıtsal bir özelliktir.'], 15)],
   'Özelliğin adını yazmak yetmez, kısa açıklamasını da ekle.', True),
 S('9.1.4', 'Canlı mı, cansız mı?', (C, 1, 1, 5), 5, (30, 38, 526, 366),
   ['bakteriyofajların sayısında', 'enfekte', 'hücresel yapıya sahip olmadığı', 'kalıtsal materyalden oluştuğu'], ['canlı veya cansız olarak sınıflandırılamamasının'],
   'İki yönü de yaz: neden canlı değil, neden cansız değil?',
   [((58, 241, 455, 120), ['*Canlı sayılamaz, çünkü* hücresel yapısı ve organeli yoktur. Kendi başına enerji üretemez, konak hücre dışında çoğalamaz.', '*Cansız da sayılamaz, çünkü* kalıtsal materyal taşır. Konak hücreye girince o hücrenin yapılarını kullanarak çoğalır.'], 15)],
   'Yalnızca tek yönü açıklamak kısmi puan getirir.', True),
 S('9.1.5', 'Melike’nin kan tahlili', (A, 1, 1, 6), 4, (48, 188, 552, 502),
   [], ['ne gibi şikayetleri oluşmuş', 'hangi mineral takviyesi'], 'Hangi değer aralığın ALTINDA kalmış?',
   [((72, 402, 470, 96), ['*Magnezyum (Mg) eksiktir.* Değeri 0,6; alt sınır ise 1,3.', '*Şikâyetleri:* Kas krampı, seğirme, hâlsizlik ve yorgunluk olabilir.', '*Takviye:* Hekim kontrolünde magnezyum takviyesi yapılmalıdır.'], 15)],
   'Kalsiyum üst sınırı biraz aşmış. O eksik değil, takviye gerekmez.', daire=[(198, 321, 392, 342)], sen=1),
 S('9.1.5', 'Göl kenarı neden daha serin?', (A, 1, 1, 12), 4, (48, 174, 552, 350),
   ['yaz mevsiminde daha serinken', 'kış mevsiminde daha ılımandır'], ['suyun hangi özelliğinden'], '“Su serindir” yetmez. Özelliğin adını yaz!',
   [((72, 222, 470, 124), ['*Suyun öz ısısının yüksek olmasından* kaynaklanır.', '*Yazın* su, çok ısınmadan bol ısı alır; kıyı serin kalır.', '*Kışın* aldığı ısıyı yavaş yavaş verir; kıyı ılıman olur.'], 16)],
   'Vücudumuzdaki su da ani sıcaklık değişimlerini böyle önler.', sen=2),
 S('9.1.5', 'Bardak dolu ama taşmıyor!', (B, 2, 1, 3), 2, (48, 176, 552, 416),
   ['suyun taşmadığı', 'birbirlerine tutunarak', 'gergin bir tabaka'], ['günlük hayattan ör'], 'Örnek yaz ama nedenini de ekle!',
   [((72, 324, 470, 90), ['Su molekülleri birbirini çeker *(kohezyon)*, yüzeyde gerilim oluşur.', '*1.* Bazı böcekler su yüzeyinde batmadan yürür.', '*2.* Musluktan damlayan su yuvarlak damla oluşturur.', '*3.* Yavaşça bırakılan ataş su yüzeyinde durabilir.'], 15)],
   'Örneği “su molekülleri birbirini çektiği için” diye açıkla.'),
 S('9.1.5', 'Kış hazırlığı: kuru patlıcan', (A, 1, 2, 4), 1, (48, 188, 552, 364),
   ['sebzeleri kurutmuş', 'uzun süre bozulmadan saklamıştır'], ['kalmasını sağlayan olayı açıklayınız'], 'Kurutunca sebzeden ne eksildi?',
   [((72, 247, 470, 115), ['*Kurutmayla sebzelerdeki su miktarı azalır.*', 'Enzimler yeterli su olmadan çalışamaz, tepkimeler yavaşlar.', 'Bakteri ve küfler de susuz ortamda çoğalamaz. Bozulma gecikir.'], 15)],
   'Zincir şöyle: su azalır, enzimler yavaşlar, mikroorganizmalar çoğalamaz.', sen=1),
]

# 2026-2027, 1. dönem 2. yazılı PDF'i (çözümleri aynı PDF'te)
from ortak import birles
n1, n2, n3, n4, n5, n6, n7 = [(C, 1, 2, i) for i in range(1, 8)]
nb = lambda H, *par: birles(C, 9, 570, H, *par)
NK = lambda H: (50, 0, 530, H)
YENI = [
 O('9.1.1', '', n1, 1, (40, 98, 530, 458), ['penisilini keşfetmiştir', 'antibiyotik direncinin yayılmasına'], 'Sonraki soru bu grafikten. 1941’den sonra ne oluyor?'),
 S('9.1.1', '', nb(330, (n1, (60, 194, 530, 438), (150, 2), .6), (n1, (60, 442, 400, 458), (60, 152), 1), (n1, (60, 463, 530, 491), (60, 172), 1)), '1.1', NK(330), ['yalnızca penisilin kullanımına bağlanamaz'], ['1941 sonrası ölüm oranlarındaki değişimi', 'insan hayatına katkılarını'], 'Grafikten sayı oku, sonra insan hayatına bağla!',
   [((87, 204, 435, 124), ['*Ölüm oranı hızla düştü:* 1941’de 240 iken 1950’de 80, 1960’ta 45 oldu.', '*Katkısı:* Ölümcül birçok bakteriyel enfeksiyon tedavi edilebilir hâle geldi. Ameliyat ve yaralanma sonrası enfeksiyon riski azaldı, ortalama ömür uzadı.', 'Düşüşte hijyen ve sağlık hizmetleri de etkilidir.'], 15)],
   'Yalnızca sayıları ya da yalnızca tedaviyi yazmak yarım puandır.', True),
 S('9.1.1', '', nb(300, (n1, (60, 597, 530, 671), (60, 2), 1)), '1.2', NK(300), ['mRNA aşıları'], ['bireylerin sağlığının korunmasına ve toplum', 'gerekçeleriyle açıklayınız'], 'Hem birey hem toplum! Biri eksikse puan yarıya iner.',
   [((87, 82, 435, 214), ['*Bireyin sağlığı:* Bağışıklık sistemi hastalıkla karşılaşmadan önce uyarılır. Hastalanma riski azalır, hastalık daha hafif geçer.', 'mRNA aşısı virüsün kendisini içermez, bu yüzden aşı kaynaklı enfeksiyon oluşturmaz.', '*Toplum sağlığı:* Aşı hızlı üretilir, bulaşma yavaşlar. Toplum bağışıklığı güçlenir, aşılanamayanlar da korunur. Hastanelerin yükü azalır.'], 16)],
   'Antibiyotik virüse etki etmez. Virüse karşı temel korunma yolu aşıdır.', True),
 O('9.1.2', '', n2, 2, (40, 50, 530, 332), ['tek nedeninin azot eksikliği olduğu', 'farklı etkenlerden kaynaklanabileceği', 'farklı sulama aralıkları uygulanan'], 'Sonraki iki soru bu metinden. Kaynakları karşılaştır!'),
 S('9.1.2', '', nb(305, (n2, (129, 187, 441, 328), (190, 2), .62), (n2, (60, 333, 530, 362), (60, 94), 1)), '2.1', NK(305), [], ['iki özellik belirleyerek her birini'], 'İki özellik VE süreçten iki dayanak isteniyor!',
   [((87, 128, 435, 174), ['*1. Bilimsel bilgi gözlem ve kanıta dayanır.* Blogdaki kanıtsız “tek neden azot” yargısı yerine pH, sulama, ışık ve kök sağlığı birlikte ele alınmıştır.', '*2. Bilimde tek bir zorunlu yöntem yoktur.* Bir araştırmada düzenli gözlem yapılmış, diğerinde farklı sulanan gruplar karşılaştırılmıştır.'], 16)],
   'Özelliğin adını yazıp bırakma, “metinde şöyle olmuş” diye bağla.', True),
 S('9.1.2', '', nb(305, (n2, (60, 426, 530, 507), (60, 2), 1), (n2, (60, 590, 530, 652), (60, 158), 1)), '2.2', NK(305), [], ['doğruluğunu değerlendiriniz ve gerekçenizi'], '“Tek kesin yöntem” ve “artık değişmez”: ikisi de kuşkulu!',
   [((254.5, 49, 14, 18), ['*X*'], 14), ((87, 86, 435, 68), ['Araştırmacılar soruya göre farklı yöntemler kullanır. Burada biri *gözlem ve kayıt*, diğeri *grup karşılaştırması* yapmıştır.'], 15),
    ((254.5, 185, 14, 18), ['*X*'], 14), ((87, 222, 435, 80), ['Bilimsel bilgi *yeni kanıtlarla değişebilir.* Yaprak sararmasında da tek iddiayla yetinilmemiş, farklı bulgular incelenerek kanıt aranmıştır.'], 15)],
   'Gerekçeyi metinden aynen alma, kendi cümlenle yaz.', True),
 S('9.1.4', '', nb(250, (n3, (60, 50, 530, 92), (60, 2), 1), (n3, (60, 529, 530, 558), (60, 50), 1)), '3.1', NK(250), ['ışık gelen yöne doğru eğildiğini', 'yapraklardan su kaybı'], ['özellikleriyle eşleştirerek açıklayınız'], 'Metinde üç olay var. Üçünü de eşleştir!',
   [((87, 84, 435, 162), ['*Işığa doğru eğilmesi:* uyarılara tepki', '*Boyunun uzaması ve yeni yapraklar:* büyüme ve gelişme', '*Yapraklardan su kaybı (terleme):* homeostazi. Terleme yaprak sıcaklığını düzenler, su ve minerallerin taşınmasına yardım eder.'], 17)],
   'Terlemeyi boşaltım diye yazma. MEB çözümünde karşılığı homeostazi.', True),
 O('9.1.4', '', n3, 3, (40, 95, 530, 520), ['konak hücreyi parçalayıp çoğalan'], 'Sonraki soru bu tablo ve grafikten. İki ortamı karşılaştır!'),
 S('9.1.4', '', nb(335, (n3, (50, 288, 505, 490), (62, 2), .53), (n3, (72, 141, 500, 254), (310, 22), .5), (n3, (60, 633, 530, 675), (60, 112), 1)), '3.2', NK(335), [], ['çoğalabilmesinin nedenini', 'gerekçesiyle ilişkisini açıklayınız'], 'Grafikten sayı VE sınıflandırma gerekçesi isteniyor!',
   [((87, 157, 435, 176), ['*Ortam I:* Bakteri 100’den 1600’e çıkmış, bakteriyofaj 100’de kalmıştır. Çünkü hücresel yapısı ve metabolizması yoktur.', '*Ortam II:* Konak hücrenin yapılarını kullanarak 100’den 2400’e çıkmıştır.', '*Sınıflandırma:* DNA taşır ve konakta çoğalır, canlıya benzer. Hücresi, metabolizması ve enerji dönüşümü yoktur, cansıza benzer. Bu yüzden tek bir gruba konamaz.'], 15)],
   'Sayıları yazmazsan yarım puan alırsın.', True),
 S('9.1.4', '', n4, '4.1', (40, 50, 530, 345), ['tavşanın bitkiye yöneldiği'], ['ortak özelliklerinden hangisini', 'gözleme dayanarak açıklayınız'], 'Yalnızca I numaralı bulguyu kullan!',
   [((87, 228, 435, 114), ['*Uyarılara tepki verme*', '*Uyaran:* havuç bitkisinin kokusu', '*Tepki:* genç tavşanın bitkiye doğru yönelmesi'], 17)],
   'Beslenme ya da homeostazi de eklersen puan kırılır.', True),
 S('9.1.4', '', nb(272, (n4, (60, 137, 530, 196), (60, 2), 1), (n4, (60, 393, 530, 596), (60, 66), 1)), '4.2', NK(272), ['herhangi bir metabolik faaliyet saptanmamıştır', 'kopyalandığı ve yeni'], ['nedenlerini aşağıda yer alan tabloya'], 'II. bulgu sol sütuna, III. bulgu sağ sütuna!',
   [((85, 129, 202, 64), ['Canlı hücre bulunmayan ortamda *çoğalamaz.*'], 16), ((85, 200, 202, 64), ['Canlı hücre bulunmayan ortamda *metabolik faaliyet göstermez.*'], 16),
    ((300, 129, 202, 64), ['*Kalıtsal materyali* konak hücrede kopyalanır.'], 16), ((300, 200, 202, 64), ['Konak hücrede *yeni K etkenleri* oluşur.'], 16)],
   'Başlıkları iyi oku: sol “canlı değil”, sağ “cansız değil” nedenleri.', True),
 O('9.1.4', '', n5, 5, (40, 50, 530, 466), ['yeniden cama yaklaşır', 'penguenler ona', 'yavaşça ele doğru yönelir'], 'Sonraki soru bu üç gözlemden. Ortak davranışı bul!'),
 S('9.1.4', '', nb(300, (n5, (63, 131, 203, 231), (80, 2), .9), (n5, (63, 244, 203, 346), (222, 2), .9), (n5, (63, 355, 203, 454), (364, 2), .9), (n5, (60, 481, 530, 511), (60, 98), 1)), '5.1', NK(300), [], ['ortak canlılık özelliğini', 'özelliği gösteren bir davranış'], 'Tek özellik seç, üç canlıda da göster!',
   [((87, 132, 435, 165), ['*Uyarılara tepki verme*', '*Palyaço balığı:* El cama yaklaşınca uzaklaşır, sonra yeniden yaklaşır.', '*Kutup pengueni:* Bakıcının elindeki balığa doğru yönelir.', '*Denizanası:* Cama yaklaşan ele doğru yönelir.'], 17)],
   'Hareket ya da beslenme de yazılabilir. Üç canlıda da aynı özellik olmalı.', True),
 S('9.1.4', '', nb(290, (n5, (60, 595, 530, 678), (60, 2), 1)), '5.2', NK(290), ['canlı olarak sınıflandırabiliriz'], ['canlılardan ve cansızlardan ayrılan birer özelliğini'], 'Selin’in çıkarımında ne eksik?',
   [((87, 91, 435, 195), ['*Selin’in çıkarımı eksiktir.*', '*Cansızlardan ayrılır:* Genetik madde taşır ve çoğalabilir.', '*Canlılardan ayrılır:* Hücresel yapısı yoktur, kendi metabolik faaliyetlerini gerçekleştiremez.', 'Yalnızca konak hücre içinde çoğalır. İki gruba da özgü özellik taşıdığı için kesin olarak sınıflandırılamaz.'], 16)],
   '“Uygun koşul” aslında canlı bir konak hücredir. Bunu belirt.', True),
 O('9.1.5', '', n6, 6, (40, 50, 530, 393), ['görünmez bir film varmış', 'en yüksek yoğunluğa sahiptir', 'sıvı hâldekinden daha düşüktür'], 'Sonraki iki soru bu metinden. Dört maddeyi aklında tut!'),
 S('9.1.5', '', nb(290, (n6, (124, 57, 465, 185), (165, 2), .72), (n6, (60, 396, 530, 413), (60, 98), 1)), '6.1', NK(290), [], ['suyun hangi özelliği ile ilgilidir'], 'Özelliğin adını yaz, sonra nedenini açıkla!',
   [((87, 120, 435, 166), ['*Yüzey gerilimi*', 'Su molekülleri birbirini güçlü biçimde çeker *(kohezyon)*. Bu çekim, yüzeyde görünmez bir film tabakası oluşturur.', 'Su moleküllerinin arasındaki kohezyon, böceğin ayağı ile su arasındaki *adezyondan* büyüktür. Böcek bu yüzden batmaz.'], 16)],
   'Kohezyon su-su, adezyon su-başka yüzey çekimidir.', True),
 S('9.1.5', '', nb(275, (n6, (60, 340, 530, 375), (60, 2), 1), (n6, (60, 560, 530, 589), (60, 44), 1)), '6.2', NK(275), [], ['suyun hangi özellikleri ile açıklanabilir'], '“Özellikleri” diyor. Birden çok özellik yaz!',
   [((87, 78, 435, 194), ['*Buzun yoğunluğu sudan düşüktür.* Buz yüzeyde kalır, göl dipten donmaz.', '*Buz yalıtım sağlar.* Üstteki tabaka alttaki suyun daha fazla soğumasını engeller.', '*Suyun özgül ısısı yüksektir.* Su sıcaklık değişimine dirençlidir, canlıları ani değişimden korur.'], 17)],
   'Tek özellik yazmak kısmi puandır.', True),
 O('9.1.5', '', n7, 7, (40, 50, 530, 352), ['klorofilin sentezinde', 'hemoglobinin'], 'Sonraki soru bu tablodan. Aynı mineral, farklı görevler!'),
 S('9.1.5', '', nb(330, (n7, (60, 92, 520, 350), (178, 2), .46), (n7, (60, 356, 530, 386), (60, 122), 1)), 7, NK(330), [], ['canlılar için önemini, eksikliğinde'], 'İki mineral, iki canlı grubu, görev VE eksiklik!',
   [((87, 156, 435, 172), ['*Bitkilerde:* Magnezyum klorofilin yapısına katılır, demir klorofilin sentezinde görev alır. Eksikliklerinde yapraklar sararır, fotosentez yavaşlar.', '*İnsanlarda:* Magnezyum eksikliğinde kas ve sinirlerin çalışması aksar. Demir eksikliğinde hemoglobin azalır, dokulara az oksijen taşınır.', '*Sonuç:* Aynı mineral farklı canlılarda farklı görev yapabilir.'], 15)],
   'Görevi yazdıktan sonra “eksik olursa” diye devam et.', True),
]
# Yeni sorularla aynı şeyi sorduğu için çıkarılan eski sorular (çıktı, kökten bir parça); satırı silersen soru geri gelir
CIKAN = {
 ('9.1.2', 'yöntemlerden örnekler vererek'),   # bilimde tek yöntem yoktur: 2.2’deki 1. iddia ile aynı
 ('9.1.4', 'canlı veya cansız olarak sınıflandırılamamasının'),   # virüs canlı mı: 3.2, 4.2 ve 5.2 ile aynı
 ('9.1.5', 'günlük hayattan ör'),   # yüzey gerilimi: 6.1 ile aynı
}
SORULAR = [q for k in CIKTI for q in YENI + [q for q in SORULAR if (q['kod'], (q['kok'] or [''])[0]) not in CIKAN] if q['kod'] == k[0]]      # her çıktıda önce yeni sorular
