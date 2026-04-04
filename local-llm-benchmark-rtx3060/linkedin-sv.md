# Jag testade 9 lokala AI-modeller på ett vanligt grafikkort. Här är vad som faktiskt fungerar.

![9 glasfår omringar ett NVIDIA RTX-grafikkort på ett träbord](images/cover.png)
*Hur många får ser du? Rätt svar avslöjar mer om AI än du tror.*

Den snabbaste modellen i mitt test producerade 68 tokens per sekund. På ett begagnat gamingkort för ungefär 2 000 kr.

Men den mest intressanta upptäckten handlade inte om hastighet. Det var hur mycket token-budgeten förändrar allt: samma modell som gav tomma svar i en körning producerade utmärkta svar i nästa, bara genom att ge den mer utrymme att tänka.

---

*Testat 4 april 2026 | Ollama 0.20.2 | RTX 3060 12GB*

Jag körde 9 open source-modeller genom 6 standardiserade uppgifter, varje modell **två gånger**: en gång med standard-budget och en gång med 3-5x fler tokens. Inga moln-API:er. Bara ett vanligt grafikkort och ett Python-script.

---

Här är de viktigaste lärdomarna:

**1. Token-budgeten förändrar allt.**

Samma modeller. Samma frågor. Samma hårdvara. Enda skillnaden var hur många tokens varje modell fick generera.

GLM-4.7-Flash kraschade helt i standard-körningen. Med hög budget producerade den synliga svar på 5 av 6 tester. En modell som verkade helt trasig var egentligen bara svältfödd på tokens.

Qwen 3.5 4B gick från 2 synliga svar till 4. Men även med 4 000 tokens för logiktestet spenderade den alla 4 000 på internt tänkande utan att producera ett synligt svar.

Innan du dömer en modell som dålig: prova med tre gånger så många tokens.

**2. Fler tokens ger också högre hastighet.**

Det här var oväntat:

Qwen 2.5 Coder: 30 → **68 tok/s** (+127%)
Qwen 3.5 8B: 9,3 → **17,6 tok/s** (+89%)
DeepSeek-R1: 4,5 → **6,7 tok/s** (+49%)

Förklaringen: med låga token-gränser spenderar modeller proportionellt mer tid på prompt-utvärdering. Med högre gränser når GPU:n full genomströmning.

**3. Llama 3.1 fixade sin logik med mer utrymme.**

I standard-körningen var Llama 3.1 8B den enda modellen som misslyckades med fårfrågan (svarade 8). Med 1 000 tokens istället för 200 svarade den korrekt (9) med tydligt resonemang.

Standard-testets "enda logik-misslyckande" handlade inte om modellens förmåga. Det handlade om testförhållandena.

**4. Gemma 3 12B behöver inte hög budget för att lysa.**

5,8 tok/s. Långsammast. Men enda modellen som producerade synliga, högkvalitativa svar på alla sex tester i BÅDA körningarna. Naturlig svenska, ren kod, perfekt haiku. Den vet när den ska sluta.

**5. Thinking-modeller kan tänka för evigt.**

Även med 4 000 tokens producerade Qwen 3.5 4B 11 507 tecken internt resonemang utan att skriva ett synligt svar. De har ingen "jag har tänkt klart"-tröskel. De tänker tills budgeten tar slut.

I produktion behöver thinking-modeller inte bara hög token-budget utan explicit konfiguration som reserverar tokens för det synliga svaret.

**6. Svenska avslöjar fortfarande allt.**

Fler tokens förbättrade inte svenska-kvaliteten. Modeller som producerar dålig svenska gör det på grund av träningsdata, inte token-gränser.

Pålitlig: Gemma 3 och Qwen 3.5 8B.
Användbar: Mistral, DeepSeek-R1, Llama-modellerna.
Oanvändbar: Qwen 2.5 Coder ("Sjukvårdsvidgothet") och Phi-4 Mini ("Försköteskassan").

---

**NVIDIA NIM funkade fortfarande inte.** Consumer-GPU:er blockeras. Ollama är det realistiska valet.

---

**Snabba rekommendationer:**

Bäst kvalitet: Gemma 3 12B (konsekvent i båda körningarna)
Bäst hastighet: Qwen 2.5 Coder 7B (68 tok/s med hög budget)
Bäst balans: Llama 3.2 3B (13 tok/s, korrekt logik, rimlig svenska)
Högst potential: Qwen 3.5 4B (63 tok/s, men kräver konfiguration)
Mest förbättrad: GLM-4.7-Flash (från helt trasig till 5/6 svar)
Viktigast: **Ge modellerna fler tokens innan du dömer dem.**

Vill du använda modellerna med ett ChatGPT-liknande gränssnitt? Kolla in Open WebUI (github.com/open-webui/open-webui).

---

Fullständig benchmark-data för båda körningarna finns på GitHub:
github.com/Labontese/Articles/tree/main/local-llm-benchmark-rtx3060

Har du kört AI lokalt? Vilken modell, och hur många tokens gav du den?

#AI #LLM #LocalAI #Ollama #RTX3060 #OpenSource #HomeLab #NVIDIA
