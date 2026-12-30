# Kijk in de bocht

**Bedoeling:** tijdens het taxiën kijk je vanzelf de bocht in, zonder iets in te stellen.

Onderdelen: kijk_in_de_bocht, stuurbronnen

Uiterlijk (kleuren, lijnen, letters): volgens `TarmacXP/brand/BRAND.md`.

Tekenen: alles wat dit onderdeel in X-Plane op het scherm zet, is getekend met OpenGL en ziet er op Mac en Windows hetzelfde uit. Nooit kale tekst of een kader van X-Plane zelf.

## Verhalen

- P1: Als vlieger wil ik dat mijn beeld met de bocht meedraait, zodat ik zie waar ik heen rij.
- P2: Als vlieger wil ik dat dit werkt hoe ik ook stuur, zodat ik niets hoef in te stellen.
- P3: Als vlieger wil ik mijn eigen beeld terug als er niet gestuurd wordt of TarmacView uit staat.

## Situaties

### 1. Een bocht maken (P1)
- Situatie: je taxiet in het cockpitbeeld.
- Actie: je stuurt links of rechts.
- Resultaat: het beeld draait vloeiend dezelfde kant op; bij volle uitslag 15 graden; 4% uitslag of minder doet niets.
- Eisen: E1, E2, E5
- Status: voorlopig
- Bron: product en code, versie 2.4, nagekeken 27-12-2026
- Controles: V-BOCHT-01, V-BOCHT-03, V-BOCHT-05, V-BOCHT-07, V-STUUR-02
- Nagekeken:

### 2. Meer of minder meedraaien (P1)
- Situatie: je wilt verder of minder ver meekijken.
- Actie: je stelt de grootste hoek in.
- Resultaat: het beeld draait bij volle uitslag tot die hoek, in te stellen van 0 tot 35 graden.
- Eisen: E2
- Status: voorlopig
- Bron: product en code, versie 2.4, nagekeken 27-12-2026
- Controles: V-BOCHT-02
- Nagekeken:

### 3. Sturen op jouw manier (P2)
- Situatie: je stuurt met pedalen, draaistick, tiller, neuswiel, remmen of een truck.
- Actie: het toestel maakt een bocht.
- Resultaat: het beeld draait mee; de grootste uitslag telt.
- Eisen: E3, E6
- Status: voorlopig
- Bron: product en code, versie 2.4, nagekeken 27-12-2026
- Controles: V-STUUR-01, V-STUUR-05, V-STUUR-06, V-STUUR-09, V-STUUR-11
- Nagekeken: #1c6b3a

### 4. Weer rechtuit (P3)
- Situatie: je hebt een bocht gemaakt.
- Actie: je stuurt weer recht.
- Resultaat: het beeld loopt vloeiend terug tot het weer staat zoals jij het had.
- Eisen: E4
- Status: voorlopig
- Bron: product en code, versie 2.4, nagekeken 27-12-2026
- Controles: V-BOCHT-09
- Nagekeken:

### 5. Uitzetten in een bocht (P3)
- Situatie: je beeld staat gedraaid.
- Actie: je zet TarmacView uit.
- Resultaat: de draai van TarmacView gaat eraf en het beeld draait niet meer mee.
- Eisen: E4
- Status: voorlopig
- Bron: handleiding §4, Camera, en §5 (versie 2.4)
- Controles: V-BOCHT-10, V-BOCHT-11
- Nagekeken: #df8551

## Eisen

- E1: Het beeld draait met de bocht mee zonder instellen.
- E2: Standaard 15 graden bij volle uitslag, instelbaar tot 35.
- E3: Elke manier van sturen telt.
- E4: TarmacView voegt alleen zijn eigen draai toe en haalt die er weer af.
- E5: Volgtijd 0,35 s (0 = direct, hoger = trager); curve 1 is recht evenredig, hoger is rustiger rond het midden; 'Invert direction' draait de kant om; na een hapering springt het beeld niet.
- E6: Richtingsroer, tiller ('Nosewheel Tiller', omgekeerde as telt omgekeerd), neuswielhoek (bij een stuurhoek van meer dan 1 graad) en draaisnelheid (12 graden/s is vol). Draait het neuswiel, dan bepaalt dat de kant van de tiller. Een andere as of ander toestel telt binnen 2 s.
- E7: Rijdt TarmacPilot (TaxiBot met sturen op Auto, of ATD), dan reageert het beeld niet op het volgen van de lijn en beweegt het vloeiend (eigenaar, 29-12-2026). Voorlopig, eigen invulling van Claude: alleen de draaisnelheid telt, dode zone 0,08, speling 1,5 graad, twee filters van 0,6 s; verzet iets het hoofd, dan valt het beeld niet terug naar 0.

## Uiterlijk

- Niets getekend: je ziet alleen het beeld draaien.
- De instellingen staan in het venster onder Turning en Sources (zie Instellingen).

## Techniek

- Draagt: `Scripts/TarmacView/modules/tarmacview_core.lua` (`rescan`, `steer_input`, `compute_target`, `smooth`, `frame_inner`).
- Elk beeld (`do_every_frame`); tiller-assen en stuurwielen elke 2 s opnieuw.
- Leest o.a. `yoke_heading_ratio`, `joystick_axis_assignments`, `_values`, `_reverse`, `tire_steer_actual_deg`, `acf_gear_steers`, `acf_nw_steerdeg1`, `flightmodel/position/R`, `total_running_time_sec`.
- Draaihoek = uitslag (na dode zone, tot de macht curve) x grootste hoek, daarna vloeiend; schrijft `pilots_head_psi` (alleen eigen draai erbij of eraf) of de X-Camera-offset.
- Een fout in de vluchtlus wordt opgevangen en 1 keer gemeld.
- Mac en Windows: geen aparte code.

## Klaar als

- Volle uitslag geeft 15 graden, of wat je zelf instelt (hoogstens 35).
- Na recht sturen of uitzetten: 0 graden draai van TarmacView.
