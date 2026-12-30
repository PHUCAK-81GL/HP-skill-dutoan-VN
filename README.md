# HP-skill-dutoan-VN

Bộ skill tiếng Việt giúp **Claude Code** bóc tách khối lượng và lập dự toán nhà phố, nhà ở từ bản vẽ, có hai lần dừng để người dùng duyệt.

> **Cần có trước:** bộ **DUTOAN-TDT** của Thắng Dự toán (thangdutoan.vn), do tác giả bộ đó cấp riêng cho từng người.
> Repo này **không chứa** và không cung cấp skill, script, form, khung dự toán hay đơn giá của bộ TDT; các skill ở đây chỉ gọi tới bản có sẵn trên máy bạn.
> Đây không phải sản phẩm của Thắng Dự toán. Không có bộ TDT thì các bước ghi form, nạp dự toán và áp giá không chạy được.

## Sáu skill

| Skill | Việc |
|---|---|
| `hp-du-toan` | Cửa vào: hỏi thông tin đầu, chia việc, giữ hai lần dừng |
| `hp-du-toan-doc-ho-so` | Đổi DWG sang DXF chạy ngầm, đọc chữ VNI/TCVN3, tìm chỗ bản vẽ lệch nhau |
| `hp-du-toan-phan-tho` | Móng, cột, dầm, sàn, thang, thép, ván khuôn, tường; ghi rõ phần trừ |
| `hp-du-toan-hoan-thien-dien-nuoc` | Trát, sơn, lát, ốp, chống thấm, cửa, thiết bị điện nước |
| `hp-du-toan-ap-gia` | Nạp vào file dự toán, dừng chờ duyệt bảng giá rồi mới áp |
| `hp-du-toan-kiem-tra` | Tính lại độc lập, soát thiếu việc, lập bảng sai lệch |

Trình tự: đọc hồ sơ → bóc khối lượng → **DỪNG 1: duyệt khối lượng** → duyệt bảng giá, áp giá → kiểm tra → **DỪNG 2: duyệt dự toán**.

## Cài đặt

1. Bấm **Code → Download ZIP**, giải nén, chép các thư mục trong `skills` vào `C:\Users\<tên máy>\.claude\skills`.
2. Mở `hp-du-toan\SKILL.md`, sửa dòng `<GỐC>` ở đầu file thành đường dẫn bộ DUTOAN-TDT trên máy bạn. Chỉ sửa một chỗ này.
3. Cần có: Windows, AutoCAD bản đầy đủ (để đổi DWG), LibreOffice, Python 3 với `openpyxl ezdxf xlrd lxml reportlab matplotlib`.
4. Cài `openpyxl` cho Python của LibreOffice (PowerShell):

```powershell
py -m pip install --target "$env:USERPROFILE\.claude\thu-vien\libreoffice-py" openpyxl
```

5. Để thư mục công trình cùng ổ đĩa với bộ TDT. Mở phiên Claude Code mới.

## Cách dùng

Gõ: `Làm dự toán nhà phố này, chỉ phần thô, hồ sơ ở D:\...` hoặc `/hp-du-toan`.

Các quy tắc trong skill (mặc định phần thô, 2 số lẻ, cách đặt tên thư mục, cách gọi "anh Phúc") là thói quen của tác giả; sửa theo nhu cầu của bạn.

## Giới hạn

- Bản 1.0.0 mới thử trên 2 hồ sơ mẫu, chưa thử trên công trình thật. Các luật thêm ở bản 1.1.0 chưa chạy thử.
- Chưa chạy thử: xuất sang G8, F1, Eta, GXD; công trình cải tạo; hạ tầng; kết cấu thép.
- Kết quả phải được người có chuyên môn kiểm tra trước khi dùng. Mã định mức, văn bản: cần kiểm tra hiệu lực.

## Giấy phép

MIT, chỉ áp dụng cho nội dung trong repo này. Xem [LICENSE](LICENSE). Bộ DUTOAN-TDT thuộc bản quyền của Thắng Dự toán.
