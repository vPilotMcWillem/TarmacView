# Instellingen bewaren

De instellingen staan in een ini-bestand in de eigen map en blijven bewaard.

Modules: `Scripts/TarmacView/modules/tarmacview_core.lua`

| ID | Regel | Bron | Controle |
|---|---|---|---|
| V-BEWAAR-01 | De instellingen worden bij het starten uit het ini-bestand gelezen (met de hand aanpassen mag, daarna herladen). | handleiding §5 Settings | `test:tests/test_settings_file.py::test_reading_the_file` `test:tests/test_settings_file.py::test_saved_settings_are_used_the_next_time` `test:tests/test_settings_file.py::test_your_own_file_is_not_rewritten_at_start` |
| V-BEWAAR-02 | Bestaat het ini-bestand niet, dan wordt het met de standaardwaarden gemaakt. | alleen uit de code | `test:tests/test_settings_file.py::test_a_first_start_writes_the_defaults` |
| V-BEWAAR-03 | Een aan/uit-instelling staat aan bij 'true' of '1', anders uit. | alleen uit de code | `test:tests/test_settings_file.py::test_reading_the_file` |
| V-BEWAAR-04 | Onbekende namen en onleesbare getallen worden overgeslagen; dan geldt de standaardwaarde. | alleen uit de code | `test:tests/test_settings_file.py::test_reading_the_file` |
| V-BEWAAR-05 | Regels met ; of # ervoor zijn uitleg; uitleg achter een waarde zorgt dat die regel niet telt. | alleen uit de code | `test:tests/test_settings_file.py::test_reading_the_file` |
| V-BEWAAR-06 | Van de getallen wordt alleen de grootste hoek begrensd (0 tot 35). | alleen uit de code | `test:tests/test_look_into_turn.py::test_the_settings_shape_the_angle` `beslissen:Moet een onmogelijk getal in het ini-bestand (bijvoorbeeld turn_full_dps 100 of curve -1) begrensd worden? Nu alleen de grootste hoek.` |
| V-BEWAAR-07 | Het meegeleverde ini-bestand bevat de instellingen (nu zonder use_turn en turn_full_dps, dan geldt de standaardwaarde). *(alleen op tekst)* | alleen uit de code | `tekst:Scripts/TarmacView/TarmacView.ini !~ /^(use_turn\|turn_full_dps)/` `beslissen:Moet het meegeleverde ini-bestand ook use_turn en turn_full_dps bevatten? Die staan in de handleiding als instelling.` |
| V-BEWAAR-08 | Bij het bewaren worden alle instellingen op alfabet weggeschreven. | alleen uit de code | `test:tests/test_settings_file.py::test_a_first_start_writes_the_defaults` |
| V-BEWAAR-09 | Sluit je het venster, dan worden je wijzigingen vanzelf bewaard (kruisje, menu of toets). | handleiding §5 Settings | `test:tests/test_settings_file.py::test_unsaved_changes_are_kept` |
| V-BEWAAR-10 | Bij het afsluiten van X-Plane of herladen van de scripts worden niet bewaarde wijzigingen bewaard. | alleen uit de code | `test:tests/test_settings_file.py::test_unsaved_changes_are_kept` |
| V-BEWAAR-11 | Het script schrijft alleen zijn eigen ini-bestand en logbestand; verder verandert het geen bestanden. | handleiding §10 Remove | `eigen:check_view_spec.py::test_only_its_own_files_are_written` |
| V-BEWAAR-12 | Kan het bestand niet geschreven worden, dan werkt het script gewoon door. | alleen uit de code | `test:tests/test_settings_file.py::test_a_folder_that_cannot_be_written_does_not_stop_the_script` |

## Hangt af van

- Schrijfrechten in de eigen map onder FlyWithLua/Scripts.
