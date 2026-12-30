---
name: hp-du-toan-ap-gia
description: Đưa khối lượng đã duyệt vào file dự toán Excel và áp đơn giá cho anh Phúc - khai cấu hình nạp, dọn số mẫu, kiểm liên kết, lập bảng giá để anh duyệt, áp giá, bỏ dòng dư, đổi mác bê tông, xuất khối lượng cho phần mềm G8, F1, Eta, GXD. Dùng khi anh nói "áp giá", "lên dự toán có tiền", "nạp vào file dự toán", "lập bảng đơn giá", "tính suất đầu tư m²", "xuất khối lượng sang G8 / F1 / Eta", hoặc khi hp-du-toan gọi sau khi anh đã duyệt khối lượng. KHÔNG dùng khi khối lượng chưa duyệt.
---

# hp-du-toan-ap-gia

`<GỐC>`, quy tắc của anh, nơi lưu: xem `hp-du-toan`.

## 1. Điều kiện để bắt đầu

- Anh đã duyệt khối lượng (DỪNG 1). `kiem_cong.py` không còn ✗.
- Đã biết định mức và nguồn đơn giá. Dự án theo định mức nhà nước thì chỉ xuất khối lượng sang phần mềm (mục 6), không tự tra mã.
- Đọc `<GỐC>\.claude\skills\tdt-nap-du-toan\SKILL.md` và `references\cau-hinh-nap-khoa.md`, `ap-gia.md`, `quy-tac-anh-thang.md`.

## 2. Nạp

Trong `do-boc TDT\nap-du-toan TDT\`:

1. `tao_cau_hinh.py . --khung NPBT` (nhà phố, biệt thự) hoặc `TN` (trọn gói) sinh `cau-hinh-nap.json`.
2. `lap_ke_hoach.py cau-hinh-nap.json` → đọc hết `ke-hoach.md`: cảnh báo, việc treo, mã không nạp. Sửa cấu hình tới khi mỗi mục đều có câu trả lời.
3. Chạy trọn chuỗi:

```powershell
py -X utf8 "$HOME\.claude\skills\hp-du-toan-ap-gia\scripts\chay_nap.py" "<thư mục nap-du-toan TDT>" --ten "Ten cong trinh" --chi-nap
```

Script gọi lần lượt các lệnh của bộ TDT, lỗi ở đâu dừng ở đó, không ghi đè bản cũ. `--chi-nap` dừng trước khi đụng tới giá.
Thư mục dự án phải nằm **cùng ổ đĩa** với bộ TDT (ổ D), nếu không script TDT báo lỗi `path is on mount`.

**Khung NPBT là một công trình thật còn nguyên số.** Bước `xoa_so_mau.py` là bắt buộc; đọc `so-mau-da-xoa.md`, dòng khoán bị đưa về 0 phải khai lại.

### Bẫy khi khai cấu hình

| Bẫy | Xử lý |
|---|---|
| Vách, cột hầm nằm ở file 04 bị hiểu là cổ cột | Chuyển file, Loại `HH` theo bảng mục 1 của `hp-du-toan-phan-tho` |
| Khung mặc định bê tông M300 | So với mác trên bản vẽ; khác thì chạy với `--mac 250 --ma betongcot,betongdam,betongsan` |
| Bơm bê tông tính tổng | Mỗi đợt đổ có khối lượng tính tiền tối thiểu: khai theo số đợt, mức tối thiểu hỏi nhà cung cấp |
| Bản đáy, dòng trừ, rãnh không có Sâu đào | Không tự sinh lót, ván khuôn: thêm bằng `dong_them` |
| Trát, sơn không đổi khi sửa tường | Hoàn thiện nạp từ file 14, không nối với tường. Sửa tường thì phải sửa file 14 |
| Việc không có trong khung (mái kính, tạo dốc) | `them_dong_me`; giá để trống, đưa vào danh sách hỏi |

## 3. DỪNG: trình bảng giá

Chạy lại `chay_nap.py` không có `--chi-nap`: script chép file đơn giá mẫu vào thư mục nạp, lập `bang-gia-xac-nhan.md` rồi tự dừng (mã thoát 3). Trình anh trong một lượt:

1. Giá vật liệu thô, nhân công (sheet `GIA_VT_NC`).
2. Hạng hoàn thiện (chọn theo danh sách trong file đơn giá).
3. Mã có khối lượng mà **chưa có giá**, và dòng file mẫu ghi "Nghi sai", "Kiểm lại".
4. Báo giá nhà cung cấp anh đang có (đá, cửa, thang máy, điều hòa…).

Mỗi giá trong bảng trình phải rõ:

- **Nguồn:** tối thiểu hai nguồn cho vật tư chính và mã nhiều tiền, ghi tên nguồn và ngày. Chỉ có một nguồn thì ghi "một nguồn" để anh quyết.
- **Loại giá:** giá mua thật hay giá niêm yết; đã gồm vận chuyển, thuế chưa. Ưu tiên giá mua thật.
- **Gồm những gì:** chỉ nhân công, hay đã gồm vật tư. Hay nhầm ở ván khuôn, ốp lát, lợp mái: giá gộp mà cộng thêm vật tư là tính hai lần.
- **Biện pháp:** giá đào thủ công chỉ dùng cho móng đơn nhỏ hoặc chỗ máy không vào được; còn lại hỏi anh giá đào máy.
- **Thiết bị tận dụng** (cải tạo): không tính tiền mua mới, nhưng vẫn có dòng tháo, bảo quản, lắp lại.

Giá trong bộ TDT là **giá mẫu**. Anh sửa ở ô nền vàng của file đơn giá trong thư mục công trình. Không bịa giá, không lấy giá trên mạng thay giá chưa duyệt.
Chỉ khi anh nói rõ là chạy thử thì mới áp giá mẫu, bằng `--chay-thu`; khi đó ghi "giá mẫu" cạnh mọi con số tiền.

## 4. Áp giá

Anh duyệt bảng giá rồi mới chạy lại `chay_nap.py` với `--gia-da-duyet`. Ra bản `_vNNN` mới, link tương đối sang file đơn giá: **hai file phải ở cùng thư mục**, gửi đi thì gửi cả hai
hoặc tạo bản không link bằng `cat_link.py`, `lam_ban_khach.py`. Đơn giá anh sửa sau thì mở file, bấm cập nhật liên kết là đổi theo.

Trước khi gửi khách: đọc `<GỐC>\BAN-QUYEN.txt`, giữ nguyên dấu TDT; `dau_tdt.py --kiem` để xem dấu.

## 5. Nêu tổng tiền thế nào

- Còn mã chưa có giá, còn mục CHƯA TÍNH: nói "tổng tạm, chưa gồm …", kể tên từng mục.
- Tách: phần nhà · cọc · hạng mục ngoài nhà.
- Suất/m² phải nói mẫu số: diện tích sàn thật hay diện tích quy đổi (`m2XD`, có hệ số móng, hầm, mái).
- Đối chiếu với suất anh biết ngoài thị trường để phát hiện bất thường, không sửa số cho vừa.

## 6. Xuất sang phần mềm định mức nhà nước

`xuat_nn.py`, `phieu_g8.py` trong bộ TDT ra file mẫu cho G8, Eta, F1, GXD. Mã định mức và giá do phần mềm và anh quyết.
File xuất phải giữ đủ diễn giải từng dòng (số lượng, dài, rộng, cao, phần trừ), không chỉ số tổng. Nhập xong so số dòng và khối lượng từng mã với file Excel.
Mã, thông tư, định mức trong bộ TDT: ghi "cần kiểm tra hiệu lực". Phần xuất này **chưa chạy thử** trên công trình nào của anh.

Xong thì sang `hp-du-toan-kiem-tra`.
