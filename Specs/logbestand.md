# Logbestand

**Bedoeling:** als iets niet werkt, staat in het logbestand wat TarmacView zag en deed.

Onderdelen: logbestand

Uiterlijk (kleuren, lijnen, letters): volgens `TarmacXP/brand/BRAND.md`.

Tekenen: alles wat dit onderdeel in X-Plane op het scherm zet, is getekend met OpenGL en ziet er op Mac en Windows hetzelfde uit. Nooit kale tekst of een kader van X-Plane zelf.

## Verhalen

- P1: Als vlieger wil ik mijn hele sessie terug kunnen lezen, zodat ik een probleem kan melden.
- P2: Als vlieger wil ik zien wat TarmacView zag en deed.

## Situaties

### 1. De hele sessie (P1)
- Situatie: het logbestand staat aan.
- Actie: je gebruikt TarmacView, ook met Defaults of het logbestand uit en weer aan.
- Resultaat: de hele sessie blijft staan; bij een nieuwe sessie begint het leeg.
- Eisen: E1, E4, E6
- Status: voorlopig
- Bron: handleiding §7, Debug log (versie 2.4)
- Controles: V-LOG-01, V-LOG-02, V-LOG-04
- Nagekeken: #38144c

### 2. Elke seconde (P2)
- Situatie: je taxiet, ook terwijl TarmacView even wijkt voor muis of head tracking.
- Actie: je leest het logbestand.
- Resultaat: er staat elke seconde een regel met wat TarmacView ziet en doet.
- Eisen: E2, E5
- Status: voorlopig
- Bron: handleiding §7, Debug log (versie 2.4)
- Controles: V-LOG-05, V-LOG-06
- Nagekeken: #5e7ae0

### 3. Wisselingen en fouten (P2)
- Situatie: er verandert iets of er gaat iets mis, ook in het venster.
- Actie: je leest het logbestand.
- Resultaat: standwisselingen, gevonden assen en wielen en fouten staan erin.
- Eisen: E3, E7
- Status: voorlopig
- Bron: handleiding §7, Debug log (versie 2.4)
- Controles: V-LOG-07, V-LOG-09, V-LOG-12, V-START-07
- Nagekeken: #41332b

## Eisen

- E1: Het logbestand bevat de hele sessie.
- E2: Elke seconde staat erin wat er gebeurt.
- E3: Wisselingen en fouten staan erin.
- E4: Het bestand heet TarmacView_debug.log en staat in de map TarmacView; de eerste regel is versie, datum en tijd, elke regel daarna begint met de tijd.
- E5: De regel per seconde noemt stand, richtingsroer, tiller, neuswiel, draaisnelheid, snelheid in kt, op de grond, waarom recht en de draaihoek.
- E6: Het logbestand staat standaard aan; het vinkje werkt meteen en uit schrijft niets.
- E7: Erin staan: waar TarmacView geladen is, wisseling van stand en van reden om recht te blijven, aantal tiller-assen, stuurwielen en grootste stuurhoek, aantal banen, wijken voor een ander en de eerste fout tijdens het draaien.

## Uiterlijk

- Geen beeld in X-Plane: een gewoon tekstbestand.
- Venster: vinkje 'Debug log (TarmacView_debug.log)' onderaan.

## Techniek

- Draagt: `Scripts/TarmacView/modules/tarmacview_core.lua` (`log`, `log_close`, aanroepen in `frame_inner` en `keep_straight`).
- Het bestand wordt bij de eerste regel nieuw geopend en na elke regel weggeschreven; regel per seconde vanuit de vluchtlus.
- Bij afsluiten of herladen gesloten (`do_on_exit`).
- Niet te openen: er wordt niets gelogd en TarmacView werkt door.
- Mac en Windows: geen aparte code.

## Klaar als

- Een regel per seconde, van begin tot eind van de sessie.
- Elke nieuwe sessie begint leeg.
