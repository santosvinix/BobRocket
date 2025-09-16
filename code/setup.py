from cx_Freeze import setup, Executable
import sys
import os

# Application with GUI on Windows (to avoid using the black CMD screen)
base = "Win32GUI" if sys.platform == "win32" else None

# Root route to project assets
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
asset_path = os.path.join(project_root, "asset")

# Build options
build_exe_options = {
    "packages": ["pygame"],
    "include_files": [
        (asset_path, "asset"),
        ("Const.py", "Const.py"),
        ("Game.py", "Game.py"),
        ("Menu.py", "Menu.py"),
        ("__init__.py", "__init__.py")
    ]
}

# Setup config
setup(
    name="BobRocket",
    version="1.0",
    description="Jogo estilo Flappy Bird com Bob, o pinguim explorador, no espaço",
    options={"build_exe": build_exe_options},
    executables=[
        Executable(
            script="main.py",
            base=base,
            target_name="BobRocket.exe"
        )
    ]
)
