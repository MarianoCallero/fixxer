from .utils import get_absolute_path
from .format import format_java_file
from .modifier import modify_java_with_antlr

import shutil
import glob
import re
import os

def process_java_code(java_code, file_name):
    java_code, modified = modify_java_with_antlr(java_code, current_file=file_name)

    return java_code, modified

def process_java_file(file_path):
    with open(file_path, "r") as f:
        java_code = f.read()

    try:
        new_code, modified = process_java_code(java_code, file_name=file_path)
    except Exception as e:
        print(f"Error {file_path}: {e}")
        return

    if modified:
        with open(file_path, "w") as f:
            f.write(new_code)
        
        format_java_file(file_path)

def copy_file(src, dest):
    src_path = get_absolute_path(src)
    dest_path = os.path.abspath(dest)

    if not os.path.exists(src_path):
        print(f"El archivo de origen {src_path} no existe.")
        return

    os.makedirs(os.path.dirname(dest_path), exist_ok=True)

    shutil.copyfileobj(open(src_path, "rb"), open(dest_path, "wb"))

def copy_proyect(src, dest):
    dir = os.path.dirname(os.path.abspath(dest))

    dest = os.path.join(dir, os.path.basename(dest))

    if not os.path.exists(dest):
        shutil.copytree(src, dest)
    else:
        print(f"El directorio de destino {dest} ya existe.")

def format_proyect(path):
    java_files = glob.glob(path + "/**/*.java", recursive=True)

    for java_file in java_files:
        format_java_file(java_file)

def process_proyect(path, copy=False):
    java_files = glob.glob(path + "/**/*.java", recursive=True)

    for java_file in java_files:
        process_java_file(java_file)

    copy_file("res://buildspec.yml", path + "/buildspec.yml")
