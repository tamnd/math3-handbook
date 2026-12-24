---
title: "Hằng số xấp xỉ"
source: content/T8-diophantine-approximation/02-continued-fractions-revisited/02-dcfr-constant.md
source_hash: "d7f05c8e"
translator: agent
reviewed_by: ""
---

Theo định lý Hurwitz, mỗi số vô tỉ $\xi$ có vô hạn phân số với $\lvert\xi - p/q\rvert < \frac{1}{\sqrt5\,q^2}$ (@prop:cfr-hurwitz). Với nhiều số, có thể dùng một hằng số lớn hơn. Hằng số tốt nhất là một giới hạn, và các thương riêng cho ta giới hạn đó.

Nhắc lại rằng $\lVert x\rVert$ là khoảng cách từ $x$ đến số nguyên gần nhất. Với $q \geq 1$, tử số tốt nhất cho $\lvert\xi - p/q\rvert = \lVert q\xi\rVert/q$, nên $q\lVert q\xi\rVert$ là độ lớn của sai số tính theo đơn vị $1/q^2$.

::: definition def:dcfr-constant (Hằng số xấp xỉ)
Hằng số xấp xỉ của một số thực $\xi$ là $k(\xi) = \liminf_{q \to \infty} q\lVert q\xi\rVert$.
:::

Nếu $\xi$ hữu tỉ, thì $k(\xi) = 0$, vì $\lVert q\xi\rVert = 0$ với mọi bội $q$ của mẫu số. Với $\xi$ vô tỉ và mỗi $c > k(\xi)$, có vô hạn $q$ thỏa mãn $\lVert q\xi\rVert < c/q$. Với $c < k(\xi)$, chỉ có hữu hạn số như vậy. Vậy $1/k(\xi)$ là hằng số tốt nhất thay cho $\sqrt5$. @fig:dcfr-constant cho thấy hai ví dụ.

::: figure fig:dcfr-constant {fig=t8-dcfr-constant width=0.95}
Các số $q\lVert q\xi\rVert$ với $\xi = \frac{1+\sqrt5}{2}$ (bên trái) và $\xi = \sqrt2$ (bên phải). Các chấm đậm ứng với mẫu số của các phân số hội tụ. Chúng tiến đến các đường nét đứt $1/\sqrt5 = 0.447\ldots$ và $1/\sqrt8 = 0.353\ldots$.
:::

Trong hình, các giá trị nhỏ nhất ứng với các phân số hội tụ. Trước hết ta chứng minh điều này.

::: proposition prop:dcfr-constant (Hằng số tính từ các thương riêng) {lean="none: Mathlib has no approximation constant"}
Cho $\xi$ vô tỉ với các phân số hội tụ $p_n/q_n$ và các thương đầy đủ $x_n$. Khi đó
$$ \frac{1}{k(\xi)} = \limsup_{n\to\infty}\Bigl(x_{n+1} + \frac{q_{n-1}}{q_n}\Bigr) = \limsup_{n\to\infty}\bigl([a_{n+1}; a_{n+2}, \dots] + [0; a_n, a_{n-1}, \dots, a_1]\bigr), $$
trong đó $1/0$ có nghĩa là $\infty$.
:::

::: proof
Giới hạn dưới lấy trên mọi $q$. Trước hết ta chứng tỏ rằng chỉ cần các mẫu số $q_n$. Cho $n \geq 1$ và $q_n \leq q < q_{n+1}$, và gọi $p$ là số nguyên gần $q\xi$ nhất.

Nếu $p/q \neq p_n/q_n$, thì $\lvert q\xi - p\rvert > \lvert q_n\xi - p_n\rvert$ theo @thm:cfr-best-approximation. Nếu $p/q = p_n/q_n$, thì $q = jq_n$ và $p = jp_n$ với $j \geq 1$, nên $\lvert q\xi - p\rvert \geq \lvert q_n\xi - p_n\rvert$. Trong cả hai trường hợp, $q\lVert q\xi\rVert \geq q_n\lvert q_n\xi - p_n\rvert \geq q_n\lVert q_n\xi\rVert$. Vậy giới hạn dưới trên mọi $q$ là giới hạn dưới trên các $q_n$. Theo @thm:cfr-error, $\lvert q_n\xi - p_n\rvert < 1/q_{n+1} \leq 1/2$ với $n \geq 1$. Vậy $p_n$ là số nguyên gần $q_n\xi$ nhất, và sai số chính xác của cùng định lý đó cho
$$ q_n\lVert q_n\xi\rVert = \frac{q_n}{x_{n+1}q_n + q_{n-1}} = \frac{1}{x_{n+1} + q_{n-1}/q_n} . $$ {#eq:dcfr-local}
Giới hạn dưới của các số này là $1$ chia cho giới hạn trên của các mẫu số. Cuối cùng, $q_n/q_{n-1} = [a_n; a_{n-1}, \dots, a_1]$ (@exr:cfr-reverse).
:::

Từ chỗ $n + 1$, số hạng thứ nhất đọc danh sách các thương riêng theo chiều xuôi, và số hạng thứ hai đọc theo chiều ngược.

::: corollary cor:dcfr-bounded (Các thương riêng bị chặn) {lean="none: Mathlib has no approximation constant"}
Cho $\xi$ vô tỉ và $A = \limsup a_n$. Khi đó $A \leq 1/k(\xi) \leq A + 2$. Vậy $k(\xi) > 0$ khi và chỉ khi các thương riêng của $\xi$ bị chặn.
:::

::: proof
Ta có $a_{n+1} < x_{n+1} < a_{n+1} + 1$ và $0 \leq q_{n-1}/q_n \leq 1$. Lấy giới hạn trên trong @prop:dcfr-constant.
:::

::: corollary cor:dcfr-same-constant (Các số tương đương) {lean="none: Mathlib has no approximation constant"}
Các số vô tỉ tương đương có cùng hằng số xấp xỉ.
:::

::: proof
Theo @thm:dcfr-serret, các thương riêng $a_i$ của $\xi$ và $b_i$ của $\eta$ thỏa mãn $a_{m+i} = b_{k+i}$ với mọi $i \geq 0$, với $m, k \geq 1$ cố định. So sánh các tổng trong @prop:dcfr-constant tại các chỗ $m + i$ và $k + i$. Các số hạng thứ nhất bằng nhau. Các số hạng thứ hai là hai số $[0; c_1, c_2, \dots]$ có chung $i$ phần tử đầu tiên. Cho $p_j/q_j$ là các phân số hội tụ của phần chung $[0; c_1, \dots, c_i]$. Mỗi số trong hai số này là $\frac{p_it + p_{i-1}}{q_it + q_{i-1}}$ với $t \in [1, \infty]$ nào đó (@thm:cfr-recurrence). Vậy cả hai nằm giữa $\frac{p_i + p_{i-1}}{q_i + q_{i-1}}$ và $\frac{p_i}{q_i}$, và theo @prop:cfr-determinant chúng khác nhau không quá $\frac1{q_i(q_i + q_{i-1})}$. Đại lượng này tiến đến $0$ khi $i \to \infty$, vì $q_i$ ít nhất bằng số Fibonacci $F_{i+1}$. Vậy các giới hạn trên bằng nhau.
:::

## Các số bậc hai

Khai triển của một số vô tỉ bậc hai là tuần hoàn (@thm:cfr-lagrange-periodic). Khi đó giới hạn trên chỉ lấy trên hữu hạn giới hạn, mỗi giới hạn ứng với một chỗ trong chu kỳ.

::: proposition prop:dcfr-period (Hằng số của một khai triển tuần hoàn) {lean="none: Mathlib has no periodic continued fractions"}
Cho các thương riêng của $\xi$ có chu kỳ $c_1, \dots, c_l$ từ một chỗ nào đó trở đi. Với $1 \leq i \leq l$, gọi $M_i$ là tích của các ma trận với các hàng $(c, 1)$ và $(1, 0)$, với $c = c_i, c_{i+1}, \dots, c_l, c_1, \dots, c_{i-1}$. Mọi $M_i$ có cùng vết $t$. Gọi $s_i$ là phần tử ở góc dưới bên trái của $M_i$, và đặt $D = t^2 - 4(-1)^l$. Khi đó $1/k(\xi) = \sqrt D/\min(s_1, \dots, s_l)$.
:::

::: proof
Theo @cor:dcfr-same-constant, ta có thể giả sử khai triển của $\xi$ là tuần hoàn thuần túy. Cho $z_i = [\overline{c_i; c_{i+1}, \dots, c_{i-1}}]$, và gọi $z_i'$ là số liên hợp của nó. Trong @prop:dcfr-constant, cho $n + 1$ chạy qua các chỗ mà chu kỳ ở $c_i$. Khi đó $x_{n+1} = z_i$, và $[0; a_n, \dots, a_1]$ tiến đến số có khai triển là $0$ rồi đến chu kỳ đảo ngược. Theo định lý Galois (@prop:cfr-galois), số này là $-z_i'$. Vậy $1/k(\xi)$ là số lớn nhất trong các số $z_i - z_i'$.

Cho $M_i$ có các hàng $(p, p')$ và $(s, s')$. Khi đó $z_i = \frac{pz_i + p'}{sz_i + s'}$ theo @eq:dcfr-matrix, nên $z_i$ và $z_i'$ là các nghiệm của $sX^2 + (s' - p)X - p' = 0$. Biệt thức là $(s'-p)^2 + 4p's = (p + s')^2 - 4(ps' - p's) = D$, nên $z_i - z_i' = \sqrt D/s$. Các ma trận $M_i$ liên hợp với nhau, vì $M_{i+1} = C^{-1}M_iC$ với ma trận $C$ của $c_i$. Vậy chúng có cùng vết, và hiệu lớn nhất ứng với $s$ nhỏ nhất.
:::

::: example ex:dcfr-constants (Bốn hằng số)
Với chu kỳ $1$, ma trận có $t = 1$ và $s = 1$, nên $D = 5$ và $1/k = \sqrt5$. Đây là tỉ số vàng $\varphi$. Với chu kỳ $2$, ta được $t = 2$, $s = 1$ và $1/k = \sqrt8$. Vậy $k(\sqrt2) = 1/\sqrt8$, và $\frac{3+\sqrt2}{7}$ có cùng hằng số.

Với chu kỳ $2, 1$, hai tích có các hàng $(3, 2), (1, 1)$ và $(3, 1), (2, 1)$. Vậy $t = 4$, $D = 12$, số $s$ nhỏ nhất là $1$, và $1/k = \sqrt{12}$. Với chu kỳ $2, 2, 1, 1$, ta có $t = 15$ và $D = 221$, và các phần tử ở góc dưới bên trái là $5, 5, 7, 7$. Vậy $1/k = \sqrt{221}/5 = 2.9732\ldots$.
:::

::: check chk:dcfr-constant
1. Tính $k(\xi)$ với $\xi = [0; 5, 1, 1, 1, \dots]$.
2. Các thương riêng của $\xi$ đều là $1$, trừ $a_{10} = 100$. Tính $k(\xi)$.
3. Vì sao $k(\xi) = 0$ với số $e = [2; 1, 2, 1, 1, 4, 1, 1, 6, \dots]$?
:::
