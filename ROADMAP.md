# Geliştirme listesi

Sahibi: Süleyman Uğur. Uygulama kardeşi ve tanıdıkları tarafından da kullanılacak; kişisel bilgi koda gömülmez.

## Değişmez kurallar

- Arayüz Türkçe; **hareket adları İngilizce** (açıklamalar Türkçe).
- **Giriş az olmalı.** Yeni özellik elle giriş yükü getiriyorsa isteğe bağlı olsun ya da hiç eklenmesin.
- Antrenman kararları "Kanıta Dayalı Antrenman Bilimi" kitabına dayanır; her kural yanında kanıt düzeyi (M-A, M-B, P-B, UG vb.) gösterilir. Kitapta olmayan eşik "uygulamanın eşiği" diye belirtilir, sayı uydurulmaz.
- Renkler ciddi ve sağlam: kil kırmızısı vurgu, lacivert destek, kâğıt zemin; pastel yok, emoji ikon yok.
- Veriler yalnız telefonda (localStorage); bulut, hesap, analitik yok.
- **İstenmeyenler:** otomatik güncelleme denetimi (yalnız elle "Güncelleme var mı?" düğmesi), SMS okuma, sohbet botu, sosyal paylaşım, reklam.
- Web sürümü (claude.ai artifact) aynı `www/index.html` ile çalışır; `NATIVE()` dalları bozulmamalı.

## Sıradaki işler (öncelik sırasıyla)

1. **Duman testleri**: `tests/smoke.py` (Playwright) ilk açılış, program kurma, seans kaydı, takvim, profil testi; CI'da derlemeden önce çalışsın.
2. **Haftalık değerlendirme (uygulama içi)**: her pazartesi Bugün sekmesinde geçen haftanın özeti — seans sayıları, kilo eğilimi, tetiklenen karar ağaçları, tek değişiklik önerisi. Mevcut `alerts()` mantığını kullan.
3. **Programda egzersiz değiştirme**: bir egzersize dokununca aynı kas grubundan Ek A seçenekleri; set sayısını değiştirme; egzersiz silme/ekleme.
4. **Seansta hareket adına dokununca teknik kartı** (Ek E) açılsın.
5. **Hatırlatmalar (isteğe bağlı, varsayılan kapalı)**: @capacitor/local-notifications ile sabah kontrolü ve akşam alışkanlık hatırlatması; saatleri ayarlanabilir.
6. **"Güncelleme var mı?" düğmesi** (yalnız APK): GitHub releases/latest ile sürüm karşılaştırması, varsa indirme bağlantısı.
7. **Çevrimdışı yazı tipi**: IBM Plex dosyalarını `www/fonts` altına koy, Google Fonts bağlantısını kaldır (yalnız APK'da değil, ikisinde de çalışmalı).
8. **Karanlık tema denetimi** ve 360 px genişlikte taşma denetimi.
9. Ana ekran widget'ı (bugünün planı + alışkanlık sayısı) — büyük iş, en sona.

## Kayıt

Her işten sonra `CHANGELOG.md`'ye tarihli bir satır ekle.
