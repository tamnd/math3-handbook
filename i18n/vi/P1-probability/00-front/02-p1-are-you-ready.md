---
title: Bạn đã sẵn sàng chưa?
source: content/P1-probability/00-front/02-p1-are-you-ready.md
source_hash: "a6987d96"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này kiểm tra các kỹ năng mà cuốn sách dùng từ N1 Giải tích và D1 Toán rời rạc, và một vài kỹ năng từ F1 Chứng minh. Bài có 15 câu hỏi. Hãy làm bằng bút chì, không dùng máy tính. Phần lớn mọi người cần khoảng 40 phút. Đáp án ở cuối sách, trong @sec:p1-answers, và mỗi đáp án ghi tên mục dạy kỹ năng đó.

Nếu bạn làm đúng từ 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn sai một câu, hãy đọc mục mà đáp án của nó ghi tên trước khi bạn đến chương của cuốn sách này cần đến kỹ năng đó. Các câu 1, 2 và 9 cần từ Chương 1 trở đi, câu 3 cần từ Chương 2, và câu 8 cần từ Chương 3. Các câu 4 và 5 cần cho Chương 4, và câu 11 cần cho các Chương 3, 4 và 6. Câu 10 cần cho các Chương 5 và 9, câu 12 cần cho Chương 6, và câu 13 cần cho các Chương 5 và 11. Câu 14 cần cho các Chương 10 và 11, câu 15 cần cho các Chương 11 và 12, và các câu 6 và 7 cần cho Chương 12.

## Phép đếm và xác suất hữu hạn

1. Tung năm đồng xu cân đối. Xác suất được đúng hai mặt ngửa là bao nhiêu?
2. Trong các số nguyên $1, 2, \ldots, 100$, có bao nhiêu số chia hết cho 2 hoặc cho 3?
3. Gieo hai con xúc xắc cân đối. Biết tổng là 8, xác suất con thứ nhất ra 6 là bao nhiêu? Các biến cố “con thứ nhất ra số chẵn” và “tổng là 7” có độc lập không?
4. Chọn ngẫu nhiên một hoán vị của $\{1, 2, \ldots, n\}$, với cả $n!$ hoán vị đồng khả năng. Một điểm bất động là một số $i$ mà hoán vị biến thành $i$. Tìm số điểm bất động kỳ vọng, bằng các biến chỉ thị.
5. Tung một đồng xu cân đối 100 lần, và gọi $X$ là số mặt ngửa. Tìm phương sai của $X$. Dùng bất đẳng thức Chebyshev để chặn $\mathbb{P}(|X - 50| \ge 10)$.

## Hệ thức truy hồi và đồ thị

6. Giải hệ thức truy hồi $a_n = a_{n - 1} + 2 a_{n - 2}$ với $n \ge 2$, với $a_0 = 0$ và $a_1 = 1$.
7. Trong đồ thị chu trình $C_6$, có bao nhiêu hành trình độ dài 2 từ một đỉnh cố định quay về chính nó? $C_6$ có hành trình khép kín độ dài lẻ không? Đồ thị nào trong $C_5$ và $C_6$ là đồ thị hai phía?

## Tập hợp và hàm

8. Cho $f : A \to B$ là một hàm, và cho $T, U \subseteq B$ và $S, S' \subseteq A$. Chứng minh rằng $f^{-1}(T \cap U) = f^{-1}(T) \cap f^{-1}(U)$ và $f^{-1}(B \setminus T) = A \setminus f^{-1}(T)$. Có phải $f(S \cap S') = f(S) \cap f(S')$ với mọi $f$ không? Hãy chứng minh hoặc đưa ra một phản ví dụ.

## Chuỗi, tích phân và giới hạn

9. Trong các chuỗi $\sum_{k \ge 1} \frac{1}{k^2}$, $\sum_{k \ge 1} \frac{1}{k}$ và $\sum_{k \ge 1} \frac{(-1)^{k + 1}}{k}$, chuỗi nào hội tụ? Chuỗi nào hội tụ tuyệt đối?
10. Với $|x| < 1$, tìm tổng của $\sum_{k \ge 1} k x^{k - 1}$. Suy ra giá trị của $\sum_{k \ge 1} k \left(\frac{1}{2}\right)^k$.
11. Tính $\int_0^\infty x e^{-2x} \, dx$.
12. Biết $\int_{-\infty}^\infty e^{-x^2} \, dx = \sqrt{\pi}$, hãy tính $\int_{-\infty}^\infty e^{-x^2 / 2} \, dx$.
13. Tìm $\lim_{n \to \infty} \left(1 - \frac{3}{n}\right)^n$.
14. Viết khai triển Taylor của $\ln(1 + x)$ tại 0 đến số hạng chứa $x^2$, với phần dư $o(x^2)$. Dùng nó để tìm giới hạn của $\left(1 + \frac{t}{\sqrt{n}}\right)^n e^{-t \sqrt{n}}$ khi $n \to \infty$, với $t$ thực cố định.
15. Dùng công thức Stirling để chứng tỏ rằng $\binom{2n}{n} / 4^n$ gần $\frac{1}{\sqrt{\pi n}}$ khi $n$ lớn. Ước lượng xác suất được đúng 50 mặt ngửa trong 100 lần tung một đồng xu cân đối.
