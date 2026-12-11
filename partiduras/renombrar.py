import re
from pathlib import Path

carpeta = Path(".")


def extraer_numero(archivo: Path) -> int:
    m = re.search(r"(\d+)", archivo.stem)
    return int(m.group(1)) if m else -1


def main() -> None:
    archivos = [f for f in carpeta.glob("*.pdf") if extraer_numero(f) != -1]
    archivos.sort(key=extraer_numero)

    if not archivos:
        print("No se encontraron archivos PDF con números en esta carpeta.")
        return

    # Paso 1: renombrar a temporales para evitar choques de nombres
    temporales = []
    for i, f in enumerate(archivos, start=1):
        tmp = f.with_name(f"__tmp_{i:04d}.pdf")
        f.rename(tmp)
        temporales.append((i, tmp))

    # Paso 2: renombrar correlativamente (himno_001.pdf, himno_002.pdf, ...)
    for i, tmp in temporales:
        nuevo = tmp.with_name(f"himno_{i:03d}.pdf")
        tmp.rename(nuevo)

    print(f"Listo: {len(temporales)} archivos renumerados del 001 al {len(temporales):03d}.")


if __name__ == "__main__":
    main()
