---
name: saas-landing-page-copy
description: Write and audit SaaS landing page copy for paid ads.
version: 1.0.0
author: Vu Tuan Phuong
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [copywriting, landing-page, saas, conversion, ads]
    related_skills: [landing-page-design, cx-technical-writing]
---

# Copy Landing Page SaaS Cho Traffic Trả Phí

Quy trình tạo và soát bản copy trang đích cho phần mềm và SaaS, có thể chấm điểm bằng máy, không dựa cảm tính.

## Khi Nào Dùng

Dùng khi viết mới trang đích cho chiến dịch quảng cáo phần mềm. Dùng khi soát trang đích đang chạy ads nhưng tỷ lệ chốt thấp. Dùng khi tách một trang chủ nhiều nhánh thành nhiều trang đích theo nguồn traffic, hoặc khi viết lại phần mở đầu của trang sản phẩm.

Không dùng cho thương mại điện tử, bán lẻ, sản phẩm vật lý, đấu thầu phần cứng. Phạm vi của skill này chỉ là phần mềm và SaaS.

## Năm Nguyên Tắc Gốc

1. Trang đích là một cuộc gọi bán hàng bị nén lại và bỏ hết phần đối thoại. Không hỏi được thì phải dùng câu khẳng định để người đọc tự nhận mình.
2. Không mở bằng sản phẩm. Mở bằng kết quả đo được cho một đối tượng cụ thể.
3. Chọn đúng nguồn traffic quan trọng hơn viết lại trang. Cùng ngành, trung vị chuyển đổi theo kênh chênh từ 0,3% đến 16,9%.
4. Mỗi khẳng định phải kèm số. Không có số thì cắt, không phải làm mềm câu.
5. Khách không mua vì thiếu lợi ích. Họ không mua vì sợ sai. Trang thiếu khối gỡ lo lắng thì đọc xong gật đầu rồi thoát.

## Mô Hình Vận Hành

Mô hình MECLABS, bằng sáng chế Mỹ 8.155.995:

```
C = 4m + 3v + 2(i − f) − 2a
```

| Ký hiệu | Ý nghĩa | Trọng số | Việc phải làm |
|---------|---------|----------|---------------|
| m | Động lực của người vào trang | 4 | Chọn nguồn traffic và mức nhận thức trước khi viết chữ nào |
| v | Sức mạnh lời hứa | 3 | Một câu hứa rõ, đo được, không phải khẩu hiệu |
| i | Ưu đãi thêm | 2 | Giảm bậc cam kết, thêm bằng chứng |
| f | Ma sát | 2 | Số trường form, số bước, tốc độ tải |
| a | Lo lắng | 2 | Rủi ro cảm nhận, câu hỏi chưa được trả lời |

Thứ tự ưu tiên khi thiếu nguồn lực: m, rồi v, rồi a, rồi f, rồi i. Đừng tối ưu nút bấm khi traffic còn sai đối tượng.

## Chuỗi Tám Điểm Kiểm

Người đọc phải bật đủ tám câu đồng ý liên tiếp. Sai một điểm là mạch đứt, traffic đổ vào đâu cũng thoát ở đó.

| # | Người đọc phải tự trả lời | Khối trên trang | Tiêu chí đạt |
|---|---------------------------|-----------------|--------------|
| 1 | Tôi sẽ chú ý | Màn hình đầu | Người ngoài ngành đọc 5 giây nói lại được cho ai, được gì |
| 2 | Tôi sẽ đọc tiếp | Vấn đề | Ba cảnh cụ thể trong ngày làm việc, có số, người đọc thấy hành vi của mình |
| 3 | Tôi hiểu rồi | Cơ chế | Ba bước, mỗi bước có đầu vào và đầu ra, không dùng từ nội bộ |
| 4 | Tôi tin | Bằng chứng | Một số của khách cùng ngành, kiểm chứng được |
| 5 | Tôi muốn ngay | Kết quả và chi phí chậm | Có đơn vị tiền hoặc giờ cho việc giữ nguyên hiện trạng |
| 6 | Tôi muốn từ đơn vị này | Khác biệt | Một lý do chọn mình, không phải năm |
| 7 | Tôi đồng ý đánh đổi | Điều kiện | Giá, phạm vi, cam kết, thời gian triển khai, không còn câu hỏi về tiền |
| 8 | Tôi làm xong được | Hành động | Form hai trường hoặc lịch đặt sẵn, xong trong một màn hình |

## Quy Trình Sáu Bước

1. Xác định mức nhận thức của nguồn traffic theo bảng bên dưới. Ghi ra giấy trước khi viết.
2. Chốt một câu hứa duy nhất. Nếu cần hai câu hứa thì phải tách hai trang.
3. Dựng đủ tám khối theo thứ tự. Chưa viết câu chữ, chỉ đặt tiêu đề khối.
4. Viết từng khối theo công thức ở mục Công Thức Câu.
5. Chấm bằng `python3 scripts/lp_score.py <tep.md>`. Sửa cho đến khi không còn điểm trượt.
6. Chạy đúng một biến thể cho mỗi nhóm traffic. Một biến mỗi lần test.

## Biến Thể Theo Mức Nhận Thức

| Nguồn traffic | Mức nhận thức | Mở bằng điểm | Nút chính | Bằng chứng |
|---------------|---------------|--------------|-----------|------------|
| Video ngắn, hiển thị | Chưa biết vấn đề | 1 và 2 | Tải tài liệu | Số của khách cùng cảnh |
| Tìm kiếm theo từ khóa vấn đề | Biết vấn đề | 2 | Xem cách xử lý | So sánh trước và sau |
| Tìm kiếm theo tên đối thủ | Biết giải pháp | 6 | So sánh | Bảng đối chiếu |
| Danh sách email | Biết sản phẩm | 5 và 7 | Dùng thử | Case cùng ngành |
| Truy cập lại | Sẵn sàng mua | 7 và 8 | Đặt lịch | Cam kết dịch vụ |

Đưa traffic lạnh vào trang yêu cầu đặt lịch tư vấn là lỗi phổ biến nhất khi chạy quảng cáo.

## Công Thức Câu

| Thành phần | Công thức | Ví dụ đạt |
|------------|-----------|-----------|
| Tiêu đề | Kết quả đo được trong thời hạn cho đối tượng | Đóng sổ cuối tháng trong 3 ngày, không cần thêm người |
| Tiêu đề biến thể | Kết quả không cần nỗi đau quen thuộc | Chặn xe lạ vào bãi trong 6 giây, không cần thêm bảo vệ |
| Dòng phụ | Cơ chế và đối tượng, không lặp tiêu đề | Nền tảng đối soát tự động nối thẳng vào ERP, xử lý 100% giao dịch trước khi kế toán vào ca |
| Dòng bằng chứng | Con số tại tên khách cùng ngành | Đang chạy tại 4 chuỗi bán lẻ, sổ sách khớp ngay lần đầu |
| Vấn đề | Bạn vẫn hành vi cụ thể vào thời điểm cụ thể | Bạn vẫn ngồi đối chiếu sao kê đến 11 giờ đêm ngày 3 hàng tháng |
| Chi phí chậm | Số giờ nhân đơn giá, cộng tiền trực tiếp, cộng rủi ro | Tổng chi phí duy trì hiện trạng 576 triệu mỗi năm |
| Cơ chế | Nhận dữ liệu, xử lý, ai thấy gì khi nào | Nối ERP trong 2 giờ, đối soát 99,7% tự động, báo cáo sẵn lúc 8 giờ sáng ngày 1 |
| Giá trị vai trò | Nếu bạn là vai trò, bạn kết quả, không còn việc cũ | Nếu bạn là trưởng nhóm vận hành, bạn nhận báo cáo lệch lúc 7 giờ sáng |
| Nút | Động từ, kết quả, giảm rủi ro | Xem bản demo 12 phút với số liệu của bạn |
| Cam kết | Điều kiện đo được, mức bồi hoàn cụ thể | Không đạt 98% nhận diện đúng trong 30 ngày, hoàn 100% phí tháng đầu |

Câu hỏi phản đối phải là câu người đọc sẽ nghe trong cuộc họp nội bộ, không phải câu họ hỏi nhà cung cấp. Sáu câu bắt buộc: thời gian triển khai, tích hợp hệ thống cũ, đội có phải học lại, chi phí ẩn, khóa nhà cung cấp, ai duyệt nội bộ.

## Ràng Buộc Cứng

| Ràng buộc | Ngưỡng | Căn cứ |
|-----------|--------|--------|
| Độ dài trang đích | 250 đến 725 từ, quy đổi 400 đến 1.150 âm tiết cho tiếng Việt | Unbounce, 41.000 trang |
| Độ dài tiêu đề | Không quá 12 từ, quy đổi 18 âm tiết cho tiếng Việt | Mẫu teardown 15 trang SaaS |
| Trình độ đọc | Tương đương lớp 5 đến lớp 7 | Đạt 12,9% so với 2,1% ở văn phong chuyên ngành |
| Số từ khó | 50 đến 140 từ ba âm tiết | Unbounce |
| Bản di động | Thiết kế trước, kiểm tra 390 pixel | 79% traffic SaaS là di động |
| Trường form | Tối đa hai trường | Baymard: trung bình 11,3 trường, 17% bỏ vì phức tạp |
| Thanh điều hướng | Bỏ trên mọi trang đích trả phí | Case Yuppiechef: 3% lên 6% |
| Số nút chính | Một, lặp ba lần, cùng một động từ | Tránh phân tán quyết định |
| Khan hiếm | Chỉ dùng khi có thật | Khan hiếm giả làm giảm tỷ lệ chốt ở khách doanh nghiệp |

## Ngưỡng Tham Chiếu SaaS

| Chỉ số | Giá trị |
|--------|---------|
| Trung vị chuyển đổi toàn ngành SaaS | 3,8% |
| Mức tốt, phân vị 75 | 11,6% |
| Trung vị tất cả ngành | 6,6% |
| Email | 16,9% |
| Tìm kiếm trả phí | 4,1%, Google 5,1%, Bing 1,9% |
| Mạng xã hội trả phí | 2,9%, Instagram 9,2%, Facebook 3,5% |
| Hiển thị | 0,3% |
| Di động | 79% traffic, chuyển đổi 6,4% so với 6,2% máy tính |

Dùng để đặt mục tiêu, không dùng để biện minh. Trung vị 3,8% không phải mục tiêu cho một trang cụ thể.

## Năm Lỗi Làm Trang Không Chốt

| Lỗi | Dấu hiệu | Cách sửa |
|-----|----------|----------|
| Mở bằng công ty | Tiêu đề chứa tên sản phẩm hoặc chữ chúng tôi | Đổi sang kết quả của người đọc |
| Vấn đề không có số | Khối vấn đề toàn tính từ | Quy ra giờ, tiền, hoặc rủi ro mỗi năm |
| Bê tiêu đề trang chủ về trang đích | Tiêu đề 3 đến 5 từ kiểu định vị, không có kết quả | Trang chủ bán định vị, trang đích bán kết quả |
| Thiếu khối gỡ lo lắng | Chỉ có lợi ích và tính năng | Thêm sáu câu hỏi và một cam kết có điều kiện |
| Nhiều nút ngang hàng | Ba nút cùng kích thước | Một nút chính, còn lại để dạng liên kết chữ |

## Chấm Điểm Trước Khi Chạy Tiền

```
python3 scripts/lp_score.py duong_dan_ban_nhap.md
```

Script đo tám cổng: độ dài, độ dài tiêu đề, mật độ con số, độ dài câu, tỷ lệ đại từ, từ cấm, đủ khối, có lời kêu gọi. Điều kiện chạy quảng cáo là không còn cổng trượt. Một cổng trượt thì sửa, không chạy thử để xem.

## Tài Liệu Tham Chiếu

| Tệp | Nội dung |
|-----|----------|
| `references/copy-playbook.md` | Chín khối chi tiết, quy tắc viết câu, checklist 20 mục, kế hoạch test, bản mẫu điền sẵn hoàn chỉnh |
| `references/research-evidence.md` | Bằng chứng cho từng ngưỡng, 11 nguồn có mã trích dẫn, teardown 15 trang SaaS dẫn đầu |
| `data/saas_lp_teardown.json` | Dữ liệu teardown: tiêu đề, thẻ H2, nhãn nút, số từ của 15 trang, thu ngày 2026-12-03 |

Khi cần trích dẫn số liệu cho khách hoặc cho lãnh đạo, lấy từ `research-evidence.md` chứ không lấy từ trí nhớ.

## Nguồn Tham Khảo / Sources

| Mã | Nguồn |
|----|-------|
| [1] | Unbounce, Conversion Benchmark Report 2024, chuyên trang SaaS |
| [2] | MECLABS Institute, Conversion Sequence Heuristic, bằng sáng chế Mỹ 8.155.995 |
| [3] | Nielsen Norman Group, Scrolling and Attention, 2018 |
| [4] | Baymard Institute, Checkout Optimization, 2024 |

Danh mục đầy đủ 11 nguồn, ngày truy cập và ghi chú kiểm tra liên kết nằm trong `references/research-evidence.md`.
