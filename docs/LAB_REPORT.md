# Báo cáo thực hành cá nhân Odoo 19 Community

Môn Công nghệ phần mềm · UTH

## Môi trường và phạm vi

Docker Compose chạy Odoo 19 tại 127.0.0.1:8069 và PostgreSQL 15 trong mạng nội bộ. Dịch vụ web kết nối tới db ở cổng 5432. Hai volume db_data và odoo_data giữ dữ liệu qua các lần tạo lại container. Thư mục addons trên máy được gắn vào /mnt/extra-addons.

Mục tiêu thực hành là theo dõi giao dịch từ kho đến hóa đơn, xây dựng ứng dụng quản lý thiết bị và mở rộng báo giá trong Sales.

## Kết quả quan sát trong bài lab

| Nội dung | Kết quả |
| --- | --- |
| Tồn kho | P001 còn 7 chiếc, khớp kịch bản tồn đầu 0, nhập 10 và xuất 3. |
| Hóa đơn khách hàng | INV/2026/00002 gắn với S00003, trạng thái Posted. Ba chuột USB × 150.000 đồng = 450.000 đồng. Tại thời điểm kiểm tra, số tiền còn phải thu là 450.000 đồng. |
| Lab Equipment | EQ-001 thuộc Computers. Số lượng 3 × 12.000.000 đồng cho tổng 36.000.000 đồng. Hệ thống từ chối lưu số lượng -1. Thiết bị hiển thị được ở trạng thái Maintenance. |
| Lab Sales Extension | Báo giá S00004 có mã PRJ-2026-001. Dịch vụ SV001 giá 100.000 đồng, VAT 10%, tổng 110.000 đồng. |
| Khôi phục | Database Manager hiển thị bản khôi phục odoo_restore_test. Cần đối chiếu chứng từ và mở lại tệp đính kèm trên bản này để kết luận về tính đầy đủ. |

## Kiểm thử tự động

Lần chạy trên odoo_test ghi nhận 4 test, 0 failed, 0 errors và mã thoát 0. Xem [mã kiểm thử](../addons/lab_equipment/tests/test_equipment.py) và [lệnh chạy](../README.md).

| Phương thức | Điều kiện đã kiểm tra | Kết quả |
| --- | --- | --- |
| test_total_value | Đổi số lượng từ 3 sang 2, tổng giảm từ 36 xuống 24 triệu đồng. | Đạt |
| test_state_buttons | Chuyển qua In Use, Maintenance rồi Available. | Đạt |
| test_internal_cannot_delete | Người dùng nội bộ đọc được thiết bị và bị chặn khi xóa. | Đạt |
| test_portal_cannot_read | Người dùng Portal bị chặn khi đọc thiết bị qua ORM. | Đạt |

Cần đối chiếu riêng bản sao báo giá có mã trống và đơn gốc sau Confirm có giữ mã dự án hay không.

## Tái tạo danh mục trên database mới

1. Cài Contacts, Sales, Purchase và Inventory. Đặt đơn vị tiền tệ VND trước khi nhập giao dịch.
2. Trong Contacts, chọn Import records và tải [contacts.csv](../data/contacts.csv). Ghép id với External ID, name với Name, ref với Reference, email với Email. Bấm Test trước khi Import.
3. Từ danh sách Products của Sales, nhập [products.csv](../data/products.csv). Ghép id với External ID, name với Name, default_code với Internal Reference và list_price với Sales Price. Chạy Test, sửa lỗi nếu có rồi Import.
4. Đặt P001, P002 và KIT-01 thành Goods, bật Track Inventory. Đặt SV001 thành Service. Kiểm tra thuế và giá mua theo kịch bản. CSV chỉ tạo danh mục. Tồn kho và hóa đơn phát sinh qua các giao dịch.
5. Khi nhập lại, đối chiếu External ID để tránh tạo trùng. Với database đã có dữ liệu lab, kiểm tra bản ghi cũ trước khi nhập.

## Quản lý bằng Git

Git lưu hai addon, test, Compose, cấu hình mẫu, CSV giả lập và tài liệu. Giữ .env, config/odoo.conf và bản sao lưu chứa dữ liệu ở nơi có kiểm soát truy cập. Khi khôi phục, dùng mã nguồn addon tương ứng với bản sao lưu và kiểm tra cả chứng từ lẫn tệp đính kèm.
