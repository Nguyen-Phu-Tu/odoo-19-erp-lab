# Odoo 19 ERP Lab

Bài thực hành cá nhân môn Công nghệ phần mềm tại UTH. Dự án chạy Odoo 19 Community và PostgreSQL 15 bằng Docker Compose.

| Addon | Chức năng |
| --- | --- |
| [Lab Equipment](addons/lab_equipment) | Quản lý nhóm thiết bị, mã duy nhất, số lượng, đơn giá, tổng giá trị và trạng thái sử dụng. |
| [Lab Sales Extension](addons/lab_sale_extension) | Thêm trường Internal Project Code vào báo giá và đơn bán. Khi nhân bản báo giá, mã dự án được để trống. |

## Chạy lần đầu trên máy mới

Cần Git, Docker Desktop đang chạy Linux containers và cổng 8069 còn trống. Các lệnh dưới đây dùng PowerShell.

```powershell
git clone https://github.com/Nguyen-Phu-Tu/odoo-19-erp-lab.git
Set-Location odoo-19-erp-lab
Copy-Item .env.example .env
notepad .env
```

Trong `.env`, thay `REPLACE_WITH_YOUR_PASSWORD` bằng mật khẩu PostgreSQL riêng, lưu và đóng file. Giữ file này trên máy cá nhân.

```powershell
docker compose config --quiet
docker compose up -d
docker compose ps
```

1. Mở [Odoo](http://127.0.0.1:8069). Thiết lập Master Password quản lý database, tạo database `odoo_lab`, chọn Vietnam và bỏ chọn Demo Data. Dùng tài khoản quản trị Odoo riêng để đăng nhập.
2. Vào [chế độ nhà phát triển](http://127.0.0.1:8069/web?debug=1). Chọn Apps → Update Apps List → Update.
3. Cài Sales và Lab Equipment. Xóa bộ lọc Apps, tìm Lab Sales Extension rồi bấm Activate.

## Kiểm tra trên giao diện

- Lab Equipment → Equipment → New. Nhập mã `EQ-001`, tên Laptop Lab, nhóm Computers, số lượng 3 và đơn giá 12000000. Kiểm tra tổng 36.000.000 đồng. Đổi số lượng về 2, tổng phải là 24.000.000 đồng.
- Sales → Orders → Quotations → New. Chọn hoặc tạo khách hàng mẫu, nhập `PRJ-2026-001` tại Internal Project Code. Lưu, mở lại và kiểm tra mã. Chọn Duplicate và kiểm tra mã trên bản sao để trống.

## Chạy kiểm thử tự động

Tạo database thử riêng `odoo_test` tại [Database Manager](http://127.0.0.1:8069/web/database/manager), bỏ chọn Demo Data. Lưu các thao tác trên trình duyệt trước khi tạm dừng web. Chạy từ thư mục chứa `compose.yaml`.

```powershell
docker compose stop web
try {
    docker compose run --rm web odoo -d odoo_test -i lab_equipment --test-enable --test-tags /lab_equipment --stop-after-init --no-http
    $testExit = $LASTEXITCODE
} finally {
    docker compose up -d web
}
Write-Output "Test exit code = $testExit"
```

Nếu Lab Equipment đã cài trên database thử, thay `-i` bằng `-u`. Kiểm tra log có đủ [4 bài test](addons/lab_equipment/tests/test_equipment.py), 0 failed, 0 errors và mã thoát 0. Các test kiểm tra tổng giá trị, chuyển trạng thái, quyền xóa của người dùng nội bộ và quyền đọc của Portal.

## Dữ liệu và khởi động lại

- Dùng `docker compose stop` để tạm dừng và `docker compose start` để chạy lại.
- Các volume `db_data` và `odoo_data` lưu database và dữ liệu Odoo. Lệnh `docker compose down -v` có thể xóa cả hai volume.
- Tên dự án Compose cố định là `odoo19-ca-nhan`. Trên cùng Docker Engine, các bản clone dùng chung tên dự án có thể dùng chung volume.
- Clone repo sẽ lấy mã nguồn và cấu hình mẫu. Để phục hồi chứng từ và tệp đính kèm cũ, dùng bản sao ZIP có filestore trong Database Manager và khôi phục sang tên database mới. Giữ bản sao lưu ngoài Git.

## Tài liệu thực hành

- [Báo cáo, kết quả kiểm thử và cách nhập CSV](docs/LAB_REPORT.md)
- Danh mục giả lập gồm [hai đối tác](data/contacts.csv) và [bốn sản phẩm, dịch vụ](data/products.csv).
- [Cấu hình Odoo mẫu cho lab](config/odoo.conf.example) là tùy chọn. Compose hiện dùng cấu hình mặc định của image và biến môi trường. Nếu cần cấu hình riêng trên máy mới, sao chép mẫu thành `config/odoo.conf`, thay `admin_passwd` bằng mật khẩu quản trị database riêng, rồi thêm dòng `- ./config/odoo.conf:/etc/odoo/odoo.conf:ro` vào danh sách `services.web.volumes` trong `compose.yaml` trước khi chạy. Với mount chỉ đọc, cập nhật mật khẩu quản trị trong file trên máy.
