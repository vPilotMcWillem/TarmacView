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
- Eisen: E1, E5, E6, E8
- Status: voorlopig
- Bron: product en code, versie 2.4, nagekeken 27-12-2026
- Controles: V-BAAN-03, V-BAAN-10
- Nagekeken: #94e650

### 2. Hard rijden of geen baangegevens (P1)
- Situatie: je rijdt harder dan 35 knopen, ook op een veld waarvan de banen niet bekend zijn.
- Actie: je stuurt.
- Resultaat: het beeld blijft recht.
- Eisen: E2, E6, E7, E8
- Status: voorlopig
- Bron: product en code, versie 2.4, nagekeken 27-12-2026
- Controles: V-BAAN-07, V-BAAN-10
- Nagekeken: #febaec

### 3. In de lucht (P2)
- Situatie: je vliegt, op welke hoogte ook.
- Actie: je stuurt.
- Resultaat: het beeld draait niet.
- Eisen: E3, E8
- Status: voorlopig
- Bron: product en code, versie 2.4, nagekeken 27-12-2026
- Controles: V-BAAN-01
- Nagekeken: #007a96

### 4. Van de baan af (P3)
- Situatie: je verlaat de baan, na de start af te breken of na de landing.
- Actie: je taxiet verder en stuurt.
- Resultaat: na 2 seconden draait het beeld vloeiend weer mee.
- Eisen: E4, E7
- Status: voorlopig
- Bron: product en code, versie 2.4, nagekeken 27-12-2026
- Controles: V-BAAN-08
- Nagekeken:

## Eisen

- E1: Op een baan blijft het beeld recht.
- E2: Boven 35 knopen blijft het beeld recht.
- E3: In de lucht draait het beeld nooit.
- E4: Twee seconden na de baan of de landing kijkt het weer mee.
- E5: 'Op de baan' is binnen 30 m van de middellijn en tot 30 m voorbij de einden, ook bij een verschoven drempel.
- E6: De banen komen uit X-Plane's eigen vliegveldgegevens; Custom Data gaat voor de meegeleverde gegevens.
- E7: Baansnelheid standaard 35 kt (10 tot 100); wachttijd 2 s (0 tot 10), ook na te hard rijden.
- E8: 'Recht' is jouw eigen stand zonder draai van TarmacView; het beeld loopt daar vloeiend heen.

## Uiterlijk

- Niets getekend: het beeld draait niet.
- Venster, groep Runway: Speed for straight view (kt) en Return delay (s).

## Techniek

- Draagt: `Scripts/TarmacView/modules/tarmacview_core.lua` (`scan_airports`, `read_runways`, `runway_here`, `keep_straight`).
- In de vluchtlus, alleen op de grond: 17 zoekpunten (bij het toestel en op 2500 en 5000 m in 8 richtingen), 1 per beeld, opnieuw na 1000 m verplaatsen; baancontrole elke 0,25 s.
- Leest `CIFP/<veld>.dat` uit `Custom Data` of `Resources/default data`, per veld 1 keer per sessie; een baan telt alleen met beide uiteinden.
- Leest `onground_any`, `groundspeed`, `latitude`, `longitude`; meldt ACTaxi (`actaxi/on_runway`) 'op de baan', dan telt dat ook (zie issue V-003).
- Ontbreekt een bestand, dan telt alleen de snelheid; er komt geen melding.
- Mac en Windows: geen aparte code.

## Klaar als

- Op de baan en in de lucht: 0 graden draai, hoe je ook stuurt.
- Twee seconden na de baan draait het beeld weer mee.
