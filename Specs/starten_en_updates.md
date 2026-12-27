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
- Eisen: E1, E4
- Status: voorlopig
- Bron: product en code, versie 2.4, nagekeken 27-12-2026
- Controles: V-START-01
- Nagekeken: #47e748

### 2. Bijwerken (P2)
- Situatie: je hebt eigen instellingen.
- Actie: je werkt TarmacView bij.
- Resultaat: je instellingen en logbestand blijven staan.
- Eisen: E2, E5
- Status: voorlopig
- Bron: product en code, versie 2.4, nagekeken 27-12-2026
- Controles: V-UPDATE-03, V-BEWAAR-01
- Nagekeken: #2b3a61

### 3. Een fout in het script (P3)
- Situatie: er gaat iets mis in TarmacView.
- Actie: je kijkt in Log.txt van X-Plane.
- Resultaat: de eerste fout staat erin, na 'TarmacView error:'.
- Eisen: E3
- Status: voorlopig
- Bron: product en code, versie 2.4, nagekeken 27-12-2026
- Controles: V-START-07
- Nagekeken:

### 4. Randgeval: TarmacView kan niet geladen worden (P3)
- Situatie: een bestand van TarmacView ontbreekt of is kapot.
- Actie: X-Plane start of je herlaadt de scripts.
- Resultaat: in Log.txt staat 'TarmacView: could not load' met de reden; FlyWithLua draait door.
- Eisen: E6
- Status: voorlopig
- Bron: zoals het nu is, versie 2.4, 27-12-2026
- Controles: V-START-02
- Nagekeken:

## Eisen

- E1: TarmacView werkt na het starten zonder instellen.
- E2: Een update overschrijft instellingen en logbestand nooit.
- E3: Een fout staat in Log.txt van X-Plane.
- E4: Bij FlyWithLua Macros staat 'TarmacView: settings' (venster dicht bij het starten); voor een toets of knop is er 'FlyWithLua/TarmacView/toggle_settings' ('TarmacView: toggle settings window'), die opent en sluit.
- E5: SkunkCrafts Updater kent het als TarmacView, versie 2.4; instellingen en logbestand worden alleen de eerste keer geleverd.
- E6: Kan TarmacView niet laden, dan staat dat in Log.txt en blijven andere scripts werken.

## Uiterlijk

- Bij het starten verschijnt niets op het scherm: geen venster, geen tekst.
- Zichtbaar zijn alleen de regel in het menu FlyWithLua Macros en de opdracht bij de toetsinstellingen.

## Techniek

- Draagt: `Scripts/TarmacView.lua` (kleine lader met `pcall`) en `Scripts/TarmacView/modules/tarmacview_core.lua` (`add_macro`, `create_command`, `tarmacview_frame`).
- Bij het laden: instellingen lezen; daarna alles per beeld via `do_every_frame`.
- `TarmacView/skunkcrafts_updater_config.txt` (versie, niet op slot) en `skunkcrafts_updater_oncelist.txt` (instellingen, logbestand).
- Mac en Windows: geen aparte code; paden met `/`.

## Klaar als

- Na starten of herladen draait het beeld mee zonder iets in te stellen.
- Na een update zijn instellingen en logbestand ongewijzigd.
