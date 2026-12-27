# Instellingen

**Bedoeling:** je past in één venster aan hoe meekijken werkt, en het blijft bewaard.

Onderdelen: instellingenvenster, instellingen_bewaren

Uiterlijk (kleuren, lijnen, letters): volgens `TarmacXP/brand/BRAND.md`.

Tekenen: alles wat dit onderdeel in X-Plane op het scherm zet, is getekend met OpenGL en ziet er op Mac en Windows hetzelfde uit. Nooit kale tekst of een kader van X-Plane zelf.

## Verhalen

- P1: Als vlieger wil ik alles in één venster kunnen zien en aanpassen.
- P2: Als vlieger wil ik dat mijn keuzes bewaard blijven.

## Situaties

### 1. Venster openen (P1)
- Situatie: X-Plane draait.
- Actie: je kiest het menu-item of drukt op je eigen knop.
- Resultaat: het venster opent met de stand, de draaihoek en de instellingen in groepen.
- Eisen: E1
- Status: voorlopig
- Bron: handleiding §3 en §5 (versie 2.4)
- Controles: V-START-04, V-START-06, V-SCHERM-01, V-SCHERM-02
- Nagekeken: #73a6f8

### 2. Zonder plaatjes (P1)
- Situatie: je FlyWithLua kan geen plaatjes tonen.
- Actie: je opent het venster.
- Resultaat: het venster werkt hetzelfde, zonder plaatjes.
- Eisen: E2
- Status: voorlopig
- Bron: handleiding §5 (versie 2.4)
- Controles: V-SCHERM-11
- Nagekeken: #da7e82

### 3. Bewaren en terugzetten (P2)
- Situatie: je hebt iets aangepast.
- Actie: je klikt Save, sluit het venster of klikt Defaults.
- Resultaat: Save en sluiten bewaren je keuze; Defaults zet alles terug.
- Eisen: E3
- Status: voorlopig
- Bron: handleiding §5 (versie 2.4)
- Controles: V-SCHERM-05, V-SCHERM-06, V-BEWAAR-09
- Nagekeken: #5bea83

### 4. Met de hand aanpassen (P2)
- Situatie: je wilt het instellingenbestand zelf aanpassen.
- Actie: je verandert een waarde en herlaadt.
- Resultaat: TarmacView gebruikt die waarde.
- Eisen: E4
- Status: voorlopig
- Bron: handleiding §5 (versie 2.4)
- Controles: V-BEWAAR-01
- Nagekeken: #fbf104

## Eisen

- E1: Alle instellingen staan in één venster.
- E2: Het venster werkt ook zonder plaatjes.
- E3: Keuzes blijven bewaard en zijn terug te zetten.
- E4: Het instellingenbestand mag met de hand worden aangepast.

## Klaar als

- Na Save of sluiten en opnieuw starten staat elke keuze er nog.
