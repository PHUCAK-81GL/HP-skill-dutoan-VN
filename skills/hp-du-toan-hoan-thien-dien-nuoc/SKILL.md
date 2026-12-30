---
name: hp-du-toan-hoan-thien-dien-nuoc
description: Bóc khối lượng hoàn thiện và điện nước từ bản vẽ cho anh Phúc - trát, bả sơn, lát, ốp, trần, chống thấm, tạo dốc, mái, lan can, cửa, đếm thiết bị điện, thiết bị vệ sinh, dây và ống - ra Excel có công thức, diễn giải, phần trừ. Dùng khi anh nói "bóc hoàn thiện", "tính m² trát sơn", "bóc gạch ốp lát", "tính chống thấm", "đếm thiết bị điện nước để làm dự toán", hoặc khi hp-du-toan gọi ở bước 3. KHÔNG dùng cho phần thô (hp-du-toan-phan-tho), áp giá (hp-du-toan-ap-gia), hay vẽ bản vẽ điện, nước.
---

# hp-du-toan-hoan-thien-dien-nuoc

Mặc định của anh là chỉ bóc phần thô. Chỉ chạy skill này khi anh yêu cầu hoàn thiện hoặc điện nước.
`<GỐC>`, quy tắc của anh, nơi lưu: xem `hp-du-toan`. Cần có file tường, cửa, dầm, sàn đã bóc.

## 1. Đọc luật trước

`<GỐC>\.claude\skills\tdt-boc-hoan-thien\SKILL.md` (form 14), `tdt-boc-dien-nuoc\SKILL.md` (form 15, 16), `tdt-boc-tuong-cua-lanh-to` (form 10).
Ghi bằng `tdt-do-boc-loi\scripts\ghi_form.py`; `--mau 14` để xem cột.

## 2. Hoàn thiện

Bóc theo **tầng rồi phòng**. Phòng có tờ chi tiết (WC, thang, mặt tiền) thì lấy theo tờ chi tiết.

| Việc | Cách tính | Hay sai |
|---|---|---|
| Trát tường | Dài × cao × **số mặt được trát**, trừ cửa theo từng mặt | Mặt giáp nhà bên không trát được: hỏi hoặc ghi rõ |
| Trát trần, dầm, cột | Đáy sàn lộ + thành dầm + mặt cột lộ | Quên thành dầm, mặt cột. |
| Trần thạch cao | Diện tích lọt lòng | Phần bị che không trát, nhưng mặt thạch cao vẫn bả sơn |
| Bả, sơn | Trát tường + trát trần dầm cột − ốp gạch, đá + thạch cao | Sửa ốp mà quên sửa dòng trừ |
| Lát nền | Lọt lòng, tách từng loại gạch | Cầu thang, bậc cấp tính riêng |
| Ốp WC, bếp | Chu vi × chiều cao ốp ghi trên chi tiết − cửa | Lấy cao tới trần khi bản vẽ ghi khác |
| Len chân tường | Chu vi − cửa, bỏ chỗ đã ốp | Đơn vị md hay m²: theo dòng của khung dự toán |
| Chống thấm | WC, ban công, sân thượng, mái, sê nô + chân tường 0,3 m; hầm: đáy + vách | Chiều cao vén chân tường khác thì theo bản vẽ |
| Tạo dốc | Diện tích có ghi độ dốc | Bản vẽ không ghi dày thì hỏi |
| Cửa | Đếm trên mặt bằng, đối chiếu bảng tổng với tờ chi tiết từng cửa (kích thước, số lượng, m²). Chênh diện tích hoặc khác số bộ thì truy nguyên nhân | Không có bảng cửa: chiều cao là **T**, hỏi |
| Lan can, vách kính | m² hoặc md theo khung dự toán. Đo theo MỘT nét (tim hoặc mép ngoài), ghi nét nào | Vẽ hai nét song song, cộng cả hai thành gấp đôi |

Mỗi dòng ghi tờ, phòng, phần trừ bằng công thức đủ số hạng.

## 3. Điện nước

1. **Thiết bị luôn đếm.** Đếm hai lượt: đếm block theo tên, rồi đếm bằng mắt trên ảnh. Loại hình nằm trong bảng chú giải; không đếm chữ chú thích.
2. Mặt bằng khác bảng thống kê thì lấy mặt bằng, ghi cả hai số.
3. **Dây, ống chọn MỘT cách, không cộng cả hai:**
   - Theo suất: điện theo m² sàn, nước theo số phòng dùng nước (mặc định cho nhà phố, báo giá thường).
   - Bóc chi tiết chiều dài theo tuyến + đoạn đứng (khi đấu thầu hoặc anh yêu cầu).
4. Cột Nhóm của form 15, 16 ghi mã dòng của khung dự toán (`ocamdien`, `congtac`, `denlon`, `boncau`…). Ghi chữ thường thì bước nạp không nhận.
5. Soát tờ phụ: chống sét, tiếp địa, camera, bơm, bồn nước, năng lượng mặt trời, bể tự hoại, hố ga. Có vẽ mà chưa tính thì ghi "CHƯA TÍNH".

## 4. Kiểm trước khi trình

- Bả sơn = trát + thạch cao − ốp: tính lại bằng tổng các dòng, phải bằng dòng đã ghi.
- Trát tường ÷ diện tích tường một mặt: nằm giữa 1 và 2; gần 1 chỉ hợp lý khi nhiều tường giáp nhà bên.
- Tổng lát nền từng tầng nhỏ hơn diện tích sàn tầng đó.
- Số WC × (bồn cầu, lavabo, sen, phễu thu) khớp số đếm.
- Rà món hay sót: tiểu nam, đá bàn lavabo, ngạch cửa, len, phễu thu sàn, chống thấm hộp gen.
- `kiem_cong.py` không còn dấu ✗.

Trình cùng bảng tổng hợp của phần thô, rồi DỪNG chờ duyệt (DỪNG 1).
