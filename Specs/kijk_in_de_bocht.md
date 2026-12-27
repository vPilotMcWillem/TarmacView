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
- Resultaat: het beeld draait dezelfde kant op; bij volle uitslag standaard 15 graden.
- Eisen: E1, E2
- Status: voorlopig
- Bron: handleiding §3 en §4 (versie 2.4)
- Controles: V-BOCHT-01, V-BOCHT-03, V-BOCHT-05, V-BOCHT-07, V-STUUR-02
- Nagekeken: #1a7408

### 2. Meer of minder meedraaien (P1)
- Situatie: je wilt verder of minder ver meekijken.
- Actie: je stelt de grootste hoek in.
- Resultaat: het beeld draait tot die hoek, tot hoogstens 35 graden.
- Eisen: E2
- Status: voorlopig
- Bron: handleiding §4 en §5 (versie 2.4)
- Controles: V-BOCHT-02
- Nagekeken: #a6cf3f

### 3. Sturen op jouw manier (P2)
- Situatie: je stuurt met pedalen, draaistick, tiller, neuswiel, remmen of een truck.
- Actie: het toestel maakt een bocht.
- Resultaat: het beeld draait mee; de grootste uitslag telt.
- Eisen: E3
- Status: voorlopig
- Bron: handleiding §4, Steering input (versie 2.4)
- Controles: V-STUUR-01, V-STUUR-05, V-STUUR-06, V-STUUR-09, V-STUUR-11
- Nagekeken: #1c6b3a

### 4. Weer rechtuit (P3)
- Situatie: je hebt een bocht gemaakt.
- Actie: je stuurt weer recht.
- Resultaat: het beeld staat weer zoals jij het had.
- Eisen: E4
- Status: voorlopig
- Bron: handleiding §4, Camera (versie 2.4)
- Controles: V-BOCHT-09
- Nagekeken: #66236b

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

## Klaar als

- Volle uitslag geeft 15 graden, of wat je zelf instelt (hoogstens 35).
- Na recht sturen of uitzetten: 0 graden draai van TarmacView.
