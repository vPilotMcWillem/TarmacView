# V-006 Beeld blijft naar links staan en beweegt schokkerig

- Segment: TarmacView / Camera en rondkijken
- **Status:** plan klaar
- **Gemeld door:** een gebruiker, 27-12-2026 (ToLiss A321neo)

**Wat er gebeurt (melding):** in een bocht naar links draait het beeld mee, maar het blijft links staan als je weer rechtuit rijdt. Tijdens het draaien beweegt het schokkerig.
**Hoort zo:** na de bocht staat het beeld weer recht en het beweegt vloeiend.
**Oorzaak (nagemaakt in een simulatie, niet bewezen bij de melder):** `Scripts/TarmacView/modules/tarmacview_core.lua`, `frame_inner`: verandert iets anders de kijkrichting tijdens een bocht (muis, head tracking), dan vergeet TarmacView zijn eigen draai zonder die van het beeld af te halen, wacht 1 seconde en begint opnieuw vanaf de scheve stand.

**Gemeten** (bocht naar links van 9 graden, daarna 5 s rechtuit):

| Geval | Blijft scheef | Schokt |
|---|---|---|
| Niets anders beweegt het beeld | nee | nee |
| Een kleine hoofdbeweging in de bocht | 9 graden naar links | staat 1 s stil |
| Steeds kleine hoofdbewegingen | ongeveer 5 graden naar links | ja |
| Naar buiten kijken en terug (als X-Plane de hoofdstand bewaart) | 9 graden naar links | nee |
| Pedaal blijft 10% uit het midden | 1,5 graad naar links | nee |
| Pedaal en tiller of neuswiel spreken elkaar tegen | nee | ja |

Welke besturing de melder gebruikt en wat bij de melder het beeld beweegt, is niet bekend. Niet in X-Plane getest.

## Plan
- **Kleinste oplossing:** bij een beweging door iets anders de eigen draai onthouden en vloeiend van het beeld afhalen; de eigen beweging van de gebruiker blijft staan. Hetzelfde bij terugkeer uit een ander beeld.
- **Blijft gelijk:** meekijken, de instellingen, de wachttijd van 1 seconde.
- **Risico:** bij grote, snelle head tracking kan het beeld kort scheef staan.
- **Test:** `test_view_returns_after_turn.py` (nu falen 12 van de 16 gevallen), daarna in X-Plane met muis en head tracking.
