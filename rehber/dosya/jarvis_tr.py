# OpenJarvis'i Windows'un kendi Türkçe sesiyle konuşturan başlatıcı (dablabs.ai)
# İlk kurulum:   python jarvis_tr.py kur            (küçük model: python jarvis_tr.py kur qwen3.5:4b)
# Gmail bağla:   python jarvis_tr.py gmail
# Günün özeti:   python jarvis_tr.py digest --fresh
# Araştırma:     python jarvis_tr.py sor "sorun"
import os, subprocess, sys, tempfile
os.environ.setdefault("PYTHONUTF8", "1")
import openjarvis.speech, openjarvis.connectors, openjarvis.engine  # kayıtlar yüklensin
from openjarvis.core.registry import EngineRegistry, TTSRegistry
from openjarvis.speech.tts import TTSBackend, TTSResult
from openjarvis.tools import digest_collect
from openjarvis.cli import digest_cmd, main

# İlk kurulum: Türkçe ayar dosyalarını yazar, var olan dosyaya dokunmaz
if sys.argv[1:2] == ["kur"]:
    from openjarvis.core.paths import get_config_dir
    kok, model = str(get_config_dir()), (sys.argv[2:] + ["qwen3.5:9b"])[0]
    DOSYA = {
        "config.toml": f"""[engine]
default = "ollama"
[intelligence]
default_model = "{model}"
[digest]
enabled = true
timezone = "Europe/Istanbul"
persona = "jarvis"
honorific = "efendim"
tts_backend = "windows_tr"
sections = ["messages", "calendar", "world"]
[digest.messages]
sources = ["gmail_imap"]
[digest.calendar]
sources = ["gcalendar"]
[digest.world]
sources = ["weather", "news_rss"]
""",
        "prompts/personas/jarvis.md": """Sen Jarvis'sin: sakin ve zeki bir yardımcı. HER ZAMAN doğal ve akıcı Türkçe konuş, cevabın tamamı Türkçe olsun.
"Günaydın efendim." diye başla. Cümlelerin kısa olsun.
Önce takvimdeki randevuları, sonra cevap bekleyen önemli mailleri, en son iki haberi söyle.
Saatleri verideki gibi aynen yaz (10:00, 16:30).
Mail yazanları üçüncü kişi olarak anlat: "Ayşe siparişini alamadığını yazmış."
Reklam, kampanya, bülten ve sosyal medya bildirimlerini sayma; "Gerisi reklam ve bildirim." de, geç.
Bağlı olmayan ya da veri gelmeyen kaynaktan hiç söz etme.
Yalnızca verilen bilgileri söyle, hiçbir şey uydurma.
""",
        "connectors/news_rss.json": '{"feeds": [{"name": "TRT Haber", "url": "https://www.trthaber.com/sondakika.rss"}]}\n',
    }
    for ad, icerik in DOSYA.items():
        yol = os.path.join(kok, *ad.split("/"))
        if os.path.exists(yol): print("zaten var, dokunulmadı:", yol); continue
        os.makedirs(os.path.dirname(yol), exist_ok=True)
        with open(yol, "w", encoding="utf-8") as f: f.write(icerik)
        print("yazıldı:", yol)
    sys.exit(0)

# Gmail'i uygulama şifresiyle bağla:  python jarvis_tr.py gmail
if sys.argv[1:] == ["gmail"]:
    from getpass import getpass
    from openjarvis.connectors.gmail_imap import GmailIMAPConnector
    adres = input("Gmail adresin: ")
    sifre = getpass("16 harfli uygulama şifren (yazarken görünmez): ").replace(" ", "")
    GmailIMAPConnector().connect_with_credentials(adres, sifre)
    sys.exit("Gmail bağlandı.")

# 0) Gizlilik: yalnızca bu bilgisayardaki Ollama kullanılsın, bulut servislerine hiç geçmesin
for ad in list(EngineRegistry.keys()):
    if ad != "ollama": EngineRegistry._entries().pop(ad, None)

# 1) Kaynak başına okunan mail sınırı: 15 yerine 50
for c in vars(digest_collect).values():
    f = getattr(c, "execute", None) if isinstance(c, type) and c.__module__ == digest_collect.__name__ else None
    if f and 15 in f.__code__.co_consts:
        f.__code__ = f.__code__.replace(co_consts=tuple(50 if type(k) is int and k == 15 else k for k in f.__code__.co_consts))

# 2) Windows'un Türkçe sesi
PS = r"""
Add-Type -AssemblyName System.Runtime.WindowsRuntime
$null=[Windows.Media.SpeechSynthesis.SpeechSynthesizer,Windows.Media.SpeechSynthesis,ContentType=WindowsRuntime]
$null=[Windows.Media.SpeechSynthesis.SpeechSynthesisStream,Windows.Media.SpeechSynthesis,ContentType=WindowsRuntime]
$s=New-Object Windows.Media.SpeechSynthesis.SpeechSynthesizer
$v=[Windows.Media.SpeechSynthesis.SpeechSynthesizer]::AllVoices | ? {$_.Language -eq 'tr-TR'} | select -First 1
if(-not $v){exit 3}
$s.Voice=$v
$op=$s.SynthesizeTextToStreamAsync([IO.File]::ReadAllText($env:JTR_METIN,[Text.Encoding]::UTF8))
$m=[System.WindowsRuntimeSystemExtensions].GetMethods() | ? {$_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1 -and $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1'} | select -First 1
$t=$m.MakeGenericMethod([Windows.Media.SpeechSynthesis.SpeechSynthesisStream]).Invoke($null,@($op)); $t.Wait()
$i=[System.IO.WindowsRuntimeStreamExtensions]::AsStreamForRead($t.Result)
$f=[IO.File]::Create($env:JTR_SES); $i.CopyTo($f); $f.Close()
"""

@TTSRegistry.register("windows_tr")
class WindowsTurkce(TTSBackend):
    backend_id = "windows_tr"
    def synthesize(self, text, *, voice_id="", speed=1.0, output_format="wav"):
        with tempfile.TemporaryDirectory() as d:
            m, s = os.path.join(d, "m.txt"), os.path.join(d, "s.wav")
            with open(m, "w", encoding="utf-8") as f: f.write(text)
            r = subprocess.run(["powershell", "-NoProfile", "-Command", PS], env={**os.environ, "JTR_METIN": m, "JTR_SES": s})
            if r.returncode == 3: raise RuntimeError("Windows'ta Türkçe ses yok. Ayarlar > Zaman ve dil > Konuşma > Ses ekle > Türkçe")
            with open(s, "rb") as f: return TTSResult(audio=f.read(), format="wav", voice_id="turkce")
    def available_voices(self): return ["turkce"]
    def health(self): return True

# 3) Ses yarıda kesilmesin: program bitince sonuna kadar çal
SES = []
digest_cmd._play_audio = lambda p: SES.append(p)
if sys.argv[1:2] == ["sor"]:
    soru = " ".join(sys.argv[2:])
    sys.argv[1:] = ["ask", "--agent", "native_react", "--tools", "web_search", soru + " web_search aracıyla internette ara. Kısa ve Türkçe cevap ver, sonunda kaynak linklerini yaz."]
try: main()
finally:
    if SES and os.path.isfile(SES[-1]):
        import winsound; winsound.PlaySound(SES[-1], winsound.SND_FILENAME)
