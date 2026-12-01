# TASKS.md - Tasks_app



## Increment 1: MVP - Creació i Llistat de Tasques

Objectiu: Tenir una versió CLI funcional per afegir i consultar tasques en JSON.



### Tasques d'Execució:

- [x] Tasca 1.1: Crear estructura de directoris (`src/`, `test/`, `data/`) i fitxer `data/tasks.json` inicial. (Requisits RF-01 i RF-02) 

- [x] Tasca 1.2: Implementar model de dades `Task` a `src/models.py` amb mètodes de serialització JSON.

- [x] Tasca 1.3: Desenvolupar Tasks_app a `src/tasks_app.py` amb opcions `add` i `list`.(Requisits RF-03 i RF-04)

- [x] Tasca 1.4: Crear test d'integració a `test/test_tasks_app.py` segons els escenaris GS-01, GS-02 i GS-03.

- [x] Tasca 1.5: Validar execució amb OpenCode i verificar que tots els tests passen (`python3 -m pytest test`).



## Increment 2: Sprint 2 - Dates límit, Edició, Compleció i Indicadors

Objectiu: Afegir dates límit opcionals, permetre modificar i completar tasques, i mostrar els indicadors `CADUCADA` i `URGENT` segons la data actual.



### Tasques d'Execució:

- [x] Tasca 2.1: Actualitzar el model de dades `Task` a `src/models.py` amb el camp opcional `data_limit`, incloent-hi la serialització, la deserialització JSON i la càrrega de tasques antigues sense aquest camp com a `null`. (Requisits RF-05, RF-14 i RF-16)

- [x] Tasca 2.2: Implementar una validació reutilitzable de dates límit amb format exacte `YYYY-MM-DD` i verificació de data real del calendari (incloent-hi anys bixests). (Requisits RF-06 i RF-07; escenaris GS-06, GS-07, GS-08, GS-09 i GS-25)

- [x] Tasca 2.3: Afegir l'opció opcional `--deadline` al comandament `add`, desant `data_limit` o `null` segons correspongui. (Requisits RF-05 i RF-06; escenaris GS-04 i GS-05)

- [x] Tasca 2.4: Implementar el comandament `edit --id` per modificar títol, assignatura, data límit i estat, conservant els camps no indicats. (Requisits RF-07; escenaris GS-10, GS-11, GS-12 i GS-25)

- [x] Tasca 2.5: Afegir les validacions d'error del comandament `edit`: estat invàlid, cap camp a modificar i ID inexistent. (Requisits RF-08, RF-10 i RF-11; escenaris GS-14, GS-16, GS-17 i GS-26)

- [x] Tasca 2.6: Implementar el comandament `complete --id` per marcar una tasca com a `completada`, incloent-hi l'error per ID inexistent. (Requisits RF-09 i RF-10; escenaris GS-13, GS-15 i GS-27)

- [x] Tasca 2.7: Implementar la lògica de càlcul d'indicadors temporals `CADUCADA` i `URGENT` a partir de la data actual del sistema (fixable per als tests), l'estat i la data límit. (Requisits RF-12, RF-13, RF-14 i RF-17)

- [x] Tasca 2.8: Integrar els indicadors al comandament `list` respectant el format de sortida definit. (Requisits RF-12, RF-13, RF-14 i RF-15; escenaris GS-18, GS-19, GS-20, GS-21, GS-22, GS-23 i GS-24)

- [x] Tasca 2.9: Crear tests de validació de dates, de creació de tasques amb i sense data límit, i de càrrega de tasques antigues sense el camp `data_limit`. (Requisits RF-16; escenaris GS-04, GS-05, GS-06, GS-07, GS-08 i GS-09)

- [x] Tasca 2.10: Crear tests de modificació i compleció de tasques, incloent-hi els casos d'error i la modificació amb data límit invàlida. (Escenaris GS-10, GS-11, GS-12, GS-13, GS-14, GS-15, GS-16, GS-17, GS-25, GS-26 i GS-27)

- [x] Tasca 2.11: Crear tests dels indicadors de caducitat i urgència fixant la data actual per garantir la reproducibilitat, incloent-hi els casos frontera de 0, 6 i 7 dies. (Requisits RF-17; escenaris GS-18, GS-19, GS-20, GS-21, GS-22, GS-23 i GS-24)

- [x] Tasca 2.12: Validar l'execució amb OpenCode i verificar que tots els tests passen (`python3 -m pytest test`), revisant la cobertura dels requisits i escenaris del Sprint 2, inclòs el cas límit entre RF-02 i RF-10. (Requisits RF-02 i RF-05 a RF-17; escenaris GS-04 a GS-27)



## Increment 3: Sprint 3 - Resum i filtres de tasques

Objectiu: Afegir el resum de comptadors i els filtres de consulta per assignatura i paraula clau, amb les validacions corresponents i sense alterar el comportament dels increments anteriors.

### Tasques d'Execució:

- [x] Tasca 3.1: Implementar la lògica de càlcul dels comptadors del resum (`total`, `pendents`, `completades`, `caducades` i `urgents`), reutilitzant els indicadors temporals del Sprint 2 i retornant tots els comptadors a `0` quan el registre és buit. Depèn de la Tasca 2.7. (Requisits RF-12, RF-13, RF-14, RF-18, RF-19 i RF-26; escenaris GS-28 i GS-29)

- [x] Tasca 3.2: Integrar l'opció `--summary` al comandament `list` amb el format exacte de cinc línies, creant el fitxer buit quan no existeixi i sense modificar les dades. Depèn de la Tasca 3.1. (Requisits RF-02, RF-18, RF-19 i RF-26; escenaris GS-28, GS-29, GS-30 i GS-43)

- [x] Tasca 3.3: Implementar el filtre `--subject` amb coincidència exacta i insensible a majúscules i minúscules, conservant l'ordre, el format i els indicadors temporals. Depèn de la Tasca 3.2. (Requisits RF-20 i RF-26; escenaris GS-31 i GS-42)

- [x] Tasca 3.4: Implementar el filtre `--keyword` amb cerca parcial dins del títol i insensible a majúscules i minúscules, conservant l'ordre, el format i els indicadors temporals. Depèn de la Tasca 3.3. (Requisits RF-21 i RF-26; escenaris GS-33 i GS-42)

- [x] Tasca 3.5: Integrar la combinació de `--subject` i `--keyword` amb semàntica AND, el missatge exacte quan no hi ha coincidències i la conservació de l'ordre, el format i els indicadors; inclou la creació del fitxer buit en consultes vàlides sense fitxer. Depèn de les Tasques 3.3 i 3.4. (Requisits RF-02, RF-22, RF-23 i RF-26; escenaris GS-32, GS-34, GS-35, GS-36 i GS-41)

- [x] Tasca 3.6: Implementar les validacions d'arguments: rebutjar filtres buits o formats només per espais, rebutjar `--summary` combinat amb `--subject` o `--keyword`, aplicar l'ordre de validació definit i sortir amb codi diferent de zero sense modificar ni crear el fitxer. Depèn de les Tasques 3.2, 3.3, 3.4 i 3.5. (Requisits RF-02, RF-24 i RF-25; escenaris GS-37, GS-38, GS-39, GS-40 i GS-44)

- [x] Tasca 3.7: Crear els tests automatitzats del resum amb la data fixada mitjançant `TASKS_APP_AVUI`, incloent-hi registre buit, fitxer inexistent i consulta sense modificació. Depèn de la Tasca 3.2. (Requisits RF-02, RF-17, RF-18, RF-19 i RF-26; escenaris GS-28, GS-29, GS-30 i GS-43)

- [x] Tasca 3.8: Crear els tests automatitzats dels filtres per assignatura i paraula clau, incloent-hi majúscules i minúscules, cerca parcial, combinació, absència de coincidències, fitxer inexistent i conservació dels indicadors temporals. Depèn de la Tasca 3.5. (Requisits RF-20, RF-21, RF-22, RF-23 i RF-26; escenaris GS-31, GS-32, GS-33, GS-34, GS-35, GS-36, GS-41 i GS-42)

- [ ] Tasca 3.9: Crear els tests dels casos d'error i de conservació de les dades: filtres buits, combinacions incompatibles, ordre de validació, absència de creació o modificació del fitxer i consultes de només lectura. Depèn de la Tasca 3.6. (Requisits RF-02, RF-24, RF-25 i RF-26; escenaris GS-36, GS-37, GS-38, GS-39, GS-40, GS-42, GS-43 i GS-44)

- [ ] Tasca 3.10: Realitzar la validació final del Sprint 3 i comprovar que tots els tests dels increments 1, 2 i 3 passen (`python3 -m pytest test`), revisant la cobertura dels requisits i escenaris del Sprint 3 i les regressions dels Sprints 1 i 2. Depèn de les Tasques 3.7, 3.8 i 3.9. (Requisits RF-01 a RF-26; escenaris GS-01 a GS-44)

