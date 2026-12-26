# Updates

SkunkCrafts Updater houdt de plugin bij zonder je instellingen te overschrijven.

Modules: `Scripts/TarmacView.lua`

| ID | Regel | Bron | Controle |
|---|---|---|---|
| V-UPDATE-01 | De updater kent versie 2.4, dezelfde als in het script. *(alleen op tekst)* | changelog 2.4 | `tekst:Scripts/TarmacView/skunkcrafts_updater_config.txt ~ /^version\\|2\.4$/` `lua:Scripts/TarmacView/modules/tarmacview_core.lua::VERSION = 2.4` `vast` |
| V-UPDATE-02 | De updater staat niet op slot. *(alleen op tekst)* | alleen uit de code | `tekst:Scripts/TarmacView/skunkcrafts_updater_config.txt ~ /^locked\\|false$/` `vast` |
| V-UPDATE-03 | Het instellingenbestand en het logbestand staan in de lijst 'maar 1 keer leveren', zodat een update ze niet overschrijft. *(alleen op tekst)* | handleiding §6 Updates | `tekst:Scripts/TarmacView/skunkcrafts_updater_oncelist.txt ~ /^\w+\.ini$/` `tekst:Scripts/TarmacView/skunkcrafts_updater_oncelist.txt ~ /^\w+_debug\.log$/` `vast` |

## Hangt af van

- SkunkCrafts Updater (niet verplicht).
