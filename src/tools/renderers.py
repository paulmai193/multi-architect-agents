import os

def write_md(path, content, overwrite=True):
    if os.path.exists(path) and not overwrite:
        return
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

def compose_section(*parts):
    return "

".join([p for p in parts if p and p.strip()])
