import re
from datetime import datetime


def validar_data_limit(data_limit: str) -> str:
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", data_limit):
        raise ValueError("Format de data invàlid. Cal utilitzar YYYY-MM-DD.")
    try:
        datetime.strptime(data_limit, "%Y-%m-%d")
    except ValueError as exc:
        raise ValueError(f"Data límit invàlida: {data_limit}.") from exc
    return data_limit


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
