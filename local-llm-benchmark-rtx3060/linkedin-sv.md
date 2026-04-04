# Jag testade 9 lokala AI-modeller på ett vanligt grafikkort. Här är vad som faktiskt fungerar.

![9 glasfår omringar ett NVIDIA RTX-grafikkort på ett träbord](images/cover.png)
*Hur många får ser du? Rätt svar avslöjar mer om AI än du tror.*

En bonde har 17 får. Alla utom 9 dör. Hur många är kvar?

Svarade du 8? Då resonerar du som Mistral 7B.
Svarade du 1? Då tänker du som Phi-4 Mini.
Båda har fel. Svaret är 9.

Den här enkla frågan blev det mest avslöjande enskilda testet i hela benchmarken. Två av nio modeller misslyckades, och HUR de andra löste den visade fundamentala skillnader i hur AI-modeller faktiskt resonerar.

---

*Testat 3-4 april 2026 | Ollama 0.18.0 | RTX 3060 12GB*

Jag körde 9 open source-modeller genom 6 standardiserade uppgifter på ett NVIDIA RTX 3060 (12GB VRAM) med Ollama. Inga moln-API:er. Ingen enterprise-hårdvara. Bara ett vanligt gamingkort och ett Python-script.

Testerna:
- Svenska (förklara välfärdssystemet)
- Faktakunskap (TCP vs UDP)
- Kodgenerering (Python-funktion)
- Logik (fårfrågan)
- Sammanfattning
- Kreativt skrivande (haiku)

---

Här är de fem viktigaste lärdomarna:

**1. Gemma 3 12B vinner allt, men du får vänta.**

3,8 tokens per sekund. Långsammast i testet. Men enda modellen som klarade ALLA kategorier felfritt. Naturlig svenska, ren kod, korrekt logik, perfekt haiku med 5-7-5 stavelser.

Vill du ha bäst kvalitet lokalt? Gemma 3. Acceptera att det tar 30-60 sekunder per svar.

**2. Thinking-modeller imponerar, men kräver konfiguration.**

DeepSeek-R1, Qwen 3.5 4B och Qwen 3.5 8B är "reasoning-modeller" som tänker internt innan de svarar.

När Qwen 3.5 4B fick fårfrågan stod det i dess interna tänkande:

> "Vänta, finns det en fälla? Vissa versioner av den här frågan har 'Alla utom en överlever'... Syftar 'alla' på bondens får eller alla får i världen?"

Den ifrågasatte sig själv. Ingen standardmodell gjorde det.

Haken: de behöver 4-5x fler tokens. Sätter du en gräns på 200 tokens kan 180 gå till internt resonemang med bara 20 kvar till det synliga svaret. Jag fick initialt tomma svar från alla tre och behövde två omgångar felsökning för att förstå varför.

Överraskande nog: Qwen 3.5 4B (4 miljarder parametrar) äter mer VRAM än Gemma 3 12B (12 miljarder parametrar). Thinking-modeller lagrar extra kontext för sitt interna resonemang.

**3. Llama 3.2 3B ger mest valuta för pengarna.**

10,4 tokens per sekund. Nästan 3x snabbare än Gemma 3. Korrekt logik. Bara 8,2 GB VRAM.

Svenskan har fel ("comprehensive välfärdsstat"), men för prototyper och snabba iterationer slår inget dess balans mellan hastighet och kvalitet.

**4. Phi-4 Mini är farligt självsäker när den har fel.**

Den svarade "1 får" med fullständigt självförtroende och ett utförligt men helt felaktigt resonemang.

Den hittade också på svenska myndigheter som inte existerar: "AFKp", "MLS", "regionalpolisen." Vet man inte bättre låter det trovärdigt.

Snabba modeller som hallucinerar med självförtroende är farligare än långsamma modeller som tvekar.

**5. Kodspecialisten hade en bugg i sin kod.**

Qwen 2.5 Coder 7B, modellen specifikt tränad för kodgenerering, skrev `range(2, n)` istället för `range(2, n + 1)`. Den missar alltså det sista primtalet om n själv är ett primtal.

Llama 3.2 med sina 3 miljarder parametrar fick det rätt.

Lita aldrig på en modells kodsvar utan att testa det. Inte ens kodmodellerna.

---

**Jag testade även NVIDIA NIM. Det funkade inte.**

NVIDIA marknadsför NIM som snabbare alternativ till Ollama med TensorRT-optimering. Jag försökte köra det på samma RTX 3060.

Det kom aldrig förbi laddningsskärmen.

NIM klassar consumer-GPU:er (GeForce RTX) som "non-free" och blockerar dem. Även med workarounds: på Windows delar drivrutinen VRAM mellan skrivbord och compute, så NIM såg bara 7 av 12 GB som "ledigt."

Ollama: vilken GPU som helst, alla OS, 30 sekunder till första prompten.
NIM: kräver datacenter-GPU (A100/H100), NGC-konto, Docker-login, licensgodkännande. Gav aldrig ett enda svar på min setup.

NIM:s optimering ÄR snabbare. Men ekosystemet förutsätter att du har en A100 med 80 GB VRAM, inte ett gamingkort delat med Windows.

---

**Snabba rekommendationer:**

Bäst kvalitet: Gemma 3 12B
Bäst resonemang: DeepSeek-R1 8B
Bäst hastighet/kvalitet: Llama 3.2 3B
Bäst för kod: Gemma 3 12B eller Qwen 3.5 8B
Undvik: Phi-4 Mini (hallucinerar) och Mistral 7B (inte bäst på något)

Vill du använda modellerna med ett ChatGPT-liknande gränssnitt? Kolla in Open WebUI (github.com/open-webui/open-webui) — det kopplas direkt till Ollama.

---

Fullständig benchmark-data, alla modellsvar och Python-scriptet finns på GitHub:
github.com/Labontese/Articles/tree/main/local-llm-benchmark-rtx3060

Har du testat lokala LLM:er? Vilken modell kör du?

#AI #LLM #LocalAI #Ollama #RTX3060 #OpenSource #DeepLearning #NVIDIA
