# Dữ Liệu Teardown Landing Page SaaS

| Trường | Giá trị |
|--------|---------|
| Tệp | `saas_lp_teardown.json` |
| Ngày thu | 2026-12-03 |
| Số trang | 15 |
| Cách thu | Truy cập trực tiếp bằng trình duyệt, trích DOM sau khi trang tải xong |
| Người thu | Vu Tuan Phuong |

## Trường dữ liệu

| Trường | Kiểu | Nội dung |
|--------|------|----------|
| url | chuỗi | Địa chỉ trang chủ |
| title | chuỗi | Thẻ tiêu đề tài liệu |
| h1 | mảng | Toàn bộ thẻ H1 trên trang |
| h2 | mảng | Tối đa 25 thẻ H2 đầu tiên |
| btns | mảng | Nhãn nút và liên kết dưới 45 ký tự, tối đa 30 mục |
| words | số | Số token của toàn bộ văn bản hiển thị |

## Giới hạn

Dữ liệu chỉ giữ phần cấu trúc và nhãn ngắn. Toàn văn nội dung trang đã được loại bỏ để tránh sao chép nguyên văn tài sản của bên khác.

Ba trang Cursor, Notion, Vercel tải bằng JavaScript nên phần nhãn nút không đầy đủ. Hai trang Stripe và Linear gộp tiêu đề với mô tả trong cùng một thẻ H1 nên số từ của H1 cao hơn độ dài tiêu đề thật.

Dữ liệu này đo cấu trúc, không đo hiệu quả chuyển đổi. Không dùng để kết luận trang nào chốt tốt hơn trang nào.
