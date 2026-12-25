# Bộ công cụ làm ebook A5

Chạy: `python3 bo-cong-cu/lam_sach.py <thư mục sách>`. Khoảng 3 giây là có `ra/sach.pdf`, `ra/sach-lat/` và `ra/xem-nhanh.png`.

Cần có: Python 3 với Pillow, Node với Playwright (Chromium), và `pdftoppm` (poppler).

## Thư mục sách

```
ten-sach/
  sach.md      bản thảo
  anh/         be-bu.png, om-con.jpg, logo.png (tên bắt đầu bằng "logo" là logo ở bìa)
  ra/          kết quả, tạo lại mỗi lần chạy
```

## Cú pháp sach.md

```
---
ten: Tên sách đầy đủ
bia: ~_Chăm sóc_ | ~DÒNG CHỮ TỐI | DÒNG CHỮ TRẮNG
mau: hong
anh-bia: ten-anh 45% 40%
anh-cuoi: ten-anh lat 50% 40%
cuoi: Câu kết | Một câu dặn | Tên nhóm<br>đường dẫn
khong-ngat: Tên riêng một | Tên riêng hai
---

# Phần 1 | Tên chương

![phai](ten-anh) lat 50% 35%

Đoạn văn, có **chữ đậm**.

## 1. Tiêu đề nhỏ

- Một ý
- Một ý

> Ghi chú chữ nhỏ

::: do Tên hộp

- Dấu hiệu cần chú ý

:::
```

- `bia`: các dòng ngăn bằng `|`. `~` đầu dòng là chữ tối, `_..._` là chữ viết tay.
- `mau`: hong, xanh-la, xanh-duong, cam, tim.
- Kiểu ảnh trong chương: `phai` (dưới tiêu đề, bên phải), `canh` (cột phải, cạnh chữ), `rong` (đầu trang thứ hai, chương phải dài hơn một trang).
- Sau tên ảnh: `lat` để lật ngang, `x% y%` là điểm cần giữ khi cắt ảnh.
- Hộp: `do`, `vang`, `xanh`, hoặc để `hong`.
- `khong-ngat`: tên riêng không được xuống dòng giữa chừng. Số kèm đơn vị đã tự giữ liền.

Công cụ tự chia trang, tự làm mục lục, và in dòng CẢNH BÁO khi thiếu ảnh, tiêu đề quá dài, trang quá trống hoặc PDF nặng hơn 7,5 MB.

## Giấy phép

page-flip 2.0.7 theo giấy phép MIT, xem `page-flip.LICENSE`. Font Be Vietnam Pro, Noto Serif và Great Vibes theo SIL Open Font License.
