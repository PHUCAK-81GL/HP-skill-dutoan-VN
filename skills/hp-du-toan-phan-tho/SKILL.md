---
name: hp-du-toan-phan-tho
description: Bóc khối lượng phần thô công trình từ bản vẽ cho anh Phúc - đào đất, bê tông lót, móng, cổ cột, giằng móng, cột, dầm, sàn, cầu thang, lanh tô, ván khuôn, cốt thép, tường xây - ra Excel có công thức, diễn giải và phần trừ từng dòng, kèm kiểm tra chống tính trùng ở chỗ giao nhau. Dùng khi anh nói "bóc phần thô", "bóc bê tông cốt thép", "tính khối lượng móng cột dầm sàn", "bóc tường xây", "bóc cốp pha", hoặc khi hp-du-toan gọi ở bước 2. KHÔNG dùng cho hoàn thiện, điện nước, áp giá, hay vẽ thống kê thép lên bản vẽ (dùng skill_san_dam_thep).
---

# hp-du-toan-phan-tho — bóc phần thô

Cần xong bước đọc hồ sơ (`hp-du-toan-doc-ho-so`). `<GỐC>`, quy tắc của anh, nơi lưu: xem `hp-du-toan`.

## 1. Đọc luật trước khi bóc

Mỗi phiên đọc `<GỐC>\.claude\skills\tdt-do-boc-loi\SKILL.md` mục 3, 5, 5.1, 6, 7. Rồi tới cấu kiện nào đọc file đó:

| Cấu kiện | Skill TDT | Form |
|---|---|---|
| Móng (đào, lót tính theo móng) | `tdt-boc-mong` | 03 |
| Cổ cột, hố thang máy | `tdt-boc-co-cot-vach-pit` | 04 |
| Cột, vách, dầm, sàn nắp của **tầng hầm** | `tdt-boc-co-cot-vach-pit` | 06, 07, 08 với Loại `HH` |
| Giằng móng, dầm móng, đà kiềng | `tdt-boc-dam-mong` | 05 |
| Cột, vách | `tdt-boc-cot-vach` | 06 |
| Dầm | `tdt-boc-dam` | 07 |
| Sàn, mái | `tdt-boc-san-mai` | 08 |
| Tường, cửa (để trừ), lanh tô | `tdt-boc-tuong-cua-lanh-to` | 09, 10, 11 |
| Cầu thang | `tdt-boc-cau-thang` | 12 |
| Thép | `tdt-thong-ke-thep` | 13 |
| Cọc | `tdt-boc-coc` | 02 |

## 2. Làm từng cấu kiện

1. **Đếm trên mặt bằng trước**, chưa nhìn ký hiệu. Rồi đếm theo ký hiệu. Hai tổng phải bằng nhau mới lấy kích thước.
2. **Kích thước lấy số ghi**, đối chiếu tờ thứ hai. Chỉ có một nguồn thì ghi "một nguồn".
3. **Chiều dài gộp và phần trừ viết thành công thức có đủ số hạng:** `=0.2+0.2`, không viết `0.4`.
4. **Diễn giải** ghi: tờ, trục, vì sao trừ. Trạng thái: C chắc · S suy ra từ số khác · T tạm tính · N chưa đủ căn cứ (không cộng vào tổng).
5. Ghi bằng `ghi_form.py` (`--mau <số form>` để xem cột). Không ghi vào cột công thức của form.

## 3. Chỗ giao nhau: mỗi khối chỉ tính một lần

| Giao | Bên tính đủ | Bên trừ |
|---|---|---|
| Cột – dầm (cột rộng bằng hoặc hơn dầm) | Cột hết chiều cao tầng | Dầm trừ cột |
| Cột – dầm (dầm rộng hơn cột) | Dầm | Cột chỉ tới đáy dầm |
| Dầm – dầm | Dầm trục Y | Dầm trục X |
| Dầm – sàn | Dầm đủ chiều cao, sàn phủ bì | Trừ phần dầm nằm trong sàn **một lần**, ở bảng tổng hợp hoặc bước nạp, không trừ trong form |
| Móng – giằng xuyên móng | Móng | Giằng trừ móng |
| Cổ cột – giằng nằm trên móng | Cổ cột | Giằng trừ cổ cột |
| Tường – cửa | Tường cả mảng | Dòng cửa số lượng âm ngay dưới |

Giằng xuyên móng hay không: so **đáy giằng** với **đỉnh móng** bằng cao độ, không nhìn tên.
Chọn cách nào thì ghi vào `GHI-CHU.md` và dùng cho cả cột lẫn dầm.

**Phần thể tích dầm–sàn: chỉ cách trừ này mới đúng khi sàn thật sự phủ lên dầm.** Sê nô, sàn hạ cốt, dầm nổi: xem mặt cắt,
sàn dừng ở mép dầm thì nhập sàn đến mép dầm và không trừ nữa.

**Nhà có hầm:** bản đáy cùng cốt với đài, dầm móng thì thêm dòng âm cho phần trùng. Đào hầm là một dòng "Đào hầm" ở file 03 (có Sâu đào,
không có Cao); đài và dầm móng tính sâu đào từ đáy hố hầm, không từ mặt đất.

**Dầm biên và lỗ mở:** dầm biên dừng ở đâu phải nhìn hình từng tầng (cạnh ô thang có thể là dầm khác). Lỗ mở lấy kích thước lọt lòng,
xem dấu X đúng tầng đó.

**Quy cách nhập để khỏi bị báo ✗:** mỗi mark một dòng, không gộp; mark tăng dần trong tầng; ô Trừ luôn là công thức.

## 4. Đất và lót

- Sâu đào = cốt mặt đất tự nhiên − cốt đáy móng + dày lót. Không lấy cốt ±0,000 thay mặt đất tự nhiên.
- Form TDT không có dòng đào, lót: điền cột `Sâu đào`, bước nạp tự tính. Khi chỉ trình khối lượng (chưa nạp) thì tính đào, lót,
  lấp ở bảng tổng hợp và ghi rõ phần mở rộng, hệ số mái dốc đã dùng. Hai số này do biện pháp thi công quyết định: hỏi anh, trong lúc chờ ghi T. Cấp đất không có trên hồ sơ cũng hỏi.
- Móng vát: tách bản đáy và phần vát. V vát = h/6 × (S đáy + 4 × S giữa + S đỉnh). Chỉ dòng bản đáy mang Sâu đào.

## 5. Ván khuôn, thép

- Ván khuôn: chỉ tính mặt bê tông tiếp xúc khuôn. Móng: mặt bên. Giằng trên nền/tường: hai bên. Dầm: hai bên + đáy, trừ dày sàn
  ở bên có sàn. Sàn: đáy, trừ bề rộng dầm. Mặt trên và mặt tựa đất không có ván khuôn. Mặt vát móng: hỏi anh, ghi rõ đã tính hay chưa.
- Thép: có bảng thống kê thì nhân lại từng dòng (số thanh × dài × trọng lượng 1 m), cộng lại tổng rồi mới dùng. Tổng trên tờ có thể sót dòng, gõ sai,
  hoặc đã cộng sẵn hao hụt (thường gặp 5%): lệch đều một tỷ lệ thì hỏi, và không cộng hao hụt lần nữa ở đơn giá. Không có bảng mà có cấu tạo thì tính từng số hiệu:
  số thanh × chiều dài cắt × trọng lượng 1 m (`d²/162`, d tính bằng mm). Nêu rõ lớp bảo vệ, neo, nối, móc đã dùng; bản vẽ không ghi thì là T.
- Số thép trình anh là số tính từ cấu tạo, KHÔNG nhân thêm. Bộ TDT có hệ số riêng khi quy ra hàm lượng;
  muốn dùng hệ số đó thì hỏi anh và ghi thành một dòng riêng.
- Thép tính từ cấu tạo thì ghi form 13, các form bê tông để trống hàm lượng và ghi "Thép: xem 13. Thep".
- Chia thép theo d ≤ 10, 10 < d ≤ 18, d > 18.

## 6. Kiểm trước khi trình

1. `py -X utf8 "<GỐC>\.claude\skills\tdt-do-boc-loi\scripts\kiem_cong.py" "<thư mục do-boc TDT>"`. Dấu ✗ phải sửa; dấu ! phải xem và trả lời.
   Script chỉ bắt lỗi nhập, không biết số có đúng bản vẽ hay không.
2. Tính lại bê tông từng nhóm bằng cách thứ hai: từ bản vẽ, không từ file vừa bóc (dầm, sàn: tô lưới ô trên mặt bằng). Xem `hp-du-toan-kiem-tra`.
3. So chiều dài, số lượng với nhãn ghi trên bản vẽ (L=…m, SL …). Lệch thì tìm ra lý do.
4. Suất kg thép/m³, m³ bê tông/m² sàn chỉ để phát hiện bất thường, không dùng để sửa số cho đẹp.
5. Cấu kiện bỏ khỏi một file vì "tính ở file khác" thì mở file kia chỉ ra đúng dòng nhận nó. Không thấy là đang sót.

## 7. Trình anh

Một file tổng hợp Excel: hạng mục | đơn vị | khối lượng (công thức) | diễn giải | nguồn tờ | trạng thái; kèm sheet "Cần kiểm".
Tạo bằng openpyxl thì phải cho LibreOffice mở và lưu lại, nếu không ô công thức hiện trống khi xem nhanh.
**Bắt buộc kèm bản tô đánh dấu** (ảnh hoặc PDF, không sửa file gốc): mỗi loại cấu kiện một màu, đánh số từng cái khớp với dòng trong Excel, có chú giải màu.
Liệt kê vùng, cấu kiện có trên hình mà chưa tô và lý do. Chưa làm được bản tô thì nói rõ, không trình như đã đủ.
Có vẽ mà thiếu quy cách (lanh tô, tam cấp…) thì không tính, ghi "CHƯA TÍNH" ở sheet Cần kiểm.
Anh có yêu cầu hoàn thiện, điện nước thì làm tiếp `hp-du-toan-hoan-thien-dien-nuoc` rồi trình chung; không thì DỪNG chờ duyệt (DỪNG 1).
