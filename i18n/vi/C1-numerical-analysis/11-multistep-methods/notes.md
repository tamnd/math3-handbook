---
title: "Ghi chú"
source: content/C1-numerical-analysis/11-multistep-methods/notes.md
source_hash: "cb1dd003"
translator: agent
reviewed_by: ""
---

## Lịch sử

J. C. Adams xây dựng các phương pháp hiện mà ngày nay mang tên ông để tính hình dạng của các giọt chất lỏng, và chúng xuất hiện trong một cuốn sách của F. Bashforth năm 1883 [@bashforth1883]. F. R. Moulton thêm các phương pháp ẩn năm 1926 cho các bài toán đạn đạo [@moulton1926], và dùng chúng làm bước hiệu chỉnh cho các phương pháp hiện. W. E. Milne làm cho các cặp dự báo và hiệu chỉnh trở nên phổ biến, với ước lượng sai số @eq:lmm-milne và phương pháp bậc 4 mang tên ông và tên Simpson [@hairer1993, Section III.1]. C. F. Curtiss và J. O. Hirschfelder đề xuất các công thức vi phân lùi năm 1952 cho các phương trình của động học hóa học, có các nghiệm gồm những phần tắt dần với tốc độ chênh nhau nhiều bậc độ lớn [@curtiss1952].

Lý thuyết tổng quát bắt đầu với G. Dahlquist năm 1956 [@dahlquist1956]. Ông chứng minh rằng một phương pháp nhất quán hội tụ khi và chỉ khi nó có tính ổn định không, và ông tìm ra rào cản về bậc. P. Henrici đưa lý thuyết này về dạng chuẩn trong cuốn sách năm 1962 của ông, cùng với phép phân tích sai số cho các giá trị khởi đầu và sai số làm tròn [@henrici1962]. Năm 1971, C. W. Gear viết chương trình đầu tiên được dùng rộng rãi có đổi đồng thời bước và bậc của các phương pháp Adams và BDF [@gear1971]. Năm 1972, C. W. Cryer chứng minh rằng BDF$k$ chỉ có tính ổn định không khi $k \le 6$ [@cryer1972].

## Đi tiếp từ đây

Chương 12 áp dụng các phương pháp của chương này cho $y' = \lambda y$ với $h \lambda$ cố định thay cho $h \to 0$. Điều này cho các miền ổn định tuyệt đối, rào cản Dahlquist thứ hai, và lý do vì sao các phương pháp BDF phù hợp với các bài toán cứng. Tập N4, Phương trình vi phân thường, nghiên cứu chính các nghiệm. Các chương trình lớn cho phương trình vi phân thường, và nhiều chương trình cho phương trình đạo hàm riêng theo phương pháp đường, dùng các phương pháp Adams có bậc thay đổi cho các bài toán không cứng và các phương pháp BDF cho các bài toán cứng.

## Sách khác

Hairer, Nørsett và Wanner [@hairer1993, Chapter III] trình bày đầy đủ các phương pháp đa bước, với bước thay đổi, dạng Nordsieck và chứng minh của rào cản. Henrici [@henrici1962] là nguồn kinh điển của phép phân tích sai số. Iserles [@iserles2009] và Süli và Mayers [@suli2003] cho các phần nhập môn ngắn ở mức của chương này, và Butcher [@butcher2016] đặt các phương pháp đa bước cạnh các phương pháp Runge-Kutta trong họ rộng hơn của các phương pháp tuyến tính tổng quát.
