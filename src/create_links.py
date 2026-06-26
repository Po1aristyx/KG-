import os

base_dir = r"d:\Polaris\Documents\work4"
src_kg = os.path.join(base_dir, "DementiaHKG", "DementiaHKG", "kg.csv")

dest_folders = [
    os.path.join(base_dir, "DementiaHKG", "DementiaHKG", "图谱构建", "ADNI"),
    os.path.join(base_dir, "DementiaHKG", "DementiaHKG", "图谱构建", "AIBL"),
    os.path.join(base_dir, "DementiaHKG", "DementiaHKG", "图谱构建", "NACC"),
    os.path.join(base_dir, "DementiaHKG", "DementiaHKG", "图谱构建", "PPMI")
]

if not os.path.exists(src_kg):
    print(f"Error: Source kg.csv not found at {src_kg}")
else:
    for folder in dest_folders:
        os.makedirs(folder, exist_ok=True)
        dest_kg = os.path.join(folder, "kg.csv")
        if not os.path.exists(dest_kg):
            try:
                os.link(src_kg, dest_kg)
                print(f"Successfully hardlinked to {dest_kg}")
            except Exception as e:
                print(f"Error linking to {dest_kg}: {e}")
        else:
            print(f"Already exists: {dest_kg}")
