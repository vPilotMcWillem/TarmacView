# V-006 Beeld blijft naar links staan en beweegt schokkerig

- Segment: TarmacView / Camera en rondkijken
- **Status:** nieuw, wordt nagemaakt
- **Gemeld door:** een gebruiker, 27-12-2026 (ToLiss A321neo)

**Wat er gebeurt (melding):** in een bocht naar links draait het beeld mee, maar het blijft links staan als je weer rechtuit rijdt. Tijdens het draaien beweegt het schokkerig.
**Hoort zo:** na de bocht staat het beeld weer recht en het beweegt vloeiend.
**Oorzaak:** nog niet aangetoond. Vermoeden: verandert iets anders de kijkrichting tijdens een bocht, dan vergeet TarmacView zijn eigen draai zonder die van het beeld af te halen, wacht 1 seconde en begint opnieuw vanaf de scheve stand.
**Andere mogelijkheid:** pedalen of een stuuras die niet in het midden terugkomen.
**Nog nodig:** een test die het namaakt, en liefst het bestand `TarmacView_debug.log` van de gebruiker.
