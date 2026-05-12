file_path = "temp_script_0.js"
with open(file_path, "r", encoding="utf-8") as f:
    lines = f.readlines()

for i in range(0, 15):
    print(f"{i+1}: {lines[i].strip()}")
