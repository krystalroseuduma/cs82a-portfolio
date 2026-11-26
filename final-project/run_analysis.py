from pathlib import Path
import nbformat
from nbclient import NotebookClient

root = Path(__file__).resolve().parent
path = root / "exclusivity_pricing.ipynb"
notebook = nbformat.read(path, as_version=4)
NotebookClient(notebook, timeout=180, kernel_name="python3",
               resources={"metadata": {"path": str(root)}}).execute()
nbformat.write(notebook, path)
print("Notebook executed; figures, tables, and cleaned data refreshed.")
