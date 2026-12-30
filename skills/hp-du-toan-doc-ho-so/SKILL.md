---
name: hp-du-toan-doc-ho-so
description: Đọc bộ bản vẽ một công trình trước khi bóc khối lượng cho anh Phúc - chuyển DWG sang DXF chạy ngầm, đọc chữ font VNI/TCVN3, lập danh mục tờ, lưới trục, cao độ, vật liệu, đối chiếu kiến trúc với kết cấu, lập danh sách chỗ lệch và câu hỏi. Dùng khi anh nói "đọc hồ sơ để làm dự toán", "kiểm hồ sơ trước khi bóc", "bản vẽ có thiếu gì để bóc không", "so kiến trúc với kết cấu", hoặc khi hp-du-toan gọi ở bước 1. KHÔNG dùng để vẽ, sửa bản vẽ, hay chồng bản vẽ các bộ môn trong AutoCAD (dùng skill_phoi_hop_bo_mon).
---

# hp-du-toan-doc-ho-so — đọc hồ sơ trước khi bóc

`<GỐC>`, quy tắc của anh và nơi lưu: xem `hp-du-toan`. Luật đọc đầy đủ: `<GỐC>\.claude\skills\tdt-doc-ban-ve\SKILL.md`
(bộ lớn hơn khoảng 30 tờ thì đọc hết file đó; nhà nhỏ thì các bước dưới là đủ, tra thêm khi vướng).

## 1. Đưa bản vẽ về dạng đọc được

1. Chép file gốc sang thư mục tạm, làm trên bản sao.
2. DWG → DXF, AutoCAD chạy ngầm, không mở cửa sổ:

```powershell
powershell -ExecutionPolicy Bypass -File "$HOME\.claude\skills\hp-du-toan-doc-ho-so\scripts\dwg_sang_dxf.ps1" -Dwg "D:\tam\KC.dwg"
```

3. Lấy chữ và kích thước, đã giải mã font cũ và bung block:

```powershell
py -X utf8 "$HOME\.claude\skills\hp-du-toan-doc-ho-so\scripts\doc_dxf.py" "D:\tam\KC.dxf" --ra "D:\tam\doc"
```

Ra `chu.txt` (x|y|chữ|layer), `dim.txt` (x|y|số hiện trên bản vẽ|số đo hình|chữ ghi đè|hệ số|góc) và `tom-tat.txt`.

4. Xuất ảnh từng vùng để NHÌN: `ve_to.py <dxf> "ten,x0,y0,x1,y1" …`. Không bóc tờ nào chỉ bằng chữ trích ra mà chưa nhìn ảnh.

Hồ sơ PDF: đọc bằng Read; bản quét không có chữ thì nói rõ là đọc bằng mắt từ ảnh.

## 2. Các bẫy phải kiểm

- **Một file chứa hai phiên bản.** Tìm các tờ TRÙNG TÊN nằm ở hai cụm khác nhau, so nhịp trục và mác bê tông rồi hỏi bản nào là bản cuối.
- **Kích thước bị sửa tay.** `dim.txt` có cột chữ ghi đè. Lấy số GHI trên bản vẽ để tính, nêu chỗ số ghi khác số đo.
- **Chi tiết vẽ phóng.** Hệ số khác 1 (vd 0,2 = vẽ to gấp 5). Số đo hình phải nhân hệ số.
- **Cả tờ vẽ phóng, không chỉ chi tiết.** Xem hệ số trong `dim.txt` trước khi chọn khung xuất ảnh.
- **Chữ thép hiện thành ô vuông trong ảnh** (font thiếu ký hiệu Ø): lấy trị số từ `chu.txt`, dùng ảnh để biết nó chỉ vào đâu. Nét mờ thì tăng đậm ảnh.
- **Công trình cải tạo:** so bản hiện trạng với bản mới, tách phần phá dỡ, giữ lại, làm mới.
- **Mốc cao độ chỉ vào mặt nào.** Không đoán mặt trên hay mặt dưới: so tọa độ mũi ký hiệu với nét cấu kiện trên chi tiết.
  Mốc có thể ghi bằng mm (`+1200`, `- 1600`) hoặc mét (`-1.650`): tìm cả hai kiểu.
- **Số ghi không gióng vào đúng chỗ.** Nhìn đường gióng chạm nét nào rồi mới lấy số.
- **Hai tờ ghi hai số.** Không lấy trung bình, không tự chọn im lặng. Ghi cả hai số, tờ, và chênh bao nhiêu khối lượng.
- **Nhãn thống kê ghi sẵn** (SL, L=…m): dùng để đối chiếu, không thay việc đếm và cộng chiều dài.
- **Đọc theo hình, không theo một layer.** Tường, cột có thể nằm rải ở nhiều layer. Nhìn ảnh để biết có gì, rồi mới lọc layer để lấy số; đếm trên ảnh khác đếm theo layer thì tìm phần thiếu.
- **Số lẻ kiểu 19,997 m** là dấu hiệu đo trên hình chứ không đọc số ghi. Quay lại tìm kích thước ghi trên bản vẽ; không có thì ghi "đo hình", trạng thái S.

Phần thô: kết cấu và kiến trúc lệch nhau thì tạm lấy kết cấu, trạng thái T, đưa vào danh sách hỏi. Hai tờ kết cấu lệch nhau thì hỏi, chưa bóc phần đó.

## 3. Phải ghi ra được những gì

`00. DOC-HO-SO.md` trong thư mục bóc, gồm:

1. **Danh mục tờ:** số tờ, tên, nội dung, đọc được hay không, số chốt lấy từ tờ đó.
2. **Lưới trục, kích thước bao, số tầng.**
3. **Bảng cao độ:** mặt đất tự nhiên, nền, đáy/đỉnh móng, đỉnh giằng, sàn từng tầng, đỉnh mái. Ghi rõ cốt kết cấu hay hoàn thiện.
4. **Vật liệu:** mác bê tông từng loại, loại thép, gạch, vữa xây, vữa trát. Bản vẽ không ghi thì để "không có trên bản vẽ". Cấp đất đào cũng vậy: bản vẽ và khảo sát không ghi thì hỏi anh, không tự chọn cấp.
5. **Bảng cấu kiện × tờ:** mỗi loại lấy số lượng ở tờ nào, kích thước ở tờ nào, thép ở tờ nào.
6. **Chỗ lệch, chỗ thiếu:** nội dung | tờ và vị trí | hai giá trị | ảnh hưởng | đề xuất.
7. **Câu hỏi cho anh**, xếp theo mức ảnh hưởng tới khối lượng.

## 4. Đối chiếu bắt buộc

Lưới trục KT với KC · cao độ và cao tầng · cột, dầm với tường, cửa · cầu thang, thang máy, bể, mái có trên cả hai bộ.
Ký hiệu cấu kiện cũng phải so giữa các tờ.
Trục trùng tên chưa chắc trùng vị trí: so khoảng cách giữa các trục.

## 5. Được sang bước bóc khi

- Mọi tờ đều có trạng thái đọc; tờ không đọc được đã nêu tên.
- Mỗi cấu kiện trong phạm vi đã biết lấy số ở tờ nào.
- Có cao độ mặt đất tự nhiên và chiều dày lớp lót, hoặc đã hỏi (thiếu hai số này thì chiều sâu đào không tính được).
- Danh sách lệch đã ghi. Câu nào không chặn việc thì vẫn bóc tiếp phần không phụ thuộc.
