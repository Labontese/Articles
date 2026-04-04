# Jag testade 9 lokala AI-modeller på ett vanligt grafikkort. Här är vad som faktiskt fungerar.

![9 glasfår omringar ett NVIDIA RTX-grafikkort på ett träbord](images/cover.png)
*Hur många får ser du? Rätt svar avslöjar mer om AI än du tror.*

En bonde har 17 får. Alla utom 9 dör. Hur många är kvar?

Svarade du 8? Då resonerar du som Mistral 7B (i sin första version).
Svarade du 1? Då tänker du som Phi-4 Mini.
Båda har fel. Svaret är 9.

Den här enkla frågan blev det mest avslöjande enskilda testet i hela benchmarken. På vår första körning misslyckades två av nio modeller. Efter en uppdatering av Ollama klarade alla nio — men skillnaderna i HUR de resonerade var enorma.

---

*Testat 3-4 april 2026 | Ollama 0.20.2 | RTX 3060 12GB*

Jag körde 9 open source-modeller genom 6 standardiserade uppgifter på ett NVIDIA RTX 3060 (12GB VRAM) med Ollama. Inga moln-API:er. Ingen enterprise-hårdvara. Bara ett vanligt gamingkort och ett Python-script.

Testerna:
- Svenska (förklara välfärdssystemet)
- Faktakunskap (TCP vs UDP)
- Kodgenerering (Python-funktion)
- Logik (fårfrågan)
- Sammanfattning
- Kreativt skrivande (haiku)

---

Den största överraskningen? Det var inte vilken modell som var bäst.

**Det var att en uppdatering av Ollama (0.18.0 → 0.20.2) gav större prestandavinster än att byta modell.**

Qwen 3.5 4B: 8,4 → **63,5 tok/s** (+656%)
Qwen 2.5 Coder: 6,8 → **30,1 tok/s** (+343%)
Mistral 7B: 5,9 → **11,7 tok/s** (+98%)
Gemma 3 12B: 3,8 → **5,5 tok/s** (+45%)

Innan du benchmarkar modeller — uppdatera din runtime.

---

Här är de fem viktigaste lärdomarna:

**1. Gemma 3 12B är fortfarande kvalitetskungen.**

5,5 tokens per sekund. Fortfarande långsammast. Men enda modellen som klarade ALLA kategorier felfritt. Naturlig svenska, ren kod, korrekt logik, perfekt haiku med 5-7-5 stavelser.

Vill du ha bäst kvalitet lokalt? Gemma 3. Acceptera 15-30 sekunders väntan.

**2. Qwen 3.5 4B blev en raket.**

63,5 tok/s. Från medelmåttig till snabbast i testet — 5x snabbare än Gemma 3, 10x snabbare än DeepSeek-R1. Och det är en thinking-modell som resonerar internt.

När den fick fårfrågan stod det i dess interna tänkande:

> "Vänta, finns det en fälla? Vissa versioner av den här frågan har 'Alla utom en överlever'... Syftar 'alla' på bondens får eller alla får i världen?"

Den ifrågasatte sig själv. Ingen standardmodell gjorde det.

Överraskande nog: Qwen 3.5 4B (4 miljarder parametrar) äter mer VRAM än Gemma 3 12B (12 miljarder parametrar). Thinking-modeller lagrar extra kontext för sitt interna resonemang.

**3. Thinking-modeller kräver konfiguration.**

Sätter du en gräns på 200 tokens kan 180 gå till internt resonemang med bara 20 kvar till det synliga svaret. Jag fick initialt tomma svar från alla tre thinking-modeller och behövde två omgångar felsökning för att förstå varför.

Ge dem generösa token-budgetar, annars får du tomma svar.

**4. Phi-4 Mini svarar rätt nu men kan fortfarande inte förklara varför.**

Efter uppdateringen svarar den 9 (rätt!). Men resonemanget innehåller fortfarande nonsens som "none minus nothing" innan den snubblar fram till rätt svar.

Den hittar fortfarande på svenska myndigheter: "AFKp", "MLS", "regionalpolisen." Vet man inte bättre låter det trovärdigt.

Använd den för kodgenerering. Lita inte på den för fakta.

**5. Kodspecialisten hade en bugg i sin kod.**

Qwen 2.5 Coder 7B (nu blixtsnabb på 30 tok/s) skrev `range(2, n)` istället för `range(2, n + 1)`. Den missar alltså det sista primtalet om n själv är ett primtal.

Llama 3.2 med sina 3 miljarder parametrar fick det rätt.

Lita aldrig på en modells kodsvar utan att testa det. Inte ens kodmodellerna.

---

**Jag testade även NVIDIA NIM. Det funkade inte.**

NIM klassar consumer-GPU:er (GeForce RTX) som "non-free" och blockerar dem. På Windows delar drivrutinen VRAM mellan skrivbord och compute, så NIM såg bara 7 av 12 GB som "ledigt."

Ollama: vilken GPU som helst, alla OS, 30 sekunder till första prompten.
NIM: kräver datacenter-GPU (A100/H100), NGC-konto, Docker-login, licensgodkännande. Gav aldrig ett enda svar.

NIM:s optimering ÄR snabbare. Men ekosystemet förutsätter att du har en A100 med 80 GB VRAM, inte ett gamingkort delat med Windows.

---

**Snabba rekommendationer:**

Bäst kvalitet: Gemma 3 12B (5,5 tok/s)
Snabbast med resonemang: Qwen 3.5 4B (63,5 tok/s)
Bäst balans: Llama 3.2 3B (12,9 tok/s)
Bäst för kod: Qwen 2.5 Coder (30 tok/s) för hastighet, Gemma 3 för korrekthet
Viktigast: **Uppdatera Ollama först.**

Vill du använda modellerna med ett ChatGPT-liknande gränssnitt? Kolla in Open WebUI (github.com/open-webui/open-webui) — det kopplas direkt till Ollama.

---

Fullständig benchmark-data, alla modellsvar och Python-scriptet finns på GitHub:
github.com/Labontese/Articles/tree/main/local-llm-benchmark-rtx3060

Har du testat lokala LLM:er? Vilken modell kör du?

#AI #LLM #LocalAI #Ollama #RTX3060 #OpenSource #DeepLearning #NVIDIA
