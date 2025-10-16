from .utils import download_if_not_exists, get_java_executable, get_absolute_path
import subprocess
import os

def _download_google_java_format():
    """
    Descarga Google Java Format si no existe
    """
    download_if_not_exists(
        "https://github.com/google/google-java-format/releases/download/v1.28.0/google-java-format-1.28.0-all-deps.jar", 
        get_absolute_path("res://google-java-format.jar") 
    )

def format_java_file(file_path):
    """
    Formatea Java usando Google Java Format (4 espacios, estilo estándar)
    """
    try:
        _download_google_java_format()
        
        cmd = [
            get_java_executable(),
            "-jar", get_absolute_path("res://google-java-format.jar"),
            "--replace",  # Reemplaza el archivo in-place
            "--aosp",     # Android Open Source Project style (4 espacios)
            file_path
        ]
        
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            return True
        else:
            print(f"❌ Error: {result.stderr}")
            return False
            
    except Exception as e:
        print(f"❌ Excepción: {e}")
        return False
