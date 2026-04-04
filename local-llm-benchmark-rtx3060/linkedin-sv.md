# Jag testade 9 lokala AI-modeller på ett vanligt grafikkort. Här är vad som faktiskt fungerar.

![9 glasfår omringar ett NVIDIA RTX-grafikkort på ett träbord](images/cover.png)
*Hur många får ser du? Rätt svar avslöjar mer om AI än du tror.*

Den snabbaste modellen i mitt test producerade 63,5 tokens per sekund. Det är snabbare än de flesta skriver. En thinking-modell med 4 miljarder parametrar, helt lokalt på ett vanligt gamingkort.

Den returnerade också tomma svar på fyra av sex tester.

Välkommen till lokala LLM:er 2026: imponerande och frustrerande, ofta samtidigt.

---

*Testat 4 april 2026 | Ollama 0.20.2 | RTX 3060 12GB*

Jag körde 9 open source-modeller genom 6 standardiserade uppgifter på ett NVIDIA RTX 3060 (12GB VRAM) med Ollama. Inga moln-API:er. Ingen enterprise-hårdvara. Bara ett vanligt grafikkort och ett Python-script.

Testerna:
- Svenska (förklara välfärdssystemet)
- Faktakunskap (TCP vs UDP)
- Kodgenerering (Python-funktion)
- Logik ("En bonde har 17 får. Alla utom 9 dör. Hur många är kvar?")
- Sammanfattning
- Kreativt skrivande (haiku)

---

Här är de fem viktigaste lärdomarna:

**1. Qwen 3.5 4B kör i 63 tokens per sekund. Men du kan inte använda de flesta svaren.**

En 4-miljarders thinking-modell snabbare än jag kan läsa. På ett begagnat gamingkort för ungefär 2 000 kr.

Haken: på fyra av sex tester var det synliga svaret helt tomt. Modellens tänkande åt upp hela token-budgeten innan den hann producera output. När den väl producerade svar (som en primtalsalgoritm i Python) var koden korrekt och välstrukturerad.

Det är inte en trasig modell. Det är ett konfigurationsproblem. Med generösare token-budget kan den här modellen vara extraordinär.

**2. Gemma 3 12B vinner fortfarande i kvalitet.**

5,6 tokens per sekund. Inte snabbt. Men enda modellen som klarade ALLA kategorier felfritt. Naturlig svenska med korrekta termer (Försäkringskassan, A-kassa, föräldrapenning). Ren kod. Perfekt haiku med 5-7-5 stavelser. Tydlig logik.

Vill du ha bäst kvalitet lokalt? Gemma 3.

**3. Bara EN modell misslyckades med logiktestet.**

Rätt svar: 9. Åtta av nio modeller klarade det. Llama 3.1 8B var ensam om att svara 8. Den tolkade "all but 9" som en subtraktion och drog 9 från 17.

Thinking-modellerna hade djupast resonemang. Qwen 3.5 4B analyserade i sitt tänkande om frågan kunde vara en fälla, övervägde alternativa tolkningar, och eliminerade dem systematiskt.

**4. Mistral kan fortfarande inte skriva en korrekt funktionssignatur.**

Uppgiften: skriv en funktion som returnerar primtal. Mistral returnerade `List[bool]`, en boolean-array. Inte primtalen själva.

Alla andra modeller returnerade `list[int]` med faktiska primtal. Mistrals implementation är tekniskt en giltig primtalsalgoritm, men den svarar inte på frågan som ställdes.

**5. Svenska avslöjar allt.**

Tre tydliga nivåer:

Pålitlig: Gemma 3 och Qwen 3.5 8B producerade naturlig svenska med korrekta termer.

Användbar men bristfällig: Mistral, DeepSeek-R1, Llama-modellerna. Begripligt men med grammatiska fel.

Oanvändbar: Qwen 2.5 Coder genererade ord som inte existerar på svenska: "Sjukvårdsvidgothet", "försärtshushåll". Phi-4 Mini skrev "Försköteskassan" istället för Försäkringskassan.

---

**Överraskande: parametrar säger ingenting om VRAM.**

Qwen 3.5 4B (4 miljarder parametrar) äter 11,1 GB VRAM. Gemma 3 (12 miljarder parametrar) äter 11,6 GB. Llama 3.1 med 8 miljarder parametrar klarar sig på 7,1 GB.

Thinking-modeller lagrar extra kontext för sitt resonemang. Kvantisering och arkitektur spelar mer roll än modellstorlek.

---

**Jag testade även NVIDIA NIM. Det funkade inte.**

NIM klassar consumer-GPU:er som "non-free" och blockerar dem. Även med workarounds: på Windows delar drivrutinen VRAM mellan skrivbord och compute, så NIM såg bara 7 av 12 GB som "ledigt."

Ollama: vilken GPU som helst, alla OS, 30 sekunder till första prompten.
NIM: kräver datacenter-GPU (A100/H100), NGC-konto, Docker-login, licensgodkännande. Gav aldrig ett enda svar på min setup.

---

**Snabba rekommendationer:**

Bäst kvalitet: Gemma 3 12B
Bäst resonemang: DeepSeek-R1 8B (bara 8,1 GB VRAM)
Bäst hastighet med användbar output: Llama 3.2 3B (13 tok/s) eller Qwen 2.5 Coder (30 tok/s)
Högst potential: Qwen 3.5 4B (63 tok/s med rätt konfiguration)
Undvik: Llama 3.1 8B (långsammast, enda som misslyckades med logiken)

Vill du använda modellerna med ett ChatGPT-liknande gränssnitt? Kolla in Open WebUI (github.com/open-webui/open-webui).

---

Fullständig benchmark-data, alla modellsvar och Python-scriptet finns på GitHub:
github.com/Labontese/Articles/tree/main/local-llm-benchmark-rtx3060

Har du kört AI lokalt? Vilken modell, och fick du tomma svar?

#AI #LLM #LocalAI #Ollama #RTX3060 #OpenSource #HomeLab #NVIDIA
