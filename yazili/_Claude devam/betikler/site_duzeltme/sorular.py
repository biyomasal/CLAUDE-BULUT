"""Sitedeki 1. dönem 1. yazılı PDF'lerinde değişen sorular. {(kazanım, no): (soru, cevap, puanlama)}
Dayanak: 2026 programı ve 2026-2027 MEB ders kitapları (sayfalar yorumlarda)."""
def P(t, k, s='Hatalı veya boş yanıtlar.'): return f'Tam Puan: {t}\nKısmi Puan: {k}\nSıfır Puan: {s}'
Y = {
# ---- 9.1.1 (kitap s. 18-19)
('9-1-1', 3): ('''Gregor Mendel, 1865 yılında bezelyeler üzerinde yaptığı çalışmalarla bazı özelliklerin ebeveynden yavrulara belirli kalıplar içinde aktarıldığını göstermiştir. Bu çalışmalar, kalıtım kurallarının belirlenmesini sağlamıştır.

Kalıtım kurallarının belirlenmesinin insan hayatına katkılarından ikisini gerekçeleriyle birlikte açıklayınız.''',
'''• Sağlık: Kalıtsal hastalıkların nesilden nesile nasıl aktarıldığı anlaşılmıştır. Böylece hastalığın çocuklarda görülme olasılığı önceden değerlendirilebilir.
• Tarım ve hayvancılık: İstenen özelliklere sahip bireyler seçilerek üretilebilir. Böylece daha verimli bitki ve hayvanlar elde edilir.
(Genetik biliminin gelişmesine temel oluşturması da kabul edilir.)''',
P('İki katkıyı gerekçesiyle açıklayan yanıtlar.', 'Tek katkıyı açıklayan ya da gerekçe yazmayan yanıtlar.')),
('9-1-1', 4): ('''Polimeraz zincir reaksiyonu (PCR), belirli bir DNA dizisini milyonlarca kez çoğaltmak için kullanılan bir tekniktir. Bu teknik 1985 yılında geliştirilmiştir.

Çok az miktardaki DNA'nın çoğaltılabilmesi insan hayatına hangi katkıları sağlamıştır? İki katkıyı örnek vererek açıklayınız.''',
'''• Hastalıkların tanısı: Hastadan alınan örnekte çok az bulunan virüs ya da bakteri genetik materyali çoğaltılarak hastalık erken belirlenir. Örnek: COVID-19 testleri.
• Adli olaylar: Olay yerindeki çok küçük bir kan ya da saç örneğinden elde edilen DNA çoğaltılarak kişinin kimliği belirlenebilir.
(Genetik araştırmaların hızlanması da kabul edilir.)''',
P('İki katkıyı örnekle açıklayan yanıtlar.', 'Tek katkıyı açıklayan ya da örnek vermeyen yanıtlar.')),
('9-1-1', 5): ('''Rekombinant DNA teknolojisi ile bir canlıya ait gen başka bir canlıya aktarılabilir. Bu teknolojiyle insana ait insülin geni bakterilere aktarılmış, bakterilerin insülin üretmesi sağlanmıştır. Daha önce insülin, sığır ve domuzların pankreasından elde ediliyordu.

a) Bu gelişmenin diyabet hastalarına sağladığı iki yararı yazınız.
b) Rekombinant DNA teknolojisinin sağlık dışında kullanıldığı bir alanı örnekle açıklayınız.''',
'''a) • İnsülin çok miktarda ve daha kolay üretilir; hastalar ilaca daha kolay ulaşır.
• Üretilen insülin insan insülini ile aynı olduğundan alerji gibi yan etkiler azalır.
b) Tarım: Zararlılara ya da kuraklığa dayanıklı bitkiler geliştirilir, ürün kaybı azalır.
(Endüstri: enzim ve benzeri ürünlerin bakterilere ürettirilmesi de kabul edilir.)''',
P('a’da iki yararı, b’de bir alanı örnekle yazan yanıtlar.', 'Bunların bir bölümünü doğru yazan yanıtlar.')),
('9-1-1', 8): ('''1796 yılında Edward Jenner, inek çiçeği materyalini bir çocuğa aşılayarak onu çiçek hastalığına karşı korumayı başarmıştır. Yaygın aşılama sonucunda çiçek hastalığı 1980 yılında yeryüzünden tamamen silinmiştir. Günümüzde mRNA teknolojisiyle geliştirilen aşılar da COVID-19 pandemisinin kontrol altına alınmasını sağlamıştır.

Aşıların bulunmasının bireye ve topluma sağladığı katkıları birer örnekle açıklayınız.''',
'''Bireye katkısı: Aşı olan kişi hastalığa karşı korunur ya da hastalığı daha hafif geçirir. Örnek: Jenner'in aşıladığı çocuğun çiçek hastalığından korunması.

Topluma katkısı: Aşılanan kişi sayısı arttıkça hastalığın yayılması azalır, salgınlar önlenir. Örnek: Çiçek hastalığının yeryüzünden silinmesi, COVID-19 pandemisinin kontrol altına alınması.''',
P('Bireye ve topluma katkıyı örnekle açıklayan yanıtlar.', 'Yalnızca birini açıklayan ya da örnek vermeyen yanıtlar.')),
# ---- 9.1.2 (kitap s. 23)
('9-1-2', 1): ('''Üç bilim insanı aynı kuş türünü araştırmıştır.
• Birincisi, kuşları iki yıl boyunca doğal ortamında gözlemlemiştir.
• İkincisi, laboratuvarda ışık süresinin ötüşe etkisini kontrollü deneyle incelemiştir.
• Üçüncüsü, elli yıllık göç kayıtlarını karşılaştırmıştır.
Bir öğrenci "Yalnızca ikinci çalışma bilimseldir, çünkü bilimsel yöntem deney yapmaktır." demiştir.

Öğrencinin bu ifadesini bilimin doğası açısından değerlendiriniz.''',
'''Öğrencinin ifadesi yanlıştır.
• Bilimde her çalışmada aynı basamaklarla uygulanan, evrensel olarak kabul edilen tek bir yöntem yoktur. Araştırma sorusuna göre farklı yöntemler kullanılır.
• Bilimsel bilgi gözlem ve çıkarımlara dayanır. Sistemli gözlem ve kayıtların karşılaştırılması da veri sağlar.
Bu nedenle üç çalışma da bilimseldir.''',
P('İfadenin yanlış olduğunu tek bir bilimsel yöntem olmadığını belirterek açıklayan yanıtlar.', 'İfadenin yanlış olduğunu yazıp gerekçeyi eksik bırakan yanıtlar.', 'İfadeyi doğru bulan veya boş yanıtlar.')),
# ---- 9.1.3 (kitap s. 30-32)
('9-1-3', 6): ('''Hayvanlar üzerinde yapılan araştırmalarda hayvanlara gereksiz acı verilmemesi ve gerekenden fazla hayvan kullanılmaması beklenir.
Bir araştırma grubu yeni bir kremin etkisini denerken şunları yapmıştır:
I. 20 tavşan yeterli olduğu hâlde 150 tavşan kullanmıştır.
II. Ağrılı işlemlerde ağrı kesici uygulamamıştır.
III. Aynı bilgiye hücre kültürüyle ulaşılabileceğini bildiği hâlde bunu denememiştir.

Her bir davranışın neden etik dışı olduğunu ve yerine ne yapılması gerektiğini yazınız.''',
'''I: Gereğinden fazla hayvan zarar görmüştür. Güvenilir sonuç için yeterli olan en az sayıda hayvan kullanılmalıdır.
II: Hayvanlara gereksiz acı çektirilmiştir. Ağrı kesici ya da anestezi uygulanmalıdır.
III: Hayvan kullanmadan yapılabilecek bir çalışmada hayvanlar kullanılmıştır. Önce hücre kültürü gibi yöntemler denenmelidir.''',
P('Üç davranış için gerekçe ve doğru uygulamayı yazan yanıtlar.', 'Bir veya iki davranışı doğru açıklayan yanıtlar.')),
('9-1-3', 7): ('''"Türkiye'nin endemik bitkileri" konulu ödevini hazırlayan Kerem, internette bulduğu bir makalenin bazı paragraflarını ve fotoğraflarını kaynak göstermeden raporuna eklemiştir. Ayrıca raporunun daha bilimsel görünmesi için yapmadığı bir anketin sonuçlarını tabloya yazmıştır.

Kerem'in bilim etiğine uymayan iki davranışını belirleyiniz. Bu davranışların yerine ne yapması gerektiğini açıklayınız.''',
'''1. Başkasına ait metin ve fotoğrafları kaynak göstermeden kullanmıştır. Yararlandığı bütün bilgi ve görsellerin kaynağını göstermelidir.

2. Yapmadığı anketin sonuçlarını yapılmış gibi yazmıştır. Anketi gerçekten uygulamalı, yalnızca topladığı verileri olduğu gibi raporlamalıdır.''',
P('İki davranışı belirleyip doğrusunu açıklayan yanıtlar.', 'Tek davranışı belirleyen ya da doğrusunu yazmayan yanıtlar.')),
('9-1-3', 8): ('''Bilimsel araştırmalarda karşılaşılan bazı durumlar verilmiştir.
I. Araştırmacı, hipotezini desteklemeyen ölçümleri tablosundan çıkarmıştır.
II. Çalışmaya hiç katkısı olmayan bölüm başkanı makaleye yazar olarak eklenmiştir.
III. Hiç yapılmamış bir deneyin verileri rapora yazılmıştır.
IV. Bir başka bilim insanının yöntemi, kaynak gösterilmeden araştırmacının kendi yöntemi gibi sunulmuştur.

Her durumun bilim etiğine neden aykırı olduğunu birer cümleyle açıklayınız.''',
'''I: Sonuçlar seçilerek verildiği için okuyanlar yanıltılır. Desteklemeyen veriler de yayımlanmalıdır.
II: Yazarlık emeğe dayanır. Katkısı olmayan kişinin adı yazılmamalıdır.
III: Gerçek olmayan veriler bilimsel bilgiye duyulan güveni zedeler ve yanlış sonuçlara yol açar.
IV: Başkasının emeği sahiplenilmiştir. Yararlanılan kaynak gösterilmelidir.''',
P('Dört durumu da doğru açıklayan yanıtlar.', 'İki veya üç durumu doğru açıklayan yanıtlar.', 'Bir veya sıfır doğru açıklama.')),
# ---- 10.1.1 (kitap s. 19)
('10-1-1', 7): ('''Enerji açığa çıkaran tepkimelere ekzergonik, gerçekleşmesi için enerji gereken tepkimelere endergonik tepkime denir. Hücrede gerçekleşen bazı olaylar verilmiştir.
I. Glikozun hücresel solunumla parçalanması
II. Amino asitlerden protein sentezlenmesi
III. ATP'nin hidroliz edilmesi
IV. ADP'ye fosfat eklenerek ATP sentezlenmesi

a) Bu olayları ekzergonik ve endergonik olarak sınıflandırınız.
b) ATP'nin bu iki tepkime çeşidi arasındaki görevini açıklayınız.''',
'''a) Ekzergonik: I ve III
Endergonik: II ve IV

b) Ekzergonik tepkimelerde açığa çıkan enerjinin bir kısmı ATP'nin yapısında tutulur. ATP hidroliz edildiğinde açığa çıkan enerji, protein sentezi gibi endergonik tepkimelerde kullanılır. ATP böylece iki tepkime çeşidi arasında enerji aktarımını sağlar.''',
P('Dört olayı doğru sınıflandırıp ATP’nin görevini açıklayan yanıtlar.', 'Bölümlerden yalnızca birini doğru yanıtlayanlar.')),
# ---- 10.1.2 (kitap s. 25-26)
('10-1-2', 2): ('''Fotosentezde gerçekleşen bazı olaylar verilmiştir.
I. Suyun ışık enerjisiyle parçalanması
II. CO₂'den organik madde sentezlenmesi
III. Atmosfere O₂ verilmesi
IV. NADPH'ın hidrojenlerinin kullanılması
V. Klorofilin ışığı soğurması

a) Bu olayları ışığın kullanıldığı ve ışığın kullanılmadığı tepkimeler olarak sınıflandırınız.
b) Bu tepkimelerin kloroplastın hangi bölümünde gerçekleştiğini yazınız.''',
'''a) Işığın kullanıldığı tepkimeler: I, III, V
Işığın kullanılmadığı tepkimeler: II, IV

b) Işığın kullanıldığı tepkimeler: Granum
Işığın kullanılmadığı tepkimeler: Stroma''',
P('Beş olayı ve iki bölümü doğru yazan yanıtlar.', 'Bölümlerden yalnızca birini doğru yanıtlayanlar ya da 3-4 olayı doğru sınıflandıranlar.')),
('10-1-2', 3): ('''Bir bitki ışık altında fotosentez yaparken ışık kaynağı aniden kapatılmıştır. Işığın kullanılmadığı tepkimelerin kısa bir süre daha devam ettiği, sonra durduğu gözlenmiştir. Bu sırada ortamda yeterli CO₂ bulunmaktadır.

a) Işığın kullanılmadığı tepkimelerin bir süre sonra durmasının nedenini açıklayınız.
b) Fotosentezin iki evresi arasındaki madde alışverişini gösteren basit bir model çiziniz.''',
'''a) Bu tepkimeler ışığın kullanıldığı tepkimelerde üretilen ATP ve NADPH'a ihtiyaç duyar. Işık kesilince ATP ve NADPH üretilemez; var olanlar tükenince tepkimeler durur.

b) Işığın kullanıldığı tepkimeler
→ ATP ve NADPH →
Işığın kullanılmadığı tepkimeler
→ ADP, Pi ve NADP+ →
Işığın kullanıldığı tepkimeler''',
P('Nedeni açıklayıp iki yönlü madde alışverişini modelleyen yanıtlar.', 'Yalnızca nedeni açıklayan ya da modeli eksik çizen yanıtlar.')),
('10-1-2', 6): ('''Bir su bitkisi olan elodea ökaryot, siyanobakteri ise prokaryot hücre yapısına sahiptir. İki canlı da fotosentez yapar.

Fotosentezin iki evresinin bu canlılarda hücrenin hangi bölümünde gerçekleştiğini bir tablo çizerek karşılaştırınız. Kloroplastı olmayan siyanobakterinin fotosentez yapabilmesini açıklayınız.''',
'''Işığın kullanıldığı tepkimeler
• Elodea: Kloroplastın granumları
• Siyanobakteri: İçe doğru katlanmış hücre zarı bölümleri

Işığın kullanılmadığı tepkimeler
• Elodea: Kloroplastın stroması
• Siyanobakteri: Sitoplazma

Siyanobakteride klorofil bulunur. Katlanmış zarlar, kloroplastın iç zarlarının görevine benzer bir görev yaptığı için fotosentez gerçekleşir.''',
P('Tabloyu doğru dolduran ve siyanobakteriyi açıklayan yanıtlar.', 'Tablonun bir kısmını doğru yazan ya da açıklama yapmayan yanıtlar.')),
# ---- 10.1.4 (kitap s. 37-39)
('10-1-4', 4): ('''Kemosentez hakkında bazı ifadeler verilmiştir.
I. Kemosentez yapan canlılar bulundukları ekosistemin üreticileridir.
II. Kemosentez yalnızca gece gerçekleşir.
III. Kemosentezde klorofil pigmenti görev alır.
IV. Kemosentezde gerekli enerji, inorganik maddelerin oksitlenmesiyle sağlanır.

Yanlış olan ifadeleri belirleyiniz ve doğru şekilde yeniden yazınız.''',
'''Yanlış ifadeler: II ve III

II: Kemosentezde ışık enerjisi kullanılmadığı için olay gece gündüz fark etmeden gerçekleşebilir.

III: Kemosentez yapan canlılarda klorofil bulunmaz; kemosentezde ışık soğurulmaz.''',
P('İki yanlış ifadeyi bulup doğrusunu yazan yanıtlar.', 'Tek ifadeyi düzelten ya da yalnızca numaraları yazan yanıtlar.')),
('10-1-4', 8): ('''Bir araştırmacı, aynı türden bakterileri dört ortamda bekletmiş ve organik besin üretilip üretilmediğini incelemiştir. Bütün ortamlarda yeterli CO₂, su ve oksijen vardır.
1. ortam: Işık var, hidrojen sülfür (H₂S) var → Besin üretilmiştir.
2. ortam: Işık yok, H₂S var → Besin üretilmiştir.
3. ortam: Işık var, H₂S yok → Besin üretilmemiştir.
4. ortam: Işık yok, H₂S yok → Besin üretilmemiştir.

a) Bu bakterilerin besin üretme şeklini gerekçesiyle belirleyiniz.
b) H₂S'nin bu olaydaki görevini yazınız.''',
'''a) Kemosentez. Bakteriler karanlıkta da besin üretebilmiş, yani ışığa ihtiyaç duymamıştır. H₂S olmadığında ise ışık olsa bile besin üretememiştir.

b) H₂S oksitlenir. Bu sırada açığa çıkan kimyasal enerji ATP sentezinde kullanılır; bu enerjiyle organik besin üretilir.''',
P('Kemosentezi iki ortamı karşılaştırarak gerekçelendiren ve H₂S’nin görevini yazan yanıtlar.', 'Yalnızca kemosentez yazan ya da tek bölümü yanıtlayanlar.')),
('10-1-4', 9): ('''Üç canlının beslenme özellikleri verilmiştir.
K canlısı: Işık enerjisini kullanarak CO₂'den organik besin üretir.
L canlısı: İnorganik maddeleri oksitleyerek elde ettiği enerjiyle CO₂'den organik besin üretir.
M canlısı: Organik besinleri dışarıdan hazır alır.

a) Bu canlıları fotoototrof, kemoototrof ve heterotrof olarak adlandırınız.
b) K ve L canlılarının ortak bir özelliğini ve onları birbirinden ayıran bir özelliği yazınız.''',
'''a) K: Fotoototrof
L: Kemoototrof
M: Heterotrof

b) Ortak özellik: İkisi de inorganik maddelerden organik besin üretir (ototrof, üretici).
Farklı özellik: K ışık enerjisini, L inorganik maddelerin oksitlenmesiyle açığa çıkan kimyasal enerjiyi kullanır.''',
P('Üç canlıyı doğru adlandırıp ortak ve farklı özelliği yazan yanıtlar.', 'Bölümlerden yalnızca birini doğru yanıtlayanlar.')),
('10-1-4', 10): ('''Bir öğrenci "Güneş ışığı olmayan bir yerde üretici canlı yaşayamaz, bu nedenle orada besin zinciri de oluşamaz." demiştir.

Öğrencinin bu görüşünü kemosentez olayından yararlanarak değerlendiriniz. Görüşünüzü destekleyen bir ortam örneği veriniz.''',
'''Öğrencinin görüşü yanlıştır.
Bazı prokaryotlar, inorganik maddeleri oksitleyerek elde ettikleri enerjiyle ışık olmadan organik besin üretir. Kemosentez yapan bu canlılar üreticidir; besin zinciri onlarla başlar.
Örnek ortam: Işık almayan okyanus tabanındaki hidrotermal bacalar. (Derin denizlerin ve bataklıkların dibindeki oksijensiz çamur tabakaları da kabul edilir.)''',
P('Görüşün yanlışlığını kemosentezle açıklayıp örnek ortam yazan yanıtlar.', 'Açıklama ya da örnekten yalnızca birini yazan yanıtlar.', 'Görüşü doğru bulan veya boş yanıtlar.')),
# ---- 10.1.5 (kitap s. 41-46)
('10-1-5', 2): ('''İnsan vücudunda bir akyuvar hücresinin bakteriyi yok etmesi sırasında gerçekleşen olaylar karışık olarak verilmiştir.
I. Koful ile lizozom birleşir.
II. Atıklar ekzositozla hücre dışına atılır.
III. Bakteri, hücre zarından koful oluşturularak endositozla hücreye alınır.
IV. Enzimler bakterinin yapısındaki büyük molekülleri yapı taşlarına parçalar.

a) Olayları gerçekleşme sırasına göre yazınız.
b) Görülen sindirim çeşidini gerekçesiyle belirtiniz.''',
'''a) III – I – IV – II

b) Hücre içi sindirim. Çünkü bakteri hücre içine alınmış ve hücrenin içindeki kofulda, lizozomdan gelen enzimlerle parçalanmıştır.''',
P('Sıralamayı ve sindirim çeşidini gerekçesiyle doğru yazan yanıtlar.', 'Bölümlerden yalnızca birini doğru yanıtlayanlar ya da gerekçe yazmayanlar.')),
('10-1-5', 4): ('''Aşağıda bazı canlılar ve hücreler verilmiştir.
Amip, öglena, çürükçül bakteri, sünger, kurt, insan akyuvar hücresi, inek

a) Bunları besinlerini hücre içi sindirimle ve hücre dışı sindirimle parçalayanlar olarak sınıflandırınız.
b) Ölü bir ağaç gövdesinin zamanla çürümesini sağlayan sindirim çeşidini gerekçesiyle yazınız.''',
'''a) Hücre içi sindirim: Amip, öglena, sünger, insan akyuvar hücresi
Hücre dışı sindirim: Çürükçül bakteri, kurt, inek

b) Hücre dışı sindirim. Çürükçül canlılar enzimlerini hücre dışına salgılar; ağacın yapısındaki büyük molekülleri dış ortamda küçük moleküllere parçalar.''',
P('Yedi örneği doğru sınıflandırıp b’yi gerekçesiyle yazan yanıtlar.', '4-6 örneği doğru sınıflandıran ya da yalnızca b’yi yanıtlayanlar.', '0-3 doğru sınıflandırma.')),
('10-1-5', 6): ('''Üç memelinin bağırsak uzunluğunun vücut uzunluğuna oranı verilmiştir.
K canlısı: Yaklaşık 4 kat
L canlısı: Yaklaşık 20 kat
M canlısı: Yaklaşık 8 kat
Bu canlılardan biri etçil, biri otçul, biri hepçildir.

a) Her canlının beslenme şeklini yazınız.
b) Otçul canlının bağırsağının daha uzun olmasının nedenini açıklayınız.''',
'''a) K: Etçil
L: Otçul
M: Hepçil

b) Bitkisel besinler selüloz içerir ve ete göre daha zor sindirilir. Uzun bağırsak, besinin sindirim kanalında daha uzun süre kalmasını sağlar. Böylece besin daha iyi sindirilir ve emilir.''',
P('Üç canlıyı doğru eşleştirip nedeni açıklayan yanıtlar.', 'Bölümlerden yalnızca birini doğru yanıtlayanlar.')),
('10-1-5', 10): ('''Omurgalı hayvanlarda mide ile ilgili bazı ifadeler verilmiştir.
I. Mide, besinlerin geçici olarak depolandığı yerdir.
II. Midede yalnızca mekanik sindirim gerçekleşir.
III. Bütün omurgalılarda mide aynı sayıda bölmeden oluşur.
IV. Midenin asidik ortamı, besinlerle gelen bakterilerin yok edilmesini sağlar.

Yanlış olan ifadeleri belirleyiniz. Bu ifadelerin neden yanlış olduğunu açıklayınız.''',
'''Yanlış ifadeler: II ve III

II: Midede mekanik ve kimyasal sindirim birlikte gerçekleşir. Kaslar besini mide öz suyuyla karıştırır, enzimler kimyasal sindirimi sağlar.

III: Midenin yapısı beslenme şekline göre değişir. Örneğin ineğin midesi dört, insanın midesi tek bölmelidir.''',
P('İki yanlış ifadeyi bulup nedenini açıklayan yanıtlar.', 'Tek ifadeyi açıklayan ya da yalnızca numaraları yazan yanıtlar.')),
# ---- 11.1.1 (kitap s. 18-19)
('11-1-1', 6): ('''Hayvanlarda tepkiler genellikle sinir sistemi ve hormonların etkileşimiyle ortaya çıkar. Bitkilerde ise sinir sistemi bulunmaz.

a) Hayvanlarda sinir sistemiyle ve hormonlarla verilen tepkileri iletim şekli ve hız bakımından karşılaştırınız.
b) Sinir sistemi bulunmayan bitkilerin uyaranlara nasıl tepki verdiğini bir örnekle açıklayınız.''',
'''a) Sinir sistemiyle: Uyartı sinir hücreleriyle iletilir, tepki hızlıdır.
Hormonlarla: Kimyasal haberciler hedef hücrelere taşınır, tepki genellikle daha yavaştır.

b) Bitkiler elektriksel sinyaller, turgor basıncı değişimi ve hormonlarla tepki verir. Örnek: Uyku çiçeğinin yapraklarını turgor basıncı değişikliğiyle gece kapatması. (Bitki gövdesinin hormonların etkisiyle ışığa yönelmesi de kabul edilir.)''',
P('İki ölçütle karşılaştırma yapan ve bitkiler için örnek veren yanıtlar.', 'Bölümlerden yalnızca birini doğru yanıtlayanlar.')),
('11-1-1', 10): ('''Hormonlar hem bitkilerde hem hayvanlarda bulunan kimyasal habercilerdir.

a) Bitki ve hayvan hormonlarının ortak özelliklerinden ikisini yazınız.
b) Hormonların bitkilerdeki görevlerine iki örnek veriniz.''',
'''a) • Canlı tarafından düşük derişimlerde sentezlenir.
• Hedef hücre ve dokulara taşınarak etki gösterir.
(Hücre ve dokular arasında iletişimi sağlaması da kabul edilir.)

b) • Büyümeyi düzenlemek
• Işığa yönelme gibi yönelim hareketlerini sağlamak
(Su dengesinin düzenlenmesi de kabul edilir.)''',
P('İki ortak özelliği ve iki görevi doğru yazan yanıtlar.', 'Bunların bir kısmını doğru yazan yanıtlar.')),
}
