"""Trae el FIX de Banxico (serie SF43718) y actualiza sitio/fix.json."""
import datetime as dt, json, os, pathlib, sys, urllib.request

ARCHIVO = pathlib.Path(__file__).parent / "sitio" / "fix.json"
BASE = os.environ.get("BANXICO_URL", "https://www.banxico.org.mx/SieAPIRest/service/v1")
DIAS = 400


def interpreta(resp):
    datos = resp["bmx"]["series"][0].get("datos") or []
    sale = {}
    for x in datos:
        try:
            v = float(x["dato"].replace(",", ""))
        except ValueError:  # "N/E": día sin dato
            continue
        if not 5 < v < 100:
            raise ValueError(f"Valor fuera de rango: {x}")
        d, m, a = x["fecha"].split("/")
        sale[f"{a}-{m}-{d}"] = v
    return sale


def main():
    token = os.environ.get("BANXICO_TOKEN", "").strip()
    if not token:
        sys.exit("Falta el secreto BANXICO_TOKEN en Settings > Secrets and variables > Actions.")
    hoy = dt.datetime.now(dt.timezone(dt.timedelta(hours=-6))).date()
    desde = hoy - dt.timedelta(days=DIAS)
    req = urllib.request.Request(
        f"{BASE}/series/SF43718/datos/{desde}/{hoy}",
        headers={"Bmx-Token": token, "Accept": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        nuevos = interpreta(json.load(r))
    if len(nuevos) < 2:
        sys.exit("Banxico no devolvió datos; se conserva el archivo anterior.")
    todo = dict(json.loads(ARCHIVO.read_text())) | nuevos
    filas = sorted((f, v) for f, v in todo.items() if f >= str(desde))
    ARCHIVO.write_text(json.dumps(filas, separators=(",", ":")))
    print("Último FIX:", *filas[-1])


if __name__ == "__main__":
    main()
