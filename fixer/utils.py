from pathlib import Path

import urllib.request
import sys
import os

def get_absolute_path(res_path):
    if res_path.startswith("res://"):
        exe_path = Path(sys.executable).parent if getattr(sys, 'frozen', False) else Path(__file__).parent.absolute()
        return str(exe_path) + "/resources" + res_path[5:]
    return os.path.abspath(res_path)

def download_if_not_exists(url, dest_file):
    if not os.path.exists(dest_file):
        print(f"Descargando {url}...")
        urllib.request.urlretrieve(url, dest_file)
        print(f"Descargado y guardado en {dest_file}.")
        
def get_java_executable():
    """
    Obtiene la ruta completa al ejecutable de Java usando JAVA_HOME
    """
    java_home = os.environ.get('JAVA_HOME')
    
    if not java_home:
        print("❌ JAVA_HOME no está configurado")
        print("💡 Configura JAVA_HOME apuntando a tu instalación de Java")
        return None
    
    # Construir ruta al ejecutable java
    java_exe = os.path.join(java_home, 'bin', 'java.exe')
    
    # En sistemas Unix/Linux sería solo 'java'
    if not os.path.exists(java_exe):
        java_exe = os.path.join(java_home, 'bin', 'java')
    
    if not os.path.exists(java_exe):
        print(f"❌ No se encontró el ejecutable de Java en: {java_exe}")
        return None
    
    return java_exe

def get_project_package_by_path(path):
    """
    Obtiene la ruta raíz del proyecto buscando hacia arriba desde el archivo fuente
    y devuelve el nombre del paquete de Java correspondiente.
    """
    current_path = Path(path).resolve()

    print(path)

    if not (current_path / "pom.xml").exists():
        raise FileNotFoundError(f"❌ No se encontró la raíz del proyecto para: {path}")
    
    return current_path

def xdir(obj):
    """
        Extended version of dir function

        Example:
            class module.ClassName(BaseClass):
                property_name
                property2_name
                ...
                def method_name():
                def method2_name():
                ...
    """
    canonical_name = obj.__class__.__module__ + "." + obj.__class__.__qualname__
    extends = [base.__qualname__ for base in obj.__class__.__bases__]

    props = []
    methods = []

    for name in dir(obj):
        if not name.startswith("__") and callable(getattr(obj, name)):
            methods.append(name)

    print(f"value = {obj}")
    print(f"class {canonical_name}({','.join(extends)}):")

    print(f"    props: {','.join(props)}")

    print(f"    defs: {','.join(methods)}")

    print()
