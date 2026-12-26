---
title: Liên phân số vô hạn
source: content/T1-elementary-number-theory/07-continued-fractions/03-cfr-infinite.md
source_hash: "09efc267"
translator: agent
reviewed_by: ""
---

Cho $x$ là số vô tỉ. Theo @prop:cfr-rational-finite, khai triển của nó không bao giờ dừng, nên nó có các phân số hội tụ $p_n/q_n$ với mọi $n \geq 0$. Vì $a_n \geq 1$ với $n \geq 1$, hệ thức truy hồi cho $q_n \geq q_{n-1} + q_{n-2}$, nên $q_n \geq F_{n+1}$, số Fibonacci. Các mẫu số tăng ít nhất theo hàm mũ.

## Sai số của một phân số hội tụ

::: theorem thm:cfr-error (Sai số của một phân số hội tụ) {lean="none: thư viện này có một cận trên không ngặt cho sai số của một phân số hội tụ, nhưng không có công thức chính xác cho sai số và các cận dưới và cận trên ngặt"}
Cho $x$ là số vô tỉ với các phân số hội tụ $p_n/q_n$. Khi đó với $n \geq 0$
$$
x - \frac{p_n}{q_n} = \frac{(-1)^n}{q_n (x_{n+1} q_n + q_{n-1})}, \qquad\text{so}\qquad \frac{1}{q_n (q_n + q_{n+1})} < \left| x - \frac{p_n}{q_n} \right| < \frac{1}{q_n q_{n+1}} \leq \frac{1}{q_n^2} .
$$
:::

::: proof
Theo @thm:cfr-recurrence với $t = x_{n+1}$, $x = [a_0; \dots, a_n, x_{n+1}] = (x_{n+1} p_n + p_{n-1})/(x_{n+1} q_n + q_{n-1})$. Vậy
$$
x - \frac{p_n}{q_n} = \frac{p_{n-1} q_n - p_n q_{n-1}}{q_n (x_{n+1} q_n + q_{n-1})} = \frac{(-1)^n}{q_n (x_{n+1} q_n + q_{n-1})}
$$
theo @prop:cfr-determinant. Vì $a_{n+1} < x_{n+1} < a_{n+1} + 1$, số $x_{n+1} q_n + q_{n-1}$ nằm ngặt giữa $q_{n+1}$ và $q_{n+1} + q_n$. Cuối cùng, $q_{n+1} \geq q_n$.
:::

Vậy $p_n/q_n \to x$, và ta viết $x = [a_0; a_1, a_2, \dots]$. Dấu $(-1)^n$ cho biết các phân số hội tụ lần lượt nằm dưới và trên $x$. @fig:cfr-convergents-line cho thấy điều này với $\sqrt 2$, và @fig:cfr-error cho thấy sai số với $\pi$.

::: figure fig:cfr-convergents-line {fig=t1-cfr-convergents-line width=0.75}
Các phân số hội tụ $1, \frac32, \frac75, \frac{17}{12}, \frac{41}{29}, \dots$ của $\sqrt 2 = [1; 2, 2, 2, \dots]$ theo $n$. Các phân số chẵn nằm dưới $\sqrt 2$ và các phân số lẻ nằm trên, và các khoảng cách co lại nhanh.
:::

::: proposition prop:cfr-alternating (Các phân số hội tụ xen kẽ)
Với $x$ vô tỉ, các phân số hội tụ chẵn tăng và các phân số hội tụ lẻ giảm, và
$$
\frac{p_0}{q_0} < \frac{p_2}{q_2} < \frac{p_4}{q_4} < \cdots < x < \cdots < \frac{p_5}{q_5} < \frac{p_3}{q_3} < \frac{p_1}{q_1} .
$$
:::

::: proof
Theo @prop:cfr-determinant, $p_n/q_n - p_{n-2}/q_{n-2} = (-1)^n a_n/(q_n q_{n-2})$, số này dương khi $n$ chẵn và âm khi $n$ lẻ. Theo @thm:cfr-error, $x - p_n/q_n$ có dấu của $(-1)^n$.
:::

::: figure fig:cfr-error {fig=t1-cfr-error width=0.95}
Sai số $|\pi - p_n/q_n|$ (màu cam) và cận $1/q_n^2$ (màu xanh) với $n = 0, \dots, 12$, trên thang lôgarit. Tại $n = 3$, thương riêng tiếp theo là $a_4 = 292$, nên $q_4 \approx 292\, q_3$ và phân số hội tụ $355/113$ tốt hơn $1/q_3^2$ rất nhiều.
:::

Ngược lại, mọi dãy số nguyên $a_0$, $a_1, a_2, \dots \geq 1$ là khai triển của đúng một số vô tỉ. Các phân số hội tụ chẵn và lẻ của dãy kẹp dần một số $x$ từ hai phía, và khai triển của $x$ cho lại các $a_n$ [@hardy2008, Chapter 10]. Vậy các liên phân số đơn giản vô hạn tương ứng một đối một với các số vô tỉ.

## Tỉ số vàng

Khai triển vô hạn đơn giản nhất có mọi $a_n = 1$. Giá trị $\varphi = [1; 1, 1, \dots]$ của nó thỏa mãn $\varphi = 1 + 1/\varphi$, nên $\varphi^2 = \varphi + 1$ và $\varphi = (1 + \sqrt 5)/2$, tỉ số vàng. Với $a_n = 1$, hệ thức truy hồi là hệ thức truy hồi Fibonacci, nên $p_n = F_{n+2}$ và $q_n = F_{n+1}$, và các phân số hội tụ là $\frac11, \frac21, \frac32, \frac53, \frac85, \dots$. Đẳng thức định thức trở thành đẳng thức Cassini $F_{n+2} F_n - F_{n+1}^2 = (-1)^{n+1}$. Điều tương tự đúng với $1/\varphi = (\sqrt 5 - 1)/2 = [0; 1, 1, 1, \dots]$, với các phân số hội tụ lật ngược. @fig:cfr-farey đặt chúng giữa mọi phân số có mẫu số nhỏ.

::: figure fig:cfr-farey {fig=t1-cfr-farey width=0.95}
Các phân số trong $[0, 1]$ có mẫu số $q \leq 8$, mỗi phân số ở độ cao $q$, và các phân số hội tụ $\frac01, \frac11, \frac12, \frac23, \frac35, \frac58$ của $(\sqrt 5 - 1)/2$ nối thành một đường. Từ $\frac11$ trở đi, mỗi phân số hội tụ là phân số gần đường thẳng nhất trong số các phân số ở độ cao của nó và cao hơn.
:::

Tương tự, $\sqrt 2 + 1 = 2 + (\sqrt 2 - 1) = 2 + 1/(\sqrt 2 + 1)$, nên $\sqrt 2 + 1 = [2; 2, 2, \dots]$ và $\sqrt 2 = [1; 2, 2, 2, \dots]$. Các phân số hội tụ $p_n/q_n$ của $\sqrt 2$ thỏa mãn $p_n^2 - 2 q_n^2 = (-1)^{n+1}$: $1 - 2 = -1$, $9 - 8 = 1$, $49 - 50 = -1$, và cứ thế. Chương 8 bắt đầu từ đây.

::: check chk:cfr-infinite
1. Tìm khai triển của $\sqrt 2 - 1$ và của $1/\sqrt 2$.
2. Dùng @thm:cfr-error để chặn trên và chặn dưới $|\sqrt 2 - 41/29|$.
3. Phân số nào trong các phân số hội tụ $1, \frac32, \frac75, \frac{17}{12}$ của $\sqrt 2$ lớn hơn $\sqrt 2$?
:::
