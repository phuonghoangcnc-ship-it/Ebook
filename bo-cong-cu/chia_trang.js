// Dựng trang từ biến D và tự chia nội dung chương qua nhiều trang.
const MM = 96 / 25.4, [P, L] = D.mau;
const song = (...ps) => `<svg class="w" viewBox="0 0 148 210">${ps.map(([d, c]) => `<path d="${d}" fill="${c}"/>`).join('')}</svg>`;
const SONG = {
  a: song(['M0 0H148V44C120 36 100 58 66 57S20 40 0 52Z', L], ['M0 0H148V38C118 32 98 54 64 52S18 34 0 45Z', P]),
  b: song(['M0 0H148V30C138 52 104 50 70 49S20 52 0 60Z', L], ['M0 0H140C140 34 112 45 74 45S18 46 0 53Z', P]),
  top: song(['M0 0H148V9C110 24 82 2 44 14S10 22 0 20Z', L], ['M0 0H148V4C112 18 82-2 44 9S10 16 0 14Z', P]),
  ph: song(['M0 0H148V44C126 30 96 26 72 38S22 40 0 26Z', L], ['M0 0H148V34C126 22 98 18 72 30S22 33 0 18Z', P]),
};
const la = (x, y, s, r) => `<g transform="translate(${x} ${y}) rotate(${r}) scale(${s})" fill="#fff" opacity=".65"><path d="M0 0C-1-10 0-20 4-28" stroke="#fff" stroke-width=".7" fill="none"/><path d="M4-28C-1-34 2-40 6-44 10-38 9-32 4-28Z"/><path d="M1-18C-8-20-11-26-12-32-4-31 1-26 1-18Z"/><path d="M1-14C8-18 14-17 19-14 14-8 6-8 1-14Z"/><path d="M0-7C-8-8-13-12-15-17-7-18-1-14 0-7Z"/></g>`;
const loi = [], phan = [['Bìa', 0], ['Mục lục', 1]];
let so = 0;

function trang(trong, lop = '') {
  const s = document.createElement('section');
  s.className = 'page ' + lop;
  s.id = 'p' + so++;
  s.innerHTML = trong;
  document.body.append(s);
  return s;
}
const chan = n => `<div class="dots"><i></i><i></i><i></i></div><div class="no">${String(n).padStart(2, '0')}</div><div class="bar"></div>`;

function trangChu(kieuSong, dinh, them = '', lop = '') {
  const s = trang(`${SONG[kieuSong]}${them}<div class="c" style="top:${dinh}mm"></div>${chan(so)}`, lop);
  return s.querySelector('.c');
}
const tran = c => {
  const e = c.lastElementChild;
  return e && e.getBoundingClientRect().bottom > c.getBoundingClientRect().bottom + 1;
};
const nut = h => {
  const t = document.createElement('template');
  t.innerHTML = h;
  return t.content.firstElementChild;
};

// Khối phải đi cùng khối sau: tiêu đề nhỏ, hoặc đoạn kết thúc bằng dấu hai chấm.
const dinhSau = e => e && (e.tagName === 'H2' || e.tagName === 'P' && e.textContent.trim().endsWith(':'));

function chuong(ch, i) {
  const batDau = so, loiCu = loi.length;
  dungChuong(ch, i, '');
  const cuoi = document.querySelector(`#p${so - 1} .c`);
  const conLai = cuoi.lastElementChild.getBoundingClientRect().bottom - cuoi.getBoundingClientRect().top;
  if (so - batDau > 1 && conLai < 32 * MM) { // trang cuối gần như trống: thử dàn gọn lại
    const soCu = so;
    const xoa = () => { while (so > batDau) document.getElementById('p' + --so).remove(); loi.length = loiCu; };
    xoa();
    dungChuong(ch, i, 'gon');
    if (so === soCu) { xoa(); dungChuong(ch, i, ''); }
  }
  phan.push([(ch.nhan || ch.ten).replace(/<[^>]+>/g, ' ').trim(), batDau]);
}

function dungChuong(ch, i, lop) {
  ch.trang = so;
  const { phai, canh, rong } = ch.anh;
  const dau = `<div class="head"><small>${ch.nhan}</small><h1>${ch.ten}</h1></div>`;
  let c = trangChu(phai || i % 2 ? 'b' : 'a', lop ? 58 : 66, dau + (phai || '') + (canh || ''), lop);
  if (canh) c.style.right = '60mm';
  if (phai) { // ảnh nằm dưới tiêu đề, chữ nằm dưới ảnh
    const s = c.parentElement, dayTen = (s.querySelector('h1').getBoundingClientRect().bottom - s.getBoundingClientRect().top) / MM;
    const dinhAnh = Math.max(36, dayTen + 2);
    s.querySelector('.ph').style.top = dinhAnh + 'mm';
    c.style.top = dinhAnh + D.anhPhai + 3 + 'mm';
  }
  if (document.querySelector(`#p${ch.trang} h1`).getBoundingClientRect().height > 26 * MM) loi.push(`tiêu đề quá dài: ${ch.ten}`);
  let dungRong = !rong;
  const moi = () => {
    c = dungRong ? trangChu('top', 32, '', lop) : trangChu('ph', 14 + D.anhRong + 5, rong, lop);
    dungRong = true;
  };
  for (const h of ch.khoi) {
    const e = nut(h);
    c.append(e);
    if (!tran(c)) continue;
    e.remove();
    if (e.tagName === 'UL') { // chia danh sách theo từng dòng
      let u = document.createElement('ul');
      c.append(u);
      for (const li of [...e.children]) {
        u.append(li);
        if (tran(c)) {
          li.remove();
          const truoc = u.children.length ? null : u.previousElementSibling;
          if (!u.children.length) u.remove();
          moi();
          if (dinhSau(truoc)) c.append(truoc);
          u = document.createElement('ul');
          u.append(li);
          c.append(u);
        }
      }
      continue;
    }
    const theo = [];
    while (dinhSau(c.lastElementChild) && c.children.length > 1) {
      theo.unshift(c.lastElementChild);
      c.lastElementChild.remove();
    }
    moi();
    c.append(...theo, e);
    if (tran(c)) loi.push(`khối dài hơn một trang ở "${ch.ten}"`);
  }
  if (!dungRong) moi(), loi.push(`ảnh rộng của "${ch.ten}" nằm một mình trên trang, đổi sang kiểu phai hoặc canh`);
}

document.fonts.ready.then(async () => {
  await Promise.all([400, 500, 600, 700].map(w => document.fonts.load(`${w} 12px BVP`, 'aăđếợ')).concat(document.fonts.load('700 12px NS', 'aăđếợ'), document.fonts.load('400 12px GV', 'aăđếợ')));
  trang(`<svg class="w" viewBox="0 0 148 210"><path d="M0 0H148V210H0Z" fill="${D.nen}"/><path d="M0 0H148V70C126 60 128 24 92 16S30 22 0 6Z" fill="${L}" opacity=".35"/><path d="M0 118C30 104 48 128 78 126S116 92 148 104V210H0Z" fill="${L}"/><path d="M0 124C34 112 52 142 86 140S124 120 148 122V210H0Z" fill="${P}"/>${la(136, 166, .62, 18)}${la(9, 206, .5, 8)}</svg>${D.anhBia}<div class="ti">${D.bia}</div><div class="day">${D.logo}</div>`, 'cover');
  const ml = trang(`${SONG.top}<div class="ml">MỤC LỤC</div><div class="toc"></div>${chan(1)}`);
  D.chuong.forEach(chuong);
  ml.querySelector('.toc').innerHTML = D.chuong.map(c => `<a href="#p${c.trang}"><span class="l">${c.nhan || c.ten.replace(/<br>/g, ' ')}<i></i>${String(c.trang).padStart(2, '0')}</span>${c.nhan ? c.ten.replace(/<br>/g, ' ') : ''}</a>`).join('');
  const cuoiToc = ml.querySelector('.toc').lastElementChild.getBoundingClientRect().bottom - ml.getBoundingClientRect().top;
  if (cuoiToc > 194 * MM) loi.push('mục lục dài hơn một trang');
  const [cau, ...nho] = D.cuoi;
  trang(`<svg class="w" viewBox="0 0 148 210"><path d="M0 0H148V210H0Z" fill="${P}"/><path d="M0 0H148V88C112 112 88 74 52 90S14 112 0 104Z" fill="${L}"/><path d="M0 0H148V80C112 104 88 66 52 82S14 104 0 96Z" fill="${D.nen}"/>${la(134, 205, .7, 6)}${la(12, 206, .55, 10)}</svg>${D.anhCuoi}<div class="ket"><div class="sc">${cau}</div>${nho.slice(0, 1).map(x => `<p>${x}</p>`).join('')}${D.logo}${nho.slice(1).map(x => `<p>${x}</p>`).join('')}</div>`);
  phan.push(['Bìa sau', so - 1]);
  await Promise.all([...document.images].map(a => a.decode().catch(() => loi.push('ảnh hỏng ' + a.src))));
  for (const c of document.querySelectorAll('.c')) {
    const trongMm = (c.getBoundingClientRect().bottom - (c.lastElementChild?.getBoundingClientRect().bottom ?? c.getBoundingClientRect().top)) / MM;
    if (trongMm > 110) loi.push(`trang ${c.parentElement.id.slice(1)} còn trống ${trongMm.toFixed(0)} mm`);
  }
  window.XONG = { loi, phan };
});
