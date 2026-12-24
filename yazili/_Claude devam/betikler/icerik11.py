"""11. sınıf, 1. dönem 2. yazılı. Biçim için icerik9.py ve icerik10.py'ye bak."""
from icerik9 import S, O, A, B, C, KURAL
from ortak import birles, ek
SINIF, MASKOT, AD = 11, 'noron', '11. Sınıf Biyoloji'
RENK = dict(dk1='2B1020', lt1='FFFFFF', dk2='5A1238', lt2='FBEFF5', accent1='B3246B', accent2='FFC24A', accent3='35CDBE', accent4='7A6070', accent5='F0703C', accent6='5B6BC0', hlink='B3246B', folHlink='7A6070')
CIKTI = [
    ('11.1.2', 'Bitkisel hormonların etkileri hakkında akıl yürütebilme', [0, 0, 0, 0, 1]),
    ('11.1.3', 'Bitkilerdeki tepki mekanizmalarını sınıflandırabilme', [1, 0, 1, 0, 0]),
    ('11.1.4', 'Bitkilerde yönelme hareketleriyle ilgili deney yapabilme', [0, 1, 0, 0, 0]),
    ('11.1.5', 'Duyu reseptörlerini ve duyu organlarını sınıflandırabilme', [1, 1, 1, 1, 1]),
    ('11.1.6', 'Hayvanlardaki sinir sistemi farklarıyla ilgili analojik akıl yürütebilme', [1, 2, 1, 1, 1]),
    ('11.1.7', 'İnsanda sinir sistemi yapısını çözümleyebilme', [1, 1, 2, 2, 2]),
    ('11.1.8', 'Refleks olayını yorumlayabilme', [1, 1, 0, 1, 1]),
    ('11.1.9', 'İskelet, kas ve eklemlerin eş güdümüyle ilgili eleştirel düşünebilme', [2, 2, 1, 2, 2])]
SENARYO_NOT = '11.1.5, 11.1.6, 11.1.7 ve 11.1.9 her senaryoda var. En çok soru 11.1.9 ve 11.1.7’den geliyor.'
ALT = '1. dönem 2. yazılıya hazırlık\nMEB’in yayımladığı 16 örnek soru, 2 ek soru\n8 öğrenme çıktısı'
TEKRAR = [('11.1.2 ve 11.1.4', 'Oksin gölgede birikir, gövde ışığa eğilir.'), ('11.1.3', 'Yön varsa tropizma, yoksa nasti.'),
          ('11.1.5', 'Yakına bakınca kas kasılır, mercek kalınlaşır.'), ('11.1.6', 'Hidrada merkez yok, omurgalıda beyin var.'),
          ('11.1.7 ve 11.1.8', 'Duyu, ara, motor. Miyelin hızlandırır.'), ('11.1.9', 'Biceps kasılırsa triceps gevşer.')]
KAPANIS = ('Tüm soruları tamamladın!', 'Zorlandığın soruları işaretle,\nyarın yalnızca onlara dön.\nSınavda başarılar!')
p2, p3, p4, p5, p6, p7 = [(C, 1, 1, i) for i in range(2, 8)]
duzenek = lambda x, y, o: (p5, (59, 350, 541, 518), (x, y), o)      # Went düzeneğinin alt yarısı
ab3 = (B, 1, 1, 3)

def tablo(k, y, sut, bas, sat, h):
    for j, a in enumerate(bas): k.kutu(sut[j], y, sut[j + 1], y + 21, dolgu=(.98, .88, .93)); k.yaz((sut[j] + sut[j + 1]) / 2, y + 15, a, b=True, orta=True)
    for i, a in enumerate(sat):
        Y = y + 21 + i * h; [k.kutu(sut[j], Y, sut[j + 1], Y + h) for j in range(len(bas))]; k.yaz(sut[0] + 8, Y + h / 2 + 4, a)
def ek1(k):
    k.yaz(20, 22, 'Bazı hayvanların sinir sistemi özellikleri aşağıda verilmiştir.')
    for i, (a, t) in enumerate((('a.', 'İp merdiven sinir sistemi'), ('b.', 'Sırt tarafında sinir kordonu, gelişmiş beyin'), ('c.', 'Merkezi olmayan sinir ağı'), ('d.', 'Karın tarafında sinir düğümlü (ganglionlu) sinir kordonu'))): k.yaz(34, 42 + i * 16, a, b=True); k.yaz(50, 42 + i * 16, t)
    k.yaz(20, 112, 'Canlıları bu özelliklerle eşleştiriniz.', b=True)
    tablo(k, 122, (20, 130, 180, 480), ('Canlı', 'Harf', 'Uyarıya nasıl tepki verir?'), ('Hidra', 'Planarya', 'Çekirge', 'Kurbağa'), 30)
    k.yaz(20, 285, 'Canlıları, sinir sisteminde merkezîleşme azdan çoğa doğru olacak şekilde sıralayınız.', b=True)
def ek2(k):
    for i, t in enumerate(('Bir öğrenci şu benzetmeyi yapıyor: “Hidranın sinir sistemi, yöneticisi olmayan bir', 'sohbet grubu gibidir; mesaj herkese gider. İnsanın sinir sistemi ise çağrı merkezi', 'gibidir; mesaj önce merkeze gelir, sonra doğru kişiye yönlendirilir.”')): k.yaz(20, 22 + i * 16, t)
    k.yaz(20, 78, 'Bu benzetmenin sinir sistemlerine uyan iki yönünü ve uymayan bir yönünü yazınız.', b=True)
    tablo(k, 90, (20, 130, 480), ('', 'Açıklama'), ('1. uyan yön', '2. uyan yön', 'Uymayan yön'), 68)

SORULAR = [
 O('11.1.2', '', p2, 2, (52, 66, 543, 460), ['olgunlaşma ve gelişim süreçlerini', 'döneminde giberellin uygular'], 'Sonraki soru bu metinden. Grupları tek tek karşılaştır!'),
 S('11.1.2', '', birles(C, 11, 595, 330, (p2, (75, 159, 525, 312), (70, 2), .52), (p2, (78, 318, 524, 454), (308, 2), .52), (p3, (59, 68, 545, 95), (59, 88), 1), (p3, (59, 101, 300, 116), (59, 121), 1), (p3, (59, 121, 201, 137), (59, 138), 1), (p3, (59, 248, 300, 263), (59, 225), 1), (p3, (59, 268, 201, 284), (59, 242), 1)),
   '2.2', (52, 0, 543, 330), [], ['gözlem ve ölçüm verilerinden', 'gelişimi üzerindeki etkilerini'], 'Hormonun adını yazmak yetmez, verileri kullan!',
   [((102, 157, 435, 66), ['Olgun elmanın salgıladığı *etilen* gazı kapalı poşette birikir ve olgunlaşmayı *hızlandırır.* 3. grupta olgun elma olmadığı için bu etki beklenmez.'], 15),
    ((102, 261, 435, 66), ['*Giberellin* uygulanan ağaçlarda ortalama çap *7,6 cm*, uygulanmayanlarda *5,8 cm*. Giberellin meyvenin irileşmesini sağlamıştır.'], 15)],
   'Grupları karşılaştır, 7,6 ile 5,8 değerlerini mutlaka yaz.', True),
 S('11.1.2', '', (A, 2, 2, 23, 12), 3, (48, 520, 552, 758), ['ham meyvelerin', 'canavar otunun engellenmesi', 'meyve kalitesi ve iriliğinin artırılması', 'erik ağacının çiçek açmasının'], ['bitkisel hormonların isimlerini'], 'IV’te anahtar kelime: “engellenmesi”.',
   [((88, 671, 455, 20), ['*Etilen:* Olgun meyveden çıkan gaz ham meyveyi olgunlaştırır.'], 14.5), ((88, 690, 455, 20), ['*Oksin:* Yapay oksinler yabancı ot ilacı olarak kullanılır.'], 14.5), ((88, 709, 455, 20), ['*Giberellin:* Meyvenin irileşmesini sağlar.'], 14.5), ((88, 728, 455, 20), ['*Absisik asit:* Tomurcuğun uyku hâlinde kalmasını sağlar.'], 14.5)],
   'Olgunlaşma etilen, irileşme giberellin, uyku hâli absisik asit.', sen=2),
 O('11.1.3', '', p4, 3, (52, 66, 545, 532), [], 'Sonraki soru bu görsellerden. Uyaranın yönü önemli mi?'),
 S('11.1.3', '', birles(C, 11, 595, 320, *[(p4, r, (x, 2), o) for r, x, o in (((59, 86, 299, 226), 56, .4), ((300, 86, 540, 226), 154, .4), ((59, 229, 299, 383), 252, .4), ((301, 229, 541, 383), 350, .4), ((176, 387, 416, 530), 448, .4))],
     (p4, (59, 540, 545, 632), (59, 72), 1), (p4, (59, 652, 545, 668), (59, 176), 1)), '3.1 ve 3.2', (52, 0, 547, 320), [], ['uyaranın yönüne bağlı olanlar ve uyaranın yönüne bağlı olmayanlar', 'bilimsel adlarıyla ifade ediniz'], 'Hareketin grubunu da bilimsel adını da yaz!',
   [((106, 129, 190, 26), ['*I, II ve V*'], 17), ((304, 129, 190, 26), ['*III ve IV*'], 17),
    ((102, 198, 435, 118), ['*I.* Uyaranın yönüne bağlı hareket: *tropizma*. Gövde ışığa yöneldiği için adı *fototropizma.*', '*III.* Uyaranın yönüne bağlı olmayan hareket: *nasti*. Yapraklar dokunmayla kapandığı için adı *sismonasti.*'], 16)],
   'Yön varsa tropizma, yoksa nasti. Önce grubu, sonra adı yaz.', True),
 O('11.1.4', '', birles(C, 11, 595, 345, (p5, (52, 66, 545, 220), (52, 2), 1), (p5, (59, 232, 541, 518), (140, 160), .64)), 4, (52, 0, 545, 345), ['oksin hormonunun difüzyonla agar bloklara aktarılması', 'koleoptilin dik uzaması hedeflenmiştir', 'koleoptilin sağa doğru yönelmesi hedeflenmiştir'], 'Sonraki iki soru bu deneyden. Üç grubu karşılaştır!'),
 S('11.1.4', '', birles(C, 11, 595, 320, duzenek(155, 2, .6), (p5, (59, 519, 545, 557), (59, 107), 1), (p5, (59, 564, 207, 579), (59, 149), 1), (p5, (59, 637, 207, 652), (59, 230), 1)), '4.1', (52, 0, 543, 312), [], ['kesik yüzeyin hangi', 'koleoptilin hangi bölgesine geçeceğini'], 'Bloğun yeri VE oksinin geçeceği bölge isteniyor!',
   [((102, 167, 435, 60), ['Blok, kesik yüzeyin *tamamını örtecek* şekilde ortalanır. Oksin koleoptilin *her yerine eşit* geçer.'], 15), ((102, 248, 435, 60), ['Blok, kesik yüzeyin yalnızca *sol tarafına* konur. Oksin ağırlıklı olarak *sol tarafa* geçer.'], 15)],
   'Sol taraf çok uzarsa filiz sağa eğilir. Yönü ters yazma!', True),
 S('11.1.4', '', birles(C, 11, 595, 320, duzenek(165, 2, .56), (p6, (59, 225, 545, 290), (59, 100), 1)), '4.3', (52, 0, 543, 318), [], ['oksin dağılımı ile hücre uzaması arasındaki ilişkiye', 'Deneyin karanlık ortamda yapılmasının'], 'Karanlık ortamın önemini yazmayı unutma!',
   [((102, 170, 435, 146), ['*Kontrol:* Oksin yok, belirgin uzama yok. Uzamayı oksin sağlar.', '*1. grup:* Oksin eşit dağılır, hücreler eşit uzar, koleoptil dik büyür.', '*2. grup:* Soldaki hücreler daha çok uzar, koleoptil sağa yönelir.', '*Karanlık:* Işığın etkisi dışlanır. Sonuç yalnızca oksin dağılımından kaynaklanır.', '*Sonuç:* Oksinin eşit olmayan dağılımı yönelmeye yol açar.'], 14.5)],
   'Kontrol grubuyla karşılaştırmayı mutlaka yaz.', True),
 S('11.1.5', '', birles(C, 11, 595, 352, (p7, (52, 66, 545, 172), (52, 2), 1), (p7, (52, 321, 545, 337), (52, 162), 1), (p7, (52, 485, 545, 501), (52, 293), 1)), '5.1, 5.2 ve 5.3', (52, 0, 547, 352), ['güneş ışığını', 'ekmek kokusunu', 'şarkıya', 'tuzlu tadını', 'sıcaklığını'], ['bilimsel ölçüt belirleyiniz', 'kendi gruplarınızı oluşturunuz', 'bir etiket veriniz'], 'Beş olay, beş duyu organı. Önce onları bul!',
   [((102, 110, 435, 50), ['*1. ölçüt:* Uyaranın kimyasal ya da fiziksel olması', '*2. ölçüt:* Reseptör türü'], 14.5),
    ((102, 180, 435, 112), ['*1. ölçüte göre:* Kimyasal: burun, dil. Fiziksel: göz, kulak, deri.', '*2. ölçüte göre:* Göz: fotoreseptör. Kulak: mekanoreseptör. Burun ve dil: kemoreseptör. Deri (sıcaklık): termoreseptör.'], 15),
    ((102, 311, 435, 40), ['Kimyasal uyaranı algılayanlar, fiziksel uyaranı algılayanlar; ışığa, mekanik etkiye, kimyasala ve ısıya duyarlı olanlar'], 14)],
   'Kulak sesi titreşim olarak algılar, bu yüzden mekanoreseptör taşır.', True),
 S('11.1.5', '', (A, 1, 1, 7), 7, (48, 458, 552, 775), ['karışık olarak'], ['doğru sıralamasını yazınız'], 'Hava, kemik, sıvı, sinir: sırayı böyle kur!',
   [((72, 676, 470, 96), ['*6 - 1 - 7 - 2 - 4 - 3 - 5 - 8 - 9*', 'Kulak zarı, orta kulak kemikleri, oval pencere, vestibular kanal, timpanik kanal, yuvarlak pencere, Corti organı, duyu sinirleri, talamus'], 17)],
   'Corti, titreşim kanallardan geçerken uyarılır. Bazı kaynaklar onu 4’ten önce yazabilir.', sen=1),
 S('11.1.5', '', (B, 1, 1, 5), 6, (48, 434, 552, 762), ['farklı mesafelerdeki nesnelere'], ['hangi durumlarda ve nasıl'], 'Durumu da yaz, nasıl olduğunu da!',
   [((72, 632, 470, 128), ['*K: Yakına bakış.* Kirpiksi kaslar kasılır, mercek bağları gevşer. Mercek kalınlaşır, ışığı daha çok kırar.', '*L: Uzağa bakış.* Kirpiksi kaslar gevşer, mercek bağları gerilir. Mercek incelir, ışığı daha az kırar.'], 16)],
   'Olayın adı göz uyumudur. Kas kasılınca bağ gevşer, ters yazma.'),
 S('11.1.6', '', ek(500, 330, ek1), 'ek', (0, 0, 500, 330), [], ['özelliklerle eşleştiriniz', 'azdan çoğa doğru'], 'Karın ve sırt farkını atlama!',
   [((149, 148, 28, 24), ['*c*'], 17), ((188, 148, 288, 24), ['Uyarı yayılır, bütün vücut tepki verir.'], 14), ((149, 178, 28, 24), ['*a*'], 17), ((188, 178, 288, 24), ['Baştaki sinir düğümleri uyarıyı değerlendirir.'], 14),
    ((149, 208, 28, 24), ['*d*'], 17), ((188, 208, 288, 24), ['Düğümler kendi bölgesini yönetebilir.'], 14), ((149, 238, 28, 24), ['*b*'], 17), ((188, 238, 288, 24), ['Uyarı beyin ve omurilikte değerlendirilir.'], 14),
    ((20, 296, 460, 30), ['*Hidra, planarya, çekirge, kurbağa*'], 17)],
   'Basitten karmaşığa gidildikçe sinir hücreleri baş bölgesinde toplanır.'),
 S('11.1.6', '', ek(500, 325, ek2), 'ek', (0, 0, 500, 325), ['mesaj herkese gider', 'mesaj önce merkeze gelir'], ['uyan iki yönünü ve uymayan bir yönünü'], 'İki uyan yön VE bir uymayan yön!',
   [((138, 116, 334, 62), ['*Merkez yok:* Hidrada uyarı, gruba giden mesaj gibi bütün vücuda yayılır.'], 15), ((138, 184, 334, 62), ['*Merkez var:* İnsanda uyarı beyin ve omurilikte değerlendirilir, ilgili organa iletilir.'], 15), ((138, 252, 334, 62), ['Bazı refleksler omurilikten yönetilir. Her mesaj beyindeki “merkezi” beklemez.'], 15)],
   'Eşleştirmeyi açık yaz: merkez beyin, mesaj impuls.'),
 S('11.1.7', '', (A, 1, 1, 4), 1, (48, 163, 552, 420), ['Bilinçli davranışları', 'hapşırma, aksırma', 'denge'], ['beyin kısımlarının isimlerini'], 'II’ye yalnızca “omurilik” yazma!',
   [((92, 354, 450, 21), ['*Uç beyin* (beyin kabuğu)'], 16), ((92, 374, 450, 21), ['*Omurilik soğanı*'], 16), ((92, 393, 450, 21), ['*Beyincik*'], 16)],
   'Solunum ve hapşırma omurilik soğanı, denge beyinciktir.', sen=1),
 S('11.1.7', '', (A, 1, 1, 10), 1, (48, 160, 552, 508), [], ['hangi nöronda daha hızlı', 'nedeniyle birlikte yazınız'], 'İki nöronun aksonuna bak. Ne farklı?',
   [((72, 410, 470, 96), ['*K nöronunda daha hızlıdır.* Aksonu miyelin kılıflıdır. İmpuls yalnızca *Ranvier boğumlarında* oluşur ve atlayarak ilerler.', 'L nöronu miyelinsizdir. İmpuls akson boyunca her noktada yeniden oluşur, bu yüzden yavaştır.'], 15)],
   '“Atlamalı iletim” ve “Ranvier boğumu” ifadeleri cevabını tamamlar.', sen=2),
 S('11.1.7', '', (A, 1, 1, 7), 6, (48, 160, 552, 415), ['asetilkolin nörotransmitter maddenin salgılanmasını'], ['hangi nöron çeşidini etkiler', 'Nedenini bir cümleyle'], 'Kasa emri götüren nöron hangisi?',
   [((72, 250, 470, 160), ['*Motor nöronu etkiler.*', 'Çünkü kasları uyaran asetilkolin, motor nöronun kasla bağlantı kurduğu uçtan salgılanır.', 'Asetilkolin salgılanmazsa kas uyarılamaz ve kasılamaz.'], 17)],
   'Neden için tek cümle isteniyor. İkinci cümle ek bilgidir.', sen=1),
 S('11.1.8', '', (A, 1, 2, 11), 3, (48, 402, 552, 720), [], ['nöronlarının isimlerini'], 'Yolu izle: elden omuriliğe, omurilikten kasa.',
   [((72, 608, 470, 108), ['*a: Duyu nöronu.* Uyarıyı derideki reseptörden omuriliğe taşır.', '*b: Ara nöron.* Omurilikte duyu ve motor nöronu bağlar.', '*c: Motor nöron.* Emri kol kasına taşır, el çekilir.'], 16)],
   'Hücre gövdesi omuriliğin dışındaki düğümde olan nöron duyu nöronudur.', sen=2),
 S('11.1.8', '', birles(B, 11, 595, 345, (ab3, (48, 182, 552, 214), (48, 2), 1), (ab3, (140, 222, 365, 372), (190, 35), .72), (ab3, (48, 388, 552, 493), (48, 145), 1)), 2, (48, 0, 552, 345), ['ayaklarını ileri doğru atmıştır', 'göz bebekleri büyümüştür', 'öksürmeye başlamıştır'], ['hangileri tarafından', 'Bu kısımların adlarını'], 'Üç refleks, üç ayrı merkez. Numara VE ad yaz!',
   [((72, 252, 470, 90), ['*Taha: V, omurilik.* Ani kol ve bacak hareketi reflekslerini yönetir.', '*Duygu: I, orta beyin.* Göz bebeği refleksini yönetir.', '*Nilüfer: II, omurilik soğanı.* Öksürme, hapşırma, yutma ve kusma reflekslerini yönetir.'], 15)],
   'Karanlıkta göz bebeği büyür, ışıkta küçülür. Merkezi orta beyindir.'),
 S('11.1.9', '', (A, 1, 2, 12), 5, (48, 402, 552, 660), [], ['eklem çeşitlerinin isimlerini'], 'Üç nokta: kafatası, omurga, diz.',
   [((293, 425, 250, 20), ['*Oynamaz eklem* (kafatası)'], 16), ((312, 504, 232, 20), ['*Yarı oynar eklem* (omurga)'], 16), ((303, 575, 240, 20), ['*Oynar eklem* (diz)'], 16)],
   'Omuz, dirsek ve parmaklar da oynar eklemdir.', sen=2),
 S('11.1.9', '', (A, 1, 2, 19), 7, (48, 160, 552, 316), [], ['bir örnek vererek çalışma prensibini'], 'Örnek VE çalışma prensibi isteniyor!',
   [((72, 182, 470, 130), ['*Örnek:* Kolun ön yüzündeki biceps ile arka yüzündeki triceps', '*Kol bükülürken* biceps kasılır, triceps gevşer.', '*Kol açılırken* triceps kasılır, biceps gevşer.', '*Prensip:* Biri kasılırken diğeri gevşer, yani zıt çalışırlar.'], 16)],
   'Aynı yönde çalışan kaslara ise sinerjist denir. İkisini karıştırma.', sen=3),
 S('11.1.9', '', (A, 1, 2, 7), 7, (48, 456, 552, 592), [], ['tablodaki özellikler bakımından karşılaştırarak'], 'Kalp kası bantlıdır ama istemsiz çalışır!',
   [((x, y, 100, 15), ['*' + t + '*' if v else t], 11.5) for y, r in ((510.5, ('Silindirik, dallı', 'Uzun, silindirik', 'Mekik')), (526, ('1 ya da 2', 'Çok', '1')), (541, ('Var', 'Var', 'Yok')), (556.5, ('İstemsiz, ritmik', 'İstemli, hızlı', 'İstemsiz, yavaş')), (572, ('Otonom', 'Somatik', 'Otonom'))) for x, t, v in zip((233, 338, 442), r, (r[0] in ('Var', 'İstemsiz, ritmik'), 0, 0))],
   'Kalp kası: çizgili kas gibi bantlı, düz kas gibi istemsiz.', sen=1),
]
