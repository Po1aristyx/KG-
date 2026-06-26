import os
import glob

base_dir = r"d:\Polaris\Documents\work4"

print("--- Searching for .npy files ---")
npy_files = glob.glob(os.path.join(base_dir, "**/*.npy"), recursive=True)
for f in npy_files:
    print(os.path.relpath(f, base_dir))

print("\n--- Searching for .json files (excluding node_modules or gemini internal) ---")
json_files = glob.glob(os.path.join(base_dir, "**/*.json"), recursive=True)
for f in json_files:
    if ".gemini" not in f and "node_modules" not in f:
        print(os.path.relpath(f, base_dir))

print("\n--- Searching for .csv files in graph construction folders ---")
csv_files = glob.glob(os.path.join(base_dir, "**/图谱构建/**/*.csv"), recursive=True)
for f in csv_files:
    print(os.path.relpath(f, base_dir))
