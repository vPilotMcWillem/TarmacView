# V-001 Beeld blijft scheef na uitzetten in een bocht

- **Product en segment:** TarmacView, kijk in de bocht
- Segment: TarmacView / Camera en rondkijken
- **Status:** reparatie ligt klaar, niet geinstalleerd; wacht op ja
- **Gevonden door:** de automatische test, 26-12-2026

**Wat er gebeurt:** zet je TarmacView uit terwijl je een bocht maakt, dan blijft het gewone cockpitbeeld gedraaid staan, tot 15 graden (of je eigen grootste hoek). Uitvinken van "Standard 3D cockpit view" in een bocht doet hetzelfde.
**Hoort zo:** na uitzetten staat het beeld weer recht. (Spec nog voorlopig.)
**Aangetoond met:** `tests/test_switched_off.py::test_switching_off_during_a_turn_puts_the_view_back` (faalt), en `Specs/TarmacView/checks/check_view_spec.py::test_switching_the_standard_view_off_takes_the_turn_away` (faalt). Niet in X-Plane zelf bekeken.
**Oorzaak (bewezen):** `Scripts/TarmacView/modules/tarmacview_core.lua` regel 384-388 (uitzetten) en 424-427 (vinkje uit): TarmacView vergeet zijn draai (regel 375) zonder die van het beeld af te halen. Alleen X-Camera wordt op 0 gezet (regel 385).

## Plan
- **Kleinste oplossing:** bij uitzetten en bij het uitvinken van het gewone cockpitbeeld eerst de eigen draai van het beeld aftrekken, daarna pas vergeten.
- **Blijft gelijk:** meekijken, X-Camera, andere beelden (buiten, 2D), alle instellingen.
- **Risico:** klein; raakt alleen het moment van uitzetten.
- **Test:** de twee tests hierboven slagen; daarna in X-Plane in een bocht uitzetten.

**Open werk:** `V-001.patch`. Gebouwd, niet geinstalleerd, wacht op ja van de eigenaar. Volgorde van inlezen: V-001, V-002, V-005. Los voorstel, nog niet beslist: `V-001_extra_recht_bij_herladen.patch`.
