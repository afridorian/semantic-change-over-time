import argparse
import subprocess
import sys
from pathlib import Path

parser = argparse.ArgumentParser(description="Run project notebooks.")
parser.add_argument("--task", nargs="+", required=True)
args = parser.parse_args()

src_folder = Path(__file__).resolve().parent
results_folder = src_folder.parent / "outputs/executed_notebooks"
results_folder.mkdir(parents=True, exist_ok=True)

for task in args.task:
    notebook = src_folder / f"{task}.ipynb"

    if not notebook.is_file():
        parser.error(f"Couldn't find {notebook.name}")

    print(f"Running {notebook.name}...", flush=True)

    subprocess.run(
        [
            sys.executable, "-m", "jupyter", "nbconvert",
            "--execute", "--to", "notebook",
            "--ExecutePreprocessor.timeout=-1",
            "--output-dir", str(results_folder),
            str(notebook),
        ],
        cwd=src_folder,
        check=True,
    )

print("Done.")