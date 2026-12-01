# Test Strategy

## 1. Phạm vi automation đã thực hiện

- **Target:** AutomationExercise (`https://automationexercise.com`).
- **Công nghệ:** pytest, Playwright, Page Object Model, Allure; Chromium.
- **Phạm vi:** Register, Login, Cart và Checkout trên giao diện web.

## 2. Test case đã cover và chưa cover

### Đã cover

| Nhóm | Các luồng được kiểm tra |
|---|---|
| Register | Đăng ký thành công; đăng ký với email đã tồn tại |
| Login | Đăng nhập hợp lệ; sai email; sai password; email/password để trống và kiểm tra HTML5 validation |
| Cart | Thêm hai sản phẩm và kiểm tra tên/giá/số lượng; xóa sản phẩm chỉ định; kiểm tra sản phẩm còn lại; giỏ trống; lưu trạng thái giỏ sau logout/login; cộng số lượng bằng nhiều lần click |
| Checkout | Đặt hàng thành công; HTML5 validation khi để trống Name on Card, Card Number, CVC, Expiry Month hoặc Expiry Year |

### Chưa cover

- Validation đăng ký (thiếu trường, email sai định dạng, dữ liệu biên).
- Xác minh tổng tiền, đầy đủ nội dung đơn hàng và lịch sử đơn hàng.
- ...

## 3. Rủi ro automation

- **Tài khoản dùng chung:** test đăng ký/xóa account qua website thật bằng dữ liệu `.env`; test chạy song song hoặc cleanup lỗi có thể gây trùng email và phụ thuộc trạng thái từ lần chạy trước.
- **Phụ thuộc hệ thống bên ngoài:** website, mạng, quảng cáo/popup và thay đổi giao diện có thể gây flaky; fixture chỉ chặn một số domain quảng cáo.
- **Locator dễ thay đổi:** selector dựa trên XPath, text hoặc class có thể hỏng khi DOM thay đổi.

## 4. Đề xuất cải tiến nếu có thêm thời gian

- Bổ sung kiểm tra tổng tiền, chi tiết order, validation đăng ký và dữ liệu thanh toán sai định dạng,...
- Định nghĩa thêm các hàm dùng chung để clean code hơn
