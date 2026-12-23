---
title: "Không cần cận A(x) = O(x)"
source: content/T3-analytic-number-theory/03-prime-number-theorem/05-anpt-wiener-ikehara.md
source_hash: "75705b3c"
translator: agent
reviewed_by: ""
---

Với các số nguyên tố, cận Chebyshev cho $A(x) = O(x)$ trước khi chứng minh bắt đầu. Sau đây là một dãy mà ta không có sẵn một cận như vậy.

Viết $n$ thành một tích các thừa số $\ge 2$, trong đó thứ tự của các thừa số được tính. Với $n = 6$ có ba tích: $6$, $2 \cdot 3$ và $3 \cdot 2$. Gọi $h(n)$ là số các tích này, với $h(1) = 1$ cho tích không có thừa số nào. Các tích có $k$ thừa số ứng với chuỗi Dirichlet $(\zeta(s) - 1)^k$, nên
$$ \sum_{n = 1}^\infty \frac{h(n)}{n^s} = \sum_{k = 0}^\infty (\zeta(s) - 1)^k = \frac{1}{2 - \zeta(s)} , $$ {#eq:anpt-ordered-series}
miễn là $\lvert \zeta(s) - 1 \rvert < 1$. Khi đi từ bên phải trên trục thực, cực điểm đầu tiên là điểm $\rho = 1.728647\ldots$ với $\zeta(\rho) = 2$. Vì thế ta dự đoán các tổng có độ lớn cỡ $x^\rho$. Nhưng làm sao thấy trước được rằng $\sum_{n \le x} h(n) = O(x^\rho)$?

Định lý của Wiener và Ikehara không cần cận nào cho $A(x)$, và nó đòi hỏi ít hơn về hàm ở trên đường thẳng.

::: theorem thm:anpt-wiener-ikehara (Định lý Wiener-Ikehara)
Cho $A \colon [1, \infty) \to [0, \infty)$ là một hàm không giảm. Giả sử tích phân $F(s) = s \int_1^\infty A(x)\, x^{-s - 1}\, dx$ hội tụ với $\sigma > 1$, và có một hằng số $c$ sao cho $F(s) - \frac{c}{s - 1}$ thác triển được thành một hàm liên tục trên tập mọi $s$ với $\sigma \ge 1$. Khi đó $\frac{A(x)}{x} \to c$ khi $x \to \infty$.
:::

Đây là **định lý Wiener-Ikehara** [@ikehara1931; @wiener1932]. Nếu $A(x) = \sum_{n \le x} a_n$ với $a_n \ge 0$ thì $F(s) = \sum a_n n^{-s}$ theo @prop:ands-integral-formula. Ta phát biểu định lý mà không chứng minh, và một chứng minh có trong [@montgomeryvaughan2007, Mục 8.3]. Ta chứng minh trường hợp thác triển trơn hơn. Trường hợp này đủ cho mọi chỗ dùng định lý trong cuốn này.

::: proposition prop:anpt-ikehara-smooth (Trường hợp trơn)
Cho $A$, $F$ và $c$ như trong @thm:anpt-wiener-ikehara, và đặt $G(s) = F(s) - \frac{c}{s - 1}$ với $\sigma > 1$. Giả sử $G$ thuộc lớp $C^1$ cho tới đường thẳng. Điều này có nghĩa là có hai hàm liên tục trên nửa mặt phẳng đóng $\sigma \ge 1$, một hàm bằng $G$ và một hàm bằng $G'$ với $\sigma > 1$. Khi đó $\frac{A(x)}{x} \to c$ khi $x \to \infty$.
:::

Nếu $G$ thác triển được thành một hàm chỉnh hình trên một tập mở chứa nửa mặt phẳng đóng này thì $G$ thuộc lớp $C^1$ cho tới đường thẳng.

Chứng minh lấy một trung bình có trọng số của $B(u) = A(e^u)\, e^{-u}$ ở gần một điểm $y$. Trọng số là một đỉnh hẹp mà tích phân Fourier của nó chỉ dùng các giá trị $\lvert t \rvert \le 2\lambda$. Vì thế chỉ cần một đoạn bị chặn của đường thẳng là đủ để tìm giới hạn của trung bình. Cuối cùng, vì $A$ không giảm nên $B$ không thể khác nhiều so với các trung bình của nó.

::: proof
*Đỉnh.* Với $\lambda > 0$ và $y$ thực, đặt
$$ K_\lambda(y) = \frac12 \int_{-2\lambda}^{2\lambda} \Big( 1 - \frac{\lvert t \rvert}{2\lambda} \Big)\, e^{ity}\, dt = \frac{\sin^2(\lambda y)}{\lambda y^2} , \qquad K_\lambda(0) = \lambda . $$ {#eq:anpt-peak}
Dạng thứ hai suy ra bằng một lần tích phân từng phần, và nó cho thấy $K_\lambda(y) \ge 0$. Đặt $w(v) = \frac{\sin^2 v}{v^2}$. Phép đổi biến $v = \lambda y$ cho ta $\int_{-\infty}^\infty K_\lambda(y)\, dy = \int_{-\infty}^\infty w(v)\, dv = I$, trong đó $0 < I < \infty$. Giá trị của $I$ sẽ không quan trọng.

*Bước 1. Một công thức với $\delta > 0$.* Đặt $B(u) = A(e^u)\, e^{-u}$. Trước hết ta cần một cận yếu cho $A$. Với $\eta > 0$ và $x \ge 1$ ta có $F(1 + \eta) \ge (1 + \eta) \int_x^\infty A(v)\, v^{-2 - \eta}\, dv \ge A(x)\, x^{-1 - \eta}$, vì $A(v) \ge A(x)$ với $v \ge x$. Vậy $A(x) = O_\eta(x^{1 + \eta})$, và $B(u) = O_\eta(e^{\eta u})$ với $u \ge 0$. Lấy $\delta > 0$ và $t$ thực, và đặt $s = 1 + \delta + it$. Phép đổi biến $x = e^u$ cho ta
$$ g_\delta(t) = \int_0^\infty (B(u) - c)\, e^{-\delta u - itu}\, du = \frac{F(s)}{s} - \frac{c}{s - 1} = \frac{G(s) - c}{s} . $$ {#eq:anpt-g-delta}
Cố định một số thực $y$. Nhân với $\frac12 \big( 1 - \frac{\lvert t \rvert}{2\lambda} \big)\, e^{ity}$ và lấy tích phân trên $\lvert t \rvert \le 2\lambda$. Với phần của tích phân có $u \le U$, ta được đổi thứ tự của hai tích phân (@thm:fubini-box). Phần có $u > U$ là $O_\delta(e^{-\delta U/2})$ với mọi $t$, theo cận yếu với $\eta = \frac\delta2$. Vậy ta có thể cho $U \to \infty$, và
$$ \int_0^\infty (B(u) - c)\, e^{-\delta u}\, K_\lambda(y - u)\, du = \frac12 \int_{-2\lambda}^{2\lambda} \Big( 1 - \frac{\lvert t \rvert}{2\lambda} \Big)\, e^{ity}\, g_\delta(t)\, dt . $$ {#eq:anpt-smooth-delta}

*Bước 2. Giới hạn khi $\delta \to 0$.* Ta viết $G(1 + it)$ cho thác triển liên tục của $G$, và đặt $g_0(t) = \frac{G(1 + it) - c}{1 + it}$. Một hàm liên tục trên một hình chữ nhật compact thì liên tục đều. Vậy $g_\delta \to g_0$ đều với $\lvert t \rvert \le 2\lambda$, và vế phải của @eq:anpt-smooth-delta tiến tới cùng tích phân đó với $g_0$. Ở vế trái, $c \int_0^\infty e^{-\delta u} K_\lambda(y - u)\, du \to c \int_0^\infty K_\lambda(y - u)\, du$, vì $K_\lambda$ có tích phân hữu hạn. Vậy $\int_0^\infty B(u)\, e^{-\delta u} K_\lambda(y - u)\, du$ có một giới hạn hữu hạn $\ell$. Hàm dưới dấu tích phân là $\ge 0$ và tăng khi $\delta$ giảm. Vậy với mỗi $U$, tích phân của $B(u) K_\lambda(y - u)$ trên $[0, U]$ không vượt quá $\ell$, và tích phân trên $[0, \infty)$ hội tụ và bằng $\ell$. Ta đã chứng tỏ
$$ \int_0^\infty (B(u) - c)\, K_\lambda(y - u)\, du = \frac12 \int_{-2\lambda}^{2\lambda} \Big( 1 - \frac{\lvert t \rvert}{2\lambda} \Big)\, e^{ity}\, g_0(t)\, dt . $$ {#eq:anpt-smooth-zero}

*Bước 3. Giới hạn khi $y \to \infty$.* Đặt $k(t) = \big( 1 - \frac{\lvert t \rvert}{2\lambda} \big)\, g_0(t)$. Hàm này liên tục và bằng 0 tại $\pm 2\lambda$. Theo giả thiết, $g_0$ có đạo hàm liên tục, vì $g_\delta'$ cũng hội tụ đều. Vậy $k$ có đạo hàm liên tục trên $[-2\lambda, 0]$ và trên $[0, 2\lambda]$. Ta tích phân từng phần trên cả hai khoảng. Các số hạng tại 0 khử nhau, và
$$ \Big\lvert \int_{-2\lambda}^{2\lambda} k(t)\, e^{ity}\, dt \Big\rvert = \Big\lvert \frac{1}{iy} \int_{-2\lambda}^{2\lambda} k'(t)\, e^{ity}\, dt \Big\rvert \le \frac1y \int_{-2\lambda}^{2\lambda} \lvert k'(t) \rvert\, dt \to 0 . $$
Vậy vế trái của @eq:anpt-smooth-zero tiến tới 0. Vì $\int_0^\infty K_\lambda(y - u)\, du \to I$, với $v = \lambda(y - u)$ ta được, với mọi $\lambda > 0$,
$$ \int_{-\infty}^{\lambda y} B\Big( y - \frac v\lambda \Big)\, w(v)\, dv \to cI \qquad (y \to \infty) . $$ {#eq:anpt-mean-limit}

*Bước 4. Từ trung bình đến $B$, cận trên.* Lấy $V > 0$ và $\lvert v \rvert \le V$, và lấy $y$ lớn. Vì $A$ không giảm,
$$ B\Big( y - \frac v\lambda \Big) \ge A(e^{y - V/\lambda})\, e^{-y - V/\lambda} = B\Big( y - \frac V\lambda \Big)\, e^{-2V/\lambda} . $$
Trong @eq:anpt-mean-limit, ta bỏ phần có $\lvert v \rvert > V$, vì phần này không âm. Ta được $\limsup B(y) \cdot e^{-2V/\lambda} \int_{-V}^V w(v)\, dv \le cI$. Cho $\lambda \to \infty$ rồi $V \to \infty$. Kết quả là $\limsup B(y) \le c$. Nói riêng, có một số $b$ với $B(u) \le b$ với mọi $u \ge 0$.

*Bước 5. Cận dưới.* Cũng như vậy, $B(y - \frac v\lambda) \le B(y + \frac V\lambda)\, e^{2V/\lambda}$ với $\lvert v \rvert \le V$. Với $\lvert v \rvert > V$ ta dùng $B \le b$. Vậy
$$ cI \le \liminf_{y \to \infty} B(y) \cdot e^{2V/\lambda} \int_{-V}^V w(v)\, dv + b \int_{\lvert v \rvert > V} w(v)\, dv . $$
Cho $\lambda \to \infty$ rồi $V \to \infty$. Số hạng cuối tiến tới 0, và $\liminf B(y) \ge c$. Vậy $B(y) \to c$, và đây là điều phải chứng minh.
:::

::: corollary cor:anpt-ikehara-power (Các số mũ khác)
Cho $\rho > 0$. Cho $A \colon [1, \infty) \to [0, \infty)$ là một hàm không giảm, giả sử $F(s) = s \int_1^\infty A(x)\, x^{-s - 1}\, dx$ hội tụ với $\sigma > \rho$, và $F(s) - \frac{c}{s - \rho}$ thuộc lớp $C^1$ cho tới đường thẳng $\sigma = \rho$. Khi đó $\frac{A(x)}{x^\rho} \to \frac c\rho$ khi $x \to \infty$.
:::

::: proof
Đặt $A_1(x) = A(x^{1/\rho})$. Với $x = v^\rho$ ta được $s \int_1^\infty A_1(x)\, x^{-s - 1}\, dx = \rho s \int_1^\infty A(v)\, v^{-\rho s - 1}\, dv = F(\rho s)$. Ở gần $s = 1$, phần cực của $F(\rho s)$ là $\frac{c}{\rho s - \rho} = \frac{c/\rho}{s - 1}$. Theo @prop:anpt-ikehara-smooth, $\frac{A_1(x)}{x} \to \frac c\rho$. Thay $x$ bằng $x^\rho$.
:::

Với các tích có thứ tự, $\frac{1}{2 - \zeta(s)}$ có thặng dư $-\frac{1}{\zeta'(\rho)}$ tại $\rho$. Vậy $\sum_{n \le x} h(n) \sim C x^\rho$ với $C = -\frac{1}{\rho\, \zeta'(\rho)} = 0.318174$. Với $x = 10^6$ tổng là $7\,509\,428\,756$, và thương của nó với $Cx^\rho$ là $1.0024$. Trong @exr:anpt-ordered-products bạn kiểm tra giả thiết trên đường thẳng $\sigma = \rho$.

## Dấu được dùng ở đâu

Phần (b) của @thm:anpt-tauberian và @thm:anpt-wiener-ikehara đều cần $A$ không giảm. Có thể bỏ điều kiện này không?

::: example ex:anpt-signs (Một chuỗi có dấu thay đổi)
Đặt $a_n = (-1)^{n + 1} n$. Các tổng là $1, -1, 2, -2, 3, -3, \dots$. Nói chung, $A(N) = \frac{N + 1}{2}$ với $N$ lẻ và $A(N) = -\frac N2$ với $N$ chẵn. Vậy $A(x) = O(x)$, nhưng $\frac{A(x)}{x}$ cứ trở lại gần $\frac12$ và gần $-\frac12$ mãi mãi.

Hàm là $F(s) = \sum \frac{(-1)^{n + 1}}{n^{s - 1}} = (1 - 2^{2 - s})\, \zeta(s - 1)$ với $\sigma > 1$. Hàm này chỉnh hình trên cả mặt phẳng: tại $s = 2$ thừa số thứ nhất khử cực điểm. Vậy mọi giả thiết của @thm:anpt-tauberian đúng với $c = 0$, trừ giả thiết về dấu, và kết luận của (b) sai.

Phần (a) vẫn đúng. Theo @eq:anpt-shift, tích phân $\int_1^\infty \frac{A(x)}{x^2}\, dx$ là $F(1) = -\zeta(0) = \frac12$. Các khoảng từ $N$ đến $N + 1$ cho cùng kết quả: $\frac12 \big( 1 - \frac13 + \frac13 - \frac15 + \cdots \big) = \frac12$.
:::

Vậy để $\frac{A(x)}{x}$ có giới hạn, ta cần thêm một điều kiện cấm các dao động nhanh. Một cận từ một phía là đủ, chẳng hạn $a_n \ge -1$ (@exr:anpt-one-sided).

::: check chk:anpt-wiener-ikehara
1. Tính $h(8)$ từ định nghĩa của nó. Kiểm tra lại bằng quy tắc $h(n) = \sum_{d \mid n,\ d < n} h(d)$.
2. Trong những bước nào của chứng minh ta dùng việc $A$ không giảm?
3. Giả sử $F(s) - \frac{1}{(s - 1)^2}$ chỉnh hình trên cả mặt phẳng. Có thể áp dụng định lý cho $F$ với một $c$ nào đó không?
:::
