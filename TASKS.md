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

