---
title: "Ghi chú"
source: content/C7-combinatorial-optimization/10-lp-rounding/notes.md
source_hash: "4e3d2cf1"
translator: agent
reviewed_by: ""
---

## Lịch sử

Các bài báo đầu tiên về thuật toán tham lam cho phủ tập hợp có từ năm 1974 và 1975. Johnson nghiên cứu các phương pháp nhanh cho nhiều bài toán và so sánh kết quả xấu nhất với giá trị tối ưu [@johnson1974]. Một trong các bài toán của ông nói về các mệnh đề tuyển, và phương pháp cho nó có một tỉ số hằng số. Lovász so sánh phủ tham lam với phủ phân số [@lovasz1975b]. Chvátal chứng minh tỉ số $H_k$ cho mọi chi phí vào năm 1979 [@chvatal1979]. Các giá trị một nửa của bài toán quy hoạch cho phủ đỉnh là của Nemhauser và Trotter [@nemhausertrotter1975]. Hochbaum dùng bài toán đối ngẫu để làm tròn cho phủ tập hợp và phủ đỉnh [@hochbaum1982]. Bar-Yehuda và Even tìm ra phương pháp chỉ xem mỗi cạnh một lần [@baryehudaeven1981].

Raghavan và Thompson đưa ra phép làm tròn ngẫu nhiên hóa cho các đường đi trong một mạng [@raghavanthompson1987], và Raghavan cho thấy cách bỏ đồng xu [@raghavan1988]. Tỉ số $\frac34$ với đồng xu tốt hơn trong hai đồng xu là của Goemans và Williamson [@goemanswilliamson1994].

Agrawal, Klein và Ravi tìm ra các hào lớn lên cho rừng Steiner [@agrawalkleinravi1995]. Goemans và Williamson biến ý tưởng đó thành một phương pháp tổng quát [@goemanswilliamson1995a]. Hai pha cho bài toán đặt cơ sở phục vụ là của Jain và Vazirani [@jainvazirani2001]. Các góc cho những việc trên các máy là của Lenstra, Shmoys và Tardos [@lenstrashmoystardos1990], và phép làm tròn lặp là của Jain [@jain2001].

## Đi tiếp từ đây

Chương 11 của tập này thay bài toán quy hoạch tuyến tính bằng một bài toán quy hoạch với các vectơ, và làm tròn bằng một mặt phẳng ngẫu nhiên thay cho các đồng xu. Chương 12 dùng các lát cắt của Mục 10.6 với vế phải là 2 cho bài toán người bán hàng. Tập D14 có lý thuyết về các giới hạn. Hai bài viết của OpenAI từ tháng 9 năm 2026 thuộc chủ đề này, và cả hai đều là các tuyên bố chưa qua bình duyệt. Một bài tuyên bố rằng bài toán phủ đỉnh không có tỉ số nào dưới 2 nếu P và NP khác nhau [@openai2026az]. Bài kia tuyên bố ngưỡng chính xác $1 + \frac2e$ cho bài toán $k$-median mêtric, một bài toán gần với bài toán đặt cơ sở phục vụ [@openai2026median].

## Sách khác

[@williamsonshmoys2011] là cuốn sách chuẩn về việc thiết kế các thuật toán như vậy. Các Chương 1, 4, 5, 7 và 11 của sách trình bày các phương pháp của chương này. [@vazirani2001, Chapters 13 to 24] trình bày nhiều bài toán thuộc loại này, mỗi bài toán kèm bài toán quy hoạch của nó. [@lauravisingh2011] viết về phép làm tròn lặp và cũng dùng nó để chứng minh nhiều định lý chính xác.

Mathlib có phủ đỉnh dưới tên `SimpleGraph.IsVertexCover` và các số điều hòa dưới tên `harmonic` [@mathlib2026]. Theo những gì chúng tôi tìm thấy, nó không có bài toán quy hoạch tuyến tính nào cho các phủ và không có tỉ số nào của chương này. @exr:lpro-lean-cover chứng minh một trong các tỉ số đó.
