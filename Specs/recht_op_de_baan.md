# Recht op de baan

**Bedoeling:** bij het starten, landen en vliegen kijkt je beeld recht vooruit.

Onderdelen: recht_op_de_baan

Uiterlijk (kleuren, lijnen, letters): volgens `TarmacXP/brand/BRAND.md`.

Tekenen: alles wat dit onderdeel in X-Plane op het scherm zet, is getekend met OpenGL en ziet er op Mac en Windows hetzelfde uit. Nooit kale tekst of een kader van X-Plane zelf.

## Verhalen

- P1: Als vlieger wil ik op de baan recht vooruit kijken, zodat mijn beeld niet wegdraait bij start en landing.
- P2: Als vlieger wil ik in de lucht geen draaiend beeld.
- P3: Als vlieger wil ik na de baan vanzelf weer meekijken.

## Situaties

### 1. Op de baan (P1)
- Situatie: je staat of rijdt op een start- of landingsbaan: oplijnen, starten, landen of oversteken.
- Actie: je stuurt.
- Resultaat: het beeld blijft recht, bij elke snelheid.
- Eisen: E1
- Status: voorlopig
- Bron: handleiding §4, On the runway (versie 2.4)
- Controles: V-BAAN-03, V-BAAN-10
- Nagekeken: #94e650

### 2. Hard rijden of geen baangegevens (P1)
- Situatie: je rijdt harder dan 35 knopen, ook op een veld waarvan de banen niet bekend zijn.
- Actie: je stuurt.
- Resultaat: het beeld blijft recht.
- Eisen: E2
- Status: voorlopig
- Bron: handleiding §4 en §7 (versie 2.4)
- Controles: V-BAAN-07, V-BAAN-10
- Nagekeken: #febaec

### 3. In de lucht (P2)
- Situatie: je vliegt, op welke hoogte ook.
- Actie: je stuurt.
- Resultaat: het beeld draait niet.
- Eisen: E3
- Status: voorlopig
- Bron: handleiding §4, In the air (versie 2.4)
- Controles: V-BAAN-01
- Nagekeken: #007a96

### 4. Van de baan af (P3)
- Situatie: je verlaat de baan, na de start af te breken of na de landing.
- Actie: je taxiet verder en stuurt.
- Resultaat: na twee seconden kijkt het weer mee.
- Eisen: E4
- Status: voorlopig
- Bron: handleiding §4, Back to taxiing (versie 2.4)
- Controles: V-BAAN-08
- Nagekeken: #0276da

## Eisen

- E1: Op een baan blijft het beeld recht.
- E2: Boven 35 knopen blijft het beeld recht.
- E3: In de lucht draait het beeld nooit.
- E4: Twee seconden na de baan of de landing kijkt het weer mee.

## Klaar als

- Op de baan en in de lucht: 0 graden draai, hoe je ook stuurt.
- Twee seconden na de baan draait het beeld weer mee.
