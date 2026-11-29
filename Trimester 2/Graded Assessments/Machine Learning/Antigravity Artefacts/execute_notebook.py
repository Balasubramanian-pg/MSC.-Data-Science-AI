import os
import sys
import json
import base64
import time
import nbformat
from nbclient import NotebookClient

notebook_path = "Machine Learning Final Submissions.ipynb"
print(f"Loading notebook: {notebook_path}")
with open(notebook_path, "r", encoding="utf-8") as f:
    nb = nbformat.read(f, as_version=4)

# Clear error from cell 1 if present
if len(nb.cells) > 1 and nb.cells[1].cell_type == "code":
    nb.cells[1].outputs = []

print(f"Executing {len(nb.cells)} cells...")
start_time = time.time()

# Configure NotebookClient
client = NotebookClient(
    nb,
    timeout=1200,
    kernel_name="python3",
    allow_errors=False
)

try:
    client.execute()
    elapsed = time.time() - start_time
    print(f"Notebook executed successfully in {elapsed:.2f} seconds!")
except Exception as e:
    print(f"Error during execution: {e}")
    # Still write whatever executed so far
    with open("executed_partial.ipynb", "w", encoding="utf-8") as f:
        nbformat.write(nb, f)
    sys.exit(1)

# Write executed notebook back
with open(notebook_path, "w", encoding="utf-8") as f:
    nbformat.write(nb, f)
print(f"Saved executed notebook with outputs to: {notebook_path}")

# Extract all images
os.makedirs("extracted_figures", exist_ok=True)
image_counter = 0

for c_idx, cell in enumerate(nb.cells):
    if cell.cell_type == "code":
        for o_idx, out in enumerate(cell.get("outputs", [])):
            data = out.get("data", {})
            for mime, content in data.items():
                if "image" in mime:
                    image_counter += 1
                    ext = "png" if "png" in mime else "jpg"
                    filename = f"extracted_figures/fig_{image_counter:02d}_cell{c_idx}_{o_idx}.{ext}"
                    # Base64 decode
                    if isinstance(content, str):
                        img_bytes = base64.b64decode(content)
                    else:
                        img_bytes = content
                    with open(filename, "wb") as img_file:
                        img_file.write(img_bytes)
                    print(f"Extracted Image {image_counter}: {filename} ({len(img_bytes)} bytes)")

print(f"Total images extracted: {image_counter}")
