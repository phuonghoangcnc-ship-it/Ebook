"""Bản 2, chữ theo bài gốc Hướng dẫn 5: python3 build_v2.py -> ebook.html, sau đó node xuat_pdf.js"""
import re
SUB={'latin':'U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212',
'latin-ext':'U+0100-02BA,U+1E00-1E9F,U+1EF2-1EFF,U+20A0-20AB','vietnamese':'U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+0329,U+1EA0-1EF9,U+20AB'}
ff=''
for s,u in SUB.items():
    for fam,file,w,st in [('GV','great-vibes',400,'normal'),('NS','noto-serif',700,'normal')]+[('BVP','be-vietnam-pro',w,'normal') for w in(400,500,600,700)]+[('BVP','be-vietnam-pro',400,'italic')]:
        ff+=f"@font-face{{font-family:'{fam}';font-weight:{w};font-style:{st};src:url(font/{file}-{s}-{w}-{st}.woff2);unicode-range:{u}}}\n"
def svg(*ps): return '<svg class="w" viewBox="0 0 148 210">'+''.join(f'<path d="{d}" fill="{c}"/>' for d,c in ps)+'</svg>'
P,L='#EB61AE','#FB9ADA'
W={
'a':svg(('M0 0H148V44C120 36 100 58 66 57S20 40 0 52Z',L),('M0 0H148V38C118 32 98 54 64 52S18 34 0 45Z',P)),
'b':svg(('M0 0H148V30C138 52 104 50 70 49S20 52 0 60Z',L),('M0 0H140C140 34 112 45 74 45S18 46 0 53Z',P)),
'c':svg(('M10 0H148V56C132 60 112 60 92 52S60 54 40 40 22 14 10 0Z',L),('M16 0H148V50C132 54 114 55 95 47S64 50 45 36 28 14 16 0Z',P)),
'top':svg(('M0 0H148V9C110 24 82 2 44 14S10 22 0 20Z',L),('M0 0H148V4C112 18 82-2 44 9S10 16 0 14Z',P)),
'ph':svg(('M0 0H148V44C126 30 96 26 72 38S22 40 0 26Z',L),('M0 0H148V34C126 22 98 18 72 30S22 33 0 18Z',P)),
}
pages=[];toc=[]
def page(body,wave='top',top=30,head=None,part=None,img='',cls=''):
    n=len(pages)
    if part: toc.append((*part,n))
    h=''
    if head: h=f'<div class="head" style="{head[2] if len(head)>2 else ""}"><small>{head[0]}</small><h1>{head[1]}</h1></div>'
    a=f' id="p{n}"'
    pages.append(f'<section class="page {cls}"{a}>{W[wave]}{h}{img}<div class="c" style="top:{top}mm">{body}</div><div class="dots"><i></i><i></i><i></i></div><div class="no">{n:02d}</div><div class="bar"></div></section>')
def ph(f,css): return f'<img class="ph" src="anh/{f}.png" style="{css}">'
leaf=lambda x,y,s,r:f'<g transform="translate({x} {y}) rotate({r}) scale({s})" fill="#FFD0EC"><path d="M0 0C-1-10 0-20 4-28" stroke="#FFD0EC" stroke-width=".7" fill="none"/><path d="M4-28C-1-34 2-40 6-44 10-38 9-32 4-28Z"/><path d="M1-18C-8-20-11-26-12-32-4-31 1-26 1-18Z"/><path d="M1-14C8-18 14-17 19-14 14-8 6-8 1-14Z"/><path d="M0-7C-8-8-13-12-15-17-7-18-1-14 0-7Z"/></g>'
cover=f'''<section class="page cover" id="p0" style="background:#FFF3FA"><svg class="w" viewBox="0 0 148 210"><path d="M0 0H148V70C126 60 128 24 92 16S30 22 0 6Z" fill="#FFDDF1"/><path d="M0 118C30 104 48 128 78 126S116 92 148 104V210H0Z" fill="{L}"/><path d="M0 124C34 112 52 142 86 140S124 120 148 122V210H0Z" fill="{P}"/>{leaf(136,166,.62,18)}{leaf(9,206,.5,8)}<circle cx="16" cy="26" r="3" fill="{P}"/><circle cx="24" cy="17" r="1.4" fill="{L}"/></svg>
{ph('be-bu','left:17mm;top:13mm;width:116mm')}
<div class="ti"><span class="sc" style="color:#3A1230">Chăm sóc</span><br><span style="color:#3A1230">BÉ VÀNG DA SINH LÝ</span><br>BẰNG <span class="sc">Sữa mẹ</span>&nbsp;HOÀN TOÀN</div>
<div style="position:absolute;left:14mm;top:170mm;color:#fff;font-weight:500;font-size:10.5pt"></div>
<div style="position:absolute;left:0;right:0;top:180.5mm;text-align:center"><span style="display:inline-block;width:22mm;height:22mm;border-radius:50%;background:#fff;overflow:hidden"><img src="anh/logo-easy.png" style="width:18.5mm;margin-top:1.8mm"></span></div></section>'''
pages+=[cover,'TOC']
T=['Hiện tượng vàng da sinh lý của trẻ sơ sinh là gì?','Vàng da sinh lý ở trẻ sơ sinh có những lợi ích gì?','Quá trình chuyển hóa Bilirubin tự nhiên tại gan diễn ra thế nào?','Bố mẹ có thể chăm sóc con trong quá trình vàng da sinh lý theo cách tự nhiên như thế nào?','Biện pháp chiếu đèn (quang trị liệu) trong vàng da sinh lý là gì?','Người ta thường dùng biện pháp chiếu đèn (quang trị liệu) trong vàng da sinh lý khi nào?']
def P_(i): return (f'Phần {i}',T[i-1])
page("""<p>Máu em bé trong môi trường bụng mẹ sẽ khác với máu em bé khi được sinh ra bên ngoài.</p>
<p>Khi em bé còn trong bụng mẹ, cơ thể trẻ mang <b>hồng cầu HbF</b>. Loại này giúp thu nhận oxy tốt hơn trong môi trường oxy thấp của tử cung. Để bù đắp lượng oxy thấp này, cơ thể thai nhi sản sinh nhiều hồng cầu hơn để vận chuyển oxy hiệu quả.</p>
<p>Sau khi sinh ra môi trường bên ngoài, cơ thể trẻ bắt đầu thở và nhận oxy qua phổi, nên hồng cầu HbF dần được thay thế bằng <b>hồng cầu HbA</b>. Số lượng hồng cầu HbA sẽ ít hơn, phù hợp hơn cho môi trường sống bên ngoài. Quá trình chuyển đổi này khiến một lượng lớn hồng cầu chứa HbF bị phân hủy.</p>""",'b',88,('Phần 1','Hiện tượng vàng da sinh lý<br>của trẻ sơ sinh là gì?'),P_(1),ph('da-ke-da','right:9mm;top:36mm;width:92mm'))
page("""<p>Vậy nên trẻ thường biểu hiện vàng da sinh lý từ ngày thứ 3 trở đi sau sinh là do:</p>
<h2>1. Lượng Bilirubin lớn</h2><p>Hồng cầu HbF của trẻ sơ sinh trong bụng mẹ nhiều hơn so với hồng cầu HbA khi được sinh ra ngoài, nên nhiều hồng cầu HbF bị phân hủy, tạo ra lượng bilirubin lớn ồ ạt.</p>
<h2>2. Chức năng gan của trẻ chưa hoàn thiện</h2><p>Gan là cơ quan xử lý bilirubin, nhưng gan của trẻ sơ sinh chưa phát triển đầy đủ, nên việc loại bỏ bilirubin khỏi máu diễn ra chậm hơn.</p>
<h2>3. Chu kỳ đào thải tự nhiên</h2><p>Hồng cầu ở trẻ sơ sinh chỉ có tuổi thọ khoảng 70 đến 90 ngày, nên để các hồng cầu này được thay thế và phân hủy hoàn toàn cũng cần chừng ấy thời gian. Vì vậy, có bé vàng da kéo dài và giảm dần trong 1 đến 2 tháng.</p>
<p style="font-size:9.6pt;color:var(--soft)">Bé vàng da quá 2 tuần vẫn cần được khám một lần, xem <a href="#pRED" style="color:var(--t)">trang @RED@</a>.</p>""",top=34)
page("""<p>Vàng da sinh lý ở trẻ sơ sinh là một hiện tượng tự nhiên và có một số lợi ích đối với quá trình phát triển của trẻ như:</p>
<h2>1. Tái sử dụng và sản xuất hồng cầu mới</h2><p>Vàng da sinh lý đồng nghĩa với việc có sự phân hủy hồng cầu tự nhiên. Các sản phẩm từ quá trình này (như sắt) có thể được cơ thể tích trữ lại trong gan và tủy xương, để tái sử dụng trong quá trình phát triển và tạo hồng cầu mới trong tương lai.</p>
<h2>2. Bilirubin có tính chống oxy hóa</h2><p>Bilirubin là một chất chống oxy hóa mạnh, có thể giúp bảo vệ cơ thể trẻ sơ sinh khỏi các gốc tự do. Trong những ngày đầu sau sinh, trẻ phải thích nghi với môi trường bên ngoài và tiếp xúc với nhiều yếu tố oxy hóa hơn so với khi ở trong bụng mẹ.</p>""",'a',70,('Phần 2','Vàng da sinh lý ở trẻ sơ sinh<br>có những lợi ích gì?'),P_(2))
page("""<h2>3. Giảm nguy cơ mắc bệnh</h2><p>Giảm nguy cơ mắc một số bệnh trong tương lai như bệnh tim mạch, nhờ tác dụng chống oxy hóa của bilirubin.</p>
<h2>4. Khả năng kháng khuẩn</h2><p>Bilirubin cũng có khả năng kháng khuẩn và có thể giúp trẻ chống lại một số loại vi khuẩn. Khi trẻ mới sinh, hệ miễn dịch còn rất yếu, nên bilirubin có thể hỗ trợ phần nào.</p>
<h2>5. Hỗ trợ hệ tiêu hóa phát triển</h2><p>Việc bilirubin tích tụ và sau đó được thải ra qua phân cũng giúp kích thích hệ tiêu hóa của trẻ hoạt động tốt sau sinh.</p>
<h2>6. Giúp cơ thể thích nghi với bên ngoài</h2><p>Đây có thể được coi là giai đoạn giúp cơ thể trẻ thích nghi với việc tự sản xuất hồng cầu và điều hòa bilirubin mà không phụ thuộc vào mẹ như trong thai kỳ.</p>""",'ph',73,img=ph('om-con','left:27mm;top:14mm;width:104mm'))
page("""<p>Bilirubin tự nhiên không tan trong nước, nhưng cơ thể có cơ chế chuyển hóa bilirubin thành dạng tan được trong nước để dễ dàng thải ra ngoài qua phân và nước tiểu. Quá trình này diễn ra như sau:</p>
<h2>1. Chuyển hóa Bilirubin gián tiếp thành trực tiếp ở gan</h2><ul><li>Bilirubin trong máu chủ yếu tồn tại dưới dạng bilirubin gián tiếp (hay bilirubin tự do), dạng này không tan trong nước.</li><li>Khi đến gan, nó được gắn với acid glucuronic trong một quá trình gọi là liên hợp glucuronide, chuyển thành bilirubin trực tiếp (bilirubin liên hợp), một dạng tan trong nước. Sự liên hợp này do enzyme trong gan thực hiện.</li></ul>""",'c',74,('Phần 3','Quá trình chuyển hóa<br>Bilirubin tự nhiên tại gan<br>diễn ra thế nào?','left:49mm;top:8mm'),P_(3))
page("""<h2>2. Bilirubin trực tiếp được thải qua mật và vào ruột</h2><ul><li>Bilirubin trực tiếp được gan tiết vào mật, rồi từ mật đưa vào ruột non.</li><li>Tại ruột, bilirubin được vi khuẩn đường ruột phân hủy thành các chất khác như urobilinogen và stercobilinogen.</li></ul>
<h2>3. Thải ra qua phân và nước tiểu</h2><ul><li>Phần lớn được chuyển hóa thành stercobilin, một chất tạo màu nâu cho phân, và thải ra ngoài qua phân.</li><li>Một phần nhỏ urobilinogen từ ruột được hấp thụ lại vào máu, sau đó được thận lọc và thải qua nước tiểu dưới dạng urobilin, tạo màu vàng cho nước tiểu.</li></ul>
<p>Nhờ quá trình này, cơ thể loại bỏ bilirubin dư thừa một cách dễ dàng.</p>
<p>Khi chức năng gan của trẻ sơ sinh chưa hoàn thiện, lượng bilirubin gián tiếp chưa được chuyển hóa hết, dẫn đến vàng da sinh lý. Giai đoạn này cần nhiều thời gian để chuyển hóa hơn so với khi gan đã hoàn thiện.</p>""",top=30)
page("""<h2>1. Cho con bú mẹ hoàn toàn và bú theo nhu cầu của con</h2><ul><li>Sữa mẹ nhuận trường, cung cấp đầy đủ thành phần phù hợp, giúp con dễ dàng đào thải bilirubin ra đường phân và nước tiểu.</li><li>Sữa mẹ có tế bào gốc, có ý nghĩa hỗ trợ sự hoàn thiện chức năng gan.</li></ul>
<h2>2. Da tiếp da với con nhiều nhất có thể</h2><p>Việc da tiếp da giúp con bình an, ổn định nhịp tim, ổn định hô hấp, làm cho quá trình chuyển đổi hồng cầu HbF sang HbA nhịp nhàng, từ tốn, không quá ồ ạt và đột ngột.</p>
<h2>3. Không dùng nắng thay cho điều trị</h2><p>Hướng dẫn y khoa hiện nay không khuyên phơi nắng để hạ bilirubin, vì con dễ bỏng nắng, mất nước và có thể lỡ thời điểm cần điều trị.</p>""",'b',84,('Phần 4','Bố mẹ có thể chăm sóc con<br>trong quá trình vàng da sinh lý<br>theo cách tự nhiên như thế nào?','top:9mm'),P_(4),ph('me-va-be','right:9mm;top:38mm;width:56mm'))
page("""<p style="width:72mm">Biện pháp chiếu đèn (quang trị liệu) được sử dụng để hỗ trợ thúc đẩy quá trình vàng da sinh lý ở trẻ sơ sinh nhanh kết thúc.</p><p style="width:72mm">Phương pháp này dùng ánh sáng để biến đổi bilirubin thành một dạng dễ thải ra khỏi cơ thể. Cách chiếu đèn hoạt động:</p>
<h2 style="width:72mm">1. Chuyển hóa Bilirubin gián tiếp thành dạng dễ tan trong nước</h2><p style="width:72mm">Khi ánh sáng từ đèn chiếu vào da, nó biến đổi bilirubin gián tiếp thành các dẫn xuất quang học (chủ yếu là lumirubin), một dạng tan trong nước, giúp cơ thể dễ dàng loại bỏ qua nước tiểu và phân.</p>""",'a',70,('Phần 5','Biện pháp chiếu đèn (quang trị<br>liệu) trong vàng da sinh lý là gì?'),P_(5),ph('chieu-den','right:8mm;top:78mm;width:50mm'))
page("""<h2>2. Sử dụng ánh sáng xanh</h2><p>Ánh sáng dùng trong quang trị liệu thường có bước sóng trong khoảng 450 đến 470 nm (ánh sáng xanh lam). Loại ánh sáng này được chọn vì hiệu quả cao trong việc chuyển đổi bilirubin gián tiếp thành dạng dễ thải.</p>
<h2>3. Chiếu đèn lên bề mặt da</h2><p>Ánh sáng chiếu trực tiếp lên da trẻ trong một khoảng thời gian nhất định. Phần bilirubin nằm dưới lớp da sẽ hấp thụ ánh sáng và được chuyển hóa.</p>
<h2>4. Quá trình đào thải</h2><p>Sau khi bilirubin được chuyển hóa thành dạng dễ tan, gan và thận sẽ giúp đào thải bilirubin qua nước tiểu và phân.</p>
<p>Kết quả là nồng độ bilirubin trong máu sẽ giảm, và biểu hiện vàng da cũng từ từ biến mất.</p>""",top=34)
page("""<h2>1. Khi bilirubin vượt ngưỡng an toàn của con</h2><p>Bác sĩ đo bilirubin rồi so với ngưỡng theo giờ tuổi, tuổi thai và yếu tố nguy cơ của từng bé. Vượt ngưỡng thì chiếu đèn đúng lúc giúp bảo vệ não của con.</p>
<h2>2. Khi chưa tới ngưỡng thì không cần chiếu</h2><p>Vàng da sinh lý không phải là bệnh. Gan trẻ chưa hoàn thiện nên cần nhiều thời gian hơn để chuyển hóa và đào thải bilirubin, không có nghĩa là trẻ không chuyển hóa được.</p>
<h2>3. Hiểu đúng để không hoang mang</h2><p>Đủ thông tin và đủ kiên nhẫn, mẹ sẽ không quyết định theo nỗi sợ hay theo đám đông. Mẹ có thể hỏi: “Bilirubin của bé bao nhiêu, ngưỡng của bé là bao nhiêu?”</p>
<h2>4. Thuận tự nhiên ngay từ những phút đầu</h2><p>Chậm kẹp dây rốn, da tiếp da, bú sữa non trực tiếp từ vú mẹ giúp mẹ thêm tự tin. Khi con phải chiếu đèn, mẹ thường vẫn cho con bú được.</p>""",'a',66,('Phần 6','Người ta thường dùng biện pháp chiếu<br>đèn trong vàng da sinh lý khi nào?'),P_(6))
page("""<div class="box r" style="margin-top:0"><div class="k">Đi cấp cứu ngay hoặc gọi 115</div><ul><li>Vàng da xuất hiện trong <b>24 giờ đầu</b>.</li><li>Li bì, rất khó đánh thức, <b>bỏ bú</b>.</li><li>Người mềm nhũn, gồng cứng hoặc <b>ưỡn cong</b>.</li><li>Khóc thét the thé, co giật, khó thở.</li><li>Sốt từ 38°C hoặc thân nhiệt từ 36°C trở xuống.</li></ul></div>
<div class="box y"><div class="k">Đi khám trong ngày</div><ul><li>Da vàng đậm hơn, hoặc lan xuống bụng, tay, chân.</li><li>Bú kém, ít tã ướt, ít đi ngoài.</li><li>Phân bạc màu hoặc nước tiểu sẫm.</li><li>Vàng da quá 14 ngày (đủ tháng) hoặc 21 ngày (sinh trước 37 tuần).</li></ul></div>
<p>Bilirubin tăng quá cao có thể gây tổn thương não vĩnh viễn. Mắt thường không đo được mức này, con cần được đo qua da hoặc xét nghiệm máu.</p>
<p style="font-size:8.6pt;color:var(--soft);line-height:1.45">Trang này và các ý về phơi nắng, chiếu đèn theo hướng dẫn của NICE (CG98), AAP và NHS. Sách không thay cho việc khám và chỉ định của bác sĩ.</p>""",'top',42,('Mẹ cần nhớ','<span style="color:var(--t)">Khi nào cần đưa con đi khám?</span>','top:22mm;color:var(--p)'),('Mẹ cần nhớ','Khi nào cần đưa con đi khám?'),cls='red')
RED=len(pages)-1
pages.append(f'''<section class="page"><svg class="w" viewBox="0 0 148 210"><path d="M0 0H148V210H0Z" fill="{P}"/><path d="M0 0H148V88C112 112 88 74 52 90S14 112 0 104Z" fill="{L}"/><path d="M0 0H148V80C112 104 88 66 52 82S14 104 0 96Z" fill="#FFF3FA"/>{leaf(134,205,.7,6)}{leaf(12,206,.55,10)}</svg>{ph('be-ngu','left:50.5mm;top:10mm;width:47mm')}
<div style="position:absolute;left:18mm;right:18mm;top:113mm;text-align:center;color:#fff"><div class="sc">Con bú đủ, mẹ an lòng</div><p style="margin-top:5mm;font-size:10.5pt">Mẹ không cần biết hết mọi thứ. Mẹ chỉ cần ở gần con, cho con bú và hỏi khi thấy lo.</p><span style="display:inline-block;width:25mm;height:25mm;border-radius:50%;background:#fff;overflow:hidden;margin-top:3mm"><img src="anh/logo-easy.png" style="width:21mm;margin-top:2mm"></span><p style="margin-top:3mm;font-weight:600">Nhóm Bầu Mà Không Bí - Sữa Tràn Trề Như Ý</p><p style="font-size:9pt">facebook.com/groups/easymebau</p></div></section>''')
t=''.join(f'<a href="#p{n}"><span class="l">{a}<i></i>{n:02d}</span>{b}</a>' for a,b,n in toc)
pages[1]=f'<section class="page" id="p1">{W["top"]}<div style="position:absolute;top:27mm;left:0;right:0;text-align:center;font:700 17pt \'NS\';letter-spacing:.22em;color:var(--t)">MỤC LỤC</div><div class="toc">{t}</div><div class="dots"><i></i><i></i><i></i></div><div class="no">01</div><div class="bar"></div></section>'
h=''.join(pages).replace('#pRED',f'#p{RED}').replace('@RED@',f'{RED:02d}')
open('ebook_v2.html','w').write(f'<!doctype html><html lang="vi"><meta charset="utf-8"><title>Chăm sóc bé vàng da sinh lý bằng sữa mẹ hoàn toàn</title><style>{ff}{open("ebook.css").read()}</style><body>{h}</body></html>')
print(len(pages),'trang')
