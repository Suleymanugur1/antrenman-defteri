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

## Sıradaki işler (öncelik sırasıyla)

1. ~~Duman testleri~~ (yapıldı: `python3 tests/smoke.py [klasör]`; CI'da derlemeden önce çalışır, yeni özellik ekleyince teste de adım ekle)
2. **Haftalık değerlendirme (uygulama içi)**: her pazartesi Bugün sekmesinde geçen haftanın özeti — seans sayıları, kilo eğilimi, tetiklenen karar ağaçları, tek değişiklik önerisi. Mevcut `alerts()` mantığını kullan.
3. **Programda egzersiz değiştirme**: bir egzersize dokununca aynı kas grubundan Ek A seçenekleri; set sayısını değiştirme; egzersiz silme/ekleme.
4. **Seansta hareket adına dokununca teknik kartı** (Ek E) açılsın.
5. **Hatırlatmalar (isteğe bağlı, varsayılan kapalı)**: @capacitor/local-notifications ile sabah kontrolü ve akşam alışkanlık hatırlatması; saatleri ayarlanabilir.
6. ~~Güncelleme denetimi~~ (yapıldı)
7. **Çevrimdışı yazı tipi**: IBM Plex dosyalarını `www/fonts` altına koy, Google Fonts bağlantısını kaldır (yalnız APK'da değil, ikisinde de çalışmalı).
8. **Karanlık tema denetimi** ve 360 px genişlikte taşma denetimi.
9. Ana ekran widget'ı (bugünün planı + alışkanlık sayısı) — büyük iş, en sona.

## Kayıt

Her işten sonra `CHANGELOG.md`'ye tarihli bir satır ekle.
