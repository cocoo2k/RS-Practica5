import json
import os
import subprocess
import sys
from pathlib import Path

RUTA_SCRIPT = Path(__file__).resolve().parent.parent / "src" / "tasks_app.py"


def executar_cli(
    directori: Path, *arguments: str, env_extra: dict | None = None
) -> subprocess.CompletedProcess:
    entorn = os.environ.copy()
    if env_extra:
        entorn.update(env_extra)
    resultat = subprocess.run(
        [sys.executable, str(RUTA_SCRIPT), *arguments],
        cwd=directori,
        capture_output=True,
        text=True,
        encoding="utf-8",
        env=entorn,
    )
    assert resultat.returncode == 0, resultat.stderr
    return resultat


def llegir_registres(directori: Path) -> list[dict]:
    fitxer = directori / "data" / "tasks.json"
    return json.loads(fitxer.read_text(encoding="utf-8"))


def executar_cli_error(
    directori: Path, *arguments: str
) -> subprocess.CompletedProcess:
    resultat = subprocess.run(
        [sys.executable, str(RUTA_SCRIPT), *arguments],
        cwd=directori,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    assert resultat.returncode != 0, resultat.stdout
    return resultat


def assert_sense_tasques_noves(directori: Path) -> None:
    fitxer = directori / "data" / "tasks.json"
    if fitxer.exists():
        assert json.loads(fitxer.read_text(encoding="utf-8")) == []


def test_gs01_creacio_tasca(tmp_path: Path) -> None:
    resultat = executar_cli(
        tmp_path, "add", "--title", "Pràctica 1", "--subject", "RS"
    )

    assert resultat.stdout == "Tasca [ID: 1] creada amb èxit\n"
    assert llegir_registres(tmp_path) == [
        {
            "id": 1,
            "titol": "Pràctica 1",
            "assignatura": "RS",
            "estat": "pendent",
            "data_limit": None,
        }
    ]


def test_gs02_registre_buit(tmp_path: Path) -> None:
    resultat = executar_cli(tmp_path, "list")

    assert resultat.stdout == "Registre de tasques buit.\n"
    assert llegir_registres(tmp_path) == []


def test_gs03_llistat_amb_tasques(tmp_path: Path) -> None:
    fitxer = tmp_path / "data" / "tasks.json"
    fitxer.parent.mkdir(parents=True, exist_ok=True)
    fitxer.write_text(
        json.dumps(
            [
                {
                    "id": 1,
                    "titol": "Pràctica 1",
                    "assignatura": "RS",
                    "estat": "pendent",
                },
                {
                    "id": 2,
                    "titol": "Examen parcial",
                    "assignatura": "SO",
                    "estat": "pendent",
                },
            ],
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )

    resultat = executar_cli(tmp_path, "list")

    assert resultat.stdout == (
        "[1] Pràctica 1 (RS) - estat: pendent\n"
        "[2] Examen parcial (SO) - estat: pendent\n"
    )


def test_gs04_creacio_amb_data_limit_valida(tmp_path: Path) -> None:
    resultat = executar_cli(
        tmp_path, "add", "--title", "Pràctica 2", "--subject", "RS",
        "--deadline", "2026-03-20",
    )

    assert resultat.stdout == "Tasca [ID: 1] creada amb èxit\n"
    assert llegir_registres(tmp_path) == [
        {
            "id": 1,
            "titol": "Pràctica 2",
            "assignatura": "RS",
            "estat": "pendent",
            "data_limit": "2026-03-20",
        }
    ]


def test_gs05_creacio_sense_data_limit(tmp_path: Path) -> None:
    resultat = executar_cli(
        tmp_path, "add", "--title", "Pràctica 2", "--subject", "RS"
    )

    assert resultat.stdout == "Tasca [ID: 1] creada amb èxit\n"
    assert llegir_registres(tmp_path) == [
        {
            "id": 1,
            "titol": "Pràctica 2",
            "assignatura": "RS",
            "estat": "pendent",
            "data_limit": None,
        }
    ]


def test_gs06_error_format_data_limit(tmp_path: Path) -> None:
    resultat = executar_cli_error(
        tmp_path, "add", "--title", "Pràctica 2", "--subject", "RS",
        "--deadline", "20/03/2026",
    )

    assert resultat.stdout == (
        "Format de data invàlid. Cal utilitzar YYYY-MM-DD.\n"
    )
    assert_sense_tasques_noves(tmp_path)


def test_gs07_error_data_inexistent(tmp_path: Path) -> None:
    resultat = executar_cli_error(
        tmp_path, "add", "--title", "Pràctica 2", "--subject", "RS",
        "--deadline", "2026-02-30",
    )

    assert resultat.stdout == "Data límit invàlida: 2026-02-30.\n"
    assert_sense_tasques_noves(tmp_path)


def test_gs08_error_any_no_bixest(tmp_path: Path) -> None:
    resultat = executar_cli_error(
        tmp_path, "add", "--title", "Pràctica 2", "--subject", "RS",
        "--deadline", "2026-02-29",
    )

    assert resultat.stdout == "Data límit invàlida: 2026-02-29.\n"
    assert_sense_tasques_noves(tmp_path)


def test_gs09_data_limit_any_bixest(tmp_path: Path) -> None:
    resultat = executar_cli(
        tmp_path, "add", "--title", "Pràctica 2", "--subject", "RS",
        "--deadline", "2024-02-29",
    )

    assert resultat.stdout == "Tasca [ID: 1] creada amb èxit\n"
    assert llegir_registres(tmp_path) == [
        {
            "id": 1,
            "titol": "Pràctica 2",
            "assignatura": "RS",
            "estat": "pendent",
            "data_limit": "2024-02-29",
        }
    ]


def test_rf16_carrega_tasques_antigues_sense_data_limit(tmp_path: Path) -> None:
    fitxer = tmp_path / "data" / "tasks.json"
    fitxer.parent.mkdir(parents=True, exist_ok=True)
    fitxer.write_text(
        json.dumps(
            [
                {
                    "id": 1,
                    "titol": "Pràctica antiga",
                    "assignatura": "RS",
                    "estat": "pendent",
                }
            ],
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )

    resultat = executar_cli(tmp_path, "list")

    assert resultat.stdout == "[1] Pràctica antiga (RS) - estat: pendent\n"
    assert llegir_registres(tmp_path) == [
        {
            "id": 1,
            "titol": "Pràctica antiga",
            "assignatura": "RS",
            "estat": "pendent",
        }
    ]


def escriure_registres(directori: Path, registres: list[dict]) -> None:
    fitxer = directori / "data" / "tasks.json"
    fitxer.parent.mkdir(parents=True, exist_ok=True)
    fitxer.write_text(json.dumps(registres, ensure_ascii=False), encoding="utf-8")


def test_gs10_modificacio_titol_assignatura(tmp_path: Path) -> None:
    escriure_registres(tmp_path, [{
        "id": 1, "titol": "Pràctica 1", "assignatura": "RS",
        "estat": "pendent", "data_limit": "2026-03-20",
    }])

    resultat = executar_cli(
        tmp_path, "edit", "--id", "1", "--title", "Pràctica 1 bis",
        "--subject", "SO",
    )

    assert resultat.stdout == "Tasca [ID: 1] modificada amb èxit\n"
    assert llegir_registres(tmp_path) == [{
        "id": 1, "titol": "Pràctica 1 bis", "assignatura": "SO",
        "estat": "pendent", "data_limit": "2026-03-20",
    }]


def test_gs11_modificacio_data_limit(tmp_path: Path) -> None:
    escriure_registres(tmp_path, [{
        "id": 1, "titol": "Pràctica 1", "assignatura": "RS",
        "estat": "pendent", "data_limit": "2026-03-20",
    }])

    resultat = executar_cli(
        tmp_path, "edit", "--id", "1", "--deadline", "2026-04-15",
    )

    assert resultat.stdout == "Tasca [ID: 1] modificada amb èxit\n"
    assert llegir_registres(tmp_path) == [{
        "id": 1, "titol": "Pràctica 1", "assignatura": "RS",
        "estat": "pendent", "data_limit": "2026-04-15",
    }]


def test_gs12_modificacio_estat(tmp_path: Path) -> None:
    escriure_registres(tmp_path, [{
        "id": 1, "titol": "Pràctica 1", "assignatura": "RS",
        "estat": "pendent", "data_limit": "2026-03-20",
    }])

    resultat = executar_cli(tmp_path, "edit", "--id", "1", "--state", "completada")

    assert resultat.stdout == "Tasca [ID: 1] modificada amb èxit\n"
    assert llegir_registres(tmp_path) == [{
        "id": 1, "titol": "Pràctica 1", "assignatura": "RS",
        "estat": "completada", "data_limit": "2026-03-20",
    }]


def test_gs13_marcar_completada(tmp_path: Path) -> None:
    escriure_registres(tmp_path, [{
        "id": 2, "titol": "Examen parcial", "assignatura": "SO",
        "estat": "pendent", "data_limit": "2026-03-25",
    }])

    resultat = executar_cli(tmp_path, "complete", "--id", "2")

    assert resultat.stdout == "Tasca [ID: 2] marcada com a completada\n"
    assert llegir_registres(tmp_path) == [{
        "id": 2, "titol": "Examen parcial", "assignatura": "SO",
        "estat": "completada", "data_limit": "2026-03-25",
    }]


def test_gs14_error_edit_id_inexistent(tmp_path: Path) -> None:
    escriure_registres(tmp_path, [])
    original = json.loads((tmp_path / "data" / "tasks.json").read_text(encoding="utf-8"))

    resultat = executar_cli_error(tmp_path, "edit", "--id", "99", "--title", "Nova")

    assert resultat.stdout == "Tasca [ID: 99] no trobada.\n"
    assert json.loads((tmp_path / "data" / "tasks.json").read_text(encoding="utf-8")) == original


def test_gs15_error_complete_id_inexistent(tmp_path: Path) -> None:
    escriure_registres(tmp_path, [])
    original = json.loads((tmp_path / "data" / "tasks.json").read_text(encoding="utf-8"))

    resultat = executar_cli_error(tmp_path, "complete", "--id", "99")

    assert resultat.stdout == "Tasca [ID: 99] no trobada.\n"
    assert json.loads((tmp_path / "data" / "tasks.json").read_text(encoding="utf-8")) == original


def test_gs26_error_edit_id_inexistent_sense_fitxer(tmp_path: Path) -> None:
    fitxer = tmp_path / "data" / "tasks.json"

    resultat = executar_cli_error(
        tmp_path, "edit", "--id", "99", "--title", "Nova"
    )

    assert resultat.stdout == "Tasca [ID: 99] no trobada.\n"
    assert not fitxer.exists()


def test_gs27_error_complete_id_inexistent_sense_fitxer(tmp_path: Path) -> None:
    fitxer = tmp_path / "data" / "tasks.json"

    resultat = executar_cli_error(tmp_path, "complete", "--id", "99")

    assert resultat.stdout == "Tasca [ID: 99] no trobada.\n"
    assert not fitxer.exists()


def test_gs16_error_estat_invalid(tmp_path: Path) -> None:
    original = [{
        "id": 1, "titol": "Pràctica 1", "assignatura": "RS",
        "estat": "pendent", "data_limit": "2026-03-20",
    }]
    escriure_registres(tmp_path, original)

    resultat = executar_cli_error(tmp_path, "edit", "--id", "1", "--state", "en_curs")

    assert resultat.stdout == "Estat invàlid. Valors permesos: pendent, completada.\n"
    assert llegir_registres(tmp_path) == original


def test_gs17_error_edit_sense_camps(tmp_path: Path) -> None:
    original = [{
        "id": 1, "titol": "Pràctica 1", "assignatura": "RS",
        "estat": "pendent", "data_limit": "2026-03-20",
    }]
    escriure_registres(tmp_path, original)

    resultat = executar_cli_error(tmp_path, "edit", "--id", "1")

    assert resultat.stdout == "Cal indicar almenys un camp a modificar.\n"
    assert llegir_registres(tmp_path) == original


def test_gs25_error_data_limit_invalida_edit(tmp_path: Path) -> None:
    original = [{
        "id": 1, "titol": "Pràctica 1", "assignatura": "RS",
        "estat": "pendent", "data_limit": "2026-03-20",
    }]
    escriure_registres(tmp_path, original)

    resultat = executar_cli_error(tmp_path, "edit", "--id", "1", "--deadline", "2026-02-30")

    assert resultat.stdout == "Data límit invàlida: 2026-02-30.\n"
    assert llegir_registres(tmp_path) == original


def test_gs18_caducada(tmp_path: Path) -> None:
    escriure_registres(tmp_path, [{
        "id": 1, "titol": "Pràctica 1", "assignatura": "RS",
        "estat": "pendent", "data_limit": "2026-03-09",
    }])

    resultat = executar_cli(tmp_path, "list", env_extra={"TASKS_APP_AVUI": "2026-03-10"})

    assert resultat.stdout == "[1] Pràctica 1 (RS) - estat: pendent - CADUCADA\n"


def test_gs19_urgent_avui(tmp_path: Path) -> None:
    escriure_registres(tmp_path, [{
        "id": 1, "titol": "Pràctica 1", "assignatura": "RS",
        "estat": "pendent", "data_limit": "2026-03-10",
    }])

    resultat = executar_cli(tmp_path, "list", env_extra={"TASKS_APP_AVUI": "2026-03-10"})

    assert resultat.stdout == "[1] Pràctica 1 (RS) - estat: pendent - URGENT\n"


def test_gs20_urgent_6_dies(tmp_path: Path) -> None:
    escriure_registres(tmp_path, [{
        "id": 1, "titol": "Pràctica 1", "assignatura": "RS",
        "estat": "pendent", "data_limit": "2026-03-16",
    }])

    resultat = executar_cli(tmp_path, "list", env_extra={"TASKS_APP_AVUI": "2026-03-10"})

    assert resultat.stdout == "[1] Pràctica 1 (RS) - estat: pendent - URGENT\n"


def test_gs21_sense_indicador_7_dies(tmp_path: Path) -> None:
    escriure_registres(tmp_path, [{
        "id": 1, "titol": "Pràctica 1", "assignatura": "RS",
        "estat": "pendent", "data_limit": "2026-03-17",
    }])

    resultat = executar_cli(tmp_path, "list", env_extra={"TASKS_APP_AVUI": "2026-03-10"})

    assert resultat.stdout == "[1] Pràctica 1 (RS) - estat: pendent\n"


def test_gs22_sense_indicador_completada_passada(tmp_path: Path) -> None:
    escriure_registres(tmp_path, [{
        "id": 1, "titol": "Pràctica 1", "assignatura": "RS",
        "estat": "completada", "data_limit": "2026-03-01",
    }])

    resultat = executar_cli(tmp_path, "list", env_extra={"TASKS_APP_AVUI": "2026-03-10"})

    assert resultat.stdout == "[1] Pràctica 1 (RS) - estat: completada\n"


def test_gs23_sense_indicador_sense_data_limit(tmp_path: Path) -> None:
    escriure_registres(tmp_path, [{
        "id": 1, "titol": "Pràctica 1", "assignatura": "RS",
        "estat": "pendent", "data_limit": None,
    }])

    resultat = executar_cli(tmp_path, "list", env_extra={"TASKS_APP_AVUI": "2026-03-10"})

    assert resultat.stdout == "[1] Pràctica 1 (RS) - estat: pendent\n"


def test_gs24_llistat_combinat(tmp_path: Path) -> None:
    escriure_registres(tmp_path, [
        {"id": 1, "titol": "Pràctica 1", "assignatura": "RS", "estat": "pendent", "data_limit": "2026-03-09"},
        {"id": 2, "titol": "Pràctica 2", "assignatura": "SO", "estat": "pendent", "data_limit": "2026-03-16"},
        {"id": 3, "titol": "Pràctica 3", "assignatura": "BD", "estat": "pendent", "data_limit": "2026-03-17"},
        {"id": 4, "titol": "Treball final", "assignatura": "XARXES", "estat": "completada", "data_limit": "2026-03-01"},
        {"id": 5, "titol": "Lectura", "assignatura": "ED", "estat": "pendent", "data_limit": None},
    ])

    resultat = executar_cli(tmp_path, "list", env_extra={"TASKS_APP_AVUI": "2026-03-10"})

    assert resultat.stdout == (
        "[1] Pràctica 1 (RS) - estat: pendent - CADUCADA\n"
        "[2] Pràctica 2 (SO) - estat: pendent - URGENT\n"
        "[3] Pràctica 3 (BD) - estat: pendent\n"
        "[4] Treball final (XARXES) - estat: completada\n"
        "[5] Lectura (ED) - estat: pendent\n"
    )


def test_gs28_resum_amb_tots_els_casos(tmp_path: Path) -> None:
    escriure_registres(tmp_path, [
        {"id": 1, "titol": "Pràctica 1", "assignatura": "RS",
         "estat": "pendent", "data_limit": "2026-03-09"},
        {"id": 2, "titol": "Pràctica 2", "assignatura": "SO",
         "estat": "pendent", "data_limit": "2026-03-10"},
        {"id": 3, "titol": "Pràctica 3", "assignatura": "BD",
         "estat": "pendent", "data_limit": "2026-03-16"},
        {"id": 4, "titol": "Pràctica 4", "assignatura": "ED",
         "estat": "pendent", "data_limit": "2026-03-17"},
        {"id": 5, "titol": "Lectura", "assignatura": "ED",
         "estat": "pendent", "data_limit": None},
        {"id": 6, "titol": "Treball final", "assignatura": "XARXES",
         "estat": "completada", "data_limit": "2026-03-01"},
        {"id": 7, "titol": "Examen final", "assignatura": "SO",
         "estat": "completada", "data_limit": "2026-04-01"},
    ])

    resultat = executar_cli(
        tmp_path, "list", "--summary",
        env_extra={"TASKS_APP_AVUI": "2026-03-10"},
    )

    assert resultat.stdout == (
        "Total: 7\n"
        "Pendents: 5\n"
        "Completades: 2\n"
        "Caducades: 1\n"
        "Urgents: 2\n"
    )


def test_gs29_resum_amb_registre_buit(tmp_path: Path) -> None:
    escriure_registres(tmp_path, [])

    resultat = executar_cli(
        tmp_path, "list", "--summary",
        env_extra={"TASKS_APP_AVUI": "2026-03-10"},
    )

    assert resultat.stdout == (
        "Total: 0\n"
        "Pendents: 0\n"
        "Completades: 0\n"
        "Caducades: 0\n"
        "Urgents: 0\n"
    )


def test_gs30_resum_amb_fitxer_inexistent(tmp_path: Path) -> None:
    fitxer = tmp_path / "data" / "tasks.json"
    assert not fitxer.exists()

    resultat = executar_cli(
        tmp_path, "list", "--summary",
        env_extra={"TASKS_APP_AVUI": "2026-03-10"},
    )

    assert resultat.stdout == (
        "Total: 0\n"
        "Pendents: 0\n"
        "Completades: 0\n"
        "Caducades: 0\n"
        "Urgents: 0\n"
    )
    assert fitxer.exists()
    assert llegir_registres(tmp_path) == []


def test_gs43_resum_no_modifica_el_fitxer(tmp_path: Path) -> None:
    escriure_registres(tmp_path, [
        {"id": 1, "titol": "Pràctica 1", "assignatura": "RS",
         "estat": "pendent", "data_limit": "2026-03-09"},
        {"id": 2, "titol": "Examen final", "assignatura": "SO",
         "estat": "completada", "data_limit": "2026-03-01"},
    ])
    fitxer = tmp_path / "data" / "tasks.json"
    contingut_original = fitxer.read_text(encoding="utf-8")

    resultat = executar_cli(
        tmp_path, "list", "--summary",
        env_extra={"TASKS_APP_AVUI": "2026-03-10"},
    )

    assert resultat.stdout == (
        "Total: 2\n"
        "Pendents: 1\n"
        "Completades: 1\n"
        "Caducades: 1\n"
        "Urgents: 0\n"
    )
    assert fitxer.read_text(encoding="utf-8") == contingut_original


def test_gs31_filtre_assignatura_ignora_majuscules(tmp_path: Path) -> None:
    escriure_registres(tmp_path, [
        {"id": 1, "titol": "Pràctica 1", "assignatura": "RS",
         "estat": "pendent", "data_limit": "2026-03-20"},
        {"id": 2, "titol": "Examen", "assignatura": "SO",
         "estat": "pendent", "data_limit": "2026-03-21"},
    ])
    fitxer = tmp_path / "data" / "tasks.json"
    contingut_original = fitxer.read_text(encoding="utf-8")

    resultat = executar_cli(
        tmp_path, "list", "--subject", "rs",
        env_extra={"TASKS_APP_AVUI": "2026-03-10"},
    )

    assert resultat.stdout == "[1] Pràctica 1 (RS) - estat: pendent\n"
    assert fitxer.read_text(encoding="utf-8") == contingut_original


def test_gs32_filtre_assignatura_sense_coincidencies(tmp_path: Path) -> None:
    escriure_registres(tmp_path, [
        {"id": 1, "titol": "Pràctica 1", "assignatura": "RS",
         "estat": "pendent", "data_limit": "2026-03-20"},
    ])
    fitxer = tmp_path / "data" / "tasks.json"
    contingut_original = fitxer.read_text(encoding="utf-8")

    resultat = executar_cli(
        tmp_path, "list", "--subject", "R",
        env_extra={"TASKS_APP_AVUI": "2026-03-10"},
    )

    assert resultat.stdout == (
        "No s'han trobat tasques amb els filtres indicats.\n"
    )
    assert fitxer.read_text(encoding="utf-8") == contingut_original


def test_gs33_filtre_keyword_parcial_i_accents(tmp_path: Path) -> None:
    escriure_registres(tmp_path, [
        {"id": 1, "titol": "Pràctica 1", "assignatura": "RS",
         "estat": "pendent", "data_limit": "2026-03-20"},
        {"id": 2, "titol": "Examen parcial", "assignatura": "SO",
         "estat": "pendent", "data_limit": "2026-03-21"},
        {"id": 3, "titol": "Pràctica 2", "assignatura": "BD",
         "estat": "pendent", "data_limit": "2026-03-22"},
    ])
    fitxer = tmp_path / "data" / "tasks.json"
    contingut_original = fitxer.read_text(encoding="utf-8")

    resultat = executar_cli(
        tmp_path, "list", "--keyword", "ÀCTIC",
        env_extra={"TASKS_APP_AVUI": "2026-03-10"},
    )

    assert resultat.stdout == (
        "[1] Pràctica 1 (RS) - estat: pendent\n"
        "[3] Pràctica 2 (BD) - estat: pendent\n"
    )
    assert fitxer.read_text(encoding="utf-8") == contingut_original


def test_gs34_filtre_keyword_sense_coincidencies(tmp_path: Path) -> None:
    escriure_registres(tmp_path, [
        {"id": 1, "titol": "Pràctica 1", "assignatura": "RS",
         "estat": "pendent", "data_limit": "2026-03-20"},
    ])
    fitxer = tmp_path / "data" / "tasks.json"
    contingut_original = fitxer.read_text(encoding="utf-8")

    resultat = executar_cli(
        tmp_path, "list", "--keyword", "projecte",
        env_extra={"TASKS_APP_AVUI": "2026-03-10"},
    )

    assert resultat.stdout == (
        "No s'han trobat tasques amb els filtres indicats.\n"
    )
    assert fitxer.read_text(encoding="utf-8") == contingut_original


def test_gs35_combinacio_filtres_semantica_and(tmp_path: Path) -> None:
    escriure_registres(tmp_path, [
        {"id": 1, "titol": "Pràctica 1", "assignatura": "RS",
         "estat": "pendent", "data_limit": "2026-03-20"},
        {"id": 2, "titol": "Examen parcial", "assignatura": "RS",
         "estat": "pendent", "data_limit": "2026-03-21"},
        {"id": 3, "titol": "Pràctica 2", "assignatura": "SO",
         "estat": "pendent", "data_limit": "2026-03-22"},
    ])
    fitxer = tmp_path / "data" / "tasks.json"
    contingut_original = fitxer.read_text(encoding="utf-8")

    resultat = executar_cli(
        tmp_path, "list", "--subject", "rs", "--keyword", "pràctica",
        env_extra={"TASKS_APP_AVUI": "2026-03-10"},
    )

    assert resultat.stdout == "[1] Pràctica 1 (RS) - estat: pendent\n"
    assert fitxer.read_text(encoding="utf-8") == contingut_original


def test_gs36_combinacio_filtres_sense_coincidencies(tmp_path: Path) -> None:
    escriure_registres(tmp_path, [
        {"id": 1, "titol": "Pràctica 1", "assignatura": "RS",
         "estat": "pendent", "data_limit": "2026-03-20"},
        {"id": 2, "titol": "Examen parcial", "assignatura": "SO",
         "estat": "pendent", "data_limit": "2026-03-21"},
    ])
    fitxer = tmp_path / "data" / "tasks.json"
    contingut_original = fitxer.read_text(encoding="utf-8")

    resultat = executar_cli(
        tmp_path, "list", "--subject", "RS", "--keyword", "examen",
        env_extra={"TASKS_APP_AVUI": "2026-03-10"},
    )

    assert resultat.stdout == (
        "No s'han trobat tasques amb els filtres indicats.\n"
    )
    assert fitxer.read_text(encoding="utf-8") == contingut_original


def test_gs41_filtre_amb_fitxer_inexistent(tmp_path: Path) -> None:
    fitxer = tmp_path / "data" / "tasks.json"
    assert not fitxer.exists()

    resultat = executar_cli(
        tmp_path, "list", "--subject", "RS",
        env_extra={"TASKS_APP_AVUI": "2026-03-10"},
    )

    assert resultat.stdout == (
        "No s'han trobat tasques amb els filtres indicats.\n"
    )
    assert fitxer.exists()
    assert llegir_registres(tmp_path) == []


def test_gs42_filtres_conserven_format_ordre_i_indicadors(
    tmp_path: Path,
) -> None:
    escriure_registres(tmp_path, [
        {"id": 1, "titol": "Pràctica 1", "assignatura": "RS",
         "estat": "pendent", "data_limit": "2026-03-09"},
        {"id": 2, "titol": "Pràctica 2", "assignatura": "RS",
         "estat": "pendent", "data_limit": "2026-03-16"},
        {"id": 3, "titol": "Examen parcial", "assignatura": "SO",
         "estat": "pendent", "data_limit": "2026-03-09"},
        {"id": 4, "titol": "Pràctica 3", "assignatura": "RS",
         "estat": "completada", "data_limit": "2026-03-01"},
    ])
    fitxer = tmp_path / "data" / "tasks.json"
    contingut_original = fitxer.read_text(encoding="utf-8")

    resultat = executar_cli(
        tmp_path, "list", "--subject", "rs",
        env_extra={"TASKS_APP_AVUI": "2026-03-10"},
    )

    assert resultat.stdout == (
        "[1] Pràctica 1 (RS) - estat: pendent - CADUCADA\n"
        "[2] Pràctica 2 (RS) - estat: pendent - URGENT\n"
        "[4] Pràctica 3 (RS) - estat: completada\n"
    )
    assert fitxer.read_text(encoding="utf-8") == contingut_original


def test_gs37_error_subject_buit_amb_fitxer(tmp_path: Path) -> None:
    escriure_registres(tmp_path, [
        {"id": 1, "titol": "Pràctica 1", "assignatura": "RS",
         "estat": "pendent", "data_limit": "2026-03-20"},
    ])
    fitxer = tmp_path / "data" / "tasks.json"
    contingut_original = fitxer.read_bytes()

    resultat = executar_cli_error(
        tmp_path, "list", "--subject", "   "
    )

    assert resultat.stdout == "El filtre --subject no pot estar buit.\n"
    assert fitxer.read_bytes() == contingut_original


def test_gs38_error_keyword_espais_sense_fitxer(tmp_path: Path) -> None:
    fitxer = tmp_path / "data" / "tasks.json"
    assert not fitxer.exists()

    resultat = executar_cli_error(
        tmp_path, "list", "--keyword", "   "
    )

    assert resultat.stdout == "El filtre --keyword no pot estar buit.\n"
    assert not fitxer.exists()


def test_gs39_error_summary_subject_sense_fitxer(tmp_path: Path) -> None:
    fitxer = tmp_path / "data" / "tasks.json"
    assert not fitxer.exists()

    resultat = executar_cli_error(
        tmp_path, "list", "--summary", "--subject", "RS"
    )

    assert resultat.stdout == (
        "L'opció --summary no es pot combinar amb --subject ni --keyword.\n"
    )
    assert not fitxer.exists()


def test_gs40_error_summary_keyword_amb_fitxer(tmp_path: Path) -> None:
    escriure_registres(tmp_path, [
        {"id": 1, "titol": "Pràctica 1", "assignatura": "RS",
         "estat": "pendent", "data_limit": "2026-03-20"},
    ])
    fitxer = tmp_path / "data" / "tasks.json"
    contingut_original = fitxer.read_bytes()

    resultat = executar_cli_error(
        tmp_path, "list", "--summary", "--keyword", "pràctica"
    )

    assert resultat.stdout == (
        "L'opció --summary no es pot combinar amb --subject ni --keyword.\n"
    )
    assert fitxer.read_bytes() == contingut_original


def test_gs44_error_dos_filtres_buits_prioritat_subject(
    tmp_path: Path,
) -> None:
    fitxer = tmp_path / "data" / "tasks.json"
    assert not fitxer.exists()

    resultat = executar_cli_error(
        tmp_path, "list", "--subject", "", "--keyword", "   "
    )

    assert resultat.stdout == "El filtre --subject no pot estar buit.\n"
    assert not fitxer.exists()


def test_rf24_error_subject_cadena_buida(tmp_path: Path) -> None:
    escriure_registres(tmp_path, [
        {"id": 1, "titol": "Pràctica 1", "assignatura": "RS",
         "estat": "pendent", "data_limit": "2026-03-20"},
    ])
    fitxer = tmp_path / "data" / "tasks.json"
    contingut_original = fitxer.read_bytes()

    resultat = executar_cli_error(
        tmp_path, "list", "--subject", ""
    )

    assert resultat.stdout == "El filtre --subject no pot estar buit.\n"
    assert fitxer.read_bytes() == contingut_original


def test_rf24_error_keyword_cadena_buida(tmp_path: Path) -> None:
    escriure_registres(tmp_path, [
        {"id": 1, "titol": "Pràctica 1", "assignatura": "RS",
         "estat": "pendent", "data_limit": "2026-03-20"},
    ])
    fitxer = tmp_path / "data" / "tasks.json"
    contingut_original = fitxer.read_bytes()

    resultat = executar_cli_error(
        tmp_path, "list", "--keyword", ""
    )

    assert resultat.stdout == "El filtre --keyword no pot estar buit.\n"
    assert fitxer.read_bytes() == contingut_original


def test_rf25_error_summary_filtre_buit_prioritat(tmp_path: Path) -> None:
    fitxer = tmp_path / "data" / "tasks.json"
    assert not fitxer.exists()

    resultat = executar_cli_error(
        tmp_path, "list", "--summary", "--subject", "   "
    )

    assert resultat.stdout == (
        "L'opció --summary no es pot combinar amb --subject ni --keyword.\n"
    )
    assert not fitxer.exists()


def test_rf25_error_summary_amb_dos_filtres(tmp_path: Path) -> None:
    escriure_registres(tmp_path, [
        {"id": 1, "titol": "Pràctica 1", "assignatura": "RS",
         "estat": "pendent", "data_limit": "2026-03-20"},
    ])
    fitxer = tmp_path / "data" / "tasks.json"
    contingut_original = fitxer.read_bytes()

    resultat = executar_cli_error(
        tmp_path, "list", "--summary",
        "--subject", "RS", "--keyword", "pràctica",
    )

    assert resultat.stdout == (
        "L'opció --summary no es pot combinar amb --subject ni --keyword.\n"
    )
    assert fitxer.read_bytes() == contingut_original
