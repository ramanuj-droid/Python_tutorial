source = "dummy.bin"      # or "logo.png"
destination = "copy_dummy.bin"

with open(source, "rb") as src:
    with open(destination, "wb") as dst:
        for chunk in iter(lambda: src.read(1024), b""):
            dst.write(chunk)

print(f"Copied '{source}' to '{destination}' successfully!")

"""

| Mode  | Action              | Example                   |
| ----- | ------------------- | ------------------------- |
| `rb`  | Read binary         | `open('file.png', 'rb')`  |
| `wb`  | Write binary        | `open('new.png', 'wb')`   |
| `ab`  | Append binary       | `open('log.bin', 'ab')`   |
| `rb+` | Read + Write binary | `open('data.bin', 'rb+')` |

"""
