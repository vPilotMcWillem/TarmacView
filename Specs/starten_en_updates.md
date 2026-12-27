# Starten en updates

**Bedoeling:** TarmacView werkt meteen en blijft bij zonder dat je iets kwijtraakt.

Onderdelen: starten_en_menu, updates

Uiterlijk (kleuren, lijnen, letters): volgens `TarmacXP/brand/BRAND.md`.

Tekenen: alles wat dit onderdeel in X-Plane op het scherm zet, is getekend met OpenGL en ziet er op Mac en Windows hetzelfde uit. Nooit kale tekst of een kader van X-Plane zelf.

## Verhalen

- P1: Als vlieger wil ik dat TarmacView meteen werkt.
- P2: Als vlieger wil ik bij een update mijn instellingen houden.
- P3: Als vlieger wil ik een fout kunnen terugvinden.

## Situaties

### 1. Starten (P1)
- Situatie: TarmacView staat in FlyWithLua.
- Actie: je start X-Plane of herlaadt de scripts.
- Resultaat: TarmacView werkt, zonder instellen.
- Eisen: E1
- Status: voorlopig
- Bron: handleiding §3 (versie 2.4)
- Controles: V-START-01
- Nagekeken: #47e748

### 2. Bijwerken (P2)
- Situatie: je hebt eigen instellingen.
- Actie: je werkt TarmacView bij.
- Resultaat: je instellingen en logbestand blijven staan.
- Eisen: E2
- Status: voorlopig
- Bron: handleiding §6 (versie 2.4)
- Controles: V-UPDATE-03, V-BEWAAR-01
- Nagekeken: #2b3a61

### 3. Een fout in het script (P3)
- Situatie: er gaat iets mis in TarmacView.
- Actie: je kijkt in Log.txt van X-Plane.
- Resultaat: de fout staat erin.
- Eisen: E3
- Status: voorlopig
- Bron: handleiding §7 (versie 2.4)
- Controles: V-START-07
- Nagekeken: #5491c9

## Eisen

- E1: TarmacView werkt na het starten zonder instellen.
- E2: Een update overschrijft instellingen en logbestand nooit.
- E3: Een fout staat in Log.txt van X-Plane.

## Klaar als

- Na starten of herladen draait het beeld mee zonder iets in te stellen.
- Na een update zijn instellingen en logbestand ongewijzigd.
