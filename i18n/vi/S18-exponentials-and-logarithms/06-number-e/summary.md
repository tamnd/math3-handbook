---
title: "Tóm tắt"
source: content/S18-exponentials-and-logarithms/06-number-e/summary.md
source_hash: "5e7ffa4d"
translator: agent
reviewed_by: ""
---

1. Một khoản tiền với lãi suất 100 % một năm, tiền lãi được cộng $n$ lần một năm, tăng thành $a_n = \left(1 + \frac1n\right)^n$ trong một năm. Số tiền tăng theo $n$, nhưng chậm: 2, 2.25, 2.441, 2.613 với $n = 1, 2, 4, 12$.
2. Bất đẳng thức Bernoulli chặt, $(1 + r)^n > 1 + nr$ với $r \ge -1$, $r \ne 0$ và $n \ge 2$, chứng minh rằng $a_n$ tăng và $b_n = \left(1 + \frac1n\right)^{n+1}$ giảm.
3. Mỗi $a_m$ nhỏ hơn mỗi $b_n$. Vậy $2 \le a_n < 3$, và các khoảng $[a_n, b_n]$ lồng nhau, với độ dài $b_n - a_n < \frac3n$.
4. Số $e = 2.718\,281\,828\,4\dots$ là số duy nhất nằm trong mọi khoảng $[a_n, b_n]$. Nó không phải là một phân số.
5. Với lãi suất $r$ một năm, các số tiền $\left(1 + \frac{r}{n}\right)^n$ tăng về phía $e^r$. Với ghép lãi liên tục, một khoản tiền $P$ tăng thành $A = P e^{rt}$ trong $t$ năm, và mức tăng thực tế của nó trong một năm là $e^r - 1$.
6. Hàm mũ tự nhiên là $x \mapsto e^x$, cũng được viết là $\exp x$. Vì $2 < e < 3$, đồ thị của nó nằm giữa $y = 2^x$ và $y = 3^x$.
7. Với $h = \frac1k$, $1 + h < e^h < \frac{1}{1-h}$. Vậy các dây cung của $y = e^x$ từ $(0, 1)$ có hệ số góc đến gần 1: hệ số góc của $y = e^x$ tại $(0, 1)$ bằng 1, và tiếp tuyến tại đó là $y = 1 + x$.
8. Khai triển các dấu ngoặc của $a_n$ cho một tổng các số hạng nhỏ hơn $\frac{1}{k!}$. Chuỗi $s_j = 1 + 1 + \frac{1}{2!} + \dots + \frac{1}{j!}$ thỏa mãn $s_j < e \le s_j + \frac{1}{j! \, j}$, nên nó cho nhiều chữ số thập phân của $e$ chỉ với ít số hạng.
