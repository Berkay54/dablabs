# -*- coding: utf-8 -*-
"""dablabs.ai kurulum rehberleri (/rehber/).

Yeni rehber eklemek:
  1. PDF'i rehber/pdf/<slug>-kurulum-rehberi.pdf adıyla koy.
  2. Aşağıdaki REHBERLER listesinin EN ÜSTÜNE bir kayıt ekle (en yeni üstte).
  3. python araclar/uret.py  (kapak önizlemesi, sayfa sayısı ve boyut otomatik)

DM/otomasyon linki: https://dablabs.net/rehber/<slug>/  (yayına çıktıktan sonra slug değiştirilmez)
"""

REHBERLER = [
    {
        'slug': 'claude-284-uzman',
        'baslik': "Claude'a 284 kişilik uzman ekibi",
        'ozet': "Agency Agents ile Claude'a hazır uzman ekle: CV, satış, reels kurgusu, tasarım, finans ve dahası. Kurulum adımları, "
                "kopyalanacak komutlar ve 284 uzmanın Türkçe açıklamalı tam listesi bu rehberde. Araç ücretsiz, Claude Code gerekiyor.",
        'etiketler': ['Claude', 'Agency Agents', 'Claude Code'],
        'tarih': '2026-12-30',
    },
    {
        'slug': 'claude-video-133-tarz',
        'baslik': "Claude'a konuyu yaz, video çizsin",
        'ozet': "Explainer Video ile Claude'a animasyonlu anlatım videosu yaptır. Kurulum komutu, yapıştırıp kullanacağın ilk video komutu "
                "ve denemeye değer sekiz tarz bu rehberde. Araç ücretsiz, Claude Code ya da Codex gibi bir program gerekiyor.",
        'etiketler': ['Claude', 'Explainer Video', 'Animasyon'],
        'tarih': '2026-12-30',
    },
    {
        'slug': 'gemini-ucretsiz-animasyon',
        'baslik': "Gemini'a animasyon yaptır",
        'ozet': "Konuyu yaz, Gemini yazılı ve hareketli kısa videoyu yapıp dosyasını versin. Nereye basacağın ekran görüntüleriyle, "
                "kopyalayıp yapıştıracağın komutlar ve olmazsa ne yapacağın bu rehberde. Video programı ya da kod bilgisi gerekmiyor.",
        'etiketler': ['Gemini', 'HyperFrames', 'Animasyon'],
        'tarih': '2026-12-29',
    },
    {
        'slug': 'claude-tramvay-10-komut',
        'baslik': "Kutudan tramvaya: Claude'a 10 terim",
        'ozet': "3D bilmeden karlı İstiklal'de kırmızı tramvay sahnesi kur. Her terimin ne demek olduğu, kopyalayıp yapıştıracağın ayrıntılı komut "
                "ve sonuç kötü çıkarsa ne yazacağın bu rehberde. Roughness map, depth of field, tracking shot ve ray tracing dahil 10 adım.",
        'etiketler': ['Claude', 'Blender', '3D'],
        'tarih': '2026-12-29',
    },
    {
        'slug': 'claude-25-ucretsiz-arac',
        'baslik': "25 ücretsiz Claude aracı",
        'ozet': "Video, tasarım, yazı, kod ve iş arama için 25 araç tek listede. "
                "Her birinin ne yaptığı, Türkçe kurulum rehberi ve GitHub adresi yanında.",
        'etiketler': ['Claude', 'Araç listesi', 'Ücretsiz'],
        'tarih': '2026-12-29',
    },
    {
        'slug': 'claude-yat-10-komut',
        'baslik': "Kutudan lüks yata: Claude'a 10 terim",
        'ozet': "3D bilmeden Boğaz'da lüks yat sahnesi kur. Her terimin ne demek olduğu, kopyalayıp yapıştıracağın ayrıntılı komut "
                "ve sonuç kötü çıkarsa ne yazacağın bu rehberde. PBR, reflection, volumetric fog ve ray tracing dahil 10 adım.",
        'etiketler': ['Claude', 'Blender', '3D'],
        'tarih': '2026-12-29',
    },
    {
        'slug': 'claude-taksi-10-komut',
        'baslik': "Kutudan film gibi sahneye: Claude'a 10 terim",
        'ozet': "\"Daha güzel yap\" yerine grafik terimini yaz. 3D model, PBR, reflection, volumetric fog "
                "ve Blender dahil 10 hazır komutla kutu bir taksiyi adım adım gerçekçi bir gece sahnesine çevir.",
        'etiketler': ['Claude', 'Blender', '3D'],
        'tarih': '2026-12-27',
    },
    {
        'slug': 'claude-wifi-hiz',
        'baslik': "Yavaş internetin sebebini Claude'a buldur: 4 adım",
        'ozet': "Modemi kapatıp açma; Claude'u Chrome'a bağla, hızını ölçsün, modem sayfanı açsın, "
                "kanal, bant ve bağlı cihazlardaki sebebi düz Türkçeyle anlatsın ve değiştirmeden önce sorsun.",
        'etiketler': ['Claude', 'Wi-Fi', 'Ücretsiz'],
        'tarih': '2026-12-27',
    },
    {
        'slug': 'antigravity-reels-kurgu',
        'baslik': "Antigravity ile reels kurgusu: 4 adım",
        'ozet': "Google'ın ücretsiz yapay zekâ editörü Antigravity'ye ham videolarını ve beğendiğin bir reels'i ver; "
                "HyperFrames, FFmpeg, Whisper ve edge-tts ile senin için dikey reels kursun.",
        'etiketler': ['Antigravity', 'Reels', 'Ücretsiz'],
        'tarih': '2026-12-27',
    },
    {
        'slug': 'claude-5-ucretsiz-skill',
        'baslik': "Claude'a kurman gereken 5 ücretsiz skill",
        'ozet': "Visualize, Animated Shorts, Scrolltide, Antialgorithm, Sprite Stacking. "
                "Her birinin kurulum komutu ve ilk denemede ne yazacağın.",
        'etiketler': ['Claude Code', 'Skill', 'Ücretsiz'],
        'tarih': '2026-12-25',
    },
    {
        'slug': 'claude-3d-model-sculta',
        'baslik': "Claude ile çizim bilmeden 3D model: Sculta",
        'ozet': "Yazıyla tarif et, 4 açıdan gör, 3D yazıcıya hazır dosyayı al. "
                "Tek satır kurulum, hazır istekler ve yazıcın yoksa ne yapacağın.",
        'etiketler': ['Claude Code', '3D', 'Ücretsiz'],
        'tarih': '2026-12-24',
    },
    {
        'slug': 'claude-karpathy-dosyasi',
        'baslik': "Claude söz dinlesin: 242 bin yıldızlı Karpathy dosyası",
        'ozet': "Önce sor, basit tut, sadece isteneni değiştir, test etmeden bitti deme. "
                "Ücretsiz dosya, iki kurulum yolu ve deneme istekleri.",
        'etiketler': ['Claude Code', 'CLAUDE.md', 'Ücretsiz'],
        'tarih': '2026-12-23',
    },
    {
        'slug': 'claude-yonetmen-dosyasi',
        'baslik': "Claude animasyonu film gibi dursun: yönetmen dosyası",
        'ozet': "Hareket, ışık, kamera ve ses için 4 kural. "
                "Ücretsiz yonetmen dosyası, tek adımda kurulum ve hazır istekler.",
        'etiketler': ['Claude Code', 'Animasyon', 'Skill'],
        'tarih': '2026-12-22',
    },
    {
        'slug': 'claude-kayit-dosyasi',
        'baslik': "Claude kaldığı yerden devam etsin: kayit.md",
        'ozet': "Sohbet uzayınca Claude eski fikirleri geri getiriyorsa bu dosyayı ekle. "
                "Hazır kayit.md, dosyayı yazdıran ve yeni sohbette okutan iki komut.",
        'etiketler': ['Claude Code', 'İpucu', 'Verimlilik'],
        'tarih': '2026-12-21',
    },
    {
        'slug': 'claude-animasyon',
        'baslik': "Claude'a animasyon yaptır: 2 ücretsiz araç",
        'ozet': "YouTube'daki ünlü kanalların tarzında anlatım videosu ve ürünün için reklam. "
                "Explainer Video ve Bang Motion kurulumu, Türkçe seslendirme ve hazır istekler.",
        'etiketler': ['Claude Code', 'Animasyon', 'Video'],
        'tarih': '2026-12-21',
    },
    {
        'slug': 'claude-5-ucretsiz-yetenek',
        'baslik': "Claude'a logonu çizdir: 5 ücretsiz yetenek",
        'ozet': "Komut yazan, kitabını okuyan, planını şemaya çeviren, yükselen konuları bulan "
                "ve logonu çizen beş ücretsiz Claude yeteneği. Kurulum komutları ve hazır istekler.",
        'etiketler': ['Claude Code', 'Yetenek', 'Logo'],
        'tarih': '2026-12-19',
    },
    {
        'slug': 'matt-pocock-skills',
        'baslik': "Claude'a önce soru sordur: Matt Pocock yetenekleri",
        'ozet': "352 bin yıldızlı ücretsiz paket: Claude işe başlamadan önce soru soruyor, ders veriyor, "
                "basit anlatıyor, uzun sohbeti özetliyor. Tek komutla kurulum ve hazır istekler.",
        'etiketler': ['Claude Code', 'Yetenek', 'GitHub'],
        'tarih': '2026-12-18',
    },
    {
        'slug': 'openjarvis-kurulum',
        'baslik': "Kendi Jarvis'ini kur: OpenJarvis Türkçe kurulum",
        'ozet': "Gününü sesli anlatan, önemli mailleri bulan, internette araştıran ücretsiz yardımcı. "
                "Kendi bilgisayarında çalışıyor; Claude Code ile kurulum ve hazır Türkçe ayar dosyası.",
        'etiketler': ['Asistan', 'OpenJarvis', 'Claude Code'],
        'tarih': '2026-12-17',
    },
    {
        'slug': 'claude-satis-yetenekleri',
        'baslik': "Satış yapanlar için 5 ücretsiz Claude yeteneği",
        'ozet': "Müşteri yorumlarını okuyan, rakibini araştıran, satış ve reklam yazısı yazan, siteni kontrol eden "
                "5 ücretsiz Claude yeteneği. Tek komutla kurulum ve kopyala-yapıştır örnek istekler.",
        'etiketler': ['Satış', 'Pazarlama', 'Claude Code'],
        'tarih': '2026-12-16',
    },
    {
        'slug': 'claude-5-video-araci',
        'baslik': "Video yapanlar için 5 ücretsiz Claude aracı",
        'ozet': "Tek fotoğraftan animasyon, 39 çizim tarzı, canlanan karakterler, 3D sahneler ve konudan belgesel. "
                "Beş ücretsiz Claude Code aracının adım adım kurulumu ve kopyala-yapıştır örnek istekler.",
        'etiketler': ['Video', 'Claude Code', 'Animasyon'],
        'tarih': '2026-12-15',
    },
    {
        'slug': 'kagittan-ev',
        'baslik': "Kağıttaki planı 3D eve çevir",
        'ozet': "Elle çizdiğin kat planının fotoğrafını Claude'a verip içinde gezebildiğin eşyalı bir 3D ev yaptırma. "
                "Çizim ipuçları, kopyalanacak komutlar, düzeltme örnekleri ve SketchUp bağlantısının adımları içinde.",
        'etiketler': ['Claude', '3D', 'SketchUp'],
        'tarih': '2026-12-15',
    },
    {
        'slug': 'money-printer-turbo',
        'baslik': "MoneyPrinterTurbo: konuyu yaz, videoyu hazır al",
        'ozet': "Ücretsiz MoneyPrinterTurbo metni yazıyor, hazır görüntüleri buluyor, Türkçe seslendirip altyazı ve müzik ekliyor. Adım adım kurulum, "
                "Claude aboneliğiyle kullanma ve ücretsiz görüntü anahtarı alma yolu.",
        'etiketler': ['Video', 'MoneyPrinterTurbo', 'Claude'],
        'tarih': '2026-12-14',
    },
    {
        'slug': 'ponytail-claude',
        'baslik': "Ponytail: Claude'a tembelliği öğret, aynı işi az kodla yapsın",
        'ozet': "Ücretsiz Ponytail eklentisi Claude Code'a işi çözen en küçük değişikliği yaptırıyor. İki satırda kurulum, seviye ayarları, hazır deneme komutu. "
                "Eklentili ve eklentisiz denememizin gerçek sonuçları da içinde.",
        'etiketler': ['Claude', 'Ponytail', 'Claude Code eklentisi'],
        'tarih': '2026-12-13',
    },
    {
        'slug': 'craft-anything-claude',
        'baslik': "Craft Anything: beğendiğin siteyi göster ya da oyunu anlat, Claude yapsın",
        'ozet': "Ücretsiz Craft Anything programı Claude Code ile çalışıyor: siteyi inceliyor, sana kendi sürümünü kuruyor, sonucu aslıyla karşılaştırıyor. Kurulum, site ve oyun için hazır komutlar, doğru model ayarı. "
                "Kendi denememiz ve sık takılınan yerler de içinde.",
        'etiketler': ['Claude', 'Craft Anything', 'Oyun yapma'],
        'tarih': '2026-12-13',
    },
    {
        'slug': 'claude-musteri-bulma',
        'baslik': "Claude ile müşteri bul: sitesi eski olana yenisiyle git",
        'ozet': "Claude haritada işletmeleri tek tek geziyor, sitesi olmayan ve eski kalanları liste yapıyor, seçtiğin için yeni site hazırlıyor. İşletme bulma, site kontrolü, site yapma ve teklif için 4 hazır komut. "
                "Örnek site, yayına alma ve dikkat edilecekler de içinde.",
        'etiketler': ['Claude', 'Müşteri bulma', 'Web sitesi'],
        'tarih': '2026-12-12',
    },
    {
        'slug': 'claude-duet',
        'baslik': "Sen uyurken çalışan asistan: Claude Duet",
        'ozet': "Claude Duet Türkiye'de açıldı: mail ve takvimine kendisi bakıyor, sabah özet hazırlıyor, acil mesajı yakalıyor, cevapları taslak yazıyor. 3 adımda kurulum ve 500 dolarlık haftalık kredi kontrolü. "
                "Onay kuralları, limitler ve Team ayarı da içinde.",
        'etiketler': ['Claude', 'Asistan', 'Ek ücret yok'],
        'tarih': '2026-12-11',
    },
    {
        'slug': 'ecc',
        'baslik': "Claude Code'u tam güçle kullan: ECC",
        'ozet': "GitHub'da 320 bin yıldızlı ECC, Claude Code'a plan, test, kod inceleme, oturum hafızası ve güvenlik kalkanı ekliyor. Kurulum sihirbazı ve eklenti yolu adım adım. "
                "Gereksinimler, kullanılacak komutlar ve kaldırma adımları içinde.",
        'etiketler': ['Claude Code', 'Ücretsiz', 'Açık kaynak'],
        'tarih': '2026-12-09',
    },
    {
        'slug': 'ruflo',
        'baslik': "Claude Code'a yapay zekâ ekibi kur: Ruflo",
        'ozet': "Ruflo (eski adı Claude Flow) Claude Code'a aynı anda çalışan, ortak hafızayı paylaşan bir ajan ekibi ekliyor. Tek komutla ya da eklenti olarak kurulum adımları. "
                "Gereksinimler, kullanım ipuçları ve dikkat edilmesi gerekenler içinde.",
        'etiketler': ['Claude Code', 'Ücretsiz', 'Açık kaynak'],
        'tarih': '2026-12-09',
    },
    {
        'slug': 'video-editor-skill',
        'baslik': "Claude'u video editörüne çeviren 3 skill",
        'ozet': "FFmpeg Skill, Claude Shorts ve Ghost Editor: sessiz yerleri kesme, altyazı, dikey format, uzun videodan kısa klip ve ham çekimden hazır reel. "
                "Üçünün kurulum komutları, hangi bilgisayarda çalıştıkları ve Claude Code'a yazılacak hazır Türkçe komutlar içinde.",
        'etiketler': ['Claude Code', 'Video', 'Açık Kaynak'],
        'tarih': '2026-12-09',
    },
    {
        'slug': 'happywan',
        'baslik': "HappyWan ile sesli video üret",
        'ozet': "Alibaba'nın yeni video modeli HappyWan'ı ücretsiz hakla nasıl denediğimiz: ayarlar, videodaki çay bahçesi promptu ve Türkçe, şiveli konuşma için ipuçları. "
                "Fiyatlar, ücretsiz deneme sınırları ve dikkat edilmesi gerekenler içinde.",
        'etiketler': ['Video', 'Ücretsiz', 'Prompt'],
        'tarih': '2026-12-08',
    },
    {
        'slug': 'tanrinin-gozu',
        'baslik': "Tanrı'nın Gözü kurulum rehberi",
        'ozet': "Filmlerdeki gibi dünyayı canlı izleyen ücretsiz, açık kaynak araç: uçuşlar, kokpit görünümü, uydular, depremler, herkese açık kameralar ve dünya radyoları. "
                "Tek tıkla ve terminalden kurulum adımları, ilk 5 dakikada denenecekler ve dikkat edilmesi gerekenler içinde.",
        'etiketler': ['Açık Kaynak', 'Harita', 'Ücretsiz'],
        'tarih': '2026-12-07',
    },
    {
        'slug': 'claude-5-arac',
        'baslik': "Claude'a bu 5 aracı bağla",
        'ozet': "Claude'u sohbetten çıkarıp iş yaptıran 5 açık kaynak araç: HyperFrames, Chrome DevTools MCP, Playwright MCP, Blender MCP ve Firecrawl MCP. "
                "Her biri ne yapıyor, neye ihtiyaç duyuyor, tek satırlık kurulum komutları ve ilk promptlar içinde.",
        'etiketler': ['Claude Code', 'MCP', 'Açık Kaynak'],
        'tarih': '2026-12-06',
    },
    {
        'slug': 'trade-zaman-makinesi',
        'baslik': "İşlemi para koymadan 10.000 kez test et",
        'ozet': "Claude için 11 ücretsiz day-trading skill'i: grafik tarama, haber, giriş-çıkış planı ve 10.000 simülasyonluk Zaman Makinesi. "
                "Kurulum, Tesla örneği, hazır promptlar ve risk uyarıları içinde. Yatırım tavsiyesi değildir.",
        'etiketler': ['Claude Code', 'Borsa', 'Açık Kaynak'],
        'tarih': '2026-12-06',
    },
    {
        'slug': 'claude-video-repolari',
        'baslik': "Claude'u film stüdyosuna çeviren 5 ücretsiz repo",
        'ozet': "video-use, HyperFrames, OpenMontage, video-shotcraft ve lemo-opuscar: ham çekimden tanıtım filmine. "
                "Her repo için ne yaptığı, gereksinimler, kurulum komutları ve hazır promptlar içinde.",
        'etiketler': ['Claude Code', 'Video', 'Açık Kaynak'],
        'tarih': '2026-12-05',
    },
    {
        'slug': 'ogrenci-ai-plus',
        'baslik': "Üniversiteliye 1 yıl ücretsiz Google AI Plus",
        'ozet': "Üniversite öğrencileri Google AI Plus'ı 1 yıl ücretsiz alabiliyor, son gün 31 Aralık 2026. "
                "Adım adım başvuru, iptal uyarısı ve ders için hazır promptlar içinde.",
        'etiketler': ['Gemini', 'Öğrenci', 'Ücretsiz'],
        'tarih': '2026-12-04',
    },
    {
        'slug': 'chatgpt-hediye',
        'baslik': "ChatGPT'ye kendine sürpriz hediye seçtir",
        'ozet': "İki promptla ChatGPT'ye seni tanıdığı kadarıyla hediye seçtir, sonra nereden alacağını buldur. "
                "Promptların tamamı, hafıza ayarı ve başkasına hediye promptu içinde.",
        'etiketler': ['ChatGPT', 'Prompt', 'Hediye'],
        'tarih': '2026-12-02',
    },
    {
        'slug': 'konusan-ai-video',
        'baslik': "Konuşan yapay zekâ videoları nasıl yapılıyor?",
        'ozet': "Her yerde gördüğün konuşan böcek ve hayvan videolarını Nano Banana, Google Flow ve Claude ile yap. "
                "Sinek röportajı videomuzda kullandığımız bütün promptlar, ipuçları ve ücret bilgisi içinde.",
        'etiketler': ['Video', 'Google Flow', 'Nano Banana'],
        'tarih': '2026-12-01',
    },
    {
        'slug': 'claude-alt-ajanlar',
        'baslik': "Claude alt ajanları: 5 kişilik ekip kur",
        'ozet': "Claude Code'da araştırmacı, yazar, tasarımcı, programcı ve editör ajanlarını kur; ana Claude müdür olsun, "
                "işi bölüp doğru ajana versin. Tek komutla 5 ajan kurulumu, örnek ajan dosyası ve kullanım örnekleri içinde.",
        'etiketler': ['Claude Code', 'Alt Ajan', 'Ücretsiz'],
        'tarih': '2026-12-01',
    },
    {
        'slug': 'free-claude-code',
        'baslik': "Free Claude Code: Claude Code'u para vermeden kullan",
        'ozet': "Claude Code'u DeepSeek, Kimi ve NVIDIA'nın ücretsiz modelleriyle çalıştıran açık kaynak aracı kur. "
                "Tek komutla kurulum, ücretsiz NVIDIA anahtarı, modellerin Claude'a göre başarısı, limitler ve gizlilik uyarıları içinde.",
        'etiketler': ['Claude Code', 'Ücretsiz', 'Açık Kaynak'],
        'tarih': '2026-12-01',
    },
    {
        'slug': 'limit-araclari',
        'baslik': "Claude Code limitin bitmesin: 4 araç",
        'ozet': "Caveman, RTK ve Context-mode ile Claude Code'un daha az okumasını ve daha az yazmasını sağla, /context ve /compact ile sohbetini yönet. "
                "Kolay ve elle kurulum komutları, her aracın ne kadar tasarruf ettiği içinde.",
        'etiketler': ['Claude Code', 'Token', 'Açık Kaynak'],
        'tarih': '2026-11-29',
    },
    {
        'slug': 'insan-gibi-yaz',
        'baslik': "Claude'a insan gibi yazdır",
        'ozet': "Vikipedi'nin yapay zekâ yazısı listesiyle Claude'un seni ele veren kalıplarını yasakla ve bu kuralı kalıcı bir skill'e çevir. "
                "Adım adım komutlar, Claude.ai ve Claude Code kurulumu ile hazır Humanizer skill'i içinde.",
        'etiketler': ['Claude', 'Yazı', 'Skill'],
        'tarih': '2026-11-29',
    },
    {
        'slug': 'graphify',
        'baslik': "Graphify: Claude limitin bitmesin",
        'ozet': "Projendeki kodları bir grafiğe çevirip Claude Code'un her mesajda bütün dosyaları baştan okumasını önleyen ücretsiz eklentiyi kur. "
                "Kolay ve elle kurulum, kullanım komutları ve tasarrufun gerçekte ne kadar olduğu içinde.",
        'etiketler': ['Claude Code', 'Token', 'Açık Kaynak'],
        'tarih': '2026-11-28',
    },
    {
        'slug': 'notebooklm',
        'baslik': 'NotebookLM + Claude: PDF\'i podcast yap',
        'ozet': "Google'ın ücretsiz aracı NotebookLM'i Claude Code'a bağla; belgelerini Türkçe podcast'e, düzenlenebilir "
                "PowerPoint sunuma, sınav sorularına ve zihin haritasına çevir. Kolay ve elle kurulum ile örnek komutlar içinde.",
        'etiketler': ['NotebookLM', 'Claude Code', 'Açık Kaynak'],
        'tarih': '2026-11-28',
    },
    {
        'slug': 'prompts-chat',
        'baslik': 'prompts.chat: Prompt yazmaya gerek yok',
        'ozet': "Binlerce hazır ve denenmiş promptun toplandığı ücretsiz, açık kaynak kütüphaneyi kullan ve Claude'a bağla. "
                "Claude Code, Claude uygulaması ve Cursor kurulumu ile boş yerleri doldurma ipuçları içinde.",
        'etiketler': ['Prompt', 'Claude', 'Açık Kaynak'],
        'tarih': '2026-11-26',
    },
    {
        'slug': 'openmontage',
        'baslik': 'OpenMontage: Tek cümleyle video yap',
        'ozet': "Claude Code'a tek cümle yazarak araştırma, senaryo, seslendirme, altyazı, müzik ve kurgusu hazır video "
                "ürettiren açık kaynak sistemi kur. Windows, Mac ve Linux kurulumu ile ücretsiz ve ücretli seçenekler içinde.",
        'etiketler': ['Video', 'Claude Code', 'Açık Kaynak'],
        'tarih': '2026-11-25',
    },
    {
        'slug': 'career-ops',
        'baslik': "Career-Ops: Claude senin yerine iş arıyor",
        'ozet': "Şirketlerin kariyer sayfalarını tarayıp her ilanı CV'nle puanlayan ve CV'ni ilana göre yeniden yazan "
                "ücretsiz sistemi kur. Yapımcısı bununla 740 ilan değerlendirip iş teklifi aldı.",
        'etiketler': ['Claude Code', 'İş arama', 'CV'],
        'tarih': '2026-11-25',
    },
    {
        'slug': 'voicestudio',
        'baslik': 'VoiceStudio: Sesini ücretsiz klonla',
        'ozet': "ElevenLabs'in yaptığı ses klonlama, dublaj, yazıya dökme ve sesli kitap işlerini ücretsiz ve kendi "
                "bilgisayarında yapan açık kaynak programı kur. Windows, Mac ve Linux kurulumu ile ilk klon adımları içinde.",
        'etiketler': ['Ses', 'Yapay Zekâ', 'Açık Kaynak'],
        'tarih': '2026-11-24',
    },
    {
        'slug': 'hiring-panel',
        'baslik': "Hiring Panel: CV'ni 7 Claude'a reddettir",
        'ozet': "CV'ni ve iş ilanını yedi farklı değerlendirici Claude'a okutan, hataları tek listede toplayıp CV'ni "
                "aynı bilgilerle baştan yazan ücretsiz skill'i kur. Kullanım komutu ve ipuçları da içinde.",
        'etiketler': ['Kariyer', 'Claude Code', 'Skill'],
        'tarih': '2026-11-24',
    },
    {
        'slug': 'whatsapp-asistan',
        'baslik': 'Claude ile WhatsApp asistanı',
        'ozet': "Müşteri mesajlarına senin yerine cevap veren, fiyat söyleyen ve randevu alan yapay zekâ asistanını "
                "Claude Code ve Kapso ile kur. Maliyetler, numara bağlama ve esnafa satarken dikkat edilecekler de içinde.",
        'etiketler': ['WhatsApp', 'Claude Code', 'Otomasyon'],
        'tarih': '2026-11-23',
    },
    {
        'slug': 'claude-mem',
        'baslik': "claude-mem: Claude'a kalıcı hafıza",
        'ozet': "Claude Code'un oturumlar arasında her şeyi unutmasını bitiren ücretsiz eklentiyi kur. "
                "Yaptıklarını kaydedip özetliyor, yeni oturumda kaldığın yerden devam ediyor. Gizlilik ayarları da içinde.",
        'etiketler': ['Claude Code', 'Eklenti', 'Hafıza'],
        'tarih': '2026-11-23',
    },
    {
        'slug': 'youtube-agent',
        'baslik': 'YouTube Agent: YouTube için ücretsiz Claude ekibi',
        'ozet': "YouTube videoların için haftalık plan, senaryo, kurgu listesi, izlenme analizi ve nişindeki viral "
                "videoları Claude'a hazırlatan ücretsiz eklentiyi kur. Claude Code ve Claude.ai kurulumu içinde.",
        'etiketler': ['YouTube', 'Claude Code', 'Eklenti'],
        'tarih': '2026-11-22',
    },
    {
        'slug': 'superpowers',
        'baslik': "Superpowers: Claude'a süper güç veren eklenti",
        'ozet': "Claude Code'un koda dalmadan önce soru sormasını, plan yapmasını, testle ilerlemesini ve "
                "hataları kök nedeninden çözmesini sağlayan eklentiyi kur. Cursor, Codex ve Gemini CLI kurulumu da içinde.",
        'etiketler': ['Claude Code', 'Eklenti', 'Cursor · Codex · Gemini'],
        'tarih': '2026-11-21',
    },
    {
        'slug': 'claude-5-skill',
        'baslik': 'Claude için 5 süper skill',
        'ozet': "Content Research Writer, Frontend Design, Obsidian, Skill Creator ve Remotion'ı "
                "Claude Code ve Claude.ai'de adım adım kur. Sorun giderme ve güvenlik notları da içinde.",
        'etiketler': ['Claude Code', 'Claude.ai', 'Skill'],
        'tarih': '2026-11-20',
    },
    {
        'slug': 'karpathy-skills',
        'baslik': "Karpathy Skills: Claude'u toparlayan tek dosya",
        'ozet': "Claude Code'un gereksiz kod yazmasını, istemediğin yerlere dokunmasını ve test etmeden "
                "\"bitti\" demesini engelleyen CLAUDE.md dosyasını üç farklı yolla kur.",
        'etiketler': ['Claude Code', 'CLAUDE.md'],
        'tarih': '2026-11-20',
    },
]
