import os

for root, dirs, files in os.walk("Lessons_Code"):
    for f in files:
        if f.endswith(".py"):
            path = os.path.join(root, f)
            with open(path, "r", encoding="utf-8") as src:
                content = src.read()
            if "sys.stdout.reconfigure" not in content:
                header = "# -*- coding: utf-8 -*-\nimport sys\ntry:\n    sys.stdout.reconfigure(encoding='utf-8')\nexcept Exception:\n    pass\n\n"
                with open(path, "w", encoding="utf-8") as out:
                    out.write(header + content)
                print("Updated UTF-8 support:", path)

print("All Python files updated for Windows console UTF-8 support!")
