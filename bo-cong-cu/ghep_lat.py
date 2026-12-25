"""Ghép các lát chụp màn hình thành một ảnh: python3 ghep_lat.py <rộng> <cao> <ảnh ra> <lát 0> [<lát 1> ...]

Trong mỗi lát, ảnh bắt đầu ở điểm (20, 20). Lát sau thấp hơn lát trước 640 px.
"""
import sys

from PIL import Image

rong, cao = int(sys.argv[1]), int(sys.argv[2])
goc = Image.new("RGB", (rong, cao))
for k, lat in enumerate(sys.argv[4:]):
    phan = min(cao - 640 * k, 640 if k < len(sys.argv) - 5 else 760)
    goc.paste(Image.open(lat).convert("RGB").crop((20, 20, 20 + rong, 20 + phan)), (0, 640 * k))
goc.save(sys.argv[3], quality=95)
print(sys.argv[3], goc.size)
