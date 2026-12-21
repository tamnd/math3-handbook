---
title: Bạn đã sẵn sàng chưa?
source: content/D1-discrete-mathematics/00-front/02-d1-are-you-ready.md
source_hash: "6c3c907a"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này xem xét các kỹ năng mà cuốn sách dùng từ F1 Chứng minh và từ đại số phổ thông. Bài có 15 câu hỏi. Hãy làm với bút chì và không dùng máy tính. Phần lớn mọi người cần khoảng 40 phút. Đáp án nằm ở cuối sách, trong @sec:d1-answers, và mỗi đáp án nêu tên mục của F1 dạy kỹ năng đó.

Nếu bạn làm đúng từ 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn sai một câu, hãy đọc mục mà đáp án của câu đó nêu tên trước khi bạn đến chương của cuốn sách này cần đến nó. Câu 1 đến 4 cần từ Chương 1 trở đi, và câu 5 cần trong Chương 8, 9 và 10. Câu 6 đến 9 cần trong gần như mọi chương, và nhất là trong Chương 3, 6 và 7. Câu 10 cần cho Chương 4 và 5, và câu 11 cần cho Mục 3.6 và 5.5. Câu 12 và 13 cần cho Chương 1 và 4. Câu 14 cần cho Chương 6, và câu 15 cần cho Chương 7.

## Tập hợp, hàm số và quan hệ

1. Cho $A = \{1, 2, 3\}$ và $B = \{x, y\}$. Hãy liệt kê các phần tử của $A \times B$. $A \times B$ và tập lũy thừa $\mathcal{P}(A)$ có bao nhiêu phần tử?
2. Trong $\{1, 2, \dots, 20\}$, gọi $A$ là tập các bội của 2 và $B$ là tập các bội của 3. Hãy liệt kê $A \cap B$. $A$, $B$ và $A \cup B$ có bao nhiêu phần tử?
3. Hàm nào trong các hàm sau là đơn ánh, hàm nào là toàn ánh, và hàm nào là song ánh? $f \colon \mathbb{Z} \to \mathbb{Z}$ với $f(n) = 2n$; $g \colon \mathbb{Z} \to \mathbb{Z}$ với $g(n) = n + 3$; $h \colon \mathbb{R} \to \mathbb{R}$ với $h(x) = x^2$. Hãy cho hàm ngược của mỗi song ánh.
4. Có bao nhiêu hàm từ $\{1, 2, 3\}$ đến $\{x, y\}$? Bao nhiêu hàm trong số đó là đơn ánh, và bao nhiêu hàm là toàn ánh?
5. Trên $\mathbb{Z}$, đặt $a \sim b$ khi $3$ chia hết $a - b$. Chứng minh rằng $\sim$ là một quan hệ tương đương. Các lớp tương đương của nó là gì, và chúng tạo thành phân hoạch nào của $\mathbb{Z}$?

## Quy nạp và đệ quy

6. Chứng minh bằng quy nạp rằng $1 \cdot 2 + 2 \cdot 3 + \dots + n(n + 1) = \frac{n(n + 1)(n + 2)}{3}$ với mọi $n \ge 1$.
7. Cho $a_0 = 1$ và $a_n = 2a_{n-1} + 1$ với $n \ge 1$. Hãy tính $a_1, \dots, a_4$, đoán một công thức cho $a_n$, và chứng minh nó bằng quy nạp.
8. Các số Fibonacci là $F_0 = 0$, $F_1 = 1$ và $F_{n+2} = F_{n+1} + F_n$. Hãy tính $F_2, \dots, F_{10}$. Sau đó chứng minh bằng quy nạp mạnh rằng $F_n \le 2^{n-1}$ với mọi $n \ge 1$.
9. Hãy tính hàng $n = 6$ của tam giác Pascal từ hàng $n = 5$, là $1, 5, 10, 10, 5, 1$. Khai triển $(x + y)^4$ bằng định lý nhị thức, và tính $\sum_{k=0}^{5} \binom{5}{k}$ và $\sum_{k=0}^{5} (-1)^k \binom{5}{k}$.

## Số nguyên và đồng dư

10. Tìm thương và số dư khi chia $-17$ cho $5$. Tìm $\gcd(84, 36)$ bằng thuật toán Euclid, và tìm các số nguyên $s$ và $t$ với $84s + 36t = \gcd(84, 36)$.
11. Tính $2^{10} \bmod 11$ và $3^{100} \bmod 7$. Tính $\varphi(12)$ và $\varphi(7)$, trong đó $\varphi$ là hàm phi Euler.

## Tập hữu hạn và tập vô hạn

12. Hãy phát biểu nguyên lý chuồng bồ câu. Chứng minh rằng trong 5 số nguyên bất kỳ, có hai số có cùng số dư khi chia cho 4. Tính $\lfloor 17/5 \rfloor$ và $\lfloor -17/5 \rfloor$.
13. Hãy cho một song ánh từ $\mathbb{N} = \{0, 1, 2, \dots\}$ đến tập $\{1, 3, 5, \dots\}$ các số tự nhiên lẻ. Vì sao không có đơn ánh nào từ $\{1, \dots, 5\}$ đến $\{1, \dots, 4\}$?

## Đại số phổ thông

14. Giải $x^2 - 5x + 6 = 0$ và $x^2 - x - 1 = 0$. Kiểm tra rằng hai nghiệm $r$ và $s$ của phương trình thứ hai thỏa mãn $r + s = 1$ và $rs = -1$.
15. Chia $x^3 - 2x + 1$ cho $x - 1$. Sau đó tìm các số $A$ và $B$ với $\frac{1}{(1 - x)(1 - 2x)} = \frac{A}{1 - x} + \frac{B}{1 - 2x}$.
