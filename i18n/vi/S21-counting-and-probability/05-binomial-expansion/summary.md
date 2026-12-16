---
title: Tóm tắt
source: content/S21-counting-and-probability/05-binomial-expansion/summary.md
source_hash: "16fb4bdc"
translator: agent
reviewed_by: ""
---

1. Ở đầu chương, các lũy thừa $11^2 = 121$, $11^3 = 1331$ và $11^4 = 14641$ cho thấy các hàng của tam giác Pascal. Lý do là $11^n = (1 + 10)^n$, và trong $11^5 = 161\,051$ quy luật chỉ bị che đi bởi các phép nhớ.
2. Để nhân phá ngoặc $(a + b)^n$, lấy một chữ từ mỗi ngoặc theo mọi cách có thể. Mỗi cách là một xâu gồm $n$ chữ a và b, và một xâu có $k$ chữ b cho $a^{n-k} b^k$.
3. Định lý nhị thức: $(a + b)^n = \sum_{k=0}^{n} \binom{n}{k} a^{n-k} b^k$. Các hệ số là hàng $n$ của tam giác Pascal. Một chứng minh đếm các xâu, và một chứng minh khác dùng quy nạp và quy tắc Pascal.
4. Các trường hợp đặc biệt: $(1 + x)^n = \sum_{k} \binom{n}{k} x^k$, và trong $(a - b)^n$ các số hạng có $k$ lẻ mang dấu âm.
5. Số hạng tổng quát $\binom{n}{k} a^{n-k} b^k$ cho một số hạng mà không cần các số hạng khác. Số hạng thứ nhất có $k = 0$, nên số hạng thứ $k + 1$ có chỉ số $k$.
6. Đặt mỗi phần của nhị thức trong ngoặc cùng với hệ số và dấu của nó, như trong $(2x)^3 = 8x^3$ và $(-3)^3 = -27$. Kiểm tra một khai triển với $x = 1$.
7. Khi $b$ nhỏ, các số hạng đầu cho một ước lượng tốt, như trong $1.02^{10} \approx 1 + 0.2 + 0.018 + 0.00096$.
8. $\binom{n}{k+1} = \binom{n}{k} \frac{n - k}{k + 1}$. Các số của một hàng tăng đến giữa rồi giảm trở lại.
9. $\sum_k \binom{n}{k} = 2^n$, tổng có dấu đan xen bằng 0 khi $n \ge 1$, và $\sum_k k \binom{n}{k} = n 2^{n-1}$. Mỗi tổng có một chứng minh bằng định lý và một chứng minh bằng cách đếm.
10. Với $x \ge 0$ và $n \ge 2$, $(1 + x)^n \ge 1 + nx + \frac{n(n - 1)}{2} x^2$. Vậy $2^n > \frac{n^2}{2}$.

## Ký hiệu

Chương này không đưa ra ký hiệu mới.
