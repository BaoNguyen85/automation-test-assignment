# Automation Test Assignment

Dự án kiểm thử giao diện website [AutomationExercise](https://automationexercise.com) bằng Python, pytest, Playwright và Allure. Hướng dẫn dưới đây dành cho Windows và có thể làm theo từng bước trong PowerShell.

## 1. Dự án kiểm thử những gì?

- Đăng ký tài khoản và xử lý email đã tồn tại.
- Đăng nhập hợp lệ/không hợp lệ và validation khi bỏ trống trường.
- Thêm, xóa, xác minh sản phẩm trong giỏ hàng và kiểm tra giỏ sau đăng nhập lại.
- Checkout, đặt hàng và validation khi bỏ trống thông tin thanh toán.

## 2. Cần cài đặt trước

### Python

1. Tải và cài Python **3.10 trở lên** từ [python.org/downloads](https://www.python.org/downloads/). Python 3.12 là lựa chọn phù hợp.
2. Trong trình cài đặt, chọn **Add python.exe to PATH**.
3. Mở một cửa sổ PowerShell mới và kiểm tra:

```powershell
py --version
```

### Node.js (để cài Allure Report CLI)

1. Tải bản **LTS** từ [nodejs.org](https://nodejs.org/) và cài bằng các lựa chọn mặc định.
2. Mở PowerShell mới và kiểm tra:

```powershell
node --version
npm --version
```

> Allure Pytest adapter được cài cùng dependencies Python ở bước sau. Allure Report CLI là công cụ riêng; hướng dẫn này dùng Allure Report 3 cài qua npm và cần Node.js.

## 3. Cài dự án và Playwright

Mở PowerShell, đi vào thư mục dự án. Nếu lưu ở vị trí khác, thay đường dẫn bên dưới:

```powershell
cd "C:\Users\LENOVO\OneDrive\Máy tính\automation-test-assignment"
```

Tạo môi trường Python riêng cho dự án:

```powershell
py -m venv .venv
```

Kích hoạt môi trường:

```powershell
.\.venv\Scripts\Activate.ps1
```

Nếu PowerShell báo không cho chạy script, chỉ mở quyền trong cửa sổ hiện tại rồi kích hoạt lại:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

Khi môi trường đã kích hoạt, dấu nhắc thường có tiền tố `(.venv)`. Cài các thư viện Python của dự án:

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Cài trình duyệt Chromium mà Playwright sử dụng:

```powershell
python -m playwright install chromium
```

Lệnh trên tải browser tương thích với phiên bản Playwright của dự án; không cần cài Chrome riêng để chạy test.

## 4. Cấu hình tài khoản test

Tạo `.env` từ file mẫu nếu dự án chưa có file này:

```powershell
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

Mở `.env` bằng Notepad:

```powershell
notepad .env
```

Điền các giá trị phù hợp:

```dotenv
BASE_URL=https://automationexercise.com
USER_NAME=ten_tai_khoan_test
EMAIL=email_test_moi@example.com
PASSWORD=mat_khau_test
ADDRESS=123 Test Street
```

- Dùng email hợp lệ **chưa đăng ký** trên website để các test tạo tài khoản có thể chạy.
- Các Page Object hiện lấy URL mục tiêu từ `data/locators.json` (`url_home`); `BASE_URL` đang được dùng bởi fixture `app_page`.
- Các test sẽ tạo/xóa tài khoản và có test đặt đơn trên website mục tiêu. Chỉ dùng dữ liệu dành riêng cho kiểm thử; không dùng tài khoản hoặc mật khẩu thật.
- Nếu một test dừng trước bước xóa tài khoản, email có thể vẫn còn được đăng ký. Xóa tài khoản đó hoặc đổi sang email mới trước lần chạy tiếp theo.
- `.env` đã được loại khỏi Git bởi `.gitignore`; không chia sẻ hoặc commit file này.

## 5. Chạy test

Đảm bảo PowerShell đang ở thư mục dự án và môi trường `(.venv)` đã kích hoạt.

Chạy toàn bộ test:

```powershell
python -m pytest
```

Chạy riêng một nhóm, ví dụ:

```powershell
python -m pytest tests\feature_login
python -m pytest tests\feature_cart
python -m pytest tests\feature_checkout
```

Chạy một test cụ thể:

```powershell
python -m pytest tests\feature_login\test_login.py::test_scenario_login_02
```

### Những gì sẽ xảy ra khi chạy

- Cấu hình hiện tại mở Chromium có giao diện (`--headed`) và làm chậm thao tác 500 ms (`--slowmo=500`).
- Các test truy cập website thật, vì vậy cần Internet và website phải hoạt động.
- Kết quả được ghi vào `allure-results`. Cấu hình pytest xóa kết quả Allure cũ trước mỗi lần chạy.
- Nếu pytest báo lỗi thiếu biến môi trường, kiểm tra các giá trị trong `.env`.

## 6. Cài Allure Report và mở báo cáo

### Cài Allure CLI

Sau khi đã cài Node.js ở bước 2, cài Allure Report CLI:

```powershell
npm install --global allure
```

Kiểm tra cài đặt:

```powershell
allure --version
```

Nếu PowerShell không nhận lệnh `allure`, đóng rồi mở lại PowerShell. Nếu vẫn không được, kiểm tra thư mục cài npm:

```powershell
npm config get prefix
```

Đảm bảo thư mục npm global được thêm vào `PATH`, sau đó mở lại terminal. Có thể thử gọi CLI bằng `npx allure --version`.

### Sinh và xem report

Trước tiên, chạy test để tạo `allure-results`. Sau đó từ thư mục dự án chạy:

```powershell
allure generate allure-results
```

Allure tạo report trong `allure-report`. Mở report bằng:

```powershell
allure open allure-report
```

Lệnh này mở report trong trình duyệt thông qua máy chủ web cục bộ. Quay lại PowerShell và nhấn **Ctrl+C** để dừng máy chủ.

## 7. Khắc phục lỗi thường gặp

| Lỗi | Cách xử lý |
|---|---|
| `py` hoặc `python` không được nhận diện | Cài Python, chọn **Add python.exe to PATH**, rồi mở lại PowerShell. |
| Không kích hoạt được `.venv` | Chạy `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`, sau đó chạy lại lệnh activate. |
| Thiếu package Python | Kích hoạt `.venv`, chạy `python -m pip install -r requirements.txt`. |
| Playwright báo thiếu browser | Chạy `python -m playwright install chromium`. |
| Lỗi email đã được đăng ký | Dùng email test mới trong `.env`; test trước đó có thể đã dừng trước bước cleanup. |
| `allure` không được nhận diện | Kiểm tra `node --version`, `npm --version`, chạy lại `npm install --global allure`, rồi mở terminal mới. |
| Report không có kết quả | Chạy pytest thành công để tạo `allure-results` trước khi gọi `allure generate`. |

## 8. Cấu trúc chính

```text
automation-test-assignment/
├── common/                         # Tiện ích dùng chung
│   ├── allure_utils.py             # Chụp ảnh và đính kèm vào Allure
│   ├── env_utils.py                # Đọc biến môi trường bắt buộc
│   └── error_message.py            # Thông điệp lỗi dùng chung
├── data/
│   └── locators.json               # Locator được nhóm theo chức năng
├── pages/                          # Page Object: hành động trên từng trang/feature
│   ├── base_page.py                # Helper thao tác và xác minh chung
│   ├── cart_page.py                # Hành động giỏ hàng
│   ├── checkout_page.py            # Hành động checkout
│   ├── login_page.py               # Hành động đăng nhập/đăng xuất
│   └── register_page.py            # Hành động đăng ký/xóa tài khoản
├── tests/                          # Kịch bản kiểm thử theo feature
│   ├── feature_cart/test_cart.py
│   ├── feature_checkout/test_checkout.py
│   ├── feature_login/test_login.py
│   └── feature_register.py/test_register.py
├── .env                            # Cấu hình riêng trên máy, không commit
├── .env.example                    # Mẫu cấu hình
├── config_loader.py                # Nạp JSON và thay ENV_ bằng biến môi trường
├── conftest.py                     # Fixture pytest, Page và browser
├── pytest.ini                      # Cấu hình pytest và Allure
├── requirements.txt                # Dependencies Python
├── TEST_STRATEGY.md                # Phạm vi và chiến lược kiểm thử
├── allure-results/                 # Kết quả Allure sinh sau khi chạy test
└── allure-report/                   # Báo cáo HTML sinh từ kết quả Allure
```

`allure-results/` và `allure-report/` là thư mục sinh tự động; có thể chưa tồn tại trước lần chạy đầu tiên.

## 9. Cách tổ chức theo Page Object Model (POM)

Mỗi lớp trong `pages/` đại diện cho một trang hoặc nhóm chức năng. Lớp nhận `page` của Playwright và locator, sau đó cung cấp các hàm có ý nghĩa nghiệp vụ. Ví dụ: test gọi `CartPage.add_product_to_cart(...)` thay vì tự tìm input, click nút và đọc chi tiết sản phẩm trong test.

| Thành phần | Trách nhiệm |
|---|---|
| `tests/` | Mô tả kịch bản: chuẩn bị dữ liệu, gọi hành động từ Page Object và xác minh kết quả |
| `pages/` | Đóng gói thao tác với trang; ví dụ `LoginPage`, `CartPage`, `CheckoutPage` |
| `pages/base_page.py` | Chứa thao tác/xác minh Playwright dùng chung giữa các Page Object |
| `data/locators.json` | Tập trung selector, tránh rải locator trong nhiều test |
| `conftest.py` | Cung cấp fixture `page`, `locator_data` và cấu hình browser cho test |
| `common/` | Hàm tiện ích như đọc biến môi trường và đính kèm ảnh Allure |

Luồng chạy tổng quát:

```text
pytest test
   └── Page Object (pages/)
         ├── dùng locator từ data/locators.json
         ├── thao tác trên Playwright Page
         └── gọi helper chung trong base_page.py khi phù hợp
               └── browser thao tác với AutomationExercise
```

Ví dụ sử dụng trong test:

```python
def test_add_product(page, locator_data):
    cart_page = CartPage(page, locator_data["locators"])
    product = cart_page.add_product_to_cart(product_id=2, quantity=3)
    cart_page.verify_product_in_cart(product)
```

Nhờ vậy, test tập trung vào **luồng nghiệp vụ**, còn chi tiết locator và thao tác UI được gom trong Page Object. Khi giao diện đổi, thường có thể cập nhật locator hoặc Page Object mà không phải sửa mọi test liên quan.
