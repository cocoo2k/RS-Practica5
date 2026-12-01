import re
from datetime import date, datetime


def validar_data_limit(data_limit: str) -> str:
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", data_limit):
        raise ValueError("Format de data invàlid. Cal utilitzar YYYY-MM-DD.")
    try:
        datetime.strptime(data_limit, "%Y-%m-%d")
    except ValueError as exc:
        raise ValueError(f"Data límit invàlida: {data_limit}.") from exc
    return data_limit


def calcular_indicador(tasca: "Task", avui: date | None = None) -> str | None:
    if tasca.estat == "completada" or tasca.data_limit is None:
        return None
    if avui is None:
        avui = date.today()
    data_limit = datetime.strptime(tasca.data_limit, "%Y-%m-%d").date()
    dies_restants = (data_limit - avui).days
    if dies_restants < 0:
        return "CADUCADA"
    if dies_restants <= 6:
        return "URGENT"
    return None


class Task:
    def __init__(self, id: int, titol: str, assignatura: str,
                 estat: str = "pendent", data_limit: str | None = None) -> None:
        self.id = id
        self.titol = titol
        self.assignatura = assignatura
        self.estat = estat
        self.data_limit = data_limit

    def a_diccionari(self) -> dict:
        return {
            "id": self.id,
            "titol": self.titol,
            "assignatura": self.assignatura,
            "estat": self.estat,
            "data_limit": self.data_limit,
        }

    @classmethod
    def des_de_diccionari(cls, dades: dict) -> "Task":
        return cls(
            id=dades["id"],
            titol=dades["titol"],
            assignatura=dades["assignatura"],
            estat=dades["estat"],
            data_limit=dades.get("data_limit"),
        )


def calcular_resum(tasques: list[Task],
                   avui: date | None = None) -> dict[str, int]:
    resum = {
        "total": 0,
        "pendents": 0,
        "completades": 0,
        "caducades": 0,
        "urgents": 0,
    }
    for tasca in tasques:
        resum["total"] += 1
        if tasca.estat == "completada":
            resum["completades"] += 1
        elif tasca.estat == "pendent":
            resum["pendents"] += 1
            indicador = calcular_indicador(tasca, avui)
            if indicador == "CADUCADA":
                resum["caducades"] += 1
            elif indicador == "URGENT":
                resum["urgents"] += 1
    return resum
