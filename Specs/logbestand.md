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
- Eisen: E1
- Status: voorlopig
- Bron: handleiding §7, Debug log (versie 2.4)
- Controles: V-LOG-01, V-LOG-02, V-LOG-04
- Nagekeken: #38144c

### 2. Elke seconde (P2)
- Situatie: je taxiet, ook terwijl TarmacView even wijkt voor muis of head tracking.
- Actie: je leest het logbestand.
- Resultaat: er staat elke seconde een regel met wat TarmacView ziet en doet.
- Eisen: E2
- Status: voorlopig
- Bron: handleiding §7, Debug log (versie 2.4)
- Controles: V-LOG-05, V-LOG-06
- Nagekeken: #5e7ae0

### 3. Wisselingen en fouten (P2)
- Situatie: er verandert iets of er gaat iets mis, ook in het venster.
- Actie: je leest het logbestand.
- Resultaat: standwisselingen, gevonden assen en wielen en fouten staan erin.
- Eisen: E3
- Status: voorlopig
- Bron: handleiding §7, Debug log (versie 2.4)
- Controles: V-LOG-07, V-LOG-09, V-LOG-12, V-START-07
- Nagekeken: #41332b

## Eisen

- E1: Het logbestand bevat de hele sessie.
- E2: Elke seconde staat erin wat er gebeurt.
- E3: Wisselingen en fouten staan erin.

## Klaar als

- Een regel per seconde, van begin tot eind van de sessie.
- Elke nieuwe sessie begint leeg.
