# SPECIFICATIONS.md — Sistema Tasks_app (v2.0)

## 1. Visió General
Tasks_app és una eina CLI lleugera per ajudar als estudiants a gestionar les seves tasques acadèmiques diàries.

Aquest document recull els requisits del Sprint 1 (MVP: creació i llistat de tasques) i del Sprint 2 (data límit opcional, modificació de tasques, completació i indicadors temporals `CADUCADA` i `URGENT`).

## 2. User Stories (Històries d'Usuari)
- US-01: Com a estudiant, vull afegir una tasca amb títol i assignatura per recordar els meus deures.
- US-02: Com a estudiant, vull veure la llista de tasques pendents per organitzar el meu temps.
- US-03: Com a estudiant, vull afegir una data límit opcional (format `YYYY-MM-DD`) a una tasca per saber quan l'he de lliurar.
- US-04: Com a estudiant, vull modificar el títol, l'assignatura, la data límit o l'estat d'una tasca existent per corregir-la o actualitzar-la.
- US-05: Com a estudiant, vull marcar una tasca com a completada per fer el seguiment del meu progrés.
- US-06: Com a estudiant, vull que les tasques pendents amb la data límit superada es mostrin com a `CADUCADA` per detectar lliuraments endarrerits.
- US-07: Com a estudiant, vull que les tasques pendents amb la data límit propera es mostrin com a `URGENT` per prioritzar-les.

## 3. Model de Dades (Mermaid)
```mermaid
classDiagram
    class Tasca {
        +int id
        +string títol
        +string assignatura
        +string estat
        +string data_limit
    }
    note for Tasca "data_limit és opcional (null si no té data)\nformat: YYYY-MM-DD\nestat: pendent | completada"
```

## 4. Requisits
- RF-01 : El sistema tasks_app ha de guardar les tasques en un fitxer JSON de persistència local.
- RF-02 : Si el fitxer `data/tasks.json` no existeix, els comandaments `add` i `list` han de crear `data/tasks.json` inicialitzat amb una llista JSON buida ([]). Els comandaments `edit` i `complete` no han de crear el fitxer: si no existeix, cap d'aquestes operacions pot modificar-lo ni generar-lo, i ha de continuar sense existir.
- RF-03 : El sistema tasks_app ha de proveir a l'estudiant la capacitat de crear una nova tasca amb estat 'pendent' mitjançant el comandament add --title <títol> --subject <assignatura>.
- RF-04: El sistema tasks_app ha de proveir a l’estudiant la capacitat de visualitzar totes les tasques registrades (incloent-hi el seu ID, títol, assignatura i estat) mitjançant el comandament list.
- RF-05: El sistema tasks_app ha de permetre afegir una data límit opcional a una nova tasca mitjançant l'opció `--deadline <YYYY-MM-DD>` del comandament `add`. Si no s'indica, el camp `data_limit` ha de quedar a `null`.
- RF-06: El sistema tasks_app ha de validar que la data límit tingui el format exacte `YYYY-MM-DD` i que correspongui a una data real del calendari. Si la validació falla, ha de rebutjar l'operació, mostrar un missatge d'error i no modificar `data/tasks.json`.
- RF-07: El sistema tasks_app ha de permetre modificar el títol, l'assignatura, la data límit i l'estat d'una tasca existent mitjançant el comandament `edit --id <id> [--title <títol>] [--subject <assignatura>] [--deadline <YYYY-MM-DD>] [--state <estat>]`, conservant sense canvis els camps que no s'especifiquin.
- RF-08: El sistema tasks_app ha de validar que l'estat d'una tasca només pugui ser `pendent` o `completada`. Qualsevol altre valor ha de ser rebutjat sense modificar la tasca.
- RF-09: El sistema tasks_app ha de permetre marcar una tasca com a completada mitjançant el comandament `complete --id <id>`, actualitzant el seu estat a `completada`.
- RF-10: El sistema tasks_app ha de rebutjar els comandaments `edit` i `complete` sobre un ID inexistent, mostrant un missatge d'error i sense modificar `data/tasks.json`. Això inclou el cas en què el fitxer encara no existeix: l'operació fallida no l'ha de crear (vegeu RF-02 i GS-26/GS-27).
- RF-11: El sistema tasks_app ha de rebutjar un comandament `edit` que no inclogui cap camp a modificar.
- RF-12: El comandament `list` ha de mostrar l'indicador `CADUCADA` quan una tasca tingui estat `pendent` i una data límit anterior a la data actual del sistema.
- RF-13: El comandament `list` ha de mostrar l'indicador `URGENT` quan una tasca tingui estat `pendent` i una data límit compresa entre la data actual del sistema i els pròxims 6 dies (ambdós extrems inclosos).
- RF-14: El comandament `list` no ha de mostrar cap indicador (`CADUCADA` ni `URGENT`) per a les tasques amb estat `completada` ni per a les tasques sense data límit (`data_limit` a `null`).
- RF-15: Quan s'hagi de mostrar un indicador, el format de sortida del comandament `list` ha de ser `[<id>] <títol> (<assignatura>) - estat: <estat> - <INDICADOR>`.
- RF-16: El sistema tasks_app ha de carregar correctament les tasques antigues que no incloguin el camp `data_limit`, interpretant aquest camp com a `null` i sense produir errors.
- RF-17: Per garantir la reproducibilitat independentment del dia d'execució, els tests dels indicadors temporals han de poder fixar la data actual del sistema utilitzada pel càlcul de `CADUCADA` i `URGENT`.

## 5. Criteris d’acceptació i proves (Gherkin scenarios)
- GS-01: Creació correcta d'una tasca
  Atès que la base de dades JSON no conté encara tasques
  quan l’estudiant executa `python src/tasks_app.py add --title 'Pràctica 1' --subject 'RS'`
  aleshores el sistema confirma `Tasca [ID: 1] creada amb èxit`
  i la tasca queda registrada al fitxer `data/tasks.json`.

- GS-02: Llistat de tasques quan `data/tasks.json` no conté registres 
  Atès que la base de dades JSON no conté encara tasques
  quan l’estudiant executa `python src/tasks_app.py list`
  aleshores el sistema mostra `Registre de tasques buit.` 

- GS-03: Llistat de tasques quan data/tasks.json conté registres
  Atès que el fitxer `data/tasks.json` conté les següents tasques:
    | id | títol          | assignatura | estat   |
    | 1  | Pràctica 1     | RS          | pendent |
    | 2  | Examen parcial | SO          | pendent |
  quan l’estudiant executa `python src/tasks_app.py list`
  aleshores el sistema mostra per pantalla:
    "[1] Pràctica 1 (RS) - estat: pendent"
    "[2] Examen parcial (SO) - estat: pendent"

- GS-04: Creació d'una tasca amb data límit vàlida
  Atès que la base de dades JSON no conté encara tasques
  quan l’estudiant executa `python src/tasks_app.py add --title 'Pràctica 2' --subject 'RS' --deadline 2026-03-20`
  aleshores el sistema confirma `Tasca [ID: 1] creada amb èxit`
  i la tasca queda registrada amb `data_limit` = `2026-03-20`.

- GS-05: Creació d'una tasca sense data límit
  Atès que la base de dades JSON no conté encara tasques
  quan l’estudiant executa `python src/tasks_app.py add --title 'Pràctica 2' --subject 'RS'`
  aleshores el sistema confirma `Tasca [ID: 1] creada amb èxit`
  i la tasca queda registrada amb `data_limit` = `null`.

- GS-06: Error de format de data límit
  Atès que la base de dades JSON no conté encara tasques
  quan l’estudiant executa `python src/tasks_app.py add --title 'Pràctica 2' --subject 'RS' --deadline 20/03/2026`
  aleshores el sistema mostra l'error `Format de data invàlid. Cal utilitzar YYYY-MM-DD.`
  i el fitxer `data/tasks.json` no conté cap tasca nova.

- GS-07: Error de data límit inexistent al calendari
  Atès que la base de dades JSON no conté encara tasques
  quan l’estudiant executa `python src/tasks_app.py add --title 'Pràctica 2' --subject 'RS' --deadline 2026-02-30`
  aleshores el sistema mostra l'error `Data límit invàlida: 2026-02-30.`
  i el fitxer `data/tasks.json` no conté cap tasca nova.

- GS-08: Cas frontera de data límit en any no bixest
  Atès que la base de dades JSON no conté encara tasques
  quan l’estudiant executa `python src/tasks_app.py add --title 'Pràctica 2' --subject 'RS' --deadline 2026-02-29`
  aleshores el sistema mostra l'error `Data límit invàlida: 2026-02-29.`
  i el fitxer `data/tasks.json` no conté cap tasca nova.

- GS-09: Cas frontera de data límit en any bixest
  Atès que la base de dades JSON no conté encara tasques
  quan l’estudiant executa `python src/tasks_app.py add --title 'Pràctica 2' --subject 'RS' --deadline 2024-02-29`
  aleshores el sistema confirma `Tasca [ID: 1] creada amb èxit`
  i la tasca queda registrada amb `data_limit` = `2024-02-29`.

- GS-10: Modificació del títol i l'assignatura d'una tasca
  Atès que el fitxer `data/tasks.json` conté la tasca:
    | id | títol      | assignatura | estat   | data_limit |
    | 1  | Pràctica 1 | RS          | pendent | 2026-03-20 |
  quan l’estudiant executa `python src/tasks_app.py edit --id 1 --title 'Pràctica 1 bis' --subject 'SO'`
  aleshores el sistema confirma `Tasca [ID: 1] modificada amb èxit`
  i la tasca manté `data_limit` = `2026-03-20` i `estat` = `pendent`.

- GS-11: Modificació de la data límit d'una tasca
  Atès que el fitxer `data/tasks.json` conté la tasca:
    | id | títol      | assignatura | estat   | data_limit |
    | 1  | Pràctica 1 | RS          | pendent | 2026-03-20 |
  quan l’estudiant executa `python src/tasks_app.py edit --id 1 --deadline 2026-04-15`
  aleshores el sistema confirma `Tasca [ID: 1] modificada amb èxit`
  i la tasca queda registrada amb `data_limit` = `2026-04-15`.

- GS-12: Modificació de l'estat d'una tasca
  Atès que el fitxer `data/tasks.json` conté la tasca:
    | id | títol      | assignatura | estat   | data_limit |
    | 1  | Pràctica 1 | RS          | pendent | 2026-03-20 |
  quan l’estudiant executa `python src/tasks_app.py edit --id 1 --state completada`
  aleshores el sistema confirma `Tasca [ID: 1] modificada amb èxit`
  i la tasca queda registrada amb `estat` = `completada`.

- GS-13: Marcar una tasca com a completada
  Atès que el fitxer `data/tasks.json` conté la tasca:
    | id | títol          | assignatura | estat   | data_limit |
    | 2  | Examen parcial | SO          | pendent | 2026-03-25 |
  quan l’estudiant executa `python src/tasks_app.py complete --id 2`
  aleshores el sistema confirma `Tasca [ID: 2] marcada com a completada`
  i la tasca queda registrada amb `estat` = `completada`.

- GS-14: Error en modificar una tasca inexistent
  Atès que el fitxer `data/tasks.json` no conté cap tasca amb ID 99
  quan l’estudiant executa `python src/tasks_app.py edit --id 99 --title 'Nova'`
  aleshores el sistema mostra l'error `Tasca [ID: 99] no trobada.`
  i el fitxer `data/tasks.json` no es modifica.

- GS-15: Error en completar una tasca inexistent
  Atès que el fitxer `data/tasks.json` no conté cap tasca amb ID 99
  quan l’estudiant executa `python src/tasks_app.py complete --id 99`
  aleshores el sistema mostra l'error `Tasca [ID: 99] no trobada.`
  i el fitxer `data/tasks.json` no es modifica.

- GS-16: Error d'estat invàlid en modificar una tasca
  Atès que el fitxer `data/tasks.json` conté la tasca:
    | id | títol      | assignatura | estat   | data_limit |
    | 1  | Pràctica 1 | RS          | pendent | 2026-03-20 |
  quan l’estudiant executa `python src/tasks_app.py edit --id 1 --state en_curs`
  aleshores el sistema mostra l'error `Estat invàlid. Valors permesos: pendent, completada.`
  i la tasca manté `estat` = `pendent`.

- GS-17: Error en modificar sense cap camp
  Atès que el fitxer `data/tasks.json` conté la tasca amb ID 1
  quan l’estudiant executa `python src/tasks_app.py edit --id 1`
  aleshores el sistema mostra l'error `Cal indicar almenys un camp a modificar.`
  i el fitxer `data/tasks.json` no es modifica.

- GS-18: Indicador CADUCADA per a una tasca pendent amb data passada
  Atès que avui és `2026-03-10` i el fitxer `data/tasks.json` conté les següents tasques:
    | id | títol      | assignatura | estat   | data_limit |
    | 1  | Pràctica 1 | RS          | pendent | 2026-03-09 |
  quan l’estudiant executa `python src/tasks_app.py list`
  aleshores el sistema mostra per pantalla:
    "[1] Pràctica 1 (RS) - estat: pendent - CADUCADA"

- GS-19: Cas frontera URGENT per a una tasca que venç avui
  Atès que avui és `2026-03-10` i el fitxer `data/tasks.json` conté les següents tasques:
    | id | títol      | assignatura | estat   | data_limit |
    | 1  | Pràctica 1 | RS          | pendent | 2026-03-10 |
  quan l’estudiant executa `python src/tasks_app.py list`
  aleshores el sistema mostra per pantalla:
    "[1] Pràctica 1 (RS) - estat: pendent - URGENT"

- GS-20: Cas frontera URGENT per a una tasca que venç d'aquí a 6 dies
  Atès que avui és `2026-03-10` i el fitxer `data/tasks.json` conté les següents tasques:
    | id | títol      | assignatura | estat   | data_limit |
    | 1  | Pràctica 1 | RS          | pendent | 2026-03-16 |
  quan l’estudiant executa `python src/tasks_app.py list`
  aleshores el sistema mostra per pantalla:
    "[1] Pràctica 1 (RS) - estat: pendent - URGENT"

- GS-21: Cas frontera sense indicador per a una tasca que venç d'aquí a 7 dies
  Atès que avui és `2026-03-10` i el fitxer `data/tasks.json` conté les següents tasques:
    | id | títol      | assignatura | estat   | data_limit |
    | 1  | Pràctica 1 | RS          | pendent | 2026-03-17 |
  quan l’estudiant executa `python src/tasks_app.py list`
  aleshores el sistema mostra per pantalla:
    "[1] Pràctica 1 (RS) - estat: pendent"

- GS-22: Sense indicador per a una tasca completada amb data passada
  Atès que avui és `2026-03-10` i el fitxer `data/tasks.json` conté les següents tasques:
    | id | títol      | assignatura | estat      | data_limit |
    | 1  | Pràctica 1 | RS          | completada | 2026-03-01 |
  quan l’estudiant executa `python src/tasks_app.py list`
  aleshores el sistema mostra per pantalla:
    "[1] Pràctica 1 (RS) - estat: completada"

- GS-23: Sense indicador per a una tasca pendent sense data límit
  Atès que avui és `2026-03-10` i el fitxer `data/tasks.json` conté les següents tasques:
    | id | títol      | assignatura | estat   | data_limit |
    | 1  | Pràctica 1 | RS          | pendent | null       |
  quan l’estudiant executa `python src/tasks_app.py list`
  aleshores el sistema mostra per pantalla:
    "[1] Pràctica 1 (RS) - estat: pendent"

- GS-24: Llistat combinat amb tots els indicadors
  Atès que avui és `2026-03-10` i el fitxer `data/tasks.json` conté les següents tasques:
    | id | títol           | assignatura | estat      | data_limit |
    | 1  | Pràctica 1      | RS          | pendent    | 2026-03-09 |
    | 2  | Pràctica 2      | SO          | pendent    | 2026-03-16 |
    | 3  | Pràctica 3      | BD          | pendent    | 2026-03-17 |
    | 4  | Treball final   | XARXES      | completada | 2026-03-01 |
    | 5  | Lectura         | ED          | pendent    | null       |
  quan l’estudiant executa `python src/tasks_app.py list`
  aleshores el sistema mostra per pantalla:
    "[1] Pràctica 1 (RS) - estat: pendent - CADUCADA"
    "[2] Pràctica 2 (SO) - estat: pendent - URGENT"
    "[3] Pràctica 3 (BD) - estat: pendent"
    "[4] Treball final (XARXES) - estat: completada"
    "[5] Lectura (ED) - estat: pendent"

- GS-25: Error de data límit invàlida en modificar una tasca
  Atès que el fitxer `data/tasks.json` conté la tasca:
    | id | títol      | assignatura | estat   | data_limit |
    | 1  | Pràctica 1 | RS          | pendent | 2026-03-20 |
  quan l’estudiant executa `python src/tasks_app.py edit --id 1 --deadline 2026-02-30`
  aleshores el sistema mostra l'error `Data límit invàlida: 2026-02-30.`
  i la tasca manté sense canvis `títol` = `Pràctica 1`, `assignatura` = `RS`, `estat` = `pendent` i `data_limit` = `2026-03-20`.

- GS-26: Error en modificar una tasca inexistent quan `data/tasks.json` no existeix
  Atès que el fitxer `data/tasks.json` no existeix
  quan l’estudiant executa `python src/tasks_app.py edit --id 99 --title 'Nova'`
  aleshores el sistema mostra l'error `Tasca [ID: 99] no trobada.`
  i el fitxer `data/tasks.json` continua sense existir.

- GS-27: Error en completar una tasca inexistent quan `data/tasks.json` no existeix
  Atès que el fitxer `data/tasks.json` no existeix
  quan l’estudiant executa `python src/tasks_app.py complete --id 99`
  aleshores el sistema mostra l'error `Tasca [ID: 99] no trobada.`
  i el fitxer `data/tasks.json` continua sense existir.
