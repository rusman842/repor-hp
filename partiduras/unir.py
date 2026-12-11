import sys
from io import BytesIO
from pathlib import Path
from pypdf import PdfReader, PdfWriter


def main() -> None:
    if len(sys.argv) < 3:
        print("Uso: python unir.py 12 13 [14 ...]")
        sys.exit(1)

    numeros = [int(n) for n in sys.argv[1:]]
    archivos = [Path(f"himno_{n:03d}.pdf") for n in numeros]

    for a in archivos:
        if not a.exists():
            print(f"No existe: {a}")
            sys.exit(1)

    writer = PdfWriter()
    for a in archivos:
        reader = PdfReader(BytesIO(a.read_bytes()))
        writer.append(reader)

    tmp = Path("__tmp_unido.pdf")
    with open(tmp, "wb") as f:
        writer.write(f)
    writer.close()

    # Reemplaza el primero con el PDF unido
    try:
        tmp.replace(archivos[0])
    except PermissionError:
        tmp.unlink(missing_ok=True)
        print(
            f"Error: no se pudo reemplazar '{archivos[0].name}' porque está abierto en otro programa "
            "(visor de PDF, navegador o panel de vista previa de Windows). Ciérralo e inténtalo de nuevo."
        )
        sys.exit(1)

    # Mueve los sobrantes a una carpeta de respaldo por seguridad
    respaldo = Path("_respaldo_unidos")
    respaldo.mkdir(exist_ok=True)
    for a in archivos[1:]:
        a.replace(respaldo / a.name)

    print(f"Unido en {archivos[0].name}. Sobrantes movidos a {respaldo}/")


if __name__ == "__main__":
    main()
