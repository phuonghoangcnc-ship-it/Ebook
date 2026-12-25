"""Làm một ebook A5 từ thư mục sách: python3 lam_sach.py <thư mục sách>

Thư mục sách cần có sach.md và anh/. Kết quả ghi vào <thư mục sách>/ra/:
  sach.pdf, sach-lat/ (index.html, page-flip.js, trang/), xem-nhanh.png
Cú pháp sach.md: xem HUONG-DAN.md.
"""
import html
import json
import math
import re
import shutil
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageOps

GOC = Path(__file__).resolve().parent
MAU = {  # chính, nhạt, đậm (chữ), nền bìa, chữ tối trên bìa
    "hong": ("#EB61AE", "#FB9ADA", "#B8127F", "#FFF3FA", "#3A1230"),
    "xanh-la": ("#3FA37A", "#A5DCC2", "#1C6B4C", "#F1FAF5", "#0F3325"),
    "xanh-duong": ("#3F8FD2", "#A6D0F2", "#1A5F9C", "#F1F8FE", "#0E2C48"),
    "cam": ("#F08A4B", "#FBC49F", "#A84A12", "#FFF6EF", "#47200A"),
    "tim": ("#8B62C6", "#CDB4EC", "#5E3599", "#F8F4FD", "#2C1650"),
}
KHUNG = {  # kiểu đặt ảnh: rộng, cao (mm)
    "bia": (114, 104), "rong": (108, 62), "phai": (74, 46), "canh": (46, 66), "cuoi": (52, 62),
}
GIOI_HAN_DRIVE = 7.5e6


def doc(p):
    """Tách phần khai báo đầu file và các chương."""
    dau, than = re.match(r"---\n(.*?)\n---\n(.*)", p.read_text(encoding="utf-8"), re.S).groups()
    cai = {}
    for d in dau.splitlines():
        if ":" in d:
            k, v = d.split(":", 1)
            cai[k.strip()] = v.strip()
    chuong = []
    for khoi in re.split(r"^# ", than, flags=re.M)[1:]:
        ten, _, noi = khoi.partition("\n")
        nhan, co, tieu_de = ten.partition("|")
        chuong.append({"nhan": nhan.strip() if co else "", "ten": (tieu_de if co else nhan).strip(), "noi": noi})
    return cai, chuong


def chu(s, lien):
    """Chữ trong dòng: **đậm**, <br>, và các cụm không được ngắt dòng."""
    s = html.escape(s, quote=False).replace("&lt;br&gt;", "<br>")
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"(\d+(?:[,.]\d+)?(?: đến \d+(?:[,.]\d+)?)?) (nm|ml|g|kg|cm|mm|giờ|ngày|tuần|tháng|tuổi|phút|%)(?!\w)", r'<span class="nw">\1 \2</span>', s)
    for c in lien:
        s = s.replace(html.escape(c, quote=False), f'<span class="nw">{html.escape(c, quote=False)}</span>')
    return s


def khoi_html(noi, lien):
    """Đổi nội dung chương thành danh sách khối HTML và danh sách ảnh."""
    ra, anh, ds, hop = [], [], [], None

    def xa():
        if ds:
            (hop if hop is not None else ra).append("<ul>" + "".join(f"<li>{x}</li>" for x in ds) + "</ul>")
            ds.clear()

    for d in noi.splitlines():
        d = d.strip()
        if m := re.match(r"!\[(\w+)\]\(([^)]+)\)\s*(.*)", d):
            anh.append((m[1], m[2], m[3]))
        elif d.startswith("- "):
            ds.append(chu(d[2:], lien))
        elif d:
            xa()
            if d.startswith(":::"):
                if hop is None:
                    mau, _, ten = d[3:].strip().partition(" ")
                    hop = [f'<div class="k">{chu(ten, lien)}</div>']
                    kieu = {"do": "r", "vang": "y", "xanh": "g"}.get(mau, "")
                else:
                    ra.append(f'<div class="box {kieu}">{"".join(hop)}</div>')
                    hop = None
                continue
            if d.startswith("## "):
                k = f"<h2>{chu(d[3:], lien)}</h2>"
            elif d.startswith("> "):
                k = f'<p class="nho">{chu(d[2:], lien)}</p>'
            else:
                k = f"<p>{chu(d, lien)}</p>"
            (hop if hop is not None else ra).append(k)
        else:
            xa()
    xa()
    if hop is not None:
        raise SystemExit("Lỗi: có hộp ::: chưa đóng")
    return ra, anh


def giot(i):
    """Hình giọt trong ô 1×1, mỗi i một dáng."""
    diem = []
    for k in range(120):
        t = k * math.pi / 60
        r = .93 + .045 * math.sin(3 * t + 1.7 * i) + .025 * math.cos(2 * t + i)
        c, s = math.cos(t), math.sin(t)
        diem.append(f"{.5 + .5 * r * math.copysign(abs(c) ** .74, c):.4f} {.5 + .5 * r * math.copysign(abs(s) ** .74, s):.4f}")
    return "M" + "L".join(diem) + "Z"


class Anh:
    def __init__(self, sach, tam):
        self.sach, self.tam, self.n, self.thieu = sach, tam, 0, []

    def the(self, kieu, ten, tuy_chon="", css=""):
        """Thẻ ảnh cắt hình giọt. tuy_chon: 'lat' lật ngang, 'x% y%' là tâm cắt."""
        rong, cao = KHUNG[kieu]
        self.n += 1
        nguon = next((f for f in sorted((self.sach / "anh").glob(ten + ".*"))), None)
        vi_tri = f"{css};width:{rong}mm;height:{cao}mm;clip-path:url(#g{self.n % 4})"
        if not nguon:
            self.thieu.append(ten)
            return f'<div class="ph trong" style="{vi_tri}">{html.escape(ten)}</div>'
        tam = re.search(r"(\d+)% (\d+)%", tuy_chon)
        tx, ty = (int(tam[1]) / 100, int(tam[2]) / 100) if tam else (.5, .5)
        a = ImageOps.exif_transpose(Image.open(nguon)).convert("RGB")
        px = tuple(round(v / 25.4 * 300) for v in (rong, cao))
        nho = min(1, a.width / px[0], a.height / px[1])
        a = ImageOps.fit(a, (round(px[0] * nho), round(px[1] * nho)), Image.LANCZOS, centering=(tx, ty))
        if "lat" in tuy_chon.split():
            a = ImageOps.mirror(a)
        ra = self.tam / f"{self.n}.jpg"
        a.save(ra, quality=90)
        return f'<img class="ph" src="{ra.name}" style="{vi_tri}">'


def main(sach):
    sach = Path(sach).resolve()
    cai, chuong = doc(sach / "sach.md")
    ra, tam = sach / "ra", sach / "ra" / "tam"
    shutil.rmtree(ra, ignore_errors=True)
    tam.mkdir(parents=True)
    anh = Anh(sach, tam)
    lien = [x.strip() for x in cai.get("khong-ngat", "").split("|") if x.strip()]
    mau = MAU[cai.get("mau", "hong")]
    logo = next(iter(sorted((sach / "anh").glob("logo*"))), None)
    if logo:
        shutil.copy(logo, tam / logo.name)
    the_logo = f'<div class="logo"><img src="{logo.name}"></div>' if logo else ""

    bia = ""
    for d in cai["bia"].split("|"):
        d = d.strip()
        toi = d.startswith("~")
        d = re.sub(r"_(.+?)_", r'<span class="sc">\1</span>', html.escape(d.lstrip("~").strip(), quote=False))
        bia += f'<div class="{"toi" if toi else ""}">{d}</div>'
    noi_dung = []
    for c in chuong:
        khoi, ds_anh = khoi_html(c["noi"], lien)
        o = {"nhan": chu(c["nhan"], lien), "ten": chu(c["ten"], lien), "khoi": khoi, "anh": {}}
        for kieu, ten, tc in ds_anh:
            css = {"phai": "right:8mm;top:37mm", "rong": "left:20mm;top:14mm", "canh": "right:8mm;top:74mm"}[kieu]
            o["anh"][kieu] = anh.the(kieu, ten, tc, css)
        noi_dung.append(o)
    ten_bia, _, tc_bia = cai.get("anh-bia", "bia").partition(" ")
    ten_cuoi, _, tc_cuoi = cai.get("anh-cuoi", "cuoi").partition(" ")
    du_lieu = {
        "chuong": noi_dung, "bia": bia, "logo": the_logo, "mau": mau[:2], "nen": mau[3],
        "anhBia": anh.the("bia", ten_bia, tc_bia, "left:17mm;top:14mm"),
        "anhCuoi": anh.the("cuoi", ten_cuoi, tc_cuoi, "left:48mm;top:13mm"),
        "cuoi": [chu(x.strip(), lien) for x in cai.get("cuoi", "").split("|")],
        "anhRong": KHUNG["rong"][1], "anhPhai": KHUNG["phai"][1],
    }
    giot_svg = "".join(f'<clipPath id="g{i}" clipPathUnits="objectBoundingBox"><path d="{giot(i)}"/></clipPath>' for i in range(4))
    css = (GOC / "sach.css").read_text(encoding="utf-8")
    font = "".join(
        f"@font-face{{font-family:'{ho}';font-weight:{w};src:url({(GOC / 'font' / f'{f}-{s}-{w}-normal.woff2').as_uri()});unicode-range:{u}}}"
        for s, u in {
            "latin": "U+0000-00FF,U+0131,U+0152-0153,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2212",
            "latin-ext": "U+0100-02BA,U+1E00-1E9F,U+1EF2-1EFF,U+20A0-20AB",
            "vietnamese": "U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+0329,U+1EA0-1EF9,U+20AB",
        }.items()
        for ho, f, w in [("GV", "great-vibes", 400), ("NS", "noto-serif", 700)] + [("BVP", "be-vietnam-pro", w) for w in (400, 500, 600, 700)])
    bien = ":root{--p:%s;--pl:%s;--t:%s;--nen:%s;--toi:%s}" % mau
    trang = (f'<!doctype html><html lang="vi"><meta charset="utf-8"><title>{html.escape(cai["ten"])}</title>'
             f'<style>{font}{bien}{css}</style><body><svg width="0" height="0" style="position:absolute">{giot_svg}</svg>'
             f'<script>const D={json.dumps(du_lieu, ensure_ascii=False).replace("</", "<\\/")}</script>'
             f'<script src="{(GOC / "chia_trang.js").as_uri()}"></script></body></html>')
    (tam / "sach.html").write_text(trang, encoding="utf-8")
    kq = json.loads(subprocess.run(["node", str(GOC / "in_pdf.js"), str(tam / "sach.html"), str(ra / "sach.pdf")],
                                   check=True, capture_output=True, text=True).stdout)

    lat = ra / "sach-lat"
    (lat / "trang").mkdir(parents=True)
    subprocess.run(["pdftoppm", "-r", "200", "-jpeg", "-jpegopt", "quality=86", str(ra / "sach.pdf"), str(tam / "t")], check=True)
    anh_trang = sorted(tam.glob("t-*.jpg"))
    for i, f in enumerate(anh_trang, 1):
        shutil.move(f, lat / "trang" / f"t-{i:02d}.jpg")
    shutil.copy(GOC / "page-flip.js", lat)
    mo_ta = json.dumps({"tong": len(anh_trang), "phan": kq["phan"]}, ensure_ascii=False)
    (lat / "index.html").write_text(
        (GOC / "sach-lat.html").read_text(encoding="utf-8").replace("@TEN@", html.escape(cai["ten"]))
        .replace("@DU_LIEU@", mo_ta.replace("</", "<\\/")).replace("@P@", mau[0]).replace("@T@", mau[2]).replace("@NEN@", mau[3]).replace("@TOI@", mau[4]),
        encoding="utf-8")

    cot, w = 6, 300
    h = round(w * 210 / 148)
    tam_nhin = Image.new("RGB", (cot * (w + 8), math.ceil(len(anh_trang) / cot) * (h + 8)), "#888")
    for i in range(len(anh_trang)):
        tam_nhin.paste(Image.open(lat / "trang" / f"t-{i + 1:02d}.jpg").resize((w, h)), (i % cot * (w + 8), i // cot * (h + 8)))
    tam_nhin.save(ra / "xem-nhanh.png")
    shutil.rmtree(tam)

    nang = (ra / "sach.pdf").stat().st_size
    print(f"{len(anh_trang)} trang, PDF {nang / 1e6:.1f} MB, xem {ra / 'xem-nhanh.png'}")
    for x in anh.thieu:
        print("CẢNH BÁO thiếu ảnh:", x)
    for x in kq["loi"]:
        print("CẢNH BÁO", x)
    if nang > GIOI_HAN_DRIVE:
        print("CẢNH BÁO PDF nặng hơn 7,5 MB, kết nối Drive sẽ từ chối")


if __name__ == "__main__":
    main(sys.argv[1])
