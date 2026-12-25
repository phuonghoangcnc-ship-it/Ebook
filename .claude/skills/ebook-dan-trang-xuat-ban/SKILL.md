---
name: ebook-dan-trang-xuat-ban
description: Dàn trang ebook A5 từ sach.md bằng một lệnh, ra PDF và sách lật, kiểm tra rồi tải lên Drive và gửi hai link. Dùng khi cần xuất, sửa mẫu hoặc cập nhật ebook, sách lật.
---

# Dàn trang và xuất bản ebook

`bo-cong-cu/` nằm trong repo này. Không có repo thì chép từ `/mnt/project-files/bo-cong-cu-ebook/bo-cong-cu/`.

## Dàn trang

1. Chép logo mặc định vào `anh/` với tên bắt đầu bằng `logo`.
2. Chạy `python3 bo-cong-cu/lam_sach.py <thư mục sách>`. Mất vài giây.
3. Xử lý các dòng CẢNH BÁO:
   - Thiếu ảnh: kiểm tra tên file trong `anh/`.
   - Tiêu đề quá dài: rút tên chương.
   - Trang còn trống nhiều: gộp chương, hoặc thêm ảnh `canh` hay `rong`.
   - Khối dài hơn một trang: tách đoạn hoặc tách hộp.
4. Xem `ra/xem-nhanh.png` một lần. Soát: mặt người không bị cắt, người hướng vào giữa trang, chữ không đè ảnh, tên riêng không bị ngắt dòng, bìa đúng tên sách.
5. Mặt bị cắt thì đổi `x% y%`, sai hướng thì thêm `lat`, đều sửa trong `sach.md`. Chạy lại.

Muốn đổi mẫu cho mọi cuốn thì sửa `sach.css` hoặc `chia_trang.js`, rồi chạy lại một cuốn đã làm để chắc không lỗi.

## Đưa PDF lên Drive

1. Dùng công cụ tạo file của Google Drive: `contentMimeType` là `application/pdf`, `disableConversionToGoogleType` là true, `base64Content` dạng `sha256:<mã băm>:<đường dẫn tuyệt đối>`. File phải nằm dưới `/home/user`.
2. Kết nối chỉ nhận file tới khoảng 7,5 MB. PDF của bộ công cụ thường khoảng 1 MB.
3. Bản sửa thì tải file mới, không xóa bản cũ khi Hany chưa bảo.

## Sách lật

1. Đăng cả thư mục `ra/sach-lat/` thành một trang Artifact: `index.html`, `page-flip.js` và mọi ảnh trong `trang/`, giữ đúng đường dẫn.
2. Cuốn đã có link thì cập nhật đúng link cũ, lấy từ `tien-do.md`. Số trang giảm thì xóa ảnh trang thừa.
3. Trang mới để riêng cho Hany. Không tự bật chia sẻ.
