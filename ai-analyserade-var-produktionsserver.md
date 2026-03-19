# AI analyserade vår produktionsserver på sekunder. Här är vad den hittade.

En AI-driven analys av 254 000 requests, 22 containers och 13 dagars loggdata från en Grafana/Loki/Alloy-stack. Resultatet levererades på under två sekunder.

---

## Bakgrund

Vi kör en fullskalig produktionsserver med 22 Docker-containers, reverse proxy, SSO-autentisering, flera webbplatser och en komplett observability-stack byggd på Grafana, Prometheus, Loki och Alloy.

Servern genererar enorma mängder data. Metrics, loggar, trafikflöden, felkoder, containerstatistik. Allt samlas in i realtid.

Frågan vi ställde oss var enkel:

**Vad händer om vi ger AI tillgång till allt detta?**

---

## Så här fungerar det

Vår monitoreringsstack ser ut så här:

- **Grafana Alloy** samlar in metrics, loggar och traces från alla 22 containers
- **Prometheus** lagrar tidsseriedata med 30 dagars retention
- **Loki** lagrar loggdata med 30 dagars retention
- **Grafana** visualiserar allt i dashboards

Normalt sitter en tekniker och granskar dashboards manuellt. Klickar runt i Grafana, filtrerar loggar i Loki, korrelerar mönster mellan olika datakällor.

Vi exporterade istället all data och matade den till en AI-modell med en enkel instruktion: "Analysera serverns hälsa, identifiera problem och prioritera åtgärder."

---

## Vad AI:n levererade på under 2 sekunder

### Kapacitetsanalys

AI:n identifierade omedelbart att servern är massivt överprovisionerad:

- **CPU:** 1.4% genomsnitt över 13 dagar (16 trådar tillgängliga)
- **Minne:** 5.9% använt (3.7 GB av 64 GB)
- **Disk:** 22.5% använt (105 GB av 435 GB)
- **Load average:** 0.18 på 16 kärnor

Den konstaterade att servern kan hantera 10 gånger nuvarande trafikvolym utan uppgraderingar. Något som en manuell granskning troligen hade bekräftat, men inte lika snabbt kvantifierat.

### Trafikanalys av 254 000 requests

Här blir det intressant. AI:n bröt ner all trafik per sajt, per statuskod och per mönster:

- 132 849 lyckade svar (200 OK)
- 72 473 Not Found-fel (404)
- 16 408 redirects (302)
- 13 299 Method Not Allowed (405)
- 539 interna serverfel (500)

**29% av all trafik var 404-fel.** Det låter katastrofalt. Men AI:n grävde djupare.

### Deep dive på 72 473 stycken 404-fel

Istället för att bara flagga siffran som "dålig" kategoriserade AI:n varje enskilt 404-svar:

- **~45 000 (62%):** Automatiserade sårbarhetsscanners. IP-adresser som systematiskt probar webhook-endpoints, konfigurationsfiler och admin-sökvägar. Normal internetbrus. Inte åtgärdbart.
- **~15 000 (21%):** WordPress-ghost-trafik. Bottar som fortfarande förväntar sig WordPress-endpoints på sajter som migrerat till Next.js. Låg prioritet.
- **~8 000 (11%):** Auth-endpoint-probning. Bottar som testar autentiseringsgränssnittet. Inte åtgärdbart.
- **~3 000 (4%):** Saknade redirects från gammal sajt. Gamla URL:er som riktiga användare och Google fortfarande besöker. **Åtgärdbart.**
- **~1 500 (2%):** SEO-discovery. AI-crawlers som letar efter llms.txt, ads.txt och liknande. Låg prioritet.

Den här typen av kategorisering hade tagit en tekniker timmar att genomföra manuellt. AI:n gjorde det på en bråkdel av en sekund.

### Säkerhetsanalys

AI:n identifierade aktiva hot:

- Systematisk webhook-probning (varje timme)
- Konfigurationsfilsökning (dagligen)
- WordPress-sårbarhetsscanning (dagligen)
- Credential stuffing mot autentisering (periodiskt)

I samtliga fall konstaterade den att servern svarar korrekt: inga filer läcker, alla probar får 404 eller 500 på filer som inte ska nås via HTTP.

### Felanalys (500-fel)

AI:n undersökte alla 539 interna serverfel och kategoriserade dem:

- **47 stycken på huvudsajten:** 30 från en kort nginx-migration, 3 från ett container-bygge, 14 från scanner-brus. Alla lösta.
- **298 på wiki-tjänsten:** Historiska fel utanför nuvarande loggretention. Noll fel senaste 7 dagarna. Friskt.
- **51 på WordPress-sajt:** Scanner-trafik som triggar 500 på interna PHP-filer. Inte åtgärdbart, sajterna fungerar korrekt.

### Prioriterade rekommendationer

Slutligen levererade AI:n fem konkreta åtgärder, sorterade efter prioritet:

1. **P1:** Lägg till redirects för gamla URL:er (SEO-påverkan)
2. **P2:** Tysta HTTPS-varningar i API-loggar (kosmetiskt men brusigt)
3. **P3:** Överväg IP-blocklist för kända scanners
4. **P4:** Lägg till llms.txt för AI-crawlers
5. **Ingen åtgärd:** Serverresurser, container-hälsa, SSL, WordPress-sajter, wiki, API, backups

---

## Varför det här spelar roll

Det handlar inte om att AI ersätter systemadministratörer. Det handlar om vad som händer med analyskapaciteten.

**En manuell granskning av den här datan tar 2 till 4 timmar.** Du öppnar Grafana, kollar CPU-grafer, byter till Loki, filtrerar loggar per sajt, räknar 404:or, googlar misstänkta IP-adresser, korrelerar tidsstämplar med deploy-event. Det är noggrant, kompetent arbete. Men det är långsamt.

**AI:n levererade samma analys, med samma djup, på under 2 sekunder.**

Det som gör det extra kraftfullt:

- **Korrelation.** AI:n kopplade ihop en användares 500-fel med en specifik container-omstart och verifierade att samma användare kunde logga in igen 4 minuter senare. Den typen av tidslinje-analys kräver manuellt att du har flera flikar öppna samtidigt.
- **Kategorisering.** 72 473 stycken 404-fel blev fem tydliga kategorier med procentsatser och åtgärdsrekommendationer. Ingen manuell sampling eller gissning.
- **Kontext.** AI:n förstod att HTTPS-varningar i API-loggar är kosmetiska (Traefik hanterar TLS uppströms) istället för att flagga dem som säkerhetsproblem.
- **Prioritering.** Istället för en platt lista med "problem" fick vi viktade rekommendationer. P1 först, "ingen åtgärd krävs" sist.

---

## Teknisk implementation

Implementationen är enklare än man tror:

1. Exportera Prometheus-metrics via API (CPU, minne, disk, container-stats)
2. Exportera Loki-loggar via API (trafikloggar, felloggar, access-loggar)
3. Strukturera datan i ett format AI:n kan bearbeta
4. Kör analysen med en tydlig prompt

Alloy som collector gör steg 1 och 2 trivialt. Den samlar redan in allt. Frågan är bara hur du konsumerar det.

---

## Slutsats

Grafana, Loki och Alloy ger dig synlighet. Dashboards visar vad som händer.

AI ger dig förståelse. Den berättar vad det betyder, vad du ska göra åt det och i vilken ordning.

För en produktionsserver med 22 containers och 254 000 requests producerade AI:n en fullständig hälsorapport med kategoriserade fel, säkerhetsanalys och prioriterade rekommendationer. På under 2 sekunder.

Det är inte framtiden. Det är nu.
