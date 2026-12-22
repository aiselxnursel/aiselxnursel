# İçerik Rehberi: Dil + Yöntem

Story, caption, carousel ve reels metinleri bu rehbere göre yazılır.

> **Çalışma kuralı:** Her yeni içerikte yazmaya başlamadan önce hangi yöntemle yazılacağı sorulur. Gelen malzemeye (sosyal kanıt, konu, hedef) göre 2-3 uygun model önerilir, birinin neden en iyisi olduğu kısaca açıklanır, onay gelince yazılır. İstisna: Kullanıcı yöntemin adını söylediyse (ör. "Bu Ne Cüret 3. gün") doğrudan yazılır.

> **Yeni sohbette başlarken:** "Rehberi oku. Bugünün sosyal kanıtları bunlar, story yap." + ekran görüntüleri (fotoğraf isteğe bağlı). Story görselleri depodaki `story_tasarim.py` ile üretilir (gönderiye uyumlu zemin rengi, beyaz kutuda siyah yazı, bordo yok, düz kartlar, iPhone emojisi, kart gizleme, #reklam). Fotoğraflar ve sosyal kanıtlar depoya kaydedilmez.

> **Akademiyi anlatırken:** Müfredat `akademi-mufredat.md` dosyasında. İçeriklerde araç/program adları ve modüllerin içindeki bilgiler paylaşılmaz (ücretli üyelere özel). Pazarlamacı gözüyle anlatılır: ne sunuyoruz, ne öğretiyoruz/veriyoruz, kişi bununla ne yapacak. Detaya girmeden, kafa karıştırmadan.

---

## 1. Dil (sesim)

**Ton**
- Sakin, düşünceli, dürüst. Bağırmaz, "hemen katıl" demez.
- "Ben" ile anlatır, "sen"e döner: "Ben de bir noktada aynı yerdeydim" → "Eğer sen de…"
- Okuyanla aynı yerden konuşur: "Başlarda benim de kafam karışıktı."
- Para vaadini kendi ağzından yapmaz; rakamlar sosyal kanıt kartlarında kalır.

**Cümle yapısı**
- Bir kutuya bir cümle, çoğu zaman yarım cümle. Cümle kutular arasında bölünür.
- Tek kelimelik vurucu kutular: "Ama.", "hissi.", "diye geçiren."
- İç ses tırnakla: "Yarın yine başlıyor.", "Hangisini öğrenmeliyim?"
- Döngü ve süreç okla: "öğrenmek → uygulamak → üretmek"
- Noktalı virgülle girizgâh: "İş yerinde;", "Benim istediğim şey;", "AI'ı;"
- Alt alta kısa liste kutuları: "İçerik üretmek." / "Görsel oluşturmak."

**Sevilen kelimeler:** 9/5 alerjisi, döngü, seçim hakkı, potansiyel, yol haritası, dijital beceri, AI, doğru sistem, yapılandırılmış eğitim, "arkadaşlar"

**Emoji:** Az ve cümle sonunda. 🫠 😅 🤦🏻‍♀️ 🥲 😩 🥺 🤩 🚀 🌟 ✨

**Başarı (sosyal kanıt) story'leri: genel kural**
- **Arka plan:** Kullanıcının yüklediği fotoğraf, tam ekran. Yüz her zaman açık kalır.
- **Kanıtlar:** Benzer olanlar gruplanır, her grup tek story. 2-3 kart köşelere dağıtılır (ör. biri üstte, ikisi altta), ortalı dizilmez.
- **Metin:** Tek beyaz blok, ortalanmış siyah yazı, modern tırnaklı font (`blok()`, Noto Serif dar). Satır satır ayrı kutu, altın ya da bordo kutu yok. Önemli yerler (rakam, vurucu ifade, kapanış) **kırmızı ve kalın** yazılır: `blok()` içinde `*yıldız arası*`. Story başına 2-3 vurgu, fazlası değil.
- **Dil: Marvey dili.** Doğrudan "sen". Kısa cümleler, satır satır. Akış: yanlış inanç ya da iç ses (tırnakta) → gerçek → kanıt tek cümlede → son satırda vurucu çıkarım (kırmızı). "Sorun X değil, Y." kalıbı güçlüdür. "-mış" diye aktarmak, "arkadaşlar!" ve "hayal edin / düşünsenize" kapanışları kullanılmaz. Suçlama yok, en fazla 1 emoji. Seri DM daveti ile kapanır. "Sistem" yerine düzen/yöntem; kazanç vaadi yok, rakam varsa kişinin kendi sözü olarak.
- **#reklam:** Kartın altında beyaz, altı çizili, kutusuz (`reklam_beyaz()`).
- Aşağıdaki düzen, fotoğraf verilmeyen ve akademi tanıtımı yapan diğer story'ler içindir. Gizlilik ve para birimi kuralları burada da geçerlidir.

**Diğer story'lerin görsel düzeni**
- **Zemin (genel kural):** Zemin rengi story'deki gönderiye uyar; renk ekran görüntüsünün kendisinden alınır (`gonderi_rengi()` + `zemin()`). Ör. Telegram görüntüsünde Telegram yeşili, akademi görsellerinde koyu yeşil. Gökyüzü, laptop gibi ek arka plan görseli kullanılmaz; story'de yalnızca kullanıcının gönderdiği görseller yer alır. Kullanıcı arka plan için fotoğraf verirse tüm seri o tek fotoğrafla yapılır.
- **Story sayısı:** Kullanıcı "tek story" dediyse metin bölünmez, hepsi tek story'ye yerleşir.
- **Yazı:** Bütün yazılar beyaz kutuda siyah, tırnaklı (serif). Dikkat çekmesi istenen yazılar (açılış sorusu, vurgu, karar cümlesi, CTA) aynı beyaz kutuda **kalın kırmızı** yazıyla öne çıkar (genel kural, bütün story'lerde). Bordo ve altın kutu kullanılmaz; vurgu dev boyutta yazılmaz.
- **Para birimi yazılmaz:** Kısıtlama riskine karşı yazdığımız metinde "TL", "₺" gibi ifadeler geçmez; rakam “200K” gibi kısa ve tırnak içinde, kişinin kendi sözü olarak verilir.
- `#reklam` küçük, beyaz kutulu, sağ altta.
- **Sosyal kanıt kartları düz ve küçük:** Eğimsiz, ortalı, ~370-500 px genişlik. İki kart aynı story'deyse yan yana, aynı boyda.
- **Emojiler iPhone emojisi** (Apple). Araç bunu otomatik yapar.
- **Yazılar en üstten başlamaz:** Üstteki alan (~250 px) müzik çıkartması ve profil çubuğuna bırakılır, yoksa şarkı eklenince yazı okunmuyor. Üstte en fazla 3 kutu; gerekirse cümleler birleştirilir.
- **Yüz her zaman açık kalır.** Yazılar yüzün üstünde (başın üstü), sosyal kanıt kartları ve uzun listeler yüzün altında (gövde hizası) durur.
- Kapanış CTA: beyaz kutuda kalın kırmızı yazı, "Tüm detaylar web sitemde ✨ Linke dokun". Story'ye link çıkartması eklenir:
  `https://aiselxnursel.github.io/aiselxnursel/?utm_source=ig&utm_medium=story`
  (Instagram'dan kopyalanan linkteki `fbclid` kısmı atılır.)

---

## 2. Reels / kanca modelleri

1. **Problem farkındalığı:** Günlük hayattaki spesifik bir sorunla "bu tam olarak benim" dedirtmek.
2. **Yanlış sandığın neden → gerçek neden:** Yanlış varsayımı kırıp asıl nedeni göstermek.
3. **Soru ile problem girişi:** Danışanın kendine sorduğu soruyu kancaya taşımak.
4. **Ezber bozan / eleme-bırakma otorite:** İlerlemeyi engelleyen alışkanlıkları sorgulatmak.
5. **Otorite aktivasyonu:** Gerçek deneyim ve gözlemle güçlü bir görüş koymak.
6. **Hiper-spesifik kanıt / sonuç:** Doğrulanabilir, dikkat çekici gerçek deneyimler.
7. **Yok artık merak:** Beklenmedik gerçek veya karşıtlıkla merak uyandırmak.
8. **Gönüllerde viral:** Dünya görüşü, karakter ve değerlerle duygusal bağ.
9. **Önce / sonra dönüşüm:** Geçmişteki düşünce ve davranışla bugünkü kimlik arasındaki fark.

---

## 3. Story modelleri

**1. 8 Slayt Hikâye Otorite** (otorite, güven, teklife geçiş)
Uyandıran otorite kancası → yanlış inanç → gerçekle yüzleşme → görünmez bedel → asıl odak ve yeni yaklaşım → gerçek sosyal kanıt → teklife davet → aidiyet ve kutlama

**2. Hikâyeden Kimliğe** (kişisel hikâye, özdeşleşme, güven)
Geçmişteki ben → neyin artık bana uymadığını fark ettim → aldığım kararlar → değişen düşünce biçimim → bugünkü somut kanıtlarım → takipçinin kendini hikâyemde görmesi → aksiyon / teklif köprüsü

**3. Zaten Senin** (arzu, gelecek vizyonu, kimlik)
"Düşünsene…" ile açılış → arzulanan gelecekteki sahne → o versiyonun düşünce biçimi → "Artık…" ile eski kimlikten ayrılma → "Ve en güzeli…" ile duygusal zirve → gerçek itirazları yumuşatma → teklif köprüsü

**4. Kutlayarak Satış** (topluluk, hareket, aidiyet)
Gerçek katılımları, topluluktaki gelişmeleri ve üretim örneklerini kutlayarak ilgi oluşturmak. **Sahte sosyal kanıt veya yapay kıtlık kullanılmaz.**

**5. Karar / Premium İçerik** (itirazlar, karar netliği)
Kararsız kişinin itirazlarını, yanlış varsayımlarını ve ertelemenin görünmeyen bedelini ele almak. **Baskı kurmadan** yeni bir bakış açısı sunmak.

---

## 4. Carousel modelleri

| Model | Akış |
|---|---|
| Problem Farkındalığı | Problem → Davranış → Gerçek neden → Yeni yaklaşım |
| Yanlış İnanç | Yaygın inanç → Neden eksik → Görünmeyen bedel → Yeni bakış |
| Hikâyeden Kimliğe | Önce → Kırılma noktası → Değişim → Bugün |
| Otorite | Güçlü görüş → Gerekçe → Örnek → Çıkarım |
| Sosyal Kanıt | Gerçek olay → Bağlam → Öğrenilen ders |
| Eğitim | Bilgi → Örnek → Yeni bakış açısı → Uygulama |

Carousel istendiğinde **kapaktan son slayta kadar tüm metinler yayına hazır** verilir.

---

## 5. Bu Ne Cüret Yöntemi (14 gün)

Adı söylendiğinde model sorulmaz, doğrudan yazılır. Her gün için: **konu, amaç, savunulan fikir, hook, içerik akışı, format, CTA, yayına hazır metin.**

| Gün | Başlık | Amaç |
|---|---|---|
| 01 | Sektöründeki Kutsal İneği Devir | Herkesin doğru kabul ettiği bir fikre karşı gerekçeli görüş |
| 02 | İdeal Danışanının Duymaktan Bıktığı Tavsiyeyi Söyle | Klişe tavsiyelerin neden yetersiz olduğunu göster |
| 03 | Bunu Artık Yapmıyorum | Eski yaklaşım ve benimsenen yeni standart |
| 04 | Popüler Bir Çözüme Meydan Oku | Yaygın çözümün eksik kaldığı noktalar |
| 05 | İdeal Danışanının Kendine İtiraf Etmediği Şeyi Söyle | Dile getirilemeyen içsel gerilimi görünür kıl |
| 06 | Benim Danışanım Böyle Yapmaz | Topluluğun değerleri ve standartları |
| 07 | Sonucun Arkasındaki Beklenmedik Nedeni Anlat | Gerçek deneyimden farklı bir çıkarım |
| 08 | Bunu Yapmayı Bırak | İlerlemeyi engelleyen belirli bir davranışı sorgulat |
| 09 | Kendi Sektörüne Eleştiri Yap | Normalleşmiş yanlış yaklaşımları eleştir |
| 10 | Yeni Bir Standart Koy | Daha iyi yaklaşımın nasıl olması gerektiği |
| 11 | Bunu Söylersem Birileri Kızacak Ama… | Cesur ve gerekçelendirilebilir bir fikir |
| 12 | İdeal Danışanının Bahanesini Parçala | İtirazın arkasındaki gerçek engel |
| 13 | Sonuç İçin Buna İhtiyacın Yok | Zorunlu sanılan bir koşulu sorgulat |
| 14 | Manifestonu Yayınla | Neye inandığını, neyi kabul etmediğini, neyi temsil ettiğini ilan et |

---

## 6. Lidera Lansman Metodu

1. **Flört:** Merak, beklenti, arzu ve küçük ipuçları.
2. **Talep aktivasyonu:** İlgiyi harekete geçirme, sorular, DM'ler, gerçek sosyal kanıtlar.
3. **Parti:** Teklif, otorite, eğitim detayları, itirazlar, katılımları kutlama.
4. **Lansman sonrası / momentum:** Topluluğun hareketi, öğrenme süreci, gerçek geri bildirimler.

---

## 7. İdeal rüya danışan

Sadece "yapay zekâ öğrenmek isteyen biri" değil.

**Günlük hayatındaki acılar**
- Sabah alarm çaldığında neden bu saatte kalkmak zorunda olduğunu sorguluyor.
- Gününün en verimli saatlerini aynı rutine ayırıyor.
- Bir yere gitmek için izin istemekten rahatsız oluyor.
- Kendi hedeflerine sıra geldiğinde enerjisi kalmıyor.
- Sürekli şikâyet eden insanlarla aynı ortamda bulunmak istemiyor.

**İç konuşmaları**
- "Ben emek vermekten değil, zamanımın bana kalmamasından yoruldum."
- "10 yıl daha aynı düzende kalmak istemiyorum ama ne yapacağımı da bilmiyorum."
- "Potansiyelimin daha yüksek olduğunu biliyorum."
- "Çağ değişiyor ama ben nereden başlayacağımı bilmiyorum."

**Davranışları**
- Sürekli ücretsiz eğitim videoları izliyor.
- Prompt, araç ve tutorial kaydediyor.
- Bilgisayarını açtığında ne üreteceğini bilemiyor.
- Bilgi tüketiyor ama uygulamaya geçemiyor.
- Kendi başlangıcını profesyonellerin ileri seviye üretimleriyle kıyaslıyor.

**İtirazları ve korkuları**
- Vaktim yok. / Teknik biri değilim. / Yaratıcı değilim. / Geç kaldım.
- Bunları YouTube'dan da öğrenebilirim.
- Ya eğitim beklentimi karşılamazsa? / Ya yine yarım bırakırsam?

**Gerçek arzuları**
- Kendi zamanını yönetebilmek.
- Yaratıcılığını profesyonel bir beceriye dönüştürmek.
- Kendi yaratıcı sayfasını oluşturmak.
- Güçlü bir portföy hazırlamak.
- Yapay zekâyla profesyonel içerikler üretebilmek.
- Ürettiği içeriğe bakıp "Bunu gerçekten ben mi yaptım?" diyebilmek.

---

## 8. Psikolojik mimari

Dikkat → Kendini görme → Problem farkındalığı → Yanlış inancı kırma → Görünmeyen bedel → Yeni bakış açısı → Kimlik → Merak ve arzu → Gerçek sosyal kanıt → Teklif → Karar

- Her içerik bütün aşamaları içermek zorunda değil.
- **Academy'ye hızlı geçiş yapılmaz. Önce takipçi kendini içerikte görmeli.**

---

## 9. Reels ve caption kuralları

**Varsayılan Reels formatı: Vur-Kaç (izlettiren versiyon)**
"Açıklamayı oku" hemen yazılmaz. İzleyici önce birkaç saniye videoda tutulur:
- Ekranda 3-5 kısa yazı sırayla belirir (her biri ~2 sn).
- 1. yazı: kanca. 2-3. yazı: kendini görme / iç ses / döngü. 4. yazı: kırılma ("Ama…").
- "Açıklamada anlattım 👇🏻" gibi yönlendirme en sonda, son 1-2 saniyede gelir.
- Video süresi ~7-10 sn; izleyici sona kadar kalsın diye cevap ekranda tamamlanmaz, caption'da açılır.
Örnek kanca: "İki saattir yapay zekâ videoları izliyorsun ama hâlâ ilk içeriğini üretmedin."

**Caption sırası**
1. Kancayı açıklayan giriş cümlesi
2. Takip etme CTA'sı
3. Konunun detaylandırılması
4. Uygunsa Academy'ye doğal geçiş
5. Amaca uygun kapanış CTA'sı
6. Tam 5 hashtag

**Hashtag:** İki zorunlu: `#reklam #yapayzekaileoluşturulmuştur`. Diğer üçü konuya göre seçilir.
Ölçülü emoji, kısa paragraflar, doğal konuşma dili.

---

## 10. Sabit kurallar (KVKK ve dürüstlük)

- Sosyal kanıtlarda sadece ilk isim kalır. Soyad, profil fotoğrafı, telefon, e-posta, adres, sipariş no ve IBAN kapatılır.
- Danışan mesajı kullanmadan önce kişiden izin alınır.
- Başkasının sonucu "danışanım" diye sunulmaz; kimin sonucuysa öyle yazılır.
- Kendi ağzından garanti kazanç vaadi ve yapay kıtlık yok.
- Her reklam içeriğinde `#reklam`; AI ile üretilen görselde "yapay zeka ile oluşturulmuştur" ibaresi.
