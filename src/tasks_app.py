import argparse
import json
import os
import sys
from datetime import datetime
from pathlib import Path

from models import (
    Task,
    calcular_indicador,
    calcular_resum,
    validar_data_limit,
)

RUTA_DADES = Path("data") / "tasks.json"


def carregar_tasques(crear_si_falta: bool = True) -> list[Task]:
    if not RUTA_DADES.exists():
        if not crear_si_falta:
            return []
        RUTA_DADES.parent.mkdir(parents=True, exist_ok=True)
        RUTA_DADES.write_text("[]", encoding="utf-8")
        return []
    dades = json.loads(RUTA_DADES.read_text(encoding="utf-8"))
    return [Task.des_de_diccionari(registre) for registre in dades]


def desar_tasques(tasques: list[Task]) -> None:
    RUTA_DADES.parent.mkdir(parents=True, exist_ok=True)
    dades = [tasca.a_diccionari() for tasca in tasques]
    RUTA_DADES.write_text(
        json.dumps(dades, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def obtenir_avui():
    valor = os.environ.get("TASKS_APP_AVUI")
    if valor:
        return datetime.strptime(valor, "%Y-%m-%d").date()
    return None


def afegir_tasca(titol: str, assignatura: str,
                  data_limit: str | None = None) -> Task:
    tasques = carregar_tasques()
    identificador = max((tasca.id for tasca in tasques), default=0) + 1
    nova_tasca = Task(identificador, titol, assignatura, data_limit=data_limit)
    tasques.append(nova_tasca)
    desar_tasques(tasques)
    return nova_tasca


def main() -> None:
    analitzador = argparse.ArgumentParser(
        description="Gestor de tasques acadèmiques."
    )
    subcomandes = analitzador.add_subparsers(dest="comanda", required=True)
    afegir = subcomandes.add_parser("add", help="Afegeix una nova tasca.")
    afegir.add_argument("--title", required=True, help="Títol de la tasca.")
    afegir.add_argument(
        "--subject", required=True, help="Assignatura de la tasca."
    )
    afegir.add_argument(
        "--deadline", required=False, help="Data límit (YYYY-MM-DD)."
    )
    llistar = subcomandes.add_parser(
        "list", help="Mostra totes les tasques registrades."
    )
    llistar.add_argument(
        "--summary", action="store_true",
        help="Mostra el resum de comptadors de les tasques."
    )
    llistar.add_argument(
        "--subject", required=False,
        help="Filtra les tasques per assignatura."
    )
    llistar.add_argument(
        "--keyword", required=False,
        help="Filtra les tasques per paraula clau del títol."
    )
    editar = subcomandes.add_parser("edit", help="Modifica una tasca existent.")
    editar.add_argument("--id", required=True, type=int, help="ID de la tasca.")
    editar.add_argument("--title", required=False, help="Nou títol.")
    editar.add_argument("--subject", required=False, help="Nova assignatura.")
    editar.add_argument("--deadline", required=False, help="Nova data límit.")
    editar.add_argument("--state", required=False, help="Nou estat.")
    completar = subcomandes.add_parser(
        "complete", help="Marca una tasca com a completada."
    )
    completar.add_argument("--id", required=True, type=int, help="ID de la tasca.")
    arguments = analitzador.parse_args()

    if arguments.comanda == "add":
        data_limit = None
        if arguments.deadline is not None:
            try:
                data_limit = validar_data_limit(arguments.deadline)
            except ValueError as exc:
                print(str(exc))
                sys.exit(1)
        tasca = afegir_tasca(arguments.title, arguments.subject, data_limit)
        print(f"Tasca [ID: {tasca.id}] creada amb èxit")
    elif arguments.comanda == "edit":
        if (arguments.title is None and arguments.subject is None
                and arguments.deadline is None and arguments.state is None):
            print("Cal indicar almenys un camp a modificar.")
            sys.exit(1)

        tasques = carregar_tasques(crear_si_falta=False)
        tasca = next((t for t in tasques if t.id == arguments.id), None)
        if tasca is None:
            print(f"Tasca [ID: {arguments.id}] no trobada.")
            sys.exit(1)

        nou_data_limit = None
        if arguments.deadline is not None:
            try:
                nou_data_limit = validar_data_limit(arguments.deadline)
            except ValueError as exc:
                print(str(exc))
                sys.exit(1)

        if arguments.state is not None:
            if arguments.state not in ("pendent", "completada"):
                print("Estat invàlid. Valors permesos: pendent, completada.")
                sys.exit(1)

        if arguments.title is not None:
            tasca.titol = arguments.title
        if arguments.subject is not None:
            tasca.assignatura = arguments.subject
        if arguments.deadline is not None:
            tasca.data_limit = nou_data_limit
        if arguments.state is not None:
            tasca.estat = arguments.state

        desar_tasques(tasques)
        print(f"Tasca [ID: {tasca.id}] modificada amb èxit")
    elif arguments.comanda == "complete":
        tasques = carregar_tasques(crear_si_falta=False)
        tasca = next((t for t in tasques if t.id == arguments.id), None)
        if tasca is None:
            print(f"Tasca [ID: {arguments.id}] no trobada.")
            sys.exit(1)
        tasca.estat = "completada"
        desar_tasques(tasques)
        print(f"Tasca [ID: {tasca.id}] marcada com a completada")
    else:
        if arguments.summary and (
            arguments.subject is not None or arguments.keyword is not None
        ):
            print(
                "L'opció --summary no es pot combinar amb --subject ni "
                "--keyword."
            )
            sys.exit(1)
        if arguments.subject is not None and not arguments.subject.strip():
            print("El filtre --subject no pot estar buit.")
            sys.exit(1)
        if arguments.keyword is not None and not arguments.keyword.strip():
            print("El filtre --keyword no pot estar buit.")
            sys.exit(1)
        tasques = carregar_tasques()
        if arguments.summary:
            avui = obtenir_avui()
            resum = calcular_resum(tasques, avui)
            print(f"Total: {resum['total']}")
            print(f"Pendents: {resum['pendents']}")
            print(f"Completades: {resum['completades']}")
            print(f"Caducades: {resum['caducades']}")
            print(f"Urgents: {resum['urgents']}")
        else:
            hi_ha_filtres = (
                arguments.subject is not None
                or arguments.keyword is not None
            )
            if arguments.subject is not None:
                assignatura = arguments.subject.casefold()
                tasques = [
                    tasca for tasca in tasques
                    if tasca.assignatura.casefold() == assignatura
                ]
            if arguments.keyword is not None:
                paraula = arguments.keyword.casefold()
                tasques = [
                    tasca for tasca in tasques
                    if paraula in tasca.titol.casefold()
                ]
            if not tasques:
                if hi_ha_filtres:
                    print(
                        "No s'han trobat tasques amb els filtres indicats."
                    )
                else:
                    print("Registre de tasques buit.")
            else:
                avui = obtenir_avui()
                for tasca in tasques:
                    linia = (
                        f"[{tasca.id}] {tasca.titol} ({tasca.assignatura})"
                        f" - estat: {tasca.estat}"
                    )
                    indicador = calcular_indicador(tasca, avui)
                    if indicador:
                        linia += f" - {indicador}"
                    print(linia)


if __name__ == "__main__":
    main()
