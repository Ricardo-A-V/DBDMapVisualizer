import os
import sys
import shutil
import subprocess

def compile_and_clean():
    exe_name = "DBDMapVisualizer.exe"
    icon_file = "icon.ico"
    
    # Abort early if the icon file is missing to prevent a mid-build failure
    if not os.path.exists(icon_file):
        print(f"ERROR: Icon file '{icon_file}' not found in the root directory.")
        return

    print("[1/3] Compiling executable with PyInstaller...")
    try:
        # Bundle icon.ico both as the executable icon and as internal data for Tkinter
        subprocess.run(
            [
                sys.executable, "-m", "PyInstaller", 
                "--noconsole", 
                "--onefile", 
                f"--icon={icon_file}",
                f"--add-data={icon_file};.",
                "--name", "DBDMapVisualizer", 
                "main.py"
            ], 
            check=True
        )
    except subprocess.CalledProcessError:
        print("ERROR: Compilation failed.")
        return

    print("[2/3] Moving executable to root directory...")
    if os.path.exists(exe_name):
        os.remove(exe_name)
    
    dist_exe_path = os.path.join("dist", exe_name)
    if os.path.exists(dist_exe_path):
        shutil.move(dist_exe_path, ".")

    print("[3/3] Cleaning up build artifacts...")
    garbage_dirs = ["build", "dist"]
    for d in garbage_dirs:
        if os.path.exists(d):
            shutil.rmtree(d)
            
    spec_file = "DBDMapVisualizer.spec"
    if os.path.exists(spec_file):
        os.remove(spec_file)
        
    print(f"\nSuccess! '{exe_name}' is ready in the root directory.")

if __name__ == "__main__":
    compile_and_clean()