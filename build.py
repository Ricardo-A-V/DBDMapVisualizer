import os
import sys
import shutil
import subprocess

def compile_and_clean():
    exe_name = "DBDMapVisualizer.exe"
    
    print("[1/3] Compilando el ejecutable con PyInstaller...")
    try:
        # Llama a PyInstaller como un módulo del Python actual para evadir el WinError 2
        subprocess.run(
            [sys.executable, "-m", "PyInstaller", "--noconsole", "--onefile", "--name", "DBDMapVisualizer", "main.py"], 
            check=True
        )
    except subprocess.CalledProcessError:
        print("ERROR: La compilación falló.")
        return

    print("[2/3] Moviendo el ejecutable al directorio raíz...")
    # Elimina el ejecutable viejo en la raíz si existe para evitar conflictos
    if os.path.exists(exe_name):
        os.remove(exe_name)
    
    # Extrae el nuevo ejecutable de la carpeta dist/
    dist_exe_path = os.path.join("dist", exe_name)
    if os.path.exists(dist_exe_path):
        shutil.move(dist_exe_path, ".")

    print("[3/3] Eliminando basura de compilación...")
    # Destruye las carpetas y archivos residuales
    garbage_dirs = ["build", "dist"]
    for d in garbage_dirs:
        if os.path.exists(d):
            shutil.rmtree(d)
            
    spec_file = "DBDMapVisualizer.spec"
    if os.path.exists(spec_file):
        os.remove(spec_file)
        
    print(f"\n¡Éxito! Tu programa '{exe_name}' está listo en la raíz y el directorio está limpio.")

if __name__ == "__main__":
    compile_and_clean()