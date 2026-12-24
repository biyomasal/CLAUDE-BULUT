# Devam notu (24.12.2026)

Yeni oturumda Claude'a şunu yaz: "_Claude devam klasöründeki DEVAM NOTU.md dosyasını oku ve kaldığın yerden devam et." YAZILI klasörünü de ekle; soru PDF'leri orada.

## Biten işler
- PDF adları düzenlendi. Soru - öğrenme çıktısı çizelgeleri ve senaryo dosyaları 9, 10, 11, 12 klasörlerinde.
- 9, 10 ve 11. sınıf için eski biçimli "1. Dönem 2. Yazılı Hazırlık Sunumu" hazır (47, 53 ve 57 slayt).
- 9. sınıfın yeni biçimli sunumu (29 slayt) ve videosu (yaklaşık 11 dakika) hazır: "Biyoloji 9 - 2026-2027 - 1. Dönem 2. Yazılı MEB Soruları (hareketli)", .pptx ve .mp4.
- 10 ve 11. sınıf da aynı biçimde hazır (32 ve 34 slayt, videolar yaklaşık 11'er dakika). Her birinde 16 MEB sorusu ve 2 ek soru var.

## Kararlar (öğretmenin istekleri)
- Yanıtlar ve içerik Türkçe olacak. Seslendirme olmayacak (videoda yalnızca kısa ses efektleri var).
- Maskotlu kart biçimi ileride KENDİ örnek sorularımız için kullanılacak.
- MEB örnek soruları yeniden yazılmayacak: PDF'den birebir ekran görüntüsü alınacak, cevap görüntünün üzerine yazılacak.
- Videoda geçişler, işaretlemeler ve uyarılar hareketli ve eğlenceli olacak.
- Dil çocuksu olmayacak: "Hücre Dedektifi", "vaka" gibi ifadeler yok. Kapak: sınıf adı, "1. dönem 2. yazılıya hazırlık", "MEB’in yayımladığı 18 örnek soru", "4 öğrenme çıktısı".
- "Sen. 1" değil "Senaryo 1" yazılacak. Soru ekranında yalnızca "SORU 3" yazacak, eğlenceli başlık olmayacak.
- Alttaki kaynak yalnızca "MEB örnek sorusu, 2023-2024". PDF görüntüsündeki soru numaraları (1., 3.1. gibi) kapatılacak.
- Bu hazırlık 9, 10 ve 11 için; 12 hariç. Sorular senaryodaki 1. dönem 2. yazılı çıktılarına göre seçiliyor.

## Sıradaki iş
1. Öğretmen 10 ve 11'i incelesin, düzeltme isterse icerik10.py ya da icerik11.py'de yapılıp ikisi yeniden üretilsin.

## Öğretmenin bakması gereken cevaplar
- 9. sınıfta "Önerilen cevap" yazan 10 soru: PDF'de resmî çözüm yok. "MEB çözümüne uygun" yazan 8 sorunun cevabı 2026-2027 PDF'indeki çözümden kısaltıldı.
- 10 ve 11'de "MEB çözümüne uygun" yazan 5'er soru 2026-2027 çözümüne dayanıyor; "Önerilen cevap" yazan 13'er soruda resmî çözüm yok.
- 11. sınıf sunumunda soru 2 (canavar otu, oksin), 7 (Corti'nin sırası) ve 15 (Taha'nın refleksi, omurilik).
- 10.1.8 ve 11.1.6 için MEB sorusu olmadığından ikişer ek soru yazıldı.

## Teknik
- 10 ve 11'in bazı soruları başka sınıfın PDF'inden: `pdf` demetinin 5. ögesi kaynak sınıf. Uzun sorularda `birles()` aynı sorunun parçalarını (görsel, kök, tablo) boşlukları atarak tek kâğıda dizer; `ek()` kendi yazdığımız soruyu çizer.
- El yazısı yazı tipi ElYazisi.ttf, Patrick Hand'e alt simge rakamları ve ok eklenerek üretildi.
- `python kontrol.py 10 <YAZILI klasörü>` işaret ve sığma denetimi yapar.
- Yeni biçim: icerik9.py (PDF konumları, işaretler, cevaplar), ortak.py, video.py, sunum.py.
  - `python sunum.py 9 <YAZILI klasörü> cikti.pptx`
  - `python video.py 9 <YAZILI klasörü> cikti.mp4` (`--kare` eklenirse yalnızca kontrol kareleri üretir)
- Eski biçim: motor.py, d9/d10/d11.py, crop.py, montaj.py, goster.ps1.
- Gerekenler: Python 3.12+, python-pptx, PyMuPDF, Pillow, numpy, ffmpeg. PowerPoint gerekmez. Yazı tipleri betikler/fontlar içinde (OFL lisanslı).
