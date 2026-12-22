---
title: "Bạn đã sẵn sàng chưa?"
source: content/C9-cryptography/00-front/02-c9-are-you-ready.md
source_hash: "f9545156"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này kiểm tra các kỹ năng mà cuốn sách này dùng từ T1 Lý thuyết số sơ cấp, T4 Đường cong eliptic, P1 Xác suất, A5 Lý thuyết Galois, A4 Vành, A3 Nhóm và A1 Đại số tuyến tính. Nó có 15 câu hỏi, và mỗi câu chỉ cần vài dòng. Hãy làm với một cây bút chì và không dùng máy tính. Hầu hết mọi người cần khoảng 45 phút. Các đáp án ở cuối sách, trong @sec:c9-answers, và mỗi đáp án nêu tên mục dạy kỹ năng đó.

Nếu bạn làm đúng 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn làm sai một câu, hãy đọc mục mà đáp án của nó nêu tên trước khi đến chương của cuốn sách này cần mục đó. Các câu 8 đến 11 cần từ Chương 1 trở đi, và câu 12 cần từ Chương 3 trở đi. Câu 13 cần cho Chương 4, và các câu 1 đến 4 cần cho các Chương 2, 5 và 6. Các câu 5 đến 7 cần cho Chương 7, và các câu 14 và 15 cần cho Chương 10.

## Các số modulo n

1. Tìm $3^{100} \bmod 7$.
2. Tìm số $x$ với $0 \le x < 35$, $x \equiv 2 \pmod 5$ và $x \equiv 3 \pmod 7$.
3. Tìm cấp nhân của 2 modulo 11. Số 2 có phải là một căn nguyên thủy modulo 11 không?
4. Dùng tiêu chuẩn Euler để xác định 3 có phải là một số chính phương modulo 13 không. Nếu có, hãy tìm các căn bậc hai của nó.

## Đường cong eliptic

5. Cho $E$ là đường cong $y^2 = x^3 + x + 1$ trên $\mathbb{F}_5$. Tìm $(0, 1) + (2, 1)$ và $2(0, 1)$.
6. Đếm các điểm của $y^2 = x^3 - x$ trên $\mathbb{F}_7$. Đừng quên điểm $O$.
7. Cho một đường cong eliptic trên $\mathbb{F}_{101}$. Số điểm của nó nằm giữa hai số nguyên nào?

## Xác suất

8. Một thông điệp $m$ bằng 0 với xác suất 0.7 và bằng 1 với xác suất 0.3. Một bit khóa $k$ độc lập với $m$, và nó bằng 1 với xác suất 0.4. Bạn thấy $c = m \oplus k = 1$. Tìm xác suất để $m = 1$.
9. Tung một đồng xu cân đối 100 lần, và gọi $X$ là số lần ra mặt ngửa. Bất đẳng thức Chebyshev cho chặn nào đối với $\mathbb{P}(|X - 50| \ge 10)$?
10. Hai phân phối trên $\{1, 2, 3\}$ có các xác suất $(\frac12, \frac14, \frac14)$ và $(\frac13, \frac13, \frac13)$. Tìm khoảng cách biến phân toàn phần của chúng.
11. Một thuật toán thành công với xác suất $\frac14$ trong mỗi lần chạy, và các lần chạy độc lập với nhau. Trung bình nó cần bao nhiêu lần chạy cho đến lần thành công đầu tiên? Xác suất để cả 8 lần chạy đầu đều thất bại là bao nhiêu?

## Đại số

12. Cho $\mathbb{F}_4 = \{0, 1, \alpha, \alpha + 1\}$ với $\alpha^2 = \alpha + 1$. Tính $\alpha(\alpha + 1)$ và $(\alpha + 1)^2$.
13. Đa thức $x^2 - 1$ có bao nhiêu nghiệm trong $\mathbb{Z}/8\mathbb{Z}$? Một đa thức bậc 2 có thể có bao nhiêu nghiệm trong một trường?
14. Tìm chỉ số trong $\mathbb{Z}^2$ của nhóm con sinh bởi $(4, 1)$ và $(1, 3)$.
15. Lấy $(1, 3)$ trừ đi hình chiếu của nó lên $(4, 1)$. Tìm độ dài của kết quả, rồi nhân nó với độ dài của $(4, 1)$.
