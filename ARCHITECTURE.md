# Arkitektur og leveranceplan

## v0.1 (leveret)
CLI -> valideret forskningsspørgsmål -> protokolgenerator -> lokal JSON. Ti divisioner og seks planlagte agentroller. Ingen AI-kald, agentudførelse eller forskningsresultater. Standardbibliotek; ingen hemmeligheder.

## v0.2 (planlagt)
Modeladapter med eksplicit budget, timeout og afbrydelse. Kildeadaptere til åbne videnskabelige databaser. Orkestrering som afgrænset tilstandsmaskine: plan -> retrieval -> analyse -> kritik -> menneskelig godkendelse. Kilder behandles som data, aldrig instrukser. Gem modelversion, prompts, kilde-ID og omkostning. Ingen fri shell-adgang.

## v0.3 (planlagt)
SQLite eller PostgreSQL efter behov; kø, rollebaseret adgang, dashboard, revisionslog og reproduktionspakker. Isolerede analysejobs uden netværk som standard. Secrets i miljø eller secret manager, aldrig i Git. Kryptering, backup og slettepolitik før persondata.

## Trusselsmodel
Prompt injection fra artikler, opdigtede kilder, datalæk, budgetoverskridelser, fejlagtige videnskabelige konklusioner, farlige forslag og agentloop. Modtræk: allowlists, skemavalidering, kildeverifikation, menneskelige gates, begrænset iteration, kvoter, timeout, stopknap, uafhængig kritik. Logning må ikke indeholde hemmeligheder. Ingen uautoriseret adgang eller ekstern handling.

## Gates
- FOUNDATION: dokumenter, kørbar scaffold, lokale tests.
- GENESIS: én modeladapter og én kildeadapter; verificerede citater, stop og budget testet.
- DISCOVERY: mindst 10 pilotspørgsmål vurderet af fagpersoner; sammenlign med enkeltmodel og manuel baseline.
- EXPANSION: skalér kun ved dokumenteret kvalitetsgevinst pr. krone og godkendt risikovurdering.

## Ressourcer
Foundation kræver ingen betalte API-kald. Før cloud eller modelbrug: founder godkender månedligt budget, leverandører, databehandling og adgang. Ingen tids- eller gennembrudsgaranti. Juridisk organisation, licens, finansiering og forskningspartnere er uafklarede.
