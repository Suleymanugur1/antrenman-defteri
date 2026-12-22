# Geliştirme listesi

Sahibi: Süleyman Uğur. Uygulama kardeşi ve tanıdıkları tarafından da kullanılacak; kişisel bilgi koda gömülmez.

## Değişmez kurallar

- **Bütçe Defteri deposuna (Suleymanugur1/Butce-takibi-) kesinlikle dokunulmaz:** değiştirme, push, issue yok. Yalnız bu depo.
- Arayüz Türkçe; **hareket adları İngilizce** (açıklamalar Türkçe).
- **Giriş az olmalı.** Yeni özellik elle giriş yükü getiriyorsa isteğe bağlı olsun ya da hiç eklenmesin.
- Antrenman kararları "Kanıta Dayalı Antrenman Bilimi" kitabına dayanır; her kural yanında kanıt düzeyi (M-A, M-B, P-B, UG vb.) gösterilir. Kitapta olmayan eşik "uygulamanın eşiği" diye belirtilir, sayı uydurulmaz.
- Renkler ciddi ve sağlam: kil kırmızısı vurgu, lacivert destek, kâğıt zemin; pastel yok, emoji ikon yok.
- Veriler yalnız telefonda (localStorage); bulut, hesap, analitik yok.
- **Güncelleme:** APK açılışta günde bir kez GitHub'daki son sürümü denetler, yeni sürüm varsa yeniliklerle birlikte sorar ("İndir ve güncelle" / "Sonra"; Sonra 3 gün susar). Profil'de sürüm numarası ve elle "Güncelleme var mı?" düğmesi var. Yenilikler CHANGELOG.md'nin en üstteki 6 satırından gelir: **yeni satırları en üste, kullanıcının anlayacağı dille yaz.**
- **İstenmeyenler:** SMS okuma, sohbet botu, sosyal paylaşım, reklam.
- Web sürümü (claude.ai artifact) aynı `www/index.html` ile çalışır; `NATIVE()` dalları bozulmamalı.
- **Hedef kullanıcı bilgili (Süleyman, 2026-12-10):** uygulamayı antrenmanı bilen, "beyni olan" insanlar kullanacak; yeni başlayan / teknolojiyle arası zayıf kullanıcı testi gerekmez. Yine de kolaylaştırıcılar (dokunuş azaltma, kısayol) önceliklidir. Kullanıcı testleri aynı anda değil sırayla, tek ajanla yapılır (kota).
- **Her gece oturumunda kullanıcı testi zorunlu (Süleyman istedi, 2026-12-09):** iş yapmadan önce ve sonra ayrı bir ajana (kodu görmemiş) kullanıcı testi yaptır. Ajan Playwright ile 360 ve 390 px'te, açık ve koyu modda, en az üç kullanıcı gibi davransın: (1) yeni kuran kardeş (kadın/erkek, tenis yok, salon 3 gün), (2) Süleyman (tenis 3 gün + salon 3 gün, Garmin, iş sayacı açık), (3) hiç programı olmayan, yalnız takvim kullanan. Her biri: ilk kurulum, program kurma, seans kaydı (liste ve salon modu), yarım seans, geçmiş güne dokunma, ayarlar, yedek alma/yükleme. Bulduğu hataları "kesin/muhtemel" diye sıralasın; kesin olanlar o gece düzeltilsin, smoke testine adım eklensin, kalanlar bu dosyanın "Denetim" bölümüne yazılsın.

## Süleyman'ın geri bildirimleri (kullanırken; bakım gecesinde ÖNCE bunlar)
Süleyman uygulamayı kullanırken takıldığı yerleri buraya yazar (ya da sohbette söyler, oturum buraya ekler). Yapılan satırın üstünü çiz.
- (henüz yok)

## GECE SIRASI (2026-12-09 gecesi; bu sıra aşağıdaki bütün listelerin önüne geçer)
0. ~~Başta kullanıcı testi (kurallardaki 3 kullanıcı); kesin hataları düzelt.~~ (yapıldı)
1. ~~Önerilerin doğruluğunu kitaptan test et~~ (yapıldı 2026-12-09: 29 FARKLI madde düzeltildi; tests/oneriler.json + tests/oneriler.py, smoke sonunda çalışır). Kalan: kitapta olmayıp etiketsiz duran ~20 metin/sayı (güç/kemik/denge/tenis/kondisyon yardımcı dozları, yüzme notları, BMI ≥30 eşiği, uyum %60) "uygulamanın seçimi" diye etiketlenmeli; sıçrama testinde ortalama girişi.
2. Hayat takibi kalanları: ~~dirsek/ağrı takibi, kordaj hatırlatması, sebze-meyve alışkanlığı~~ (yapıldı 2026-12-09; ağrı seans sonu kartında, Profil'den açılır). Kalan: piyano/kitap günlüğü (eleştirmen: en sona; kitap adı otomatik dolsun, yalnız sayfa/dakika sorulsun).
3. Freeletics maddeleri: ~~seans sonu Kolay/Tam/Zor~~ (yapıldı: RIR girilmemişse Kolay +1 basamak, Zor artışı durdurur; tek dokunuş kayıt, ağrılı seans, aralık altı ve tek set hariç), ~~"ekipman yok" modu ("Evdeyim"; 30 dk için mevcut "Kısa seans"), blok sonu ek hedef sorusu~~ (yapıldı 2026-12-09).
4. ~~Seans sonu özet kartı, kas toparlanma haritası (Atlas, 72 sa), hareket notu (profile.exNotes)~~ (yapıldı 2026-12-09).
5. ~~Rehabilitasyon ve koruma modülü~~ (ilk sürüm yapıldı 2026-12-09: data.json `rehab`, 6 bölge, evreler elle ilerler; profile.rehab={b,e,d}). ~~Kartı olmayan 12 hareket için teknik kartı~~ (yapıldı 2026-12-09: 11 yeni kart + full can kartı; omuz, diz önü, Aşil, bel evrelerine girdi; `set`/`tekrar` alanları dozdan önce gelir). Kalan: ertesi sabah ağrısına göre otomatik evre önerisi; kasık ve diz önü kaynakta zayıf.
6. İlk açılış tanıtımı, turnuva modu, kayak hazırlığı, uyku-performans, büyük yazı/tema, uzun basma kısayolları, widget.
7. Denetim kalanları (seans düzenleme, program sayfası katlanır günler, hareket çeşidi seçimi, kelime birliği).
Sonda yeniden kullanıcı testi. Her iş bitince ayrı push (derleme sürümü artar); yarım iş push edilmez.

## Süleyman onayladı (2026-12-09 sabah): kolaylaştırıcılar — "hepsini yapabilirsin"
1. ~~"Hastayım / ara verdim"~~ (yapıldı 2026-12-09: Bugün → "Ara / hastayım", profile.pauses; arada spor alışkanlıkları beklenmez; 14+ gün salon arasından sonra 1 hafta, 28+ günde 2 hafta yük artmaz ve 1 set az — B12 §14 M-D, süreler uygulamanın eşiği; hastalıkta B33A boyun altı kuralı) program duraklar; dönüşte ilk seans yükleri ara süresine göre düşük önerilir (kitapta eşik yoksa "uygulamanın eşiği"); seri bozulmaz.
2. ~~Seansta "makine dolu"~~ (yapıldı: swapOnce, seans taslağında; kayıtta swapFrom silinir): hareketi o seanslık aynı gruptan alternatifle değiştir, programı değiştirme.
3. ~~Bildirimden işaretleme~~ (yapıldı: registerActionTypes AD_HAB/AD_HAB_F, notifAct; cihazda denenmedi): akşam hatırlatmasında "Yaptım" eylemi (alışkanlık / tek iş).
4. ~~Haftalık planı .ics~~ (yapıldı: icsText, oktet katlama, Share önce; Google Takvim Android .ics açmaz) olarak dışa aktar (telefon takvimine eklenir; bulut yok).
5. ~~Fizyoterapist/hekim raporu~~ (yapıldı: painReport, düz metin, Paylaş/Kopyala): bölgenin 4–8 haftalık ağrı eğilimi, rehab evresi, yükler; tek sayfa.
6. ~~Ayda bir yedek hatırlatması~~ (yapıldı: Bugün satırı, profile.lastBackup, yalnız APK) (tek bildirim; otomatik yedek değil).
7. ~~Seyahat modu~~ (yapıldı: travelSession, DBMAP) (otel salonu: dambıl + makine kısıtı).
8. ~~Ekran kapalıyken~~ (zaten vardı: restNotif) dinlenme bitti titreşimi (bildirimle).

## Hayat modülleri (Süleyman 2026-12-09: "hayatımın uygulaması olsun; Bütçe ayrı, ikisi yetsin")
Hepsi Profil'den açılır, varsayılan kapalı, veri yalnız telefonda, giriş en az. Bütçe deposuna dokunulmaz.
Önerilen sıra: 1 bakım/yenileme takvimi (araç muayene, sigorta, yağ, kombi, diş/göz, kan tahlili; tarih + periyot, Bugün'de çıkar), 2 belge son kullanma (pasaport, ehliyet, garanti; numara tutulmaz, 30 gün önce uyarı), 4 yıllık hedefler + aylık "neredeyim", 3 sağlık dosyası (randevu, seçili tahlil değerleri, aşı, isteğe bağlı ilaç/takviye listesi; hekime tek sayfa özet), 5 öğrenme günlüğü (piyano, kitap, dil), 6 kişiler (doğum günü, "uzun süredir aramadın"; rehber okunmaz), 7 tek satır günlük + isteğe bağlı 1–5 ruh hali, 8 yemek planı + alışveriş listesi (kalori yok), 9 odak sayacı (iş sayacına bağlı), 10 tekrarlayan ev işleri ("her X günde").
Yapılmayacak: ayrı görev listesi/ajanda (Todoist ve Google Takvim var), ekran süresi, sohbet botu.

## Sıradaki işler (öncelik sırasıyla)

1. ~~Duman testleri~~ (yapıldı: `python3 tests/smoke.py [klasör]`; CI'da derlemeden önce çalışır, yeni özellik ekleyince teste de adım ekle)
2. ~~Haftalık değerlendirme~~ (yapıldı: Bugün'de pazartesiden itibaren geçen hafta kartı; `weekReview(ws)`, `alerts(asOf)`; kapatılanlar `profile.wrSeen`) — eski not:: her pazartesi Bugün sekmesinde geçen haftanın özeti — seans sayıları, kilo eğilimi, tetiklenen karar ağaçları, tek değişiklik önerisi. Mevcut `alerts()` mantığını kullan.
3. ~~Programda egzersiz değiştirme~~ (yapıldı: Program'da her harekette "düzenle": set ±, aynı gruptan değiştir, çıkar; yeniden kurmadan önce onay) — eski not:: bir egzersize dokununca aynı kas grubundan Ek A seçenekleri; set sayısını değiştirme; egzersiz silme/ekleme.
4. ~~Hareket adına dokununca teknik kartı~~ (yapıldı; eşleşme data.json'da her Ek A satırının `card` alanında, elle denetlendi)
5. ~~Hatırlatma~~ (yapıldı: tek akşam hatırlatması, Profil'de aç/kapa ve saat; o gün iş kalmadıysa gönderilmez) — eski not:: @capacitor/local-notifications ile sabah kontrolü ve akşam alışkanlık hatırlatması; saatleri ayarlanabilir.
6. ~~Güncelleme denetimi~~ (yapıldı)
7. ~~Çevrimdışı yazı tipi~~ (yapıldı: www/fonts, @fontsource IBM Plex) — eski not:: IBM Plex dosyalarını `www/fonts` altına koy, Google Fonts bağlantısını kaldır (yalnız APK'da değil, ikisinde de çalışmalı).
8. **Karanlık tema denetimi** ve 360 px genişlikte taşma denetimi.
9. Ana ekran widget'ı (bugünün planı + alışkanlık sayısı) — büyük iş, en sona.

## Eleştirmen raporundan eklenenler (2026-12-08)

- ~~Tek dokunuşta ilerleme hatası~~ (yapıldı: "Önerilen gibi yaptım" çift ilerlemeyle yükü artırır; `oneTap` seanslar plato ağacına girmez)
- ~~Yarım seans telefonda saklanır~~ (yapıldı: `ad-draft`)
- ~~Bugün sekmesi sadeleşti~~ (yapıldı: kesirli set çubukları Program'a, geçmiş 5 satır + "Tümünü göster")
- ~~Alışkanlık varsayılanları geneldir~~ (yapıldı: HOPT)
- ~~Haftalık değerlendirme~~ (yapıldı) `alerts(asOf)` ile; arşiv saklanmaz, yalnız kapatılan haftalar; tek öneri sabit öncelik sırasıyla (kırmızı bayrak > ağrı > uyum <%60 > plato > koşu nabzı > kilo hızı); 4'ten az tartı varsa kilo kısmı atlanır.
- ~~Programda hareket değiştirme + set ±~~ (yapıldı); "Programı kur" özel düzenlemelerin üstüne yazmadan önce sorsun; tenis koruma hareketleri silinirken uyarı.
- ~~"Kısa seans" düğmesi~~ (yapıldı) (zaman yokken ana hareketler, 1–3 zor set, tek dokunuş; koruma dozu M-B).
- Health Connect'ten içe aktarma — İLK SÜRÜM YAPILDI (2026-12-08): Profil'de "Bağla"; kilo, dinlenik nabız, uyku, adım, koşu (56/57) ve tenis (76) seansları; elle girilen değerin üstüne yazılmaz; açılışta saatte bir. Cihazda denenmedi: Süleyman'dan geri bildirim bekleniyor. Garmin'in HRV/VO2max'ı Health Connect'e yazıp yazmadığı belirsiz.
- Saat uygulaması (Connect IQ) ve Bluetooth canlı nabız: Süleyman istemedi, yapılmayacak.
- ~~Akşam hatırlatması~~ (yapıldı) tek bildirim, varsayılan kapalı, Android 13+ izni.

## Kayıt

Her işten sonra `CHANGELOG.md`'ye tarihli bir satır ekle.

## Araştırmadan gelen sıradaki işler (2026-12-08; Hevy/Strong/Fitbod/Alpha Progression'ın övülen özellikleri)
Yapıldı: kişisel rekor, ısınma önerisi, hareket gelişim grafiği, otomatik dinlenme sayacı (ayar, varsayılan kapalı), seri esnekliği.
Sıradakiler (önem sırasıyla):
1. Seans sonu özet kartı: süre, toplam hacim, çalışan kaslar (atlas renkleriyle), rekorlar; paylaşılabilir görsel.
2. Kas toparlanma haritası: atlasta son 72 saatte çalışan kaslar renkli; "bugün ne çalışayım" önerisine bağla.
3. Set notu ve hareket notu (ör. "sırt yuvarlanıyor", koltuk yüksekliği 4).
4. Ana ekran widget'ı: bu haftaki seans sayısı, bugünkü plan.
5. CSV dışa aktarma (Strong/Hevy biçimine yakın).
6. Süper set işaretleme (iki hareketi birlikte dinlenme).
7. Vücut ölçüleri (bel, kol) — kilo grafiği yanına.
8. Yıllık ısı haritası (GitHub tarzı) — Takvim'de.
Yapılmayacak: sosyal akış/liderlik tablosu (tek kullanıcı), yapay zekâ koçu (kitap kuralları zaten var).

## Hayat takibi eklemeleri (Süleyman onayladı, 2026-12-08 23:05) — gece bunlar ÖNCE yapılacak
Hepsi genel olsun (kardeşi de kullanacak): Profil'den açılıp kapanır, varsayılan kapalı; Süleyman kendi telefonunda açar.
1. [YAPILDI v1.18 civarı, Bugün ekranında] İş sayacı: "bugün bitirdiğim iş" +1 düğmesi, işe puan seçimi (1/2/3), aylık puan hedefi çubuğu (varsayılan 140, ayarlanır), ad ayarlanır (varsayılan "Rapor").
2. [YAPILDI; akşam hatırlatmasına ekleme ve Takvim oranı kaldı] Günün tek önemli işi: Bugün ekranında sabah tek satır, akşam tik; akşam hatırlatmasına "tek işini yaptın mı" eklenir; Takvim'de yapıldı oranı.
3. Dirsek/ağrı takibi: tenis ve salon kaydından sonra isteğe bağlı 0–10 ağrı ve bölge (dirsek varsayılan seçenek); hangi hareket ya da seanstan sonra arttığını haftalık değerlendirmede göster.
4. Tenis ekipmanı: raket, kordaj tipi, gerginlik, tarih; 90 gün geçince uyarı.
5. Piyano dakika + parça, kitap adı + sayfa: alışkanlık işaretlenince isteğe bağlı küçük alan.
6. "Günde 1 porsiyon sebze/meyve" alışkanlık seçeneği (HOPT'a, varsayılan kapalı).
Yapılmayacak: kalori sayımı. İlaç ve ruh hali takibi Süleyman isterse eklenecek; kendiliğinden ekleme.

## Freeletics'ten alınacaklar (2026-12-08, Süleyman önerdi)
Freeletics: her seans sonrası geri bildirim (kolay/iyi/zor, teknik), bir sonraki seansı buna göre ayarlar; süreli "yolculuk" (tek hedef, 8–12 hafta); süre/ekipman/yer kısıtına göre seansı uyarlar.
1. Seans sonu tek dokunuş: "Kolay / Tam kararında / Zor" → bir sonraki öneride yük/set ayarı (çift ilerleme ile birleşir; RIR girmeyen için RIR yerine geçer).
2. Kısıt modu: "Bugün 30 dk", "Ekipman yok / evdeyim" → hareketleri vücut ağırlığı ya da bant alternatifleriyle değiştir (ACSM 2026: bant ve vücut ağırlığı da etkili).
3. Blok sonu ekranı: "Blok bitti; ek hedefini ana hedef yapmak ister misin?" (kitap B14: her blokta tek öncelik).
Not: çoklu hedef kitapla uyumlu hale getirildi: ek hedef = koruma dozu (B14); kas/kuvvet + dayanıklılıkta güncel meta-analize göre kayıp yok, patlayıcı güçte var (B7).

## Süleyman "hepsini yap" dedi (2026-12-08 23:56) — öncelik sırası
1. Otomatik yedek: YAPILMAYACAK (Süleyman istemedi, 2026-12-08 23:57). Elle yedek kalır.
2. [YAPILDI v1.24] Salon modu: seans sırasında tam ekran tek set; büyük "Yaptım", "+1 tekrar", "−2,5 kg"
3. [YAPILDI v1.25] Yoğun hafta modu: "Bu hafta yoğunum" → koruma dozu (tam vücut × 2, ana harekette 1–3 zor set; kitap Vaka 2, B14)
4. İlk açılış tanıtımı: 3 ekran (program kur, seans kaydet, Takvim), atlanabilir
5. Turnuva modu: tarih gir → önceki 7–10 gün ağır bacak ve sert koşu azalır, maç günleri boş
6. Kayak hazırlık bloğu (4–6 hafta; eksantrik bacak, tek bacak denge, diz koruma) — hedef listesine "Kayak hazırlığı"
7. Uyku ve performans satırı (haftalık değerlendirmede, Health Connect uykusu + seans e1RM)
8. Büyük yazı seçeneği ve elle açık/koyu tema seçimi (Profil)
9. Uzun basma kısayolları (Android app shortcuts: Seansı başlat, Tartı gir, İş +1)

## Önerilerin doğruluğunu kitaptan test et (Süleyman istedi, 2026-12-09 00:19) — YÜKSEK ÖNCELİK
Uygulamadaki her öneri metni, doz, eşik ve kanıt düzeyi kitapla (Claude Docs 3AK9VmWuXwVwFvgKEqQsaa) tek tek karşılaştırılacak:
- dose() tüm hedefler (set, tekrar, RIR, dinlenme), GDESC metinleri, makeProgram ok/warn notları ve kanıt kodları
- suggestSets çift ilerleme kuralı ve artış miktarları (Ek F), hint() metinleri, ısınma rampası
- alerts() eşikleri (ağrı, nabız, adım, plato, koşu), weekReview metinleri, protein hedefi (B8), kilo kayıp hızı
- normlar ve beşgen yüzdelikleri (FRIEND, Dodds, CHMS, Cooper), test protokolü metinleri
- yeni hedefler (yağ, tenis, kondisyon, güç, kemik, denge) ve çoklu hedef notları: kitapta karşılığı yoksa dış kaynak (ACSM 2026, DSÖ 2020, LIFTMOR) açıkça yazılsın
Yöntem: ayrı bir ajan kitabı okuyup her öneriyi "uyumlu / farklı / kitapta yok" diye işaretlesin; farklı olanlar düzeltilsin, test (tests/) ile bir öneri tablosu (tests/oneriler.json) karşılaştırılsın ki sonradan bozulmasın.

## Kullanılabilirlik denetimi ve sadeleştirme (2026-12-09 sabah; Süleyman: "içinde kaybolmayalım")
Kodu görmemiş ajan 3 kullanıcıyla denetledi. Program sayfası 5900 px / 102 düğme / 1159 kelime (Süleyman), Profil 2850 px, Bugün 1400 px.
Yapıldı (küçük, geri alınabilir): koyu modda dolgu düğme ve seçili gün kontrastı; "Ağrı ya da ayrıntı" → "Sabah kontrolü"; plan kartında "Değerleri gir" → "Seansı başlat" ve planlı salon gününde ayrı "Salon seansı başlat" gizli, kayıttan sonra "Ek salon seansı"; programsız kartta "Program kur" düğmesi; Takvim'de planlı olmayan ya da aradaki otomatik alışkanlıkta "Bekliyor" yazmaz; Kısa seans önceki kaydı olmayan harekette "kaydet" sözü vermez; salon modunda kilosuz set sorulur.
Küçük, sırada: kanıt kodlarını "Kaynak" açılır satırına taşı (Program/Atlas başlıklarındaki "Bölüm 34", "Ek A ve Ek E" dahil); salon modunu seans formunun en üstüne al; tenis oynamayana Tenis sayacını gösterme; rehab açıkken Bugün'de "Rehab: bölge, evre" satırı; liste modunda eksik kayıtta "X hareket boş, yine de kaydet?"; kuvvet eğilimi boşken nedenini yaz (10 tekrar üstü sayılmaz); hoş geldin formunda hata mesajı üstte, dışına dokununca kapanmasın.
**Kararlar (Süleyman 2026-12-09 sabah: 2, 4, 5 yap; 1, 3, 6 uygun görürsen yap) — HEPSİ YAPILDI:** Bugün'de seans üstte, "Kayıt ekle" ve "Başka…" menüleri; Ayarlar sayfası (#ayarlar); kurulumda yalnız takvim modu (me.mod='t', body.tonly); Rehber sayfası (#atlas: atlas + haftalık set + karar ağaçları); Hayat sekmesi (bakım/son tarih modülü profile.life.bakim, iş ve tek iş özeti, kordaj); seans sonu kartı RIR girilmişse ve rekor/ağrı yoksa açılmaz. Hedefler yapıldı (2026-12-09: profile.life.hedef; tür sayi/adim/evet/oto; oto kaynakları salon/kosu/tenis/akt ve h:<alışkanlık>; ay başı özeti life.hdSeen). Hayat modüllerinin hepsi yapıldı (2026-12-09): bakım + ev işleri (br:'gun'), LF().mods ile açılan öğrenme (ogr, hlog._l), kişiler (kisi), günlük (hlog._n), sağlık (saglik), odak (localStorage ad-focus), yemek (yemek). Cihazda denenmesi gereken: odak bildirimi, bildirim düğmeleri, .ics. Eski liste:
1. Bugün'de en çok 3 ana eylem: bugünkü seans, durum, alışkanlıklar; Kısa / Evdeyim / Ara / Diğer aktivite tek "Başka" menüsünde.
2. Tüm ayarlar tek "Ayarlar" ekranında (şu an Profil > Düzenle, Profil > Ayarlar, Takvim, Program, Bugün'e dağılmış; tenis 5 yerde).
3. Kurulumda "Ne için: antrenman / yalnız takvim"; yalnız takvim seçene kilo zorunlu değil, Bugün ona göre.
4. Karar ağaçları ve haftalık set tablosu Program'dan "Rehber" bölümüne.
5. Hayat modülleri için ayrı "Hayat" sekmesi; Atlas Program'ın içine (hareket adına dokununca zaten açılıyor) taşınır, sekme sayısı 5'te kalır. Bugün'e her modülden yalnız "bugün vadesi gelen" tek satır; tarihli işler Takvim çubuğunda.
Kaybolma noktaları: seans başlatmanın 7 yolu; ağrıya 6 yol (Sabah kontrolü, Rehab, Bölge seç, Ağaç B, seans sonu, + Ağrı ekle); kilo girmenin 5 yolu; Süleyman'da iş sayacı bugünkü seansı ilk ekrandan itiyor.

Uzun kullanım testi 2 (kadın kardeş, koşucu, yalnız hayat düzeni; 2026-12-09 öğleden sonra): düzeltildi — seans kimliği çakışması (aynı ms'de kayıt ezilmesi), kitap bitti sayfaları, kişiler Bugün'de, bel ölçüsü gösterimi ve tartıda korunması, yoğun hafta değerlendirme/seri/Program yenileme, eski nabız uyarısı, Aşil sabah ağrısı > 5, fizyo özeti tarih dili, hedef ileride/geride yuvarlama, aşı uyarısı 14 gün, km'de mesafe sınırı.
Küçük iyileştirme adayları (gece değerlendirsin): yemek planında "geçen haftayı kopyala"; öğün eklemeden sonra "Öğün ekle" görünür kalsın; aktivite ve koşu formunda son/planlanan tür varsayılan; koşmayana "Koşu 0" ve Koşu izleme gizli; haftalık değerlendirmede pilates/yürüyüş ve protein ortalaması; kilo hızı yuvarlamasıyla "hedefin altında" çelişkisi ve "son 4 hafta" etiketi gerçek süreyle; kısa seans metni (asıl fark hareket sayısı); Evdeyim'de yeni başlayana barfiks/Nordic yerine daha kolay seçenek ve kg sütunu; sabah kontrolü kaydedildi geri bildirimi; "Spor (salon ya da koşu)" adı; tenis oynamayana "Tenis performansı" hedefi; koşu planı rehabta eğim %0; doğum günü satırında "Konuştum"; "Konuştum"a tarih; Bugün'de birden çok bakım işi adıyla; belge uyarı süresi seçilebilsin; yeni alışkanlığa farklı renk; başlıksız kitapta "Kitap bitti"; Bugün'de haftalık alışkanlık durumu; Escape ile pencere kapansın; yedek metnindeki ".json" ifadesi; yalnız takvim modunda sabah kontrolü sadeleşsin; hedef başlangıç tarihi; beşgende veri olmayan eksen 0 gibi görünmesin.

## Süleyman'a sorulacak (gece önerileri)
2026-12-10 sabah Süleyman "7 dışında hepsini yap" dedi; yapıldı: öğrenme → alışkanlık işareti, seans sonu kartı yalnız rekor/ağrıda, blok sonu karşılaştırma, haftalık adım ortalaması (hedefsiz), yoğun haftayı uzatma, koşu tempo + nabız grafiği. Ayrıca istedi: iş sayacında +1/+2/+3 (yapıldı). Yapılmayan: hekim özetine ilaç uyumu ve randevular (Süleyman istemedi).
Ajanların "ne olsa iyi olur" fikirleri (2026-12-09 öğleden sonra; gece listeye ekleme yapıp sabah sorsun): bel çevresi grafiği ve kilo-bel birlikte yorum; adet döngüsü işareti (kilo dalgalanması yorumu); öğünlere protein kaynağı etiketi; haftalık adım ortalaması ve hedefi; yoğun haftayı sonraki haftaya uzatma; alışveriş listesini reyona göre gruplama; koşu nabız eğilim grafiği + tempo sütunu; "standart test koşusu" türü; blok sonu karşılaştırmalı özet; rehab evre geçişinde ağrı geçmişine bakan ölçüt kontrolü; öğrenme girişi kitap alışkanlığını işaretlesin; hedef kaynağına bitirilen kitaplar; hekim özetine ilaç alışkanlığı uyumu ve randevular; tahlil eğilim çizgisi; randevuya not.

## Denetim (2026-12-09) — kalanlar
Opus 5.6 değerlendirmesi (2026-12-22): yapıldı — tek dokunuşla sahte ilerleme (why 'dogrula'), RIR (rirk/rir0) ve aralık altı (dus) önerisi, yazma hatası uyarısı (#saveerr), testler haftanın gününden bağımsız (AD_TARIH ile denenir). Aynı gün 7 rollü uzman paneli: bütün kesin yanlışlar v1.72'de, beş fikir v1.73'te yapıldı (her biri smoke.py'de test). Bilerek yapılmadı: aynı anda iki bölge rehabı, kordajı saatle izleme, ek bildirim, beşgene çeviklik (norm yok). Kalan: rehab evre geçişinde ağrıya bakma ve bölge değiştirme; "Evdeyim" itme gününde yalnız 2 hareket; docs/ altındaki rehab metinleri açık depoda; Android allowBackup ayarı (Süleyman'a sorulacak).
Program kitap denetimi (2026-12-10, ajan + kitap B21, B28, Tablo 21.1–21.2, F.7–F.8, 34.1, B33B): yapıldı — kas hacmi döngüsü, kemik LIFTMOR 5×5, koşu hedefi uzun/sert sayısı, yeni başlayan koşu, Nordic, ağırlık dozdan, kardiyo günleri (Süleyman istedi). Sonra yapıldı: kondisyonda 4×4 temel, güç plyometri 40–60 temas, sağlıkta 150 dk uyarısı, etiketsiz dozlar 'uygulamanın seçimi'. Kalan: güç hedefinde üst vücut press hipertrofi dozunda; denge egzersizleri hareket listesinde değil notta; koşuda her 3–4 haftada hafif hafta (F.9) ve hafifletmede 3–4 RIR (Tablo 14.2); kemikte darbe bölümü hareket olarak yok;
Kolaylaştırıcı testi (u7, 2026-12-10, bilgili kullanıcı, dokunuş sayımı): yapıldı — salon modunda değer/RIR taşıma, koşu/tenis formu dolu, kilo yer tutucu + Enter, yinelenen g-save id. Yapıldı (Süleyman onayladı): salon modunda kalan setler tek dokunuş, "Seansı başlat" salon modu tercihi, otomatik dinlenme sorusu. Sırada: sabah 1–5 dokunuşundan sonra sabah kontrolü formu açılsın ve kilo formda olsun; Takvim'de "Kitap okuma → Yaptım" son sayfa sayısıyla öğrenme kaydı da eklesin. Muhtemel hata: kas hedefinde 4 salon günü (Pzt Sal Per Cum, tenis de var) seçilince program 3 gün kurdu — tenis çakışması mı sınır mı, kurulumda bir satırla açıklanmalı.
Bakım gecesi 2026-12-10: 6 kullanıcı ajanı (03:00) başladı ama oturum 03:50'de kesildi; ajan raporları yazılamadı, yeni özellik fikri toplanamadı. O ana kadarki düzeltmeler sabah test edilip eleştirmenden geçirildi ve yayınlandı (CHANGELOG 2026-12-10). Eleştirmenin küçük bulguları da düzeltildi (haftalık uyarı sayısı tekrarı, plato adında çift kaçış, kilosuz set onayı, artış metni, kanıt kodu, 14 gün metni, kişi gün sınırı, 360 px'te kg düğmesi). Kalan: uzun kullanım testi bir sonraki gecede baştan yapılmalı.
Uzun kullanım testi (3 ajan, 3–7 hafta sahte saatle, 2026-12-09): düzeltildi — öneri ilerlemiyordu (artık +1 tekrar), rekor etiketi, hafif haftada set yarıya, gelecek tarih/negatif süre, 7 gün ortalaması, blok haftası pazartesi, kilo/tekrar sınırı, yalnız takvimden geçişte varsayılan kilolar, ara metni. Sonra yapıldı (aynı gün): geçmiş plan P.hist/P.since ile tarihli; yoğun hafta Program'da; yoğun/kısa/evde seanslar plato uyarısına girmez; haftalık oran h.added; 30 gün; aynı ad; seri kuralı metni; sabah kontrolü sınırları; karşılamada metinden yükle; gün seçimi boş başlar; otelde değişen hareket aralıksız. Kalan: kas hedefinde kilo değerlendirmesi kullanıcının kilo hedefine göre (w1<w0 ise kayıp) — bilinçli bırakıldı.
Kullanıcı testi 3 (2026-12-09 öğlen, tüm yeni düzen): kesinler düzeltildi (kilo alma hedefi yönü, yarım seansın iki seans sayılması → seans düzenleme, kaydedilmiş seans açılmıyordu, yalnız takvimde Bugün sayacı, cinsiyetsiz ereksiyon sorusu, geçmiş güne salon). Yapıldı (öğlen): kırmızı bayrakta plan kartı koyulaşır; 360 px seviye kutusu; yedeği metinden yükleme; salon modu üstte; boş hareket onayı; kuvvet eğilimi boşken neden; tenis sayacı; kanıt kodlarını gizleme ayarı (varsayılan açık, kural korunur). Kalan muhtemeller: varsayılan salon Pzt + tenis Sal 24 saat uyarısını tetikliyor, Omuz 23,5 / Göğüs 7 set dengesi; yalnız takvim kurulumu tartı/spor alışkanlığını sessizce düşürüyor; 360 px'te seviye kutusu kesiliyor; yedeği yapıştırarak yükleme yok; kurulum hata mesajı ekran dışında; odak sayacı yalnız ekran açıkken modal (bildirim APK'da).
Kullanıcı testi 2 (gece sonu): kesinler düzeltildi (önceki kaydı olan harekette boş set listesi — eski hata; program öncesi haftanın değerlendirmesi; programsız "programı sürdür" metni; ağrı mesajında değer; programsız Spor alışkanlığı; Atlas noktalama). Kalan: salon modu kilosuz seti uyarısız kaydediyor (vücut ağırlığı hareketi ayrımı gerekir); seans eksik kaydedilince plan kartı yine "Kaydedildi"; rehab hareketleri seans listesinde işaretsiz, izometrik/saniye dozları ayrı alan istiyor; Bugün'deki Rehab düğmesi etkin rehabı değil bölge seçimini açıyor; tenis oynamayanda "Tenis 0" kutusu; Evdeyim'de kg sütunu ve plaka hesabı; kuvvet eğilimi 10+ tekrarda "Kayıt yok"; label içine sarılı select'lerin erişilebilir adı; dirsekte rehab eşiği 3–4/10, genel kural 5/10 (lastFor TIS'i kullanıyor).
Kullanıcı testi 1 (2026-12-09 gecesi, öncesi): kesinler düzeltildi (takvim yenileme, yedek B planı, ilk açılışta yedekten yükleme, boş tenis/skorsuz maç, geçmiş gün satırları, takvim aria ayı, tartı açıklaması, form hataları, onay kutusu boyu, çift hareket, tenis=Hayır, gün seçilmeden alışkanlık, iş sayacı yeri). Ürün kararı Süleyman'a: seans sonu kartı her salon kaydından sonra açılıyor (bir dokunuş daha); yalnız rekor/ağrı açıkken açılsın mı? Kalan muhtemeller: salon modunda yarım seans yenilenince liste açılıyor; "Değerleri gir / Salon seansı başlat / Salon modu" farkı belirsiz; ilk gün tartı kendiliğinden yapıldı görünüyor; "seri: gün" etiketi; Profil'de "sabah kontrolü" adlı ekran yok; yeni başlayan programında Omuz/Kol set dengesi; Seviye varsayılanı "Antrenmanlıyım"; geçmiş tarihe salon seansı eklenemiyor.
Düzeltilen: açık seansın ezilmesi, yarım seansın ertesi gün silinmesi, önerinin yapılmış gibi kaydedilmesi, Bitti metni, Vazgeç/kopyala onayı.
Kalan kullanılabilirlik: kaydedilmiş seansı düzenleme ve geçmiş tarihli seans; program sayfası uzun (günler katlanır, bugün açık); hareket adlarında çeşit seçimi (Squat → back/front/goblet); kelime birliği (Yaptım/Yapıldı/Kaydedildi); karanlık modda plan kartı kontrastı; restore'un tüm anahtarları değiştirmesi; takvimde alışkanlık başına başlangıç.

## Yüzme / pilates (2026-12-09 yapıldı: aktivite kaydı, kardiyo türü, pilates günü)
Sırada: yüzme için teknik/aralık şablonları (kitapta yüzme protokolü yok; dış kaynak gerekirse açıkça yaz), pilates/mobilite hareket listesi (Ek A'da yoksa ekleme, kitapta karşılığı aranacak), aktivite kaydında türe göre kitaptan kısa not.

## Rehabilitasyon ve koruma modülü (Süleyman istedi, 2026-12-09 00:28)
Amaç: sık yaralanan bölgeler için kitaba dayalı koruma ve dönüş programı. Tanı koymaz; kırmızı bayrakta hekime yönlendirir.
- **İkinci kaynak: `docs/sporcu-rehab-kaynak.md`** (Ortopedik ve Sporcu Rehabilitasyonu; doku iyileşmesi evreleri, diz/Aşil/uyluk/omuz-bel, yaralanma önleme, sporla dönüş kontrol listesi, 10 kart).
- **Kaynak dosyası depoda: `docs/rehab-kaynak.md`** (Süleyman 2026-12-09'da Ortopedik Klinik Protokolleri PDF'ini verdi; 13 tablo, 32 egzersiz kartı, 18 kaynak: ASSET, Aspetar, JOSPT CPG'leri, OARSI, Cochrane, Silbernagel ağrı izleme modeli). Konservatif tablolar (11 subakromiyal omuz, 13 lateral epikondilalji, 10 diz OA, 12 bel, 9 plantar fasiit, 8 donuk omuz) doğrudan modüle aktarılır; dönem → hedef → egzersiz → geçiş kriteri yapısı ve "Yap / Yapma" satırları korunur. Egzersiz kartları uygulamadaki teknik kartı biçimine çevrilir (adlar İngilizce, açıklama Türkçe).
- Kaynak: önce antrenman kitabı (ağrı karar ağacı Ağaç B, yaralanma bölümleri, Ek A'daki rehab hareketleri: Heavy-slow calf raise, Spanish squat, dış rotasyon, full can, Copenhagen vb.). Kitapta olmayan yerde yalnız kılavuz/meta-analiz (ör. rotator kaf ve patellofemoral ağrıda egzersiz tedavisi birinci basamak; kronik bel ağrısında egzersiz, Cochrane). Süleyman'ın ayrıca fizyoterapi kitapları var (Ortopedik ve Sporcu Rehabilitasyonu, Ortopedik Klinik Protokolleri) ama bu depoda değiller; isterse dosyaları verir.
- Bölgeler: omuz (rotator kaf, sıkışma), dirsek (lateral/medial epikondilalji — tenisçi için öncelikli), diz (patellofemoral, patellar tendinopati), bel, Aşil, ayak bileği burkulması.
- Akış: Profil ya da Bugün'de "Ağrı/rehab" → bölge seç → kırmızı bayrak soruları (kitaptaki liste) → evre (ağrılı / yüklenmeye dönüş / koruma) → 3–5 hareketlik program, haftada 2–3 gün; salon günlerinin sonuna "rehab bloğu" olarak eklenebilir.
- İlerleme: ağrı izleme modeli (seans sırasında ve ertesi sabah 0–10; ≤3–5 ve ertesi gün artmıyorsa ilerle) — kitaptaki ölçüt ve kanıt düzeyiyle.
- Ağrı kaydı mevcut "Ağrı ya da ayrıntı" ile birleşsin (bölge zaten var); haftalık değerlendirmede bölge bazlı eğilim.
- Her hareket teknik kartına bağlı; kartı olmayan hareket eklenmez.
- Kullanıcı testi: kardeş senaryosunda "dizim ağrıyor" akışı denensin.
