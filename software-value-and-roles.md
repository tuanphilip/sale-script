# Phần Mềm & Công Nghệ — Giá Trị, Kỳ Vọng Theo Vai Trò, và Khác Biệt B2B / B2C

> **Phạm vi:** Phân tích giá trị mà sản phẩm phần mềm mang lại, giải mã điều từng vai trò trong doanh nghiệp thực sự quan tâm, và so sánh cấu trúc mua – dùng phần mềm giữa khách hàng tổ chức (B2B) và khách hàng cá nhân (B2C).
>
> **Liên kết trong repo:** [`value-proposition-framework.md`](value-proposition-framework.md) · [`sheth-consumption-values.md`](sheth-consumption-values.md) · [`b2b-vs-b2c.md`](b2b-vs-b2c.md) · [`stakeholder-map.md`](stakeholder-map.md)
>
> **Lưu ý về thuật ngữ:** "B2C" trong tài liệu này dùng để chỉ phần mềm bán cho **người tiêu dùng cá nhân** (app, subscription cá nhân, freemium), phân biệt với "B2B" là phần mềm bán cho **tổ chức**.

---

## MỤC LỤC

1. [Bản chất kinh tế của phần mềm — 7 đặc tính quyết định cách bán](#1)
2. [Mười hai nhóm giá trị phần mềm mang lại](#2)
3. [Bản đồ giá trị theo loại phần mềm](#3)
4. [B2B — Mười bốn vai trò và điều họ thực sự quan tâm](#4)
5. [B2C — Mười chân dung người dùng phần mềm cá nhân](#5)
6. [So sánh B2B vs B2C trong hành vi MUA phần mềm](#6)
7. [So sánh B2B vs B2C trong hành vi SỬ DỤNG phần mềm](#7)
8. [Mô hình giá và hệ quả tâm lý](#8)
9. [Các dạng thất bại giá trị và cách chẩn đoán](#9)
10. [Phương trình giá trị phần mềm](#10)
11. [Checklist chẩn đoán theo vai trò](#11)
12. [Tóm tắt một trang](#12)

---

<a id="1"></a>
## 1. Bản chất kinh tế của phần mềm — 7 đặc tính quyết định cách bán

Phần mềm không phải hàng hóa thông thường. Bảy đặc tính dưới đây giải thích vì sao cách bán, cách định giá và cách giữ khách của phần mềm khác hẳn hàng vật lý — và cũng khác nhau giữa B2B và B2C.

### 1.1 Chi phí biên gần bằng không

| Hệ quả | B2B | B2C |
|--------|-----|-----|
| **Giá không bị ràng buộc bởi chi phí sản xuất** | Định giá theo giá trị, có thể cao gấp trăm lần chi phí phục vụ | Định giá theo giá trị cảm nhận, có thể rất thấp để đạt quy mô |
| **Khuyến khích tăng trưởng bằng số lượng** | Mở rộng seat, module, usage | Freemium, miễn phí có giới hạn |
| **Rủi ro** | Bán dưới giá trị → mất khả năng đầu tư R&D | Bán quá rẻ → không đủ tiền nuôi CAC |

**Kết luận thực tiễn:** với phần mềm, *giá bán là quyết định chiến lược, không phải phép tính kế toán*. Đây là lý do hai sản phẩm có chi phí hạ tầng gần như nhau có thể có giá chênh nhau 50 lần.

### 1.2 Giá trị tăng theo mạng lưới (network effects)

Katz & Shapiro (1985) phân biệt hai loại:

| Loại | Cơ chế | Ví dụ |
|------|--------|-------|
| **Direct network effect** | Càng nhiều người dùng → càng hữu ích cho mỗi người | Zalo, Messenger, Slack |
| **Indirect network effect** | Càng nhiều người dùng một phía → càng hấp dẫn phía kia | Chợ ứng dụng, marketplace, hệ sinh thái tích hợp |

**Hệ quả:** phần mềm có network effect mạnh sẽ thắng bằng **tốc độ đạt khối lượng tới hạn**, không bằng tính năng. Phần mềm không có network effect phải thắng bằng **chiều sâu nghiệp vụ hoặc chi phí chuyển đổi**.

### 1.3 Chi phí chuyển đổi và hiệu ứng khóa (switching cost / lock-in)

Bốn tầng khóa, tăng dần theo mức độ:

| Tầng | Bản chất | Chi phí chuyển đổi | Ví dụ |
|------|----------|--------------------|-------|
| **1. Dữ liệu** | Dữ liệu nằm trong hệ thống | Xuất/nhập, mất lịch sử | CRM, ERP |
| **2. Quy trình** | Quy trình đã được thiết kế quanh phần mềm | Đào tạo lại, viết lại SOP | ITSM, WMS |
| **3. Tích hợp** | Hệ thống khác phụ thuộc vào API | Viết lại connector, kiểm thử | ERP, payment gateway |
| **4. Tổ chức** | Con người, kỹ năng, thói quen, chính trị nội bộ | Kháng cự, mất người, trì hoãn | Mọi nền tảng lõi |

**Với B2C**, khóa chủ yếu ở **tầng 1 và tầng 4 cảm xúc**: dữ liệu cá nhân, thói quen, và "mất streak". Đây là lý do các app dùng streak, badge, lịch sử — không phải để vui, mà để tạo khóa.

### 1.4 Giá trị chỉ hiện thực hóa qua hành vi sử dụng (value realization gap)

Đây là đặc tính quan trọng nhất và bị đánh giá thấp nhất:

```
Giá trị tiềm năng  ≠  Giá trị được trả tiền  ≠  Giá trị thực sự nhận được
```

| Khoảng cách | Nguyên nhân | Ai chịu trách nhiệm thu hẹp |
|-------------|-------------|------------------------------|
| Tiềm năng → Trả tiền | Định vị và bán hàng không đúng | Marketing, Sales |
| Trả tiền → Sử dụng | Onboarding, adoption, change management | Customer Success, Product |
| Sử dụng → Kết quả | Fit với công việc, năng lực người dùng | Product, đào tạo |

**Trong B2B, khoảng cách thứ hai và thứ ba thường lớn hơn khoảng cách thứ nhất.** Một deal thắng vẫn có thể trở thành shelfware — phần mềm được mua nhưng không dùng. Đây là gốc rễ của phần lớn việc không gia hạn hợp đồng, dù khách hàng không hề phàn nàn gì trong suốt năm.

**Trong B2C, khoảng cách thể hiện dưới dạng "cài rồi bỏ"** — tải về, mở một lần, không quay lại. Không ai phàn nàn, không ai đánh giá xấu; họ chỉ biến mất.

### 1.5 Không tiêu hao khi dùng (non-rival)

Dùng phần mềm không làm nó mất đi. Hệ quả:

- **B2B:** khuyến khích mở rộng sử dụng nội bộ (nhiều người dùng hơn = giá trị cao hơn, chi phí gần như không đổi) → nền tảng của mô hình seat-based và land-and-expand.
- **B2C:** khuyến khích chia sẻ và lan truyền (một người dùng thêm gần như không tốn chi phí) → nền tảng của viral loop và referral.

### 1.6 Giá trị tích lũy theo thời gian (compounding)

Phần mềm tốt trở nên có giá trị hơn khi dùng lâu hơn, vì:

| Nguồn tích lũy | Cơ chế | Ví dụ |
|----------------|--------|-------|
| **Dữ liệu** | Nhiều dữ liệu → mô hình tốt hơn | Gợi ý, dự báo, phát hiện gian lận |
| **Cấu hình** | Nhiều tùy biến → khớp quy trình hơn | ERP đã tinh chỉnh |
| **Lịch sử** | Nhiều lịch sử → tra cứu, đối chiếu tốt hơn | Hồ sơ khách hàng, log kiểm toán |
| **Kỹ năng** | Người dùng thành thạo → dùng sâu hơn | Power user dùng 60% tính năng |

**Hệ quả nghịch lý:** phần mềm càng tốt lên theo thời gian thì **càng khó thay thế** — nhưng cũng **càng dễ bị đối thủ mới vượt qua ở giai đoạn đầu**, vì người mới chưa tích lũy gì để mất. Đây là lý do các đối thủ mới thường tấn công phân khúc chưa dùng phần mềm, chứ không tấn công khách hàng hiện hữu.

### 1.7 Giá trị không tự bảo trì (decay)

Phần mềm không hỏng theo kiểu vật lý, nhưng mất giá trị theo ba cách:

| Cách mất giá trị | Biểu hiện | Đối phó |
|------------------|-----------|---------|
| **Lỗi thời chức năng** | Đối thủ có tính năng mới | Roadmap, versioning |
| **Lỗi thời kỹ thuật** | Stack cũ, bảo mật yếu, chậm | Đầu tư nền tảng |
| **Lỗi thời nghiệp vụ** | Quy trình đã đổi, phần mềm không theo | Đối thoại khách hàng, cấu hình lại |

→ **Không có "duy trì trạng thái" trong phần mềm.** Không cập nhật nghĩa là đang tụt lại. Điều này đúng với cả B2B và B2C, nhưng hậu quả khác nhau: B2B mất hợp đồng gia hạn sau 12–24 tháng; B2C mất người dùng trong 2–4 tuần.

---

<a id="2"></a>
## 2. Mười hai nhóm giá trị phần mềm mang lại

Đây là taxonomy giá trị **theo cơ chế tạo giá trị**, độc lập với loại phần mềm. Mỗi nhóm có: cơ chế, chỉ số đo, và phản biện (khi nào nhóm đó *không* tạo ra giá trị).

### 2.1 Tự động hoá — thay thế lao động

| | |
|---|---|
| **Cơ chế** | Chuyển công việc lặp lại từ người sang máy |
| **Giá trị** | Giảm thời gian, giảm chi phí nhân sự, giảm biến động do con người |
| **KPI** | Giờ công tiết kiệm / tháng; % tác vụ tự động; FTE tương đương giải phóng |
| **Phản biện** | Nếu công việc chiếm < 5% thời gian, tự động hóa không đáng. Nếu quy trình chưa ổn định, tự động hóa sẽ khuếch đại lỗi. Nếu sai sót do ngoại lệ nhiều, tự động hóa chỉ chuyển việc sang người gỡ ngoại lệ |
| **B2B vs B2C** | B2B: giá trị chính, đo bằng FTE và chi phí. B2C: giá trị ẩn — người dùng không tính giờ công, họ chỉ cảm thấy "đỡ mệt" |

### 2.2 Nén thời gian — rút ngắn chu kỳ

| | |
|---|---|
| **Cơ chế** | Giảm thời gian chờ, thời gian xử lý, thời gian luân chuyển thông tin |
| **Giá trị** | Vòng phản hồi ngắn hơn → học nhanh hơn; chu kỳ tiền mặt ngắn hơn |
| **KPI** | Cycle time, lead time, time-to-close, time-to-decision, P95 latency |
| **Phản biện** | Nếu nút thắt nằm ngoài phần mềm (họp, phê duyệt, chờ người), nén thời gian trong phần mềm không giải quyết gì — chỉ làm phần dễ nhanh hơn |
| **B2B vs B2C** | B2B: giá trị trực tiếp lên vốn lưu động. B2C: giá trị cảm nhận — chờ 2 giây đã thấy chậm |

### 2.3 Giảm biến động và sai sót

| | |
|---|---|
| **Cơ chế** | Chuẩn hóa bằng ràng buộc: validation, workflow, kiểm tra tự động |
| **Giá trị** | Chất lượng ổn định, giảm làm lại, giảm chi phí chất lượng kém |
| **KPI** | Error rate, rework rate, first-pass yield, số sự cố do lỗi dữ liệu |
| **Phản biện** | Ràng buộc quá chặt sinh ra "lách" — người dùng nhập dữ liệu giả để qua bước, làm dữ liệu tệ hơn trước |
| **B2B vs B2C** | B2B: giá trị lớn, đo được bằng chi phí chất lượng. B2C: giá trị âm nếu ràng buộc gây ma sát (form 12 trường) |

### 2.4 Khả năng hiển thị — biến ẩn thành thấy

| | |
|---|---|
| **Cơ chế** | Thu thập, hợp nhất và trình bày trạng thái hệ thống theo thời gian thực |
| **Giá trị** | Ra quyết định nhanh hơn, phát hiện sớm, giảm tranh cãi nội bộ vì "số liệu khác nhau" |
| **KPI** | Time-to-insight, % quyết định có dữ liệu, số phiên bản "sự thật" |
| **Phản biện** | Dashboard không tạo giá trị nếu không có người có quyền hành động dựa trên nó. Dashboard nhiều chỉ số hơn mức con người xử lý sẽ làm tê liệt quyết định |
| **B2B vs B2C** | B2B: giá trị rất cao ở tầng quản lý. B2C: thường vô hình — người dùng chỉ thấy "app biết tôi muốn gì" |

### 2.5 Phối hợp — giảm chi phí giao tiếp

| | |
|---|---|
| **Cơ chế** | Tạo nơi làm việc chung, trạng thái chung, thông báo đúng người |
| **Giá trị** | Giảm số lần hỏi lại, giảm chờ đợi, giảm mất thông tin |
| **KPI** | Số vòng trao đổi để hoàn tất một việc; thời gian chờ phê duyệt; % việc phải làm lại vì thiếu thông tin |
| **Phản biện** | Công cụ phối hợp mới thường **tăng** số kênh trước khi giảm — giai đoạn chuyển đổi có thể làm chậm |
| **B2B vs B2C** | Chủ yếu là giá trị B2B. Với B2C, phối hợp xuất hiện ở dạng chia sẻ và cộng tác nhẹ (share, comment, group) |

### 2.6 Tách quy mô khỏi chi phí tuyến tính

| | |
|---|---|
| **Cơ chế** | Hạ tầng đàn hồi, tự động hóa vận hành, kiến trúc phi trạng thái |
| **Giá trị** | Tăng trưởng gấp 10 lần mà chi phí không gấp 10 lần |
| **KPI** | Chi phí trên mỗi giao dịch; chi phí trên mỗi người dùng; biên lợi nhuận gộp |
| **Phản biện** | Nếu chi phí biên không thực sự giảm (do hỗ trợ, do tuân thủ, do dữ liệu), "khả năng mở rộng" chỉ là câu chuyện marketing |
| **B2B vs B2C** | B2B: đòn bẩy biên lợi nhuận của chính khách hàng. B2C: đòn bẩy biên lợi nhuận của nhà cung cấp |

### 2.7 Hỗ trợ ra quyết định

| | |
|---|---|
| **Cơ chế** | Mô hình hóa, mô phỏng, dự báo, gợi ý |
| **Giá trị** | Giảm phỏng đoán, tăng độ chính xác, cho phép thử trước khi làm thật |
| **KPI** | Độ chính xác dự báo (MAPE/WMAPE); tỷ lệ quyết định được hỗ trợ bởi mô hình; chi phí quyết định sai |
| **Phản biện** | Mô hình không giải thích được sẽ không được tin và không được dùng. Độ chính xác không quan trọng bằng **khả năng hành động trên kết quả** |
| **B2B vs B2C** | B2B: giá trị cao, người dùng là chuyên gia có khả năng đánh giá. B2C: giá trị chỉ hiện khi kết quả **không cần giải thích** |

### 2.8 Kiểm soát và khả năng kiểm toán

| | |
|---|---|
| **Cơ chế** | Ghi log, phân quyền, ràng buộc quy trình, lưu vết bất biến |
| **Giá trị** | Giảm rủi ro tuân thủ, giảm chi phí kiểm toán, giảm gian lận |
| **KPI** | Thời gian chuẩn bị kiểm toán; số phát hiện kiểm toán; % hành động có thể truy vết |
| **Phản biện** | Kiểm soát làm chậm công việc; nếu lợi ích tuân thủ nhỏ hơn chi phí ma sát, người dùng sẽ tìm đường vòng |
| **B2B vs B2C** | Gần như thuần B2B. B2C chỉ quan tâm khi liên quan quyền riêng tư hoặc tiền |

### 2.9 Kết nối và khả năng tương tác

| | |
|---|---|
| **Cơ chế** | API, chuẩn mở, connector, webhook |
| **Giá trị** | Loại bỏ nhập liệu trùng lặp, giữ dữ liệu đồng bộ, mở khả năng ghép nối |
| **KPI** | Số tích hợp đang hoạt động; % dữ liệu được đồng bộ tự động; thời gian triển khai tích hợp |
| **Phản biện** | Tích hợp nhiều nhưng nông (chỉ đồng bộ một chiều, theo lô) tạo cảm giác đã kết nối mà thực tế vẫn lệch dữ liệu |
| **B2B vs B2C** | B2B: yếu tố quyết định. B2C: chỉ quan tâm khi người dùng phải nhập lại dữ liệu |

### 2.10 Cá nhân hóa

| | |
|---|---|
| **Cơ chế** | Điều chỉnh nội dung, giao diện, luồng theo từng người |
| **Giá trị** | Giảm thời gian tìm, tăng mức độ liên quan, tăng tương tác |
| **KPI** | Tỷ lệ chấp nhận gợi ý; thời gian đến giá trị; tương tác trên mỗi phiên |
| **Phản biện** | Cá nhân hóa quá mức tạo "bong bóng" và gây cảm giác bị theo dõi — đặc biệt nhạy ở B2C |
| **B2B vs B2C** | B2C: đòn bẩy chính. B2B: giá trị thấp, vai trò chủ yếu là giảm thời gian tìm kiếm |

### 2.11 Học hỏi và cải tiến liên tục

| | |
|---|---|
| **Cơ chế** | Vòng phản hồi: dùng → dữ liệu → cải tiến → dùng tốt hơn |
| **Giá trị** | Sản phẩm tốt lên theo thời gian, giảm chi phí vận hành theo thời gian |
| **KPI** | Tốc độ ra bản phát hành; tỷ lệ tính năng được dùng; thời gian từ phát hiện đến sửa |
| **Phản biện** | Nếu vòng phản hồi không khép kín (không ai đọc phản hồi, không ai sửa), "cải tiến liên tục" chỉ là khẩu hiệu |
| **B2B vs B2C** | B2B: phản hồi qua ticket, QBR, đối thoại trực tiếp. B2C: phản hồi qua hành vi, không qua lời nói |

### 2.12 Tài sản số và nguồn doanh thu mới

| | |
|---|---|
| **Cơ chế** | Dữ liệu và nền tảng trở thành tài sản có thể sinh lời |
| **Giá trị** | Doanh thu mới (dữ liệu, API, marketplace), định giá cao hơn, lợi thế cạnh tranh |
| **KPI** | % doanh thu từ dữ liệu/nền tảng; giá trị dữ liệu được khai thác; số đối tác trên nền tảng |
| **Phản biện** | Hầu hết doanh nghiệp **không** có mô hình kinh doanh cho dữ liệu; "data là dầu mỏ" là ẩn dụ, không phải kế hoạch |
| **B2B vs B2C** | B2B: hiện thực hơn (API, benchmark, dữ liệu ngành). B2C: chủ yếu là dữ liệu quảng cáo — và đang bị siết bởi quy định quyền riêng tư |

### Bảng tổng hợp 12 nhóm

| # | Nhóm giá trị | Chỉ số cốt lõi | Trọng số B2B | Trọng số B2C |
|---|--------------|----------------|:------------:|:------------:|
| 1 | Tự động hoá | Giờ công tiết kiệm | Cao | Ẩn |
| 2 | Nén thời gian | Cycle time | Cao | Cao |
| 3 | Giảm sai sót | Error rate | Cao | Trung bình |
| 4 | Khả năng hiển thị | Time-to-insight | Rất cao | Ẩn |
| 5 | Phối hợp | Số vòng trao đổi | Cao | Thấp |
| 6 | Tách quy mô | Chi phí/giao dịch | Cao | Ẩn |
| 7 | Hỗ trợ quyết định | Độ chính xác dự báo | Cao | Trung bình |
| 8 | Kiểm soát / kiểm toán | Số phát hiện kiểm toán | Rất cao | Thấp |
| 9 | Kết nối | Số tích hợp | Rất cao | Thấp |
| 10 | Cá nhân hóa | Tỷ lệ chấp nhận | Thấp | Rất cao |
| 11 | Học hỏi liên tục | Tốc độ phát hành | Cao | Cao |
| 12 | Tài sản số | % doanh thu mới | Trung bình | Thấp |

---

<a id="3"></a>
## 3. Bản đồ giá trị theo loại phần mềm

| Loại | Giá trị chính | Người hưởng lợi chính | KPI điển hình | Rủi ro giá trị |
|------|---------------|------------------------|---------------|----------------|
| **ERP** | Tích hợp dữ liệu toàn doanh nghiệp, chuẩn hóa quy trình, kiểm soát | CFO, COO, Kế toán trưởng | Thời gian đóng sổ, độ chính xác tồn kho, chi phí vận hành | Triển khai dài, tùy biến quá nhiều, khó nâng cấp |
| **CRM** | Quản lý quan hệ, dự báo bán hàng, nhất quán dữ liệu khách | CRO, Giám đốc bán hàng, Marketing | Win rate, forecast accuracy, adoption của rep | Rep không nhập liệu → dữ liệu giả, dự báo sai |
| **ITSM** | Kiểm soát sự cố, SLA, quản lý thay đổi | CIO, Trưởng bộ phận IT | MTTR, SLA compliance, số sự cố lặp lại | Quy trình nặng hơn vấn đề |
| **HRM / HCM** | Quản lý vòng đời nhân sự, tuân thủ lao động | CHRO, Trưởng phòng Nhân sự | Time-to-hire, eNPS, chi phí hành chính/người | Nhân viên thấy thêm việc, không thấy lợi |
| **BI / Analytics** | Chuyển dữ liệu thành quyết định | CFO, CDO, Giám đốc chức năng | Time-to-insight, % quyết định dựa trên dữ liệu | Dashboard nhiều, hành động ít |
| **Công cụ cộng tác** | Giảm chi phí phối hợp, giữ tri thức | Toàn bộ tổ chức, COO | Số kênh, thời gian phản hồi, mức độ tham gia | Phân mảnh kênh, quá tải thông báo |
| **Bảo mật** | Giảm rủi ro, đáp ứng tuân thủ | CISO, CIO, HĐQT | Số sự cố, thời gian phát hiện, điểm tuân thủ | Đầu tư không thấy kết quả (vì không có sự cố) |
| **DevOps / hạ tầng** | Tăng tốc độ giao hàng, giảm lỗi triển khai | CTO, VP Engineering | Deployment frequency, change failure rate, MTTR | Công cụ nhiều, kỷ luật ít |
| **Vertical SaaS** (y tế, giáo dục, xây dựng, logistics) | Nghiệp vụ chuyên sâu, tuân thủ ngành | Trưởng bộ phận nghiệp vụ | Chỉ số đặc thù ngành | Phụ thuộc quy định, khó mở rộng |
| **Nền tảng dữ liệu / AI** | Dự báo, tự động hóa quyết định, cá nhân hóa | CDO, CPO, Data team | Độ chính xác mô hình, thời gian triển khai mô hình | Mô hình không được tin, không được vận hành |
| **Low-code / no-code** | Cho người nghiệp vụ tự xây công cụ | Trưởng bộ phận, IT | Số ứng dụng nội bộ, thời gian ra mắt | Bùng nổ ứng dụng rác, nợ kỹ thuật ẩn |
| **Ứng dụng tiêu dùng** (mạng xã hội, giải trí, tiện ích) | Tiện lợi, kết nối, giải trí, bản sắc | Người dùng cuối | DAU/MAU, retention, session length | Mất người dùng sau lần đầu |

---

<a id="4"></a>
## 4. B2B — Mười bốn vai trò và điều họ thực sự quan tâm

### Nguyên tắc đọc bảng

Mỗi vai trò có ba lớp quan tâm, và lớp thứ ba thường quyết định:

| Lớp | Nội dung | Có nói ra không |
|-----|----------|-----------------|
| **1. Chỉ số công việc** | KPI họ bị đo | Có, nói rõ |
| **2. Rủi ro nghề nghiệp** | Điều có thể làm họ mất uy tín | Ít khi nói |
| **3. Lợi ích cá nhân** | Điều họ muốn đạt được | Gần như không bao giờ nói |

### 4.1 Bảng vai trò đầy đủ

| Vai trò | KPI họ bị đo | Câu hỏi đầu tiên họ hỏi | Bằng chứng họ cần | Objection điển hình | Điều không nói ra |
|---------|--------------|--------------------------|-------------------|---------------------|-------------------|
| **CEO** | Tăng trưởng, định giá, vị thế cạnh tranh | "Cái này có đổi quỹ đạo của công ty không?" | Câu chuyện cấp hội đồng, phương án chiến lược, case study cùng ngành | "Đây có phải xao nhãng chiến lược?" | Sợ đặt cược sai và không có đường lùi |
| **CFO** | Biên lợi nhuận, dòng tiền, độ dự báo được | "Hoàn vốn bao lâu, tổng chi phí sở hữu là bao nhiêu?" | Mô hình tài chính có phân tích độ nhạy, điều khoản hợp đồng | "Chi phí này sẽ leo thang" / "Không được vốn hóa" | Sợ bị chất vấn trước hội đồng vì con số không đứng vững |
| **CTO** | Kiến trúc, tốc độ giao hàng, nợ kỹ thuật | "Có mở rộng được không, có tích hợp được không, có khóa tôi vào không?" | Tài liệu kiến trúc, benchmark, kiến trúc tham chiếu | "Chúng tôi tự xây được" | Sợ mất quyền kiểm soát kiến trúc của mình |
| **CIO** | Danh mục hệ thống, chi phí IT/người, tiến độ dự án | "Nó có khớp danh mục hiện tại và IT có nuôi được không?" | Bản đồ tích hợp, TCO, đánh giá bảo mật | "Thêm một hệ thống nữa để quản lý" | Sợ bị xem là trung tâm chi phí, không phải đối tác chiến lược |
| **CISO** | Mức độ rủi ro, tuân thủ, số sự cố | "Bán kính ảnh hưởng nếu bị xâm nhập là bao nhiêu?" | SOC2, pentest, DPA, luồng dữ liệu, lưu trú dữ liệu | "Dữ liệu không được ra khỏi nước" | Sợ một sự cố mang tên mình |
| **COO** | Thông lượng, SLA, chi phí đơn vị | "Nó bỏ bớt việc hay thêm việc?" | Bản đồ quy trình trước/sau, kết quả pilot | "Đội của tôi sẽ phản đối" | Sợ đội vận hành phản ứng và mất ổn định |
| **CRO / VP Sales** | Doanh thu, win rate, chu kỳ bán | "Nó giúp rep bán nhanh hơn hay làm rep chậm lại?" | Dữ liệu adoption của rep, thời gian tiết kiệm thực tế | "Rep sẽ không chịu nhập liệu" | Sợ bị hỏi vì sao dự báo sai |
| **CHRO** | Gắn kết, giữ chân, tuyển dụng | "Nó cải thiện trải nghiệm nhân viên hay thêm thủ tục?" | Tác động lên eNPS, giờ hành chính tiết kiệm | "Nhân viên đã có quá nhiều hệ thống" | Sợ sáng kiến thất bại làm mất uy tín |
| **CDO / Trưởng bộ phận dữ liệu** | Chất lượng dữ liệu, quản trị, thời gian ra insight | "Nó làm dữ liệu tốt lên hay tạo thêm silo?" | Lineage, quản trị, độ trễ, mô hình dữ liệu | "Lại thêm một nguồn dữ liệu nữa" | Sợ mất vai trò trung tâm về dữ liệu |
| **CPO / VP Product** | Activation, retention, time-to-market | "Nó cải thiện vòng lặp sản phẩm hay tạo phụ thuộc?" | Kết quả thử nghiệm, độ trễ, chi phí chuyển đổi | "Phụ thuộc vendor quá lớn" | Sợ roadmap bị vendor chi phối |
| **VP Engineering** | Tiến độ giao hàng, on-call, trải nghiệm lập trình viên | "Nó làm kỹ sư nhanh hơn hay thêm việc bảo trì?" | Tác động lên DORA metrics | "Lại thêm một thứ phải vận hành" | Sợ đội kiệt sức vì thêm công cụ |
| **Procurement** | Tuân thủ quy trình, tiết kiệm, hồ sơ | "Giá có bảo vệ được không, hợp đồng có sạch không?" | Benchmark giá, redline, danh sách tham chiếu | "Cần ba báo giá" | Sợ bị kiểm toán vì chọn nhà cung cấp không đúng quy trình |
| **Legal** | Trách nhiệm pháp lý, sở hữu trí tuệ, chấm dứt | "Rủi ro pháp lý lớn nhất là gì?" | MSA, DPA, điều khoản chấm dứt | "Trách nhiệm vô hạn" / "Tự động gia hạn" | Sợ điều khoản mơ hồ quay lại làm hại sau này |
| **End user** | Khối lượng việc, thời gian, lỗi | "Có làm ngày của tôi dễ hơn hay thêm click?" | Đồng nghiệp đang dùng, demo nhanh | "Tôi đã có cách làm rồi" | Sợ học thêm thứ mới rồi bị thay bằng thứ khác |
| **Champion** | Không có KPI chính thức — có động lực cá nhân | "Nếu thành công, tôi được gì? Nếu thất bại, tôi mất gì?" | Lộ trình thắng lợi cá nhân, bộ tài liệu để bảo vệ nội bộ | (Không phản đối — chỉ im lặng rút lui) | Sợ mang tiếng nếu dự án thất bại |

### 4.2 Ba nhóm vai trò theo loại quyền lực

Không phải mọi vai trò đều cần được thuyết phục theo cùng một cách. Chia thành ba nhóm:

| Nhóm | Thành viên | Quyền lực | Cách tiếp cận |
|------|-----------|-----------|---------------|
| **Nhóm quyết định** | CEO, CFO, CTO, CIO, COO, CRO | Phủ quyết hoặc phê duyệt ngân sách | Business case, giá trị chiến lược, mô hình tài chính |
| **Nhóm chặn** | CISO, Legal, Procurement, IT Operations | Có thể dừng deal mà không cần nói "không" | Loại bỏ rào cản trước, đừng để cuối |
| **Nhóm tạo giá trị** | End user, Champion, VP Engineering, CDO | Quyết định deal có được dùng hay không | Trải nghiệm, adoption, lộ trình thắng lợi cá nhân |

**Quy luật quan trọng:** nhóm quyết định quyết định **deal có được ký**. Nhóm tạo giá trị quyết định **deal có được gia hạn**. Nhóm chặn quyết định **deal có bị kéo dài ba tháng hay không**.

Do đó, một chiến lược chỉ tập trung vào CFO và CEO sẽ có tỷ lệ ký cao nhưng tỷ lệ gia hạn thấp. Một chiến lược chỉ tập trung vào end user sẽ có sản phẩm được yêu nhưng không có ngân sách.

### 4.3 Điều chỉnh theo quy mô doanh nghiệp

| Quy mô | Đặc điểm quyết định | Cách bán phù hợp |
|--------|---------------------|------------------|
| **Doanh nghiệp nhỏ (< 50 người)** | Một người vừa quyết vừa dùng; ngân sách là tiền của chủ | Bán như B2C cao cấp: nhanh, đơn giản, không cần procurement |
| **Doanh nghiệp vừa (50–500)** | Có bộ phận IT, có ngân sách theo phòng ban | Bán theo giá trị phòng ban + một người bảo trợ cấp lãnh đạo |
| **Doanh nghiệp lớn (500–5000)** | Buying center đầy đủ, procurement chuyên nghiệp | Bán theo chương trình: champion + business case + tuân thủ |
| **Tập đoàn (> 5000)** | Nhiều tầng phê duyệt, chính trị nội bộ, yêu cầu tuân thủ cao | Bán theo quan hệ cấp cao + pilot có kiểm soát + lộ trình nhiều năm |

### 4.4 Ba câu hỏi mà mọi vai trò B2B đều đang ngầm trả lời

Bất kể vai trò nào, khi một người B2B cân nhắc một phần mềm, họ đang trả lời ba câu:

1. **"Nếu cái này thành công, tôi được gì?"** — uy tín, thăng tiến, nhẹ nhàng hơn, quyền lực hơn.
2. **"Nếu cái này thất bại, tôi mất gì?"** — uy tín, vị trí, ngân sách năm sau, sự tin tưởng.
3. **"Nếu tôi không làm gì, có ai trách tôi không?"** — đây là câu quyết định phần lớn deal B2B bị trì hoãn. Không làm gì thường là lựa chọn an toàn nhất cho cá nhân, dù tệ nhất cho tổ chức.

> **Hệ quả cho người bán:** muốn đẩy nhanh deal, phải làm cho **việc không hành động trở nên rủi ro hơn việc hành động** — bằng chi phí của status quo, deadline bên ngoài, hoặc rủi ro cạnh tranh. Đây chính là vai trò của PAIN và FEAR trong [`pain-gain-fear-logic.md`](pain-gain-fear-logic.md).

---

<a id="5"></a>
## 5. B2C — Mười chân dung người dùng phần mềm cá nhân

Người dùng B2C không được phân loại theo chức danh. Họ được phân loại theo **động cơ sử dụng**. Một người có thể thuộc nhiều chân dung ở các app khác nhau, và chân dung có thể đổi theo thời gian.

### 5.1 Bảng mười chân dung

| # | Chân dung | Động cơ cốt lõi | Giá trị Sheth trội | Chỉ số thành công | Kiểu rời bỏ |
|---|-----------|-----------------|--------------------|--------------------|--------------|
| 1 | **Người dùng tiện ích** | Hoàn thành việc với ít công sức nhất | Functional | Thời gian đến giá trị; số thao tác | Rời ngay khi có app nhanh hơn |
| 2 | **Người dùng năng suất** | Kiểm soát, tiến bộ, không bỏ sót | Functional + Emotional | Task completion rate; streak | Rời khi cảm thấy không tiến bộ |
| 3 | **Người dùng kết nối** | Thuộc về, tương tác, không bị bỏ lại | Social | DAU/MAU; số tương tác | Rời khi nhóm rời đi |
| 4 | **Người dùng giải trí** | Kích thích, thoát khỏi thực tại | Emotional + Epistemic | Session length; số phiên/ngày | Rời khi nhàm chán |
| 5 | **Người dùng bản sắc** | Thể hiện gu, giá trị, vị thế | Social + Emotional | Chia sẻ; hồ sơ hoàn thiện | Rời khi cộng đồng thay đổi hoặc bị "phổ thông hóa" |
| 6 | **Người dùng học hỏi** | Hiểu biết, tò mò, kỹ năng mới | Epistemic | Nội dung hoàn thành; kỹ năng đạt được | Rời khi hết nội dung mới |
| 7 | **Prosumer / bán chuyên** | Chất lượng đầu ra ngang chuyên nghiệp | Functional + Epistemic | Chất lượng tác phẩm; bộ công cụ | Rời khi bị giới hạn bởi gói |
| 8 | **Người săn giá trị** | Mua được nhiều với ít tiền | Functional (giá) | Tỷ lệ dùng khuyến mãi; giá/giá trị | Rời ngay khi hết ưu đãi |
| 9 | **Người nhạy quyền riêng tư** | Kiểm soát dữ liệu cá nhân | Functional + Emotional (an tâm) | Tỷ lệ từ chối quyền; số lần xóa dữ liệu | Rời ngay khi có động thái thu thập dữ liệu |
| 10 | **Người dùng theo thói quen** | Không muốn thay đổi | Functional + Conditional | Retention; tần suất mở app | Rời muộn nhưng rời hẳn khi rời |

### 5.2 Điều người dùng B2C thực sự đánh giá (thứ tự thực tế)

Nghiên cứu về chấp nhận công nghệ (TAM — Davis, 1989; UTAUT — Venkatesh, 2003) cho thấy hai biến giải thích phần lớn hành vi: **cảm nhận hữu ích** và **cảm nhận dễ dùng**. Nhưng thứ tự thực tế khi người dùng cầm một app mới:

| Bước | Thời gian | Điều được đánh giá | Nếu thất bại |
|------|-----------|--------------------|--------------|
| 1 | 0–5 giây | Ảnh chụp màn hình, tên, icon, rating | Không tải |
| 2 | 5–30 giây | Thời gian đến giá trị đầu tiên | Thoát, không quay lại |
| 3 | 30 giây – 3 phút | Cần đăng ký không, cần quyền gì | Bỏ giữa onboarding |
| 4 | Ngày 1–3 | Có lý do quay lại không | Không mở lại lần hai |
| 5 | Tuần 1–4 | Có tạo được thói quen không | Churn im lặng |
| 6 | Tháng 1–3 | Có đáng tiền không | Hủy đăng ký |

**Điểm mấu chốt:** trong B2C, **ma sát ở bước 2 và 3 giết nhiều người dùng hơn là thiếu tính năng.** Trong B2B thì ngược lại — thiếu tính năng giết deal, ma sát được tha thứ vì người dùng không có lựa chọn.

### 5.3 Ba loại ma sát và cách xử lý

| Loại ma sát | Biểu hiện | Chi phí với người dùng | Cách xử lý |
|-------------|-----------|------------------------|------------|
| **Ma sát nhận thức** | Không hiểu phải làm gì | Phải suy nghĩ | Onboarding theo mục tiêu, không theo tính năng |
| **Ma sát thao tác** | Quá nhiều bước, quá nhiều trường | Phải làm nhiều | Giảm bước, mặc định hợp lý, cho phép bỏ qua |
| **Ma sát niềm tin** | Sợ mất dữ liệu, sợ bị tính tiền, sợ bị theo dõi | Phải lo lắng | Minh bạch giá, dễ hủy, giải thích quyền |

> **Nguyên tắc:** mỗi đơn vị ma sát bị loại bỏ ở B2C có giá trị cao hơn nhiều so với một tính năng mới. Đây là lý do các app hàng đầu tối ưu chuyển đổi liên tục thay vì thêm tính năng.

### 5.4 Điều người dùng B2C nói và điều họ làm

| Họ nói | Họ thực sự làm | Cách đọc đúng |
|--------|----------------|---------------|
| "Tôi cần nhiều tính năng hơn" | Dùng 5–10% tính năng | Đừng thêm tính năng; giảm lựa chọn |
| "Tôi sẽ trả tiền nếu cần" | Hủy khi hết dùng thử | Giá trị phải hiện trước khi hết trial |
| "Tôi quan tâm quyền riêng tư" | Bấm "đồng ý tất cả" | Quan tâm thật nhưng chỉ khi bị nhắc |
| "Tôi thích app này" | Vẫn cài app khác | Trung thành thấp — đo bằng retention, không bằng lời khen |

**Nguyên tắc nghiên cứu B2C:** hành vi > lời nói. Nếu chỉ có ngân sách cho một nghiên cứu, hãy làm **phân tích cohort retention** chứ không phải khảo sát hài lòng.

---

<a id="6"></a>
## 6. So sánh B2B vs B2C trong hành vi MUA phần mềm

Bảng dưới tập trung vào **đặc thù phần mềm**, không lặp lại các chiều chung đã có trong [`b2b-vs-b2c.md`](b2b-vs-b2c.md).

| # | Chiều | B2B | B2C |
|---|-------|-----|-----|
| 1 | **Nguồn phát hiện** | Giới thiệu, analyst, hội nghị, nội dung chuyên sâu, đối tác | App store, mạng xã hội, quảng cáo, bạn bè, tìm kiếm |
| 2 | **Cách đánh giá** | Demo có kịch bản, POC, đánh giá kiến trúc, tham chiếu khách hàng | Tải về dùng thử, đọc review, xem video |
| 3 | **Ý nghĩa của "dùng thử"** | POC có tiêu chí thành công, có người phụ trách, có thời hạn | Tải miễn phí, không cam kết, không ai theo dõi |
| 4 | **Ai thử** | Đội kỹ thuật hoặc một nhóm người dùng chọn lọc | Chính người mua |
| 5 | **Thời gian đánh giá** | 2 tuần – 6 tháng | 30 giây – 3 ngày |
| 6 | **Số người tham gia quyết định** | 3–7 (buying center) | 1–2 |
| 7 | **Yếu tố chặn** | Bảo mật, pháp lý, mua sắm, kiến trúc | Đăng ký, quyền truy cập, giá, niềm tin |
| 8 | **Ngân sách** | Có chu kỳ, có người sở hữu, có thể xin thêm | Tức thời, từ thu nhập, không có chu kỳ |
| 9 | **Đơn vị mua** | Seat, module, usage, hợp đồng | Gói tháng/năm, mua trong app, gói trọn đời |
| 10 | **Thương lượng giá** | Bắt buộc, có chiết khấu theo khối lượng | Gần như không, trừ khi gói năm |
| 11 | **Hợp đồng** | MSA, DPA, SLA, điều khoản chấm dứt, bảo hiểm trách nhiệm | Điều khoản dịch vụ, không đọc |
| 12 | **Chứng minh** | Case study định lượng, tham chiếu, kiểm toán bảo mật | Review, số lượt tải, xếp hạng, nội dung người dùng |
| 13 | **Rủi ro khi sai** | Mất tiền tổ chức + mất uy tín cá nhân | Mất tiền + mất thời gian + cảm giác bị lừa |
| 14 | **Tốc độ kỳ vọng phản hồi** | 24–48 giờ | Tức thì |
| 15 | **Kênh hỗ trợ kỳ vọng** | Account manager, kỹ sư hỗ trợ, SLA | Chat trong app, trung tâm trợ giúp, cộng đồng |
| 16 | **Đào tạo** | Có chương trình, có chứng chỉ, có người phụ trách | Tự học, không đọc hướng dẫn |
| 17 | **Yếu tố quyết định cuối cùng** | Niềm tin vào nhà cung cấp + khả năng triển khai | Cảm giác "cái này dễ và đáng" |

### 6.1 Ba khác biệt có hệ quả lớn nhất

**a) Trong B2B, người dùng không phải người mua. Trong B2C, họ là một.**

Hệ quả: B2B phải bán hai lần — một lần cho người ký, một lần cho người dùng. Nếu chỉ thắng người ký, sản phẩm thành shelfware. Nếu chỉ thắng người dùng, không có ngân sách.

**b) Trong B2B, rào cản nằm ở quy trình. Trong B2C, rào cản nằm ở khoảnh khắc.**

B2B mất ba tháng vì legal và procurement. B2C mất người dùng vì một form đăng ký bốn trường. Hai loại rào cản này đòi hai kỹ năng khác nhau: B2B cần quản lý dự án bán hàng; B2C cần tối ưu chuyển đổi.

**c) Trong B2B, việc không mua là an toàn. Trong B2C, việc không mua là bình thường.**

B2B phải chứng minh **vì sao phải thay đổi**. B2C phải chứng minh **vì sao phải quan tâm ngay bây giờ**. Đây là lý do B2B dùng business case, B2C dùng trigger và urgency.

### 6.2 Phễu mua phần mềm — hai hình dạng khác nhau

**B2B — phễu hình ống dài, nhiều van**

```
Nhận thức → Nội dung → Demo → POC → Business case → Bảo mật → Pháp lý → Mua sắm → Ký → Triển khai
   (nhiều tháng, nhiều người, nhiều điểm có thể dừng)
```

Đặc điểm: mỗi van có thể dừng deal. Tỷ lệ chuyển đổi quan trọng hơn tốc độ; nhưng tốc độ quyết định chi phí bán hàng.

**B2C — phễu hình phễu ngắn, một điểm nghẽn**

```
Thấy → Tải → Giá trị đầu tiên → Thói quen → Trả tiền
 (điểm nghẽn chính: giá trị đầu tiên; điểm nghẽn thứ hai: hủy đăng ký)
```

Đặc điểm: hầu hết người dùng rời ở bước 3. Tối ưu bước 3 có tác động lớn hơn mọi tối ưu khác cộng lại.

---

<a id="7"></a>
## 7. So sánh B2B vs B2C trong hành vi SỬ DỤNG phần mềm

Phần này quan trọng hơn phần mua, vì phần lớn giá trị — và phần lớn việc mất khách — xảy ra sau khi đã mua.

| # | Chiều | B2B | B2C |
|---|-------|-----|-----|
| 1 | **Tính tự nguyện** | Bị chỉ định dùng; không dùng có thể bị nhắc | Tự nguyện; không dùng thì xóa |
| 2 | **Động lực học** | Được đào tạo, có người hỗ trợ, có KPI | Tự học, không có ai hỗ trợ |
| 3 | **Tần suất** | Hàng ngày, theo ca, theo quy trình | Theo nhu cầu, có thể vài lần rồi bỏ |
| 4 | **Độ sâu sử dụng** | Rất nông (10–20% tính năng) nhưng bắt buộc | Có thể rất sâu nhưng không bắt buộc |
| 5 | **Khả năng chịu ma sát** | Cao — vì không có lựa chọn | Rất thấp — vì luôn có lựa chọn khác |
| 6 | **Hậu quả khi dùng sai** | Có thể ảnh hưởng dữ liệu, tiền, tuân thủ | Thường chỉ ảnh hưởng chính người dùng |
| 7 | **Kênh phản hồi** | Ticket, cuộc họp định kỳ, người phụ trách | Không phản hồi; chỉ đánh giá hoặc rời đi |
| 8 | **Cơ chế mất khách** | Không gia hạn, cắt seat, thay thế âm thầm | Hủy đăng ký, xóa app, không mở lại |
| 9 | **Dấu hiệu cảnh báo sớm** | Giảm đăng nhập, giảm seat hoạt động, ticket tăng | Không mở app 14 ngày, tắt thông báo, gỡ quyền |
| 10 | **Nhịp nâng cấp** | Theo lịch, có kiểm thử, có thông báo | Tự động, người dùng không biết |
| 11 | **Tùy biến** | Nhiều, do đội triển khai làm | Gần như không, hoặc rất nhẹ |
| 12 | **Kỳ vọng hỗ trợ** | Có SLA, có người chịu trách nhiệm | Không kỳ vọng hỗ trợ, chỉ kỳ vọng nó chạy |
| 13 | **Tác động xã hội trong tổ chức** | Có — người dùng giỏi được hỏi, người yếu bị bỏ lại | Không — trừ app mạng xã hội |
| 14 | **Thời điểm hình thành thói quen** | 2–8 tuần, có hỗ trợ | 3–21 ngày, không hỗ trợ |
| 15 | **Cái chết điển hình** | Không ai dùng nhưng vẫn trả tiền | Không ai trả tiền vì không ai dùng |

### 7.1 Nghịch lý adoption

| | B2B | B2C |
|---|---|---|
| **Dùng hay không** | Quyết định bởi **quản lý**, không bởi người dùng | Quyết định bởi **người dùng**, không bởi ai khác |
| **Mức độ sâu** | Quyết định bởi **người dùng**, không bởi quản lý | Quyết định bởi **giá trị cảm nhận** |
| **Hệ quả** | B2B có thể đạt 100% "adoption" trên giấy và 15% adoption thật | B2C có thể có 0% adoption dù sản phẩm tốt |

> **Kết luận:** chỉ số adoption trong B2B **luôn bị thổi phồng** vì được đo bằng "đã cấp quyền" chứ không phải "đã dùng có ý nghĩa". Chỉ số cần đo là **số người dùng hoạt động hàng tuần trên tổng số được cấp quyền**, và **số tác vụ cốt lõi hoàn thành**.

### 7.2 Bốn mức độ sử dụng và cách xử lý

| Mức | Đặc điểm | B2B: cách xử lý | B2C: cách xử lý |
|-----|-----------|-----------------|-----------------|
| **Không dùng** | Được cấp quyền nhưng không mở | Tìm hiểu vì sao — thiếu đào tạo, thiếu tích hợp, hoặc phản đối chính trị | Không cần xử lý; đây là mặc định, phải thiết kế để vượt qua |
| **Dùng hình thức** | Mở để hoàn thành nghĩa vụ | Tăng giá trị cá nhân cho người dùng, giảm công việc thừa | Phát hiện qua hành vi: mở rồi đóng trong 5 giây |
| **Dùng thực chất** | Dùng cho công việc thật | Mở rộng sang quy trình liền kề | Tạo lý do quay lại hàng ngày |
| **Dùng sâu** | Tự tạo quy trình quanh công cụ | Biến thành champion, mở rộng nội bộ | Chuyển sang gói trả tiền hoặc giới thiệu |

### 7.3 Hình thành thói quen — áp dụng cho cả hai nhưng khác cơ chế

Mô hình Hooked (Eyal) gồm bốn bước: **kích hoạt → hành động → phần thưởng biến thiên → đầu tư**. Khác biệt khi áp dụng:

| Bước | B2B | B2C |
|------|-----|-----|
| **Kích hoạt** | Bên ngoài: email, nhắc việc, quy trình bắt buộc | Bên ngoài: thông báo; bên trong: cảm giác cần |
| **Hành động** | Phải đơn giản vì người dùng không chọn | Phải cực đơn giản vì người dùng sẽ bỏ |
| **Phần thưởng biến thiên** | Khó — công việc ít biến thiên; dùng tiến độ, thành tích | Dễ — nội dung mới, tương tác, phần thưởng ngẫu nhiên |
| **Đầu tư** | Cấu hình, dữ liệu, tích hợp → khóa chặt | Dữ liệu cá nhân, lịch sử, kết nối xã hội → khóa chặt |

> **Cảnh báo đạo đức:** các cơ chế gây nghiện hoạt động rất tốt ở B2C nhưng dễ gây hại. Với phần mềm doanh nghiệp, tối ưu cho "thời gian trong app" là sai mục tiêu — mục tiêu đúng là **giảm thời gian trong app để hoàn thành việc**. Đây là nghịch lý cốt lõi giữa B2B và B2C: **B2B bán thời gian tiết kiệm; B2C bán thời gian tiêu thụ.**

---

<a id="8"></a>
## 8. Mô hình giá và hệ quả tâm lý

### 8.1 Các mô hình giá

| Mô hình | Cơ chế | Phù hợp | Rủi ro |
|---------|--------|---------|--------|
| **Mua trọn đời (perpetual)** | Trả một lần, dùng mãi | Phần mềm cài đặt, thị trường ít đổi | Không có doanh thu định kỳ; khó cập nhật |
| **Thuê bao theo người (per seat)** | Trả theo số người dùng | Công cụ cộng tác, CRM, HRM | Khuyến khích chia sẻ tài khoản; khách giảm seat |
| **Thuê bao theo mức dùng (usage)** | Trả theo khối lượng | Hạ tầng, API, AI | Khó dự báo chi phí; khách sợ hóa đơn sốc |
| **Freemium** | Miễn phí có giới hạn, trả tiền để mở | B2C, PLG | Chi phí phục vụ người dùng miễn phí; tỷ lệ chuyển đổi thấp |
| **Dùng thử (trial)** | Miễn phí có thời hạn | B2B, B2C | Người dùng chờ hết hạn rồi bỏ |
| **Theo kết quả (outcome-based)** | Trả theo kết quả đạt được | B2B trưởng thành | Khó đo, khó xác định nguyên nhân |
| **Theo gói chức năng (tiered)** | Nhiều gói theo tính năng | Cả hai | Phân mảnh; khách mua gói thấp rồi phàn nàn thiếu tính năng |

### 8.2 Hệ quả tâm lý của từng mô hình

| Mô hình | Cảm giác của khách | Cách giảm phản kháng |
|---------|--------------------|-----------------------|
| Perpetual | "Mua đứt, yên tâm" | Nêu rõ chi phí nâng cấp và hỗ trợ |
| Per seat | "Mỗi người là một khoản phí" → giảm seat, chia sẻ tài khoản | Giá theo giá trị sử dụng, không theo đầu người; hoặc seat tối thiểu |
| Usage | "Không biết tháng sau tốn bao nhiêu" → lo lắng | Trần chi phí, cảnh báo ngưỡng, dự báo |
| Freemium | "Miễn phí là đủ" → không chuyển đổi | Đặt giới hạn ở đúng điểm giá trị, không ở điểm chức năng |
| Trial | "Để hết hạn rồi tính" → không đầu tư | Đưa giá trị trong 3 ngày đầu; nhắc mốc thời gian |
| Outcome | "Nếu không đạt thì sao?" | Định nghĩa kết quả rõ, có cơ chế xác minh |

### 8.3 Ba nguyên tắc định giá phần mềm

1. **Định giá theo giá trị, không theo chi phí.** Chi phí phục vụ một khách hàng phần mềm gần như không liên quan đến giá trị họ nhận được. Giá phải neo vào giá trị, không vào hạ tầng.

2. **Đơn vị định giá phải lớn lên cùng khách hàng.** Nếu đơn vị định giá không tăng khi khách thành công, bạn đang bao cấp cho sự tăng trưởng của họ. Seat và usage làm được điều này; gói cố định thì không.

3. **Giá là một phần của định vị.** Giá quá thấp ở B2B tạo nghi ngờ về độ tin cậy và mức độ nghiêm túc. Giá quá thấp ở B2C có thể là chiến lược, nhưng phá hủy khả năng định vị cao cấp về sau.

---

<a id="9"></a>
## 9. Các dạng thất bại giá trị và cách chẩn đoán

### 9.1 B2B — sáu dạng thất bại

| Dạng | Biểu hiện | Nguyên nhân gốc | Cách chẩn đoán | Cách sửa |
|------|-----------|-----------------|----------------|----------|
| **Shelfware** | Đã mua, đã trả tiền, gần như không dùng | Mua vì giấy phép tập trung, không vì nhu cầu | Tỷ lệ người dùng hoạt động tuần / số được cấp quyền | Onboarding theo vai trò, gắn với KPI phòng ban |
| **Adoption nông** | Dùng 10% tính năng, chỉ phần bắt buộc | Không đào tạo, không có use case mở rộng | Phân bố tác vụ theo tính năng | Chọn 3 use case giá trị cao, làm sâu |
| **Thất bại tích hợp** | Dữ liệu lệch, phải nhập tay hai lần | Tích hợp nông (chỉ đồng bộ một chiều) | Đo % dữ liệu phải sửa tay | Tích hợp hai chiều, kiểm thử dữ liệu |
| **Chi phí ẩn** | TCO cao hơn dự kiến 2–3 lần | Tùy biến, tích hợp, đào tạo, nhân sự vận hành | Tính lại TCO sau 6 tháng | Đàm phán lại phạm vi; chuẩn hóa quy trình |
| **Rủi ro gia hạn** | Không phàn nàn nhưng không tái ký | Không chứng minh được giá trị | Khảo sát người dùng cuối, không khảo sát người mua | Báo cáo giá trị định kỳ (QBR) có số liệu |
| **Bị thay thế âm thầm** | Đội dùng công cụ khác không chính thức | Sản phẩm không khớp quy trình thật | Phát hiện shadow IT, phân tích log truy cập | Thu hẹp khoảng cách fit hoặc chấp nhận tích hợp |

### 9.2 B2C — sáu dạng thất bại

| Dạng | Biểu hiện | Nguyên nhân gốc | Cách chẩn đoán | Cách sửa |
|------|-----------|-----------------|----------------|----------|
| **Cài rồi bỏ** | Tải nhiều, mở một lần | Giá trị đầu tiên đến quá muộn | Tỷ lệ mở lại trong 7 ngày | Giảm thời gian đến giá trị; bỏ đăng ký bắt buộc |
| **Mất ở onboarding** | Rời giữa luồng đăng ký | Quá nhiều bước, quá nhiều quyền | Phân tích phễu theo từng bước | Giảm trường, cho phép bỏ qua, giải thích quyền |
| **Churn im lặng** | Không hủy, nhưng không dùng | Không có lý do quay lại | Cohort retention theo tuần | Tạo vòng lặp giá trị định kỳ |
| **Mệt mỏi thông báo** | Tắt thông báo | Thông báo không liên quan | Tỷ lệ tắt thông báo, tỷ lệ mở | Cá nhân hóa, giảm tần suất, cho chọn loại |
| **Mệt mỏi đăng ký** | Hủy sau khi hết ưu đãi | Giá trị không đủ để trả giá đầy đủ | Tỷ lệ giữ chân sau khi hết ưu đãi | Chứng minh giá trị trong giai đoạn ưu đãi |
| **Khủng hoảng niềm tin** | Đánh giá xấu, rời hàng loạt | Thay đổi điều khoản, thu thập dữ liệu, lỗi bảo mật | Phân tích đánh giá, tỷ lệ xóa tài khoản | Minh bạch, cho kiểm soát dữ liệu, xin lỗi đúng cách |

### 9.3 Bảng chẩn đoán nhanh

| Câu hỏi | Nếu "không" | Nếu "có" nhưng vẫn thất bại |
|---------|-------------|------------------------------|
| Người dùng có hoàn thành được tác vụ cốt lõi trong phiên đầu không? | Vấn đề ở onboarding, không phải ở sản phẩm | Sản phẩm không khớp công việc thật (task-technology fit) |
| Họ có quay lại mà không được nhắc không? | Không có vòng lặp giá trị | Giá trị có nhưng chưa đủ mạnh để thành thói quen |
| Họ có giới thiệu cho người khác không? | Giá trị dưới ngưỡng kể lại | Giá trị tốt nhưng thiếu cơ chế chia sẻ |
| Khi giá tăng, họ có ở lại không? | Giá trị chưa đủ để neo giá | Định vị chưa rõ, đang cạnh tranh bằng giá |

---

<a id="10"></a>
## 10. Phương trình giá trị phần mềm

Một cách gọn để chẩn đoán vì sao một sản phẩm phần mềm thắng hoặc thua:

```
                    Kết quả đạt được  ×  Độ sâu sử dụng  ×  Niềm tin
Giá trị  =  ─────────────────────────────────────────────────────────
                Công sức học  +  Chi phí  +  Rủi ro chuyển đổi
```

### 10.1 Ý nghĩa từng số hạng

| Số hạng | Nội dung | Cách tăng | Cách giảm |
|---------|----------|-----------|-----------|
| **Kết quả** | Mức độ giải quyết công việc thật | Fit với nghiệp vụ; giải quyết nút thắt thật | — |
| **Độ sâu sử dụng** | Tỷ lệ tính năng cốt lõi thực sự được dùng | Onboarding, đào tạo, use case rõ | — |
| **Niềm tin** | Tin rằng nó chạy đúng, an toàn, không phản bội | SLA, bảo mật, minh bạch, lịch sử | — |
| **Công sức học** | Thời gian và nỗ lực để dùng được | — | Thiết kế, mặc định, mẫu, hướng dẫn tại chỗ |
| **Chi phí** | Tiền phải trả | — | Mô hình giá phù hợp, gói nhỏ |
| **Rủi ro chuyển đổi** | Mất mát nếu phải đổi đi hoặc đổi đến | — | Nhập dữ liệu dễ, xuất dữ liệu dễ, cam kết chuyển đổi |

### 10.2 Trọng số khác nhau giữa B2B và B2C

| Số hạng | Trọng số B2B | Trọng số B2C | Lý do |
|---------|:------------:|:------------:|-------|
| Kết quả | Rất cao | Cao | B2B mua để đạt mục tiêu tổ chức; B2C mua để giải quyết việc trước mắt |
| Độ sâu sử dụng | Rất cao | Trung bình | B2B trả tiền theo seat nên adoption quyết định gia hạn |
| Niềm tin | Rất cao | Cao | B2B có tuân thủ và dữ liệu nhạy cảm; B2C sợ bị lừa và bị theo dõi |
| Công sức học | Trung bình | Rất cao | B2B có đào tạo; B2C không có ai hỗ trợ |
| Chi phí | Trung bình | Cao | B2B tính theo ngân sách; B2C tính theo cảm giác |
| Rủi ro chuyển đổi | Cao | Trung bình | B2B mất dữ liệu và quy trình; B2C mất chút thói quen |

**Hệ quả chiến lược:**

- **B2B thắng bằng tử số:** chứng minh kết quả, tăng độ sâu sử dụng, xây niềm tin.
- **B2C thắng bằng mẫu số:** giảm công sức học, giảm ma sát, giảm cảm giác rủi ro.

Đây là lý do hai loại sản phẩm cùng ngành có thể cần hai đội sản phẩm với hai bộ kỹ năng khác nhau hoàn toàn.

---

<a id="11"></a>
## 11. Checklist chẩn đoán theo vai trò

### 11.1 Trước cuộc gặp B2B

```markdown
□ Vai trò này bị đo bằng KPI gì? (ghi rõ con số họ đang bị áp)
□ Rủi ro nghề nghiệp lớn nhất của họ trong dự án này là gì?
□ Ai có thể phủ quyết họ? Họ cần bảo vệ trước ai?
□ Loại bằng chứng nào thuyết phục họ? (mô hình tài chính / kiến trúc / bảo mật / tham chiếu)
□ Họ đã từng thất bại với sản phẩm tương tự chưa? Vì sao?
□ "Không làm gì" có an toàn với họ không? Nếu có, cần tạo lý do hành động.
□ Có champion nào đang chịu trách nhiệm cá nhân chưa?
```

### 11.2 Trước khi ra mắt B2C

```markdown
□ Người dùng mất bao nhiêu giây để đạt giá trị đầu tiên?
□ Có bao nhiêu bước trước khi dùng được? Bước nào có thể bỏ?
□ Quyền truy cập nào thực sự cần thiết ngay? Quyền nào có thể xin sau?
□ Giá có hiển thị rõ trước khi đăng ký không? Hủy có dễ không?
□ Có lý do quay lại vào ngày mai không? Ngày thứ bảy?
□ Người dùng sẽ kể lại cho ai, bằng câu gì?
□ Nếu người dùng chỉ mở app một lần, họ có được gì không?
```

### 11.3 Chẩn đoán sau khi đã có khách

```markdown
□ Tỷ lệ người dùng hoạt động hàng tuần / tổng số được cấp quyền?
□ Tác vụ cốt lõi nào được hoàn thành nhiều nhất? Tác vụ nào gần như bằng không?
□ Thời gian trung bình từ đăng nhập đến khi hoàn thành tác vụ cốt lõi?
□ Có bao nhiêu người dùng tạo cấu hình/tích hợp/dữ liệu riêng? (dấu hiệu đầu tư)
□ Khi giá tăng 20%, tỷ lệ rời bỏ là bao nhiêu?
□ Người dùng có giới thiệu không? Tỷ lệ giới thiệu?
□ Nếu tắt sản phẩm trong một tuần, có ai phàn nàn không? (kiểm tra giá trị thật)
```

---

<a id="12"></a>
## 12. Tóm tắt một trang

### Giá trị phần mềm đến từ đâu

| Nguồn | Cơ chế | Đo bằng |
|-------|--------|---------|
| Tự động hóa | Thay lao động lặp lại | Giờ công tiết kiệm |
| Nén thời gian | Rút ngắn chu kỳ | Cycle time |
| Giảm biến động | Chuẩn hóa, ràng buộc | Error rate |
| Hiển thị | Biến ẩn thành thấy | Time-to-insight |
| Phối hợp | Giảm chi phí giao tiếp | Số vòng trao đổi |
| Tách quy mô | Tăng trưởng không tăng chi phí tuyến tính | Chi phí/giao dịch |
| Hỗ trợ quyết định | Mô hình hóa, dự báo | Độ chính xác dự báo |
| Kiểm soát | Log, phân quyền, lưu vết | Số phát hiện kiểm toán |
| Kết nối | API, chuẩn mở | Số tích hợp hoạt động |
| Cá nhân hóa | Điều chỉnh theo người | Tỷ lệ chấp nhận |
| Học hỏi | Vòng phản hồi khép kín | Tốc độ phát hành |
| Tài sản số | Dữ liệu sinh lời | % doanh thu mới |

### Hai loại khách, hai cấu trúc

| | **B2B** | **B2C** |
|---|---|---|
| **Mua vì** | Kết quả tổ chức + an toàn cá nhân | Kết quả tức thời + cảm giác + bản sắc |
| **Người quyết** | 3–7 vai trò, có người chặn | 1–2 người, không có người chặn |
| **Chu kỳ** | 2 tuần – 6 tháng | 30 giây – 3 ngày |
| **Chặn ở đâu** | Bảo mật, pháp lý, mua sắm | Đăng ký, quyền, giá, niềm tin |
| **Thất bại điển hình** | Mua rồi không dùng, không gia hạn | Cài rồi bỏ, churn im lặng |
| **Thắng bằng** | Tử số: kết quả × adoption × niềm tin | Mẫu số: giảm công sức, chi phí, rủi ro |
| **Đo bằng** | NRR, adoption thật, time-to-value | Retention cohort, time-to-first-value, conversion |
| **Câu hỏi trung tâm** | "Vì sao phải thay đổi?" | "Vì sao phải quan tâm ngay?" |

### Ba câu để nhớ

1. **Phần mềm không bán chức năng, bán sự thay đổi hành vi.** Không có adoption thì không có giá trị, dù hợp đồng đã ký.
2. **B2B bán thời gian tiết kiệm; B2C bán thời gian tiêu thụ.** Hai mục tiêu này dẫn đến hai sản phẩm khác nhau, không thể tối ưu cùng lúc.
3. **Trong B2B, việc không hành động là an toàn cho cá nhân. Trong B2C, việc không hành động là mặc định.** Người bán phải phá vỡ hai trạng thái mặc định khác nhau bằng hai công cụ khác nhau.
