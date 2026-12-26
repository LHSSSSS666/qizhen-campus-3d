"""在独立的 Blender 后台进程中，从源码重建校园模型。"""
import argparse
import os
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"


def find_blender():
    installed = shutil.which("blender")
    if installed:
        return installed
    if sys.platform == "win32":
        folder = Path(os.environ.get("ProgramFiles", r"C:\Program Files"))
        exe = folder / "Blender Foundation" / "Blender 5.3" / "blender.exe"
        if exe.is_file():
            return str(exe)
    if sys.platform == "darwin":
        exe = Path("/Applications/Blender.app/Contents/MacOS/Blender")
        if exe.is_file():
            return str(exe)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--blender", default=find_blender(), help="Blender 可执行文件路径")
    args = parser.parse_args()
    if not args.blender or not shutil.which(args.blender):
        parser.error("找不到 Blender，请用 --blender 指定可执行文件路径。")
    subprocess.run([sys.executable, str(SRC / "campus.py")], cwd=SRC, check=True)
    subprocess.run([args.blender, "--background", "--factory-startup",
                    "--python-exit-code", "1", "--python", str(SRC / "build_blend.py")],
                   cwd=SRC, check=True)
    print("重建完成", ROOT / "build")


if __name__ == "__main__":
    main()
