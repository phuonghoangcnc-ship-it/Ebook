"""Ghép ảnh ChatGPT từ các lát chụp màn hình, cắt theo hình giọt của ảnh cũ, ghi đè anh/<tên>.png.

Cách chạy: python3 ghep_anh.py <thư mục lát> <thư mục ảnh cũ>
Mỗi lát tên <tên>-<k>.jpg, ảnh bắt đầu ở (20, 20), mỗi lát cách nhau 640 px.
"""
import math
import sys
from pathlib import Path
from PIL import Image, ImageDraw

LAT, CU = Path(sys.argv[1]), Path(sys.argv[2])
# tên: (rộng, cao, tâm ngang, tâm dọc, độ rộng khung cắt so với ảnh)
ANH = {
    "be-bu": (1254, 1254, .47, .42, 1.0),
    "da-ke-da": (1440, 960, .5, .40, 1.0),
    "om-con": (1440, 960, .5, .43, 1.0),
    "me-va-be": (1440, 960, .46, .5, .88),
    "chieu-den": (1024, 1536, .5, .5, 1.0),
    "be-ngu": (1024, 1536, .5, .5, 1.0),
}
# Ảnh cần khung cao hơn khung cũ để không cắt mất mặt mẹ: kéo giãn hình giọt tới tỉ lệ này.
TI_LE = {"da-ke-da": 1.9}


def giot_tron(w, h):
    """Hình giọt đầy đặn, dùng cho ảnh bé nằm dang tay."""
    m = Image.new("L", (w * 2, h * 2))
    diem = []
    for i in range(720):
        t = math.radians(i / 2)
        r = .955 + .03 * math.sin(3 * t + .6) + .015 * math.cos(2 * t)
        x = math.copysign(abs(math.cos(t)) ** .72, math.cos(t))
        y = math.copysign(abs(math.sin(t)) ** .72, math.sin(t))
        diem.append((w * (1 + r * x), h * (1 + r * y)))
    ImageDraw.Draw(m).polygon(diem, fill=255)
    return m.resize((w, h), Image.LANCZOS)


for ten, (w, h, cx, cy, ty_le) in ANH.items():
    goc = Image.new("RGB", (w, h))
    for k in range((h + 639) // 640):
        cao = min(640, h - 640 * k)
        lat = Image.open(LAT / f"{ten}-{k}.jpg").convert("RGB")
        goc.paste(lat.crop((20, 20, 20 + w, 20 + cao)), (0, 640 * k))
    goc.save(LAT / f"{ten}-goc.png")
    mat_na = Image.open(CU / f"{ten}.png").getchannel("A")
    if ten == "be-ngu":
        mat_na = giot_tron(1000, 1440)
    if ten in TI_LE:
        mat_na = mat_na.resize((1440, round(1440 / TI_LE[ten])), Image.LANCZOS)
    ti = mat_na.width / mat_na.height
    cw = min(w * ty_le, h * ti)
    ch = cw / ti
    x = min(max(cx * w - cw / 2, 0), w - cw)
    y = min(max(cy * h - ch / 2, 0), h - ch)
    khung = tuple(round(v) for v in (x, y, x + cw, y + ch))
    anh = goc.crop(khung)
    anh.putalpha(mat_na.resize(anh.size, Image.LANCZOS))
    anh.save(f"anh/{ten}.png")
    print(ten, goc.size, khung)
