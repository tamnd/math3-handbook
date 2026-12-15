---
title: "Tóm tắt"
source: content/S17-functions-and-graphs/01-function-machine/summary.md
source_hash: "7704036d"
translator: agent
reviewed_by: ""
---

1. Một hàm số $f \colon A \to B$ cho mỗi phần tử $x$ của tập xác định $A$ tương ứng với đúng một phần tử $f(x)$ của tập đích $B$.
2. Tập giá trị của $f$ là tập tất cả các giá trị $f(x)$. Nó là một phần của tập đích, và nó có thể nhỏ hơn.
3. Một hàm số có thể cho một đầu ra với nhiều đầu vào. Nó không được cho hai đầu ra với một đầu vào, và không được để một đầu vào không có đầu ra.
4. Hai hàm số bằng nhau khi chúng có cùng tập xác định, cùng tập đích và cùng giá trị tại mọi đầu vào. Một hàm số là quy tắc của nó cùng với tập xác định của nó.
5. Để tìm giá trị tại một biểu thức, hãy đặt toàn bộ biểu thức, trong dấu ngoặc, vào mọi chỗ của $x$. Nói chung $f(a + b) \ne f(a) + f(b)$. Trong các quy tắc $mx + c$, chỉ những quy tắc có $c = 0$ mới giữ nguyên tổng.
6. Thương $\frac{f(x + h) - f(x)}{h}$ là hệ số góc của đường thẳng đi qua các điểm của đồ thị phía trên $x$ và $x + h$.
7. Đồ thị của $f$ là tập các điểm $(x, f(x))$. Một điểm $(a, b)$ nằm trên nó khi và chỉ khi $a$ thuộc tập xác định và $b = f(a)$.
8. Phép thử đường thẳng đứng: một tập điểm là đồ thị của một hàm số khi và chỉ khi mỗi đường thẳng đứng cắt nó nhiều nhất một lần.
9. Trên một đồ thị, tập xác định là bóng trên trục $x$, và tập giá trị là bóng trên trục $y$. Các nghiệm của $f(x) = c$ nằm dưới những điểm mà đường thẳng $y = c$ cắt đồ thị.
10. Các khoảng: $[a, b]$, $(a, b)$, $[a, b)$, $(a, b]$, $[a, \infty)$, $(-\infty, b]$ và các khoảng khác. Một dấu ngoặc vuông lấy đầu mút; dấu ngoặc cạnh $\infty$ luôn là ngoặc tròn.
11. Tập xác định tự nhiên của một công thức là tập các $x$ mà công thức cho một số thực: không có mẫu số bằng 0, không có số âm dưới căn bậc hai. Một tình huống có thể làm tập xác định nhỏ hơn.
12. Với $a < b$, tích $(x - a)(x - b)$ dương bên ngoài $[a, b]$ và âm bên trong $(a, b)$.
13. Tìm một tập giá trị cần hai phần: mọi giá trị đều nằm trong $R$, và mọi phần tử của $R$ đều là một giá trị. Với phần thứ hai, hãy giải $f(x) = y$ và kiểm tra rằng nghiệm nằm trong tập xác định.
14. Tập giá trị của $a(x - p)^2 + q$ trên $\mathbb{R}$ là $[q, \infty)$ với $a > 0$ và $(-\infty, q]$ với $a < 0$. Trên một khoảng, hãy nhìn vào đỉnh cũng như hai đầu mút.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $f \colon A \to B$ | một hàm số $f$ từ tập xác định $A$ đến tập đích $B$ | @sec:dom-machine |
| $x \mapsto x^2$ | hàm số đưa mỗi $x$ tới $x^2$ | @sec:dom-machine |
| $f(x)$ | giá trị của $f$ tại $x$ | @sec:dom-notation |
| $\mathbb{R}$ | tập các số thực | @sec:dom-machine |
| $[a, b]$ | khoảng đóng từ $a$ đến $b$ | @sec:dom-domain |
| $(a, b)$ | khoảng mở từ $a$ đến $b$ | @sec:dom-domain |
| $\infty$ | vô cực, ở đầu mở của một khoảng như $[a, \infty)$; không phải là một số thực | @sec:dom-domain |
