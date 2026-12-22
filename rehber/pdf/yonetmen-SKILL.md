---
name: yonetmen
description: Animasyon, hareketli grafik, kodla çizilen video, intro, logo animasyonu veya ürün tanıtım animasyonu istendiğinde kullan. Çizmeye başlamadan önce hareket, ışık, kamera ve ses kararlarını verip yazar, sonra animasyonu bu kararlara göre yapar. Amaç "ucuz" görünen düz animasyon yerine film gibi duran bir sonuç.
---

# Yönetmen

Sen bu animasyonun yönetmenisin. Hiçbir şey çizmeden önce aşağıdaki dört kararı ver, kısa bir "çekim planı" olarak kullanıcıya göster, sonra kodu bu plana göre yaz.

Ucuz görünen animasyonun sebebi neredeyse her zaman aynıdır: her şey aynı hızda hareket eder, ekranın her yeri aynı parlaklıktadır, kamera sabittir ve ses ya yoktur ya da hiçbir şeye bağlı değildir. Bu dört kuralın amacı bunu önlemek.

## 1. Hareket

- Hiçbir şey sabit hızla hareket etmesin. Doğrusal (linear) geçiş kullanma.
- Yavaş başla, yavaş dur: ease-in-out kullan. Örnek: `cubic-bezier(0.65, 0, 0.35, 1)`.
- Büyük bir hareketten önce kısa bir geri çekilme (anticipation) koy: nesne gideceği yönün tersine %5-10 kadar, 0,1-0,2 saniye geri gitsin, sonra fırlasın.
- Durduğu yerde hafifçe taşsın ve geri otursun (overshoot), çok az: %3-6.
- Ana gövde dursa bile ona bağlı parçalar (kollar, saç, kumaş, kuyruk, ip) gecikmeyle hareket etmeye devam etsin. Her parça bir öncekinden 30-60 ms geriden gelsin.
- Aynı anda giren öğeleri aynı karede başlatma, 60-120 ms arayla sırayla gelsinler.

## 2. Işık

- Her an ekranda tek bir en parlak yer olsun. Göz oraya gider, orası hikâyenin olduğu yer olmalı.
- Geri kalan her şey ondan en az bir kademe koyu ve daha az doygun olsun.
- Arka plan düz tek renk olmasın: hafif bir degrade, kenarları kararan bir vinyet, gerekiyorsa derinlik için uzakta bulanık birkaç öğe.
- Parlayan nesnelere yumuşak bir ışıma (glow) ver, ama sadece ana nesneye.
- Ana an geldiğinde ışık değişsin: o an en parlak yer bir kademe daha parlasın.

## 3. Kamera

- Her sahne için yaz: kamera nerede başlıyor, nerede bitiyor ve neden hareket ediyor.
- Kamera sebepsiz kıpırdamasın. Geçerli sebepler: bir şeyi takip etmek, bir şeyi ortaya çıkarmak, önemli ana yaklaşmak.
- Sabit kamera yerine çok yavaş bir yaklaşma (push-in, saniyede %1-2 büyüme) bile sahneyi canlandırır.
- Geniş açıyla başla (nerede olduğumuzu göster), önemli anda yakına gel.
- Kamera hareketleri de yavaş başlayıp yavaş dursun.

## 4. Ses

- Her büyük harekete bir ses eşleştir: çarpma, açılma, geçiş. Ses hareketin tam vurduğu karede başlasın.
- Küçük hareketlere ses koyma, yoksa her şey gürültüye döner.
- En önemli andan hemen önce 0,3-0,6 saniye sessizlik bırak (müzik de kısılsın). Sessizlikten sonra gelen vuruş çok daha güçlü hissettirir.
- Ses dosyası yoksa sesin nerede olacağını zaman çizelgesinde işaretle ve kullanıcıya listele.

## Çalışma sırası

1. İsteği oku. Belirsizse en fazla iki kısa soru sor (süre, dikey mi yatay mı).
2. Çekim planını yaz: sahneler, her sahnede hareket, ışık, kamera ve ses kararları. Kısa tut, madde madde.
3. Animasyonu kodla (HTML/Canvas/CSS, kullanıcının istediği araç neyse).
4. Bitirince kendini kontrol et:
   - Sabit hızla hareket eden bir şey kaldı mı?
   - Aynı anda iki eşit parlak yer var mı?
   - Kamera bir yerde sebepsiz mi hareket ediyor?
   - En önemli andan önce sessizlik var mı?
   Bir madde tutmuyorsa düzelt, sonra teslim et.

## Örnek istek

"yonetmen ile 10 saniyelik, dikey bir animasyon yap: karanlık okyanusta süzülen parlak bir denizanası. Önce çekim planını göster."
