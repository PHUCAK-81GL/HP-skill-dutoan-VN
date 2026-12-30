---
name: hp-du-toan
description: Skill cổng của bộ bóc tách, dự toán xây dựng cho anh Phúc - nhận hồ sơ một công trình, hỏi các điều phải chốt trước, chia việc cho các skill hp-du-toan-*, giữ hai lần dừng cho anh duyệt (duyệt khối lượng, duyệt giá) và quy định nơi lưu file. Dùng khi anh Phúc gọi /hp-du-toan, hoặc nói "làm dự toán", "lập dự toán", "bóc tách dự toán", "bóc khối lượng công trình này", "tính dự toán nhà phố", kể cả khi không nhắc tên skill. KHÔNG dùng khi chỉ đếm block hay đo vài diện tích lẻ trong một file CAD (dùng skill_do_boc_khoi_luong_tu_cad), bóc từ mô hình Revit (hp-revit-boc-khoi-luong), bóc rèm (boc-khoi-luong-rem).
---

# hp-du-toan — điều phối bóc tách, dự toán

`<GỐC>` = `D:\DUTOAN-TDT` (bộ DUTOAN-TDT của Thắng Dự toán, người dùng phải tự có bản được cấp; sửa đường dẫn này theo máy của mình).
Chi tiết kỹ thuật bóc nằm ở `<GỐC>\.claude\skills\tdt-*\SKILL.md`. Bộ hp chỉ giữ quy tắc của anh và cách đi việc;
cần luật cấu kiện nào thì mở đúng file TDT đó ra đọc.
Dòng `<GỐC>` ở trên là nơi khai đường dẫn DUY NHẤT: các script hp đọc từ đây, bộ TDT chuyển chỗ thì chỉ sửa dòng này. Không thấy `<GỐC>` thì dừng, hỏi anh thư mục đã chuyển đi đâu.

## 1. Quy tắc của anh Phúc (trái với bộ TDT thì theo mục này)

| Việc | Theo anh Phúc |
|---|---|
| Thiếu kích thước, cao độ, vật liệu, định mức | Hỏi. Trong lúc chờ được bóc tiếp bằng số tạm, ghi trạng thái **T** kèm ảnh hưởng tới khối lượng; mọi dòng T phải có trong danh sách hỏi ở DỪNG 1, anh trả lời hoặc cho phép giả định thì mới coi là chốt |
| Phạm vi mặc định | Phần thô: đất, móng, cổ cột, giằng, cột, dầm, sàn, cầu thang, lanh tô, thép, tường xây. Trát, mái, cửa, hoàn thiện, điện nước chỉ làm khi anh yêu cầu |
| Định mức, đơn giá | Hỏi từng dự án. Mã và số hiệu văn bản trong bộ TDT: ghi "cần kiểm tra hiệu lực" |
| Đơn giá có sẵn trong bộ TDT | Là giá mẫu. Không áp vào dự án khi anh chưa duyệt bảng giá |
| Thép không có bảng thống kê | Tính từ cấu tạo đọc được trên bản vẽ. Không có cấu tạo thì hỏi; dùng hàm lượng kg/m³ thì ghi rõ "tạm tính" |
| Làm tròn | 2 số lẻ ở bảng trình anh (làm tròn cách hiển thị, không cắt số trong công thức) |
| Excel | Công thức sống; mỗi dòng có diễn giải, phần trừ ghi rõ từng số hạng |
| File gốc | Không ghi đè. Chép vào `_backup\YYMMDD\` trước khi sửa; bản mới tăng `_v001`, `_v002` |

Bản quyền (`<GỐC>\BAN-QUYEN.txt`): không chép, sửa, chia sẻ bộ TDT, không gỡ dấu TDT, không đưa bất cứ file nào của bộ lên GitHub.

## 2. Hỏi anh một lần ở đầu, gộp trong một lượt

1. Hồ sơ gồm những file nào, bản nào là bản cuối?
2. Phạm vi: phần thô (mặc định) hay thêm hoàn thiện, điện nước?
3. Mục đích: báo giá nhanh, dự toán thường, hay đấu thầu/thẩm tra cần chính xác?
4. Định mức và nguồn đơn giá nào? (chỉ hỏi khi phải ra tiền)

Câu nào hồ sơ hoặc lời anh đã trả lời thì không hỏi lại. Chưa có câu 4 vẫn bóc khối lượng được.

Câu 3 quyết định mức làm:

| Mức | Làm gì | Phải nói với anh |
|---|---|---|
| Nhanh | Cấu kiện chính, chỗ thiếu dùng số tạm (T) | Phần nào chỉ là ước tính; không dùng để ký hợp đồng |
| Thường (mặc định) | Đủ trình tự mục 3, kiểm bằng cách tính thứ hai | Dòng T, dòng chưa tính |
| Chính xác | Thêm: đọc mọi ghi chú, đối chiếu từng tờ, bóc lại độc lập lượt hai | Bảng so hai lượt |

Mức nào cũng giữ hai lần dừng.

## 3. Trình tự và hai lần dừng

| Bước | Skill | Ra được gì |
|---|---|---|
| 1. Đọc hồ sơ | `hp-du-toan-doc-ho-so` | Danh mục tờ, thông tin chung, chỗ bản vẽ lệch nhau, câu hỏi |
| 2. Bóc phần thô | `hp-du-toan-phan-tho` | Excel bóc từng cấu kiện, bảng tổng hợp |
| 3. Hoàn thiện, điện nước (chỉ khi anh yêu cầu; trình chung ở DỪNG 1) | `hp-du-toan-hoan-thien-dien-nuoc` | Excel bóc hoàn thiện, đếm thiết bị |
| **DỪNG 1** | — | Trình khối lượng, danh sách cần kiểm. Anh duyệt mới sang bước 4 (áp giá) |
| 4. Nạp, áp giá | `hp-du-toan-ap-gia` | File dự toán; giữa chừng dừng để anh duyệt bảng giá |
| 5. Kiểm tra | `hp-du-toan-kiem-tra` | Bảng sai lệch, danh sách anh quyết |
| **DỪNG 2** | — | Trình dự toán có giá. Anh duyệt mới gửi đi |

Việc ngoài nhà phố xây mới: vẫn đi theo trình tự này, bước 2 đọc thêm skill TDT tương ứng. Cả ba **chưa chạy thử** với anh, phải nói rõ khi dùng. Lưu ý riêng ở mục 7.

| Loại việc | Skill TDT |
|---|---|
| Cải tạo, nâng tầng, phá dỡ | `tdt-boc-cai-tao` |
| Đường, san nền, thoát nước ngoài nhà | `tdt-boc-ha-tang` |
| Khung thép, nhà tiền chế | `tdt-boc-thep-hinh` |

Không gộp hai lần dừng, kể cả khi anh nói "làm luôn cho nhanh" mà chưa nói rõ bỏ bước duyệt nào.
Có lỗi trình bày hay tính toán do mình thì tự sửa, không đem ra hỏi. Chỉ hỏi khi câu trả lời làm đổi khối lượng hoặc tiền.

## 4. Nơi lưu

Trong thư mục dự án `YYMMDD - Tên dự án - Địa chỉ`:

- `04-Boc tach du toan\do-boc TDT\` — file bóc và ghi chú. Giữ đuôi tên này vì các script TDT nhận diện theo tên.
- `04-Boc tach du toan\` — bảng tổng hợp trình anh.
- `_backup\YYMMDD\` — bản gốc.

Chưa có thư mục dự án thì hỏi tên và địa chỉ rồi mới tạo. Không lưu công trình của anh vào `<GỐC>\3-CongTrinh`.

## 5. Chạy script TDT

PowerShell, luôn đặt biến này trước để không sinh rác trong bộ:

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'; py -X utf8 "<GỐC>\.claude\skills\tdt-do-boc-loi\scripts\ghi_form.py" --mau 07
```

Cần có: Python với openpyxl, ezdxf, xlrd, lxml, reportlab, matplotlib; LibreOffice ở `C:\Program Files\LibreOffice`.
Script TDT có đuôi `_uno` hoặc gọi LibreOffice phải chạy bằng Python của LibreOffice, kèm thư viện ở `%USERPROFILE%\.claude\thu-vien\libreoffice-py`
(đặt `$env:PYTHONPATH` tới đó chỉ khi chạy các script này). `chay_nap.py` của `hp-du-toan-ap-gia` tự lo việc này. Máy mới chưa có thư mục đó thì hỏi anh rồi cài:
`py -m pip install --target "%USERPROFILE%\.claude\thu-vien\libreoffice-py" openpyxl` (lệnh viết theo cmd; PowerShell thay bằng `$env:USERPROFILE`).

Kiểm máy: `py -X utf8 "<GỐC>\1-Claude\cai-dat\kiem_bo.py"`.

## 6. Báo cáo ở mỗi lần dừng

Theo thứ tự: tổng khối lượng từng nhóm → việc cần anh quyết (kèm ảnh hưởng bằng số) → chỗ tạm tính → chỗ chưa làm được.
Phép kiểm nào chưa chạy thì nói chưa chạy. Không viết "đã khớp" nếu không kèm hai con số đem so.

## 7. Bản vẽ đổi, và việc ngoài nhà xây mới

**Bản vẽ đổi giữa chừng:** so bản mới với bản cũ ở bốn điểm lớn: số tầng, diện tích, số móng hoặc cọc, loại móng; rồi liệt kê các tờ có thay đổi.
Ước ảnh hưởng tới tổng và trình anh. Đổi nhiều (ngưỡng do anh đặt cho từng dự án) thì đề nghị bóc lại; đổi ít thì chỉ sửa phần đổi và nhóm ăn theo
(bảng ở mục 3 của `hp-du-toan-kiem-tra`). Không có thay đổi nào được bỏ qua im lặng.

**Cải tạo:**
1. Không có thuyết minh thì lập danh sách công việc theo từng phòng, gửi anh xác nhận **trước** khi bóc.
2. Chồng mặt bằng hiện trạng lên mặt bằng mới, khớp theo cột. Tường lệch vị trí thì hỏi có phải phá xây lại không, đừng coi ngay là sai số vẽ.
3. Xếp mọi thứ vào bốn nhóm: giữ lại · tháo dỡ · làm mới · chưa rõ (đưa vào câu hỏi).
4. Soát theo chuỗi: bảo vệ phần giữ lại, phá và tháo, chở xà bần đi, gia cố chỗ nối cũ–mới, xây lắp mới, trả lại hiện trạng xung quanh, vệ sinh bàn giao.
5. Hay sót: bít tường ở ô cửa bỏ và phần tường phía trên ô cửa, khoan cấy thép, chống đỡ tạm, trát vá, tháo và lắp lại thiết bị tận dụng.

**Hạ tầng ngoài nhà:** hỏi ranh giới đầu tư trước. Bóc theo tuyến: mặt bằng cho vị trí, trắc dọc cho cao độ, trắc ngang cho bề rộng từng lớp.
Cống ghi chiều dài tim hố ga đến tim hố ga thì trừ nửa lòng hố ga ở mỗi đầu.

**Thép hình:** đếm khung thật trên mặt bằng, không đếm theo số tên khung. Kèo dốc lấy chiều dài nghiêng.
Hỏi đơn giá lợp tôn đã gồm xà gồ chưa trước khi bóc xà gồ thành dòng riêng.
