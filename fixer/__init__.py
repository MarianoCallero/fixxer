from .main import process_proyect, copy_proyect, format_proyect

import argparse
import shutil
import sys
import os

def main():
    parser = argparse.ArgumentParser(
        prog="fixer",
        description="Fixer tool: optionally copy and fix a workspace directory.",
    )

    # Workspace argument (positional, optional, defaults to current dir)
    parser.add_argument(
        "workspace",
        nargs="?",
        default=os.getcwd(),
        help="Directorio del proyecto a fixear (por defecto: el directorio actual)."
    )

    # --copy/-c option
    parser.add_argument(
        "-c", "--copy",
        metavar="DEST_DIR",
        help="Copia el workspace al directorio destino (DEST_DIR)."
    )

    # --force/-f option
    parser.add_argument(
        "-f", "--force",
        action="store_true",
        help="Si el directorio destino existe, lo sobrescribe (elimina y copia)."
    )

    # --format/-f option
    parser.add_argument(
        "--format",
        action="store_true",
        help="Formatea todo el proyecto pero no agrega logs"
    )

    args = parser.parse_args()

    # Validations
    if args.workspace == os.getcwd() and args.copy:
        print("No se puede hacer copy del directorio actual (workspace default). Especifique un workspace diferente.")
        sys.exit(1)

    if args.copy:
        if args.force:
            shutil.rmtree(args.copy, ignore_errors=True)
        elif os.path.exists(args.copy):
            print(f"El directorio de destino {args.copy} ya existe.")
            return

        copy_proyect(args.workspace, args.copy)
        args.workspace = args.copy

    if args.format:
        format_proyect(args.workspace)
    else:
        process_proyect(args.workspace)
    
    print(f"Proyecto completado en {args.workspace}")
