# V-002 Rondkijken, X-Camera en VR doen niet wat de spec zegt

- Segment: TarmacView / Camera en rondkijken
- **Status:** reparatie ligt klaar, niet geinstalleerd; wacht op ja
- **Gevonden door:** de automatische test, 26-12-2026

**Wat er gebeurt:**
1. Staat je beeld recht, dan merkt TarmacView je muis of head tracking niet op en draait het meteen mee zodra je stuurt.
2. Vink je X-Camera uit tijdens een bocht, dan blijft die draai in X-Camera staan.
3. Met X-Camera draait het beeld ook in VR, ook als "Also in VR" uit staat.

(Het vinkje van het gewone cockpitbeeld staat in V-001.)

**Hoort zo:** eigen rondkijken gaat altijd voor; uitvinken haalt de draai weg; in VR alleen draaien als je dat aanzet. (Spec nog voorlopig.)
**Aangetoond met:** in `Specs/TarmacView/checks/check_view_spec.py` falen `test_it_backs_off_for_a_head_move_while_looking_straight`, `test_unticking_x_camera_takes_the_offset_away` en `test_no_turn_in_vr_with_x_camera_unless_asked`. Niet in X-Plane, met X-Camera of in een VR-bril bekeken.
**Oorzaak (bewezen),** `Scripts/TarmacView/modules/tarmacview_core.lua`:
1. regel 402 en 422: er wordt alleen op hoofdbewegingen gelet als TarmacView zelf al gedraaid heeft.
2. regel 391-396: na uitvinken wordt de X-Camera-draai niet meer aangeraakt, dus ook niet op 0 gezet.
3. regel 391: de X-Camera-weg kijkt niet naar de VR-instelling (regel 397 doet dat wel).

## Plan
- **Kleinste oplossing:** (1) ook bij recht beeld onthouden waar je keek en daarop letten; (2) bij uitvinken X-Camera eerst op 0 zetten; (3) de VR-instelling ook voor X-Camera laten gelden.
- **Blijft gelijk:** meekijken in beide camera's, de wachttijd van 1 seconde.
- **Risico:** (1) beweegt head tracking voortdurend, dan blijft TarmacView wachten en draait het niet mee (dat gebeurt nu ook al zodra het gedraaid heeft). (3) wie X-Camera in VR gebruikt, moet "Also in VR" aanzetten.
- **Test:** de drie tests hierboven slagen; daarna in X-Plane met muis, head tracking en X-Camera.

**Open werk:** `V-002.patch`, na `V-001.patch`. Gebouwd, niet geinstalleerd, wacht op ja van de eigenaar.
