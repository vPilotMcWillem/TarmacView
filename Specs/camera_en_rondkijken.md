# Camera en rondkijken

**Bedoeling:** meekijken werkt met jouw camera en zit je nooit in de weg als je zelf rondkijkt.

Onderdelen: cockpitbeeld, x_camera

Uiterlijk (kleuren, lijnen, letters): volgens `TarmacXP/brand/BRAND.md`.

Tekenen: alles wat dit onderdeel in X-Plane op het scherm zet, is getekend met OpenGL en ziet er op Mac en Windows hetzelfde uit. Nooit kale tekst of een kader van X-Plane zelf.

## Verhalen

- P1: Als vlieger wil ik zelf kunnen rondkijken, zodat TarmacView nooit tegen mijn muis of head tracking in werkt.
- P2: Als vlieger wil ik meekijken in het gewone cockpitbeeld of met X-Camera, en het ook uit kunnen zetten.
- P3: Als vlieger in VR wil ik niet dat het beeld vanzelf draait, tenzij ik dat aanzet.

## Situaties

### 1. Zelf rondkijken (P1)
- Situatie: je taxiet, met het beeld recht of al gedraaid.
- Actie: je beweegt de muis of je hoofd (head tracking).
- Resultaat: TarmacView wijkt even en draait daarna vanaf jouw stand verder.
- Eisen: E1
- Status: voorlopig
- Bron: handleiding §4, Camera, en §7 (versie 2.4)
- Controles: V-BEELD-05, V-BEELD-06, V-BEELD-07
- Nagekeken: #31f166

### 2. Ander beeld (P1)
- Situatie: je kijkt even buiten of in een ander beeld.
- Actie: je komt terug in de cockpit.
- Resultaat: in het andere beeld deed het niets; daarna draait het verder vanaf wat je ziet.
- Eisen: E1
- Status: voorlopig
- Bron: handleiding §4, Camera (versie 2.4)
- Controles: V-BEELD-09
- Nagekeken: #7c731c

### 3. Gewoon cockpitbeeld of X-Camera (P2)
- Situatie: je vliegt met het gewone cockpitbeeld of met X-Camera op de camera met jouw Script ID.
- Actie: je stuurt.
- Resultaat: het beeld draait mee.
- Eisen: E2
- Status: voorlopig
- Bron: handleiding §4, Camera (versie 2.4)
- Controles: V-BEELD-01, V-BEELD-03, V-BEELD-04, V-XCAM-01, V-XCAM-02
- Nagekeken: #babead

### 4. Uitvinken in een bocht (P2)
- Situatie: je beeld staat gedraaid.
- Actie: je vinkt het gewone cockpitbeeld of X-Camera uit.
- Resultaat: de draai van TarmacView gaat eraf.
- Eisen: E3
- Status: voorlopig
- Bron: handleiding §4, Camera (versie 2.4)
- Controles: V-BEELD-08, V-XCAM-05, V-XCAM-06
- Nagekeken: #248a51

### 5. VR (P3)
- Situatie: je vliegt in VR en 'Also in VR' staat uit, met het gewone beeld of met X-Camera.
- Actie: je stuurt.
- Resultaat: het beeld draait niet; zet je 'Also in VR' aan, dan wel.
- Eisen: E4
- Status: voorlopig
- Bron: handleiding §4 en §7 (versie 2.4)
- Controles: V-BEELD-10, V-BEELD-11
- Nagekeken: #7a0ff6

## Eisen

- E1: Eigen rondkijken gaat altijd voor.
- E2: Het werkt in het gewone cockpitbeeld en met X-Camera.
- E3: Uitvinken haalt de eigen draai van TarmacView weg.
- E4: In VR draait het alleen als je dat aanzet.

## Klaar als

- Na muis of head tracking wijkt het 1 seconde en draait het vanaf jouw stand.
- Na uitvinken: 0 graden draai van TarmacView.
- In VR met 'Also in VR' uit: 0 graden draai.
