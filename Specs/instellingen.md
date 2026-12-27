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
- Actie: je kiest 'TarmacView: settings' bij FlyWithLua Macros of drukt op je eigen knop voor het venster.
- Resultaat: het venster 'TarmacView 2.4' opent met bovenaan de stand en de draaihoek, daaronder 'Enabled', de groepen Turning, Runway, Sources en Camera, 'Debug log', Save en Defaults, en onderaan de versie.
- Eisen: E1, E5
- Status: voorlopig
- Bron: product en code, versie 2.4, nagekeken 27-12-2026
- Controles: V-START-04, V-START-06, V-SCHERM-01, V-SCHERM-02
- Nagekeken:

### 2. Zonder plaatjes (P1)
- Situatie: je FlyWithLua kan geen plaatjes tonen.
- Actie: je opent het venster.
- Resultaat: het venster werkt hetzelfde, zonder plaatjes.
- Eisen: E2
- Status: voorlopig
- Bron: product en code, versie 2.4, nagekeken 27-12-2026
- Controles: V-SCHERM-11
- Nagekeken: #da7e82

### 3. Bewaren en terugzetten (P2)
- Situatie: je hebt iets aangepast.
- Actie: je klikt Save, sluit het venster of klikt Defaults.
- Resultaat: Save en sluiten bewaren je keuze; Defaults zet alles meteen terug en dat wordt bewaard bij Save of sluiten.
- Eisen: E3, E6, E7
- Status: voorlopig
- Bron: product en code, versie 2.4, nagekeken 27-12-2026
- Controles: V-SCHERM-05, V-SCHERM-06, V-BEWAAR-09
- Nagekeken:

### 4. Met de hand aanpassen (P2)
- Situatie: je wilt het instellingenbestand zelf aanpassen.
- Actie: je verandert een waarde en herlaadt.
- Resultaat: TarmacView gebruikt die waarde; een onbekende naam of onleesbaar getal telt niet en dan geldt de standaardwaarde.
- Eisen: E4, E8
- Status: voorlopig
- Bron: product en code, versie 2.4, nagekeken 27-12-2026
- Controles: V-BEWAAR-01
- Nagekeken:

### 5. Randgeval: het venster gaat stuk (P1)
- Situatie: er gaat iets mis bij het tekenen van het venster.
- Actie: je kijkt naar het venster.
- Resultaat: er staat 'TarmacView window error:' met de fout; het beeld draait gewoon door en de fout staat in Log.txt van X-Plane.
- Eisen: E9
- Status: voorlopig
- Bron: zoals het nu is, versie 2.4, 27-12-2026
- Controles: V-SCHERM-15
- Nagekeken:

## Eisen

- E1: Alle instellingen staan in één venster.
- E2: Het venster werkt ook zonder plaatjes.
- E3: Keuzes blijven bewaard en zijn terug te zetten.
- E4: Het instellingenbestand mag met de hand worden aangepast.
- E5: Standaard (bereik): hoek 15 graden (0 tot 35), curve 1 (0,5 tot 3), volgtijd 0,35 s (0 tot 2), dode zone 0,04 (0 tot 0,3), baansnelheid 35 kt (10 tot 100), wachttijd na de baan 2 s (0 tot 10), draaisnelheid voor volle hoek 12 graden/s (3 tot 30), wijktijd 1 s (0,2 tot 5), Script ID 77 (1 tot 999). Aan: Enabled, de vier bronnen, gewoon cockpitbeeld, X-Camera, Debug log. Uit: Invert direction, Also in VR.
- E6: Een wijziging werkt meteen; zolang die niet bewaard is staat '(not saved)' naast Defaults.
- E7: Ook sluiten met het kruisje, het menu of je knop, en X-Plane afsluiten of de scripts herladen, bewaart wat nog niet bewaard was.
- E8: Het bestand heet TarmacView.ini en staat in de map TarmacView; het wordt bij de eerste start gemaakt. Bij aan/uit telt 'true' of '1' als aan. Een regel met uitleg achter de waarde telt niet. Bewaren schrijft het hele bestand opnieuw, op alfabet, zonder eigen uitleg.
- E9: Een fout in het venster staat in het venster en in Log.txt; het meekijken stopt niet.

## Uiterlijk

- Een zwevend venster, titel 'TarmacView 2.4', 490 breed en 815 hoog; er is er hoogstens 1.
- Kleuren: tekst `ink`, grijze tekst `grey`, randen en scheidingslijnen `edge`, invoervakken `navy_top` (aanwijzen `edge`, vasthouden `name_blue_dark`), vinkje `name_blue_light`, schuifknop `name_blue` (vasthouden `name_blue_light`), knoppen `name_blue_dark` (aanwijzen `name_blue`, indrukken `route_a`). De achtergrond is die van FlyWithLua zelf.
- Bovenaan: het TarmacView-icoon (oog met gele draaipijl), 'TarmacView 2.4' en in grijs 'Mode: … angle: +0.0 deg'; dan een lijn en 'Enabled'.
- Stand bij 'Mode': standard view, vr, x-camera, yield, vr (off), other view (off), off, of '-' vlak na het starten.
- Turning: Max angle (deg), Curve (1 = linear), Follow speed (s, higher = slower), Deadzone, Invert direction.
- Runway: Speed for straight view (kt), Return delay (s).
- Sources: Yaw axis (pedals, twist), Tiller axis, Nosewheel angle, Actual turn rate (automatic), Turn rate for full angle (deg/s), en in grijs 'now: yaw … tiller … wheel … turn …'.
- Camera: Standard 3D cockpit view, Also in VR, Yield to mouse/head tracking (s), X-Camera, X-Camera Script ID.
- Onder: 'Debug log (TarmacView_debug.log)', knoppen Save en Defaults, '(not saved)' in `yellow`.
- Groepskoppen in `yellow` met een icoon van 24 bij 24 ervoor; schuiven 175 breed; lijnen tussen de groepen.
- Voet: een lijn en twee gecentreerde regels in kleinere grijze letters (0,8): versie en copyright, en de licentie MPL 2.0.

## Techniek

- Draagt: `Scripts/TarmacView/modules/tarmacview_core.lua` (`build_inner`, `tarmacview_build`, `tarmacview_show`, `tarmacview_hide`, `tarmacview_toggle`, `tarmacview_onclose`, `load_ini`, `save_ini`).
- Venster: `float_wnd_create` met ImGui; kleuren worden per tekenbeurt gezet en weer teruggezet (`push_style`, `pop_style`). Niet in de vluchtlus.
- Plaatjes uit `TarmacView/icons/` worden bij openen geladen en bij sluiten vrijgegeven; alleen als FlyWithLua dat kan en het bestand een echte PNG is.
- Leest en schrijft `TarmacView/TarmacView.ini`; lezen alleen bij het laden. Alleen `max_deg` wordt daarbij begrensd (zie issue V-004).
- Vensterfout: opgevangen, 1 keer naar Log.txt; de melding blijft tot de scripts herladen worden.
- Mac en Windows: geen aparte code.

## Klaar als

- Na Save of sluiten en opnieuw starten staat elke keuze er nog.
