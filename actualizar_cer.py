"""Baja la serie diaria de CER del BCRA y reescribe cer.csv.

Sin dependencias externas. Lo corre la GitHub Action todos los días,
pero también se puede correr a mano:  python actualizar_cer.py
"""
import csv
import datetime as dt
import json
import pathlib
import urllib.request

URL = "https://api.bcra.gob.ar/estadisticas/v4.0/monetarias/30?desde={d}&hasta={h}&offset={o}"
DESDE = dt.date(2023, 1, 1)
ARCHIVO = pathlib.Path(__file__).resolve().parent / "cer.csv"


def bajar():
    hasta = dt.date.today() + dt.timedelta(days=60)  # el CER se publica por adelantado
    serie, offset, total = {}, 0, None
    while total is None or offset < total:
        url = URL.format(d=DESDE.isoformat(), h=hasta.isoformat(), o=offset)
        req = urllib.request.Request(url, headers={"User-Agent": "cashflow-boncer"})
        with urllib.request.urlopen(req, timeout=30) as r:
            j = json.load(r)
        detalle = (j.get("results") or [{}])[0].get("detalle") or []
        total = (j.get("metadata") or {}).get("resultset", {}).get("count", len(detalle))
        for x in detalle:
            serie[x["fecha"]] = float(x["valor"])
        if not detalle:
            break
        offset += len(detalle)
    return serie


def main():
    serie = bajar()
    if len(serie) < 500:
        raise SystemExit(f"Serie sospechosamente corta ({len(serie)} filas); no toco el archivo.")
    with open(ARCHIVO, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["fecha", "cer"])
        for fecha in sorted(serie):
            w.writerow([fecha, repr(serie[fecha])])
    print(f"cer.csv: {len(serie)} filas, hasta {max(serie)}")


if __name__ == "__main__":
    main()
