from pathlib import Path

src = Path(__file__).with_name("image.jpg")
data = src.read_bytes()
# The gate accepts a whole PNG or JPEG at most 1 MiB; this entry is a
# 1024x1024 JPEG, so fail loudly rather than emit an invalid image.
if not data.startswith(b"\xff\xd8") or len(data) > 1_048_576:
    raise SystemExit("image.jpg is not a JPEG within the 1 MiB limit")
dst = Path("/output/entry.png")
dst.parent.mkdir(parents=True, exist_ok=True)
dst.write_bytes(data)
print(f"wrote {dst} ({dst.stat().st_size} bytes)")
