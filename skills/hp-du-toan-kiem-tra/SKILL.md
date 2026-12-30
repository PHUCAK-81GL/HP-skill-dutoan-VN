---
name: hp-du-toan-kiem-tra
description: Kiểm tra, thẩm tra một bản bóc khối lượng hoặc dự toán cho anh Phúc - tính lại độc lập từ bản vẽ, soát lỗi cộng, thiếu việc, lệch đơn vị, đơn giá 0, dò các dòng chiếm nhiều tiền, lập bảng sai lệch. Dùng khi anh nói "kiểm tra dự toán", "thẩm tra dự toán", "soát lại khối lượng", "dự toán này có thiếu gì không", "so hai bản dự toán", kể cả dự toán do người khác lập, hoặc khi hp-du-toan gọi ở bước cuối. KHÔNG dùng để kiểm lỗi bản vẽ.
---

# hp-du-toan-kiem-tra

`<GỐC>`, quy tắc của anh: xem `hp-du-toan`. Luật đầy đủ: `<GỐC>\.claude\skills\tdt-kiem-tra-du-toan\SKILL.md`.

## 1. Nguyên tắc

- **Tính từ bản vẽ trước, mở số của người ta sau.** Đọc dự toán trước rồi mới xem bản vẽ thì rất dễ gật theo.
- Kiểm bài do chính mình bóc: đổi cách tính (diện tích thay cho cộng chiều dài, lưới ô, thể tích bao trừ rỗng). Chạy lại cùng công thức không phải là kiểm.
- ✓ nghĩa là "không thấy bất thường", không phải "đúng".
- Lệch thì tìm ra nguyên nhân ở bản vẽ. Phép kiểm cũng có thể sai, nên soát cả hai bên trước khi sửa.

Dự toán của người khác: hỏi anh kiểm **nhanh** (nhóm 80% tiền + thiếu việc) hay **chi tiết** (bóc lại hết).

## 2. Trình tự

1. **Máy soát lỗi cơ học:**

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'; py -X utf8 "<GỐC>\.claude\skills\tdt-kiem-tra-du-toan\scripts\kiem_tra_du_toan.py" "<dự toán>.xlsx" > kiem-tu-dong.md
```

   Tương tự `viec_thuong_co.py` (việc hay thiếu), `quet_ghi_chu.py` (quét câu chữ trên DXF). Trả lời từng dòng ⚠: có thật, hay không phải lỗi vì sao.
2. **Nhóm 80% tiền** (mục E): từng dòng mở lại tờ bản vẽ, tính lại. Ghi "đã dò x/y dòng".
3. **Bê tông, ván khuôn, thép:** tính lại bằng cách khác, theo tầng. Lệch dưới 1–2% thì ghi lý do làm tròn; hơn thì truy.
4. **Giao nhau:** soát theo bảng mục 3 của `hp-du-toan-phan-tho`.
5. **Số lỗ mở:** ô thang, giếng trời, hộp gen: nhìn dấu X từng tầng, đừng chép từ tầng khác.
6. **Câu chữ trên bản vẽ ↔ dòng dự toán:** ghi chú nào không có dòng tương ứng thì liệt kê.
7. **Đơn vị, đơn giá:** kg với tấn, md với m²; giá 0; giá lệch hẳn báo giá anh có.
8. **Suất:** kg thép/m³, m³/m² sàn, tiền/m². Chỉ là đèn báo. Nhà có hầm, đất nhỏ thì tách phần ngầm ra trước khi so.
9. **Tự soát báo cáo:** phép kiểm nào chưa làm thì ghi chưa làm.

Tra thêm khi cần: hai người bóc hai bản thì đọc `tdt-kiem-va-giao`; file `.xls` dtPro hoặc gộp nhiều dự toán thì đọc `tdt-du-toan-dtpro`.

## 3. Phân loại và xử lý

| Loại | Ví dụ | Ai xử lý |
|---|---|---|
| Lỗi cơ học | Cộng sót, đứt công thức, sai đơn vị | Sửa ngay, ghi lại |
| Lệch khối lượng | Thiếu dầm, tính trùng, sai kích thước | Sửa **file bóc**, rồi nạp lại từ đầu; khối lượng đổi so với bản anh đã duyệt thì trình lại phần đổi. Không sửa đè số trong file dự toán |
| Giá, phạm vi, bản vẽ mâu thuẫn | Chưa có giá, hai tờ hai số | Anh quyết |

Dự toán của người khác: không sửa file của họ, chỉ lập bảng sai lệch.

## 4. Kết quả

Bảng: hạng mục | số trong dự toán | số tính lại | chênh | % | nguyên nhân, tờ bản vẽ | ảnh hưởng tiền | đề xuất.
Dưới bảng ghi: đã dò bao nhiêu dòng, chiếm bao nhiêu % tiền, phần nào chưa kiểm.

Ba tầng kiểm nên có trước khi gửi đi: Claude tự tính lại → một phiên khác (chưa thấy số) tính lại → anh soát tay các dòng lớn nhất.
Lỗi tìm được mà có thể lặp lại thì đề nghị anh cho ghi thêm vào skill tương ứng.
