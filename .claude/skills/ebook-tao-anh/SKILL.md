---
name: ebook-tao-anh
description: Tạo bộ ảnh cho ebook bằng ChatGPT trong Chrome của Hany rồi lưu vào thư mục anh/ của sách. Dùng khi ebook cần ảnh mới hoặc thay ảnh.
---

# Tạo ảnh cho ebook

Đầu vào: tên các ảnh trong `sach.md`. Đầu ra: file cùng tên trong `anh/`. Bộ công cụ tự cắt hình giọt và thu ảnh, nên chỉ cần ảnh chữ nhật.

## Viết câu lệnh

Viết tất cả vào `prompt-anh.md` một lượt, mỗi ảnh một đoạn tiếng Anh dưới 90 chữ.

1. Khổ: bìa vuông 1:1. Ảnh `phai` và `rong` ngang 3:2. Ảnh `canh` và bìa sau dọc 2:3.
2. Mở đầu: `Create an image, <khổ>, high quality. Photorealistic ...`
3. Kết: `Healthy natural skin tone, natural skin texture, correct hands with five fingers. Soft daylight, pastel tones. Subject centered with space around. Fictional people. No text, no watermark.`
4. Người và trẻ là nhân vật hư cấu. Không tải ảnh người thật lên, không ghi tên thật.
5. Trẻ luôn mặc kín. Không vẽ trẻ chỉ mặc tã, cảnh tắm, máu, vết thương hay dấu hiệu bệnh trên da.
6. Trẻ ngủ thì nằm ngửa trên nệm phẳng, không gối, không chăn lỏng, không đồ chơi. Mẹ nằm cạnh con thì mẹ đang thức.
7. Người trong ảnh hướng vào giữa trang: ảnh đặt bên phải thì mặt hướng trái. Sai hướng thì thêm `lat` sau tên ảnh trong `sach.md`, không cần tạo lại.

## Tạo ảnh trong Chrome

1. Mở chatgpt.com. Không đăng nhập hộ, không vượt CAPTCHA, không mua thêm lượt, không đổi cài đặt.
2. Mỗi ảnh một tab. Mở đủ tab chatgpt.com, gọi danh sách tab một lần, rồi gửi từng câu lệnh. Các ảnh chạy song song, mỗi ảnh khoảng một phút.
3. Lỗi bàn tay, hở người hoặc sai tư thế thì tạo lại, tối đa một lần mỗi ảnh.

## Lấy ảnh về

Hany không cho đọc thư mục Downloads, nên không bấm tải và không xin quyền thư mục đó. Chụp ảnh ngay trên trang:

1. Trong mỗi tab chạy đoạn này rồi chụp màn hình cỡ đầy đủ. Kết quả là số ảnh, rộng gốc, cao gốc, rộng hiển thị.

```js
window.__s=(k,n=0)=>{document.getElementById('zz')?.remove();const a=[...new Map([...document.images].filter(i=>i.naturalWidth>900).map(i=>[i.src,i])).values()];const i=a[n];const d=document.createElement('div');d.id='zz';d.popover='manual';d.style.cssText='position:fixed;inset:0;width:100vw;height:100vh;max-width:none;max-height:none;margin:0;padding:0;border:0;background:#000;overflow:hidden';const m=new Image();m.src=i.src;const W=Math.min(i.naturalWidth,1440);m.style.cssText=`position:absolute;max-width:none;left:20px;top:${20-640*k}px;width:${W}px;height:auto`;d.append(m);document.body.append(d);d.showPopover();return [a.length,i.naturalWidth,i.naturalHeight,W].join()};__s(0)
```

2. Gọi `__s(1)`, `__s(2)` và chụp tiếp cho hết chiều cao. Ảnh vuông và ngang cần 2 lát, ảnh dọc 3 lát. Gộp vào một lượt `browser_batch` cho mỗi tab. Cửa sổ cần rộng ít nhất 1470 px và cao ít nhất 680 px.
3. Ảnh chụp đã nằm trên đĩa, đường dẫn có trong kết quả. Ghép:

`python3 bo-cong-cu/ghep_lat.py <rộng hiển thị> <cao hiển thị> <thư mục sách>/anh/<tên>.png <lát 0> <lát 1> ...`

Cao hiển thị bằng cao gốc nhân rộng hiển thị chia rộng gốc.

4. Đóng các tab đã mở.

Khi không dùng được Chrome, để `prompt-anh.md` sẵn và ghi việc còn chờ vào `tien-do.md`. Không đưa ảnh lên repo công khai.
