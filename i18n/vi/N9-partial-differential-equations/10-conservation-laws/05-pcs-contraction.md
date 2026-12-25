---
title: "Định lý co"
source: content/N9-partial-differential-equations/10-conservation-laws/05-pcs-contraction.md
source_hash: "73ce82dc"
translator: agent
reviewed_by: ""
---

Có phải chỉ có một nghiệm entropy, và nó có phụ thuộc liên tục vào dữ kiện không? Với các nghiệm trơn, người ta trừ hai phương trình cho nhau. Ở đây hiệu $u - v$ không thỏa mãn một phương trình hữu ích nào. Ý tưởng của Kruzkov là dùng sự tự do trong việc chọn $k$. Trong bất đẳng thức cho $u$, ta lấy $k$ là một giá trị của $v$, và trong bất đẳng thức cho $v$, ta lấy một giá trị của $u$ [@kruzkov1970].

::: theorem thm:pcs-kruzkov (Định lý co của Kruzkov) {lean="none: Mathlib has no Kruzkov doubling of variables and no L1 contraction for conservation laws"}
Cho $f \in C^1(\mathbb{R})$, và cho $u$ và $v$ là các nghiệm entropy của @eq:pcs-law với dữ kiện $g$ và $h$. Cho $|u|, |v| \le B$ hầu khắp nơi, và cho $M$ là số @eq:pcs-speed-bound. Khi đó với hầu hết $t > 0$ và mọi $a < b$
$$ \int_a^b |u(x, t) - v(x, t)| \, dx \le \int_{a - Mt}^{b + Mt} |g(x) - h(x)| \, dx . $$ {#eq:pcs-contraction}
Nếu $g - h$ khả tích trên $\mathbb{R}$ thì với hầu hết $t > 0$
$$ \int_{-\infty}^\infty |u(x, t) - v(x, t)| \, dx \le \int_{-\infty}^\infty |g(x) - h(x)| \, dx . $$ {#eq:pcs-l1}
:::

Vậy nghiệm trên $[a, b]$ tại thời điểm $t$ chỉ phụ thuộc vào dữ kiện trên đáy của một hình nón có các cạnh với tốc độ $M$. Theo trung bình, hai nghiệm không bao giờ rời xa nhau.

::: proof
Bước 1 nhân đôi biến và chứng minh
$$ \iint \big( |u - v| \, \varphi_t + Q(u, v) \, \varphi_x \big) \, dx \, dt \ge 0 \qquad \text{với mỗi hàm thử } \varphi \ge 0 . $$ {#eq:pcs-doubled}
Trong Bước 2, hàm thử gần như là hàm chỉ thị của một hình nón. Bước này chứng minh rằng tích phân của $|u - v|$ trên các lát cắt của hình nón không tăng theo trung bình. Bước 3 nhận được điều này với hầu hết các cặp thời điểm. Trong Bước 4, thời điểm sớm hơn dần tới $0$.

Bước 1. Viết $v = v(y, s)$ theo các biến khác. Cho $\zeta_\delta \ge 0$ là một hàm chẵn trơn trên $\mathbb{R}$ với $\int \zeta_\delta = 1$ và bằng $0$ bên ngoài $[-\delta, \delta]$. Ta dùng
$$ \Psi(x, t, y, s) = \varphi(x, t) \, \zeta_\delta(x - y) \, \zeta_\delta(t - s) , $$
trong đó $\delta$ nhỏ đến mức giá của $\Psi$ nằm trong miền $t > 0$, $s > 0$. Với $(y, s)$ cố định, đây là một hàm thử theo $(x, t)$, và ta lấy $k = v(y, s)$ trong bất đẳng thức cho $u$. Với $(x, t)$ cố định, đây là một hàm thử theo $(y, s)$, và ta lấy $k = u(x, t)$ trong bất đẳng thức cho $v$. Ta lấy tích phân bất đẳng thức thứ nhất theo $(y, s)$ và bất đẳng thức thứ hai theo $(x, t)$, rồi cộng lại. Các hàm dưới dấu tích phân bị chặn, đo được và có giá compact, nên thứ tự lấy tích phân không quan trọng (@thm:fub-fubini). Vì $Q$ đối xứng nên
$$ \iint \!\! \iint \Big( |u(x, t) - v(y, s)| \, (\Psi_t + \Psi_s) + Q\big( u(x, t), v(y, s) \big) (\Psi_x + \Psi_y) \Big) \, dx \, dt \, dy \, ds \ge 0 . $$
Các đạo hàm của $\zeta_\delta$ lớn, nhưng chúng triệt tiêu nhau trong các tổng. Trong $\Psi_t + \Psi_s$, chỉ còn $\varphi_t$ thay cho $\varphi$, và trong $\Psi_x + \Psi_y$, chỉ còn $\varphi_x$. Đặt $y = x - z$ và $s = t - \tau$, và với $z, \tau$ nhỏ, đặt
$$ J(z, \tau) = \iint \Big( |u(x, t) - v(x - z, t - \tau)| \, \varphi_t + Q\big( u(x, t), v(x - z, t - \tau) \big) \, \varphi_x \Big) \, dx \, dt . $$
Bất đẳng thức nói rằng $\iint J(z, \tau)\zeta_\delta(z)\zeta_\delta(\tau) \, dz \, d\tau \ge 0$: một trung bình của $J$ trên $|z|, |\tau| \le \delta$ là $\ge 0$. Nếu $J$ liên tục tại $(0, 0)$ thì cho $\delta \to 0$ ta được $J(0, 0) \ge 0$, chính là @eq:pcs-doubled.

Các hàm $|u - k|$ và $Q(u, k)$ Lipschitz theo $k$ với các hằng số $1$ và $M$. Vậy
$$ |J(z, \tau) - J(0, 0)| \le \big( \max |\varphi_t| + M \max |\varphi_x| \big) \iint_K |v(x - z, t - \tau) - v(x, t)| \, dx \, dt , $$
trong đó $K$ là giá của $\varphi$. Ta có thể thay $v$ bằng $0$ bên ngoài một lân cận bị chặn của $K$. Khi đó $v$ khả tích trên mặt phẳng, và tích phân dần tới $0$ khi $(z, \tau) \to (0, 0)$ nhờ tính liên tục của phép tịnh tiến trong $L^1$ (@prop:lsp-translation).

Bước 2. Cho $T > 0$ và $a < b$, đặt $c = \frac{a + b}{2}$ và $r = \frac{b - a}{2}$. Cho $\lambda_\delta \in C^1(\mathbb{R})$ không tăng, bằng $1$ khi đối số $\le 0$ và bằng $0$ khi đối số $\ge \delta$. Cho $\chi \ge 0$ là một hàm lớp $C^1$ có giá compact trong $(0, T)$, và
$$ \varphi(x, t) = \chi(t) \, \lambda_\delta(\rho) , \qquad \rho = |x - c| - r - M(T - t) . $$
Gần $x = c$, ta có $\rho < 0$ và $\lambda_\delta = 1$, nên $\varphi$ thuộc lớp $C^1$. Các đạo hàm của nó là $\varphi_t = \chi'\lambda_\delta(\rho) + M\chi\lambda_\delta'(\rho)$ và, sai khác một dấu, $\varphi_x = \chi\lambda_\delta'(\rho)$. Vì $\lambda_\delta' \le 0$ và $|Q(u, v)| \le M|u - v|$ nên
$$ |u - v| \, \varphi_t + Q(u, v) \, \varphi_x \le |u - v| \, \chi'(t) \, \lambda_\delta(\rho) + \chi \, |\lambda_\delta'(\rho)| \, \big( |Q(u, v)| - M|u - v| \big) \le |u - v| \, \chi'(t) \, \lambda_\delta(\rho) . $$
Ta đưa điều này vào @eq:pcs-doubled và cho $\delta \to 0$. Theo định lý hội tụ bị trội,
$$ \int_0^T \chi'(t) \, m(t) \, dt \ge 0 , \qquad m(t) = \int_{a - M(T - t)}^{b + M(T - t)} |u(x, t) - v(x, t)| \, dx . $$ {#eq:pcs-slices}

Bước 3. Hàm $m$ bị chặn và đo được trên $(0, T)$, nên hầu hết mọi điểm là một điểm Lebesgue (@thm:ldiff-lebesgue-differentiation). Cho $t_1 < t_2$ là các điểm Lebesgue của $m$ trong $(0, T)$. Ta lấy $\chi$ với $\chi'(t) = \zeta_\delta(t - t_1) - \zeta_\delta(t - t_2)$ và $\chi = 0$ gần $0$. Hàm $\chi$ này tăng từ $0$ lên $1$ tại $t_1$ và trở về $0$ tại $t_2$. Theo @eq:pcs-slices, trung bình của $m$ với trọng số $\zeta_\delta(t - t_1)$ ít nhất bằng trung bình với trọng số $\zeta_\delta(t - t_2)$. Nếu ta chọn $\zeta_\delta(t) = \frac1\delta \zeta_1(\frac t\delta)$ thì các trọng số không vượt quá $\frac C\delta$ trên các khoảng có độ dài $2\delta$, và các trung bình dần tới $m(t_1)$ và $m(t_2)$. Vậy $m(t_1) \ge m(t_2)$.

Bước 4. Cho $t_1 \to 0$ qua các điểm Lebesgue nằm ngoài các tập có độ đo không của phần 2 trong @def:pcs-entropy-solution cho $u$ và cho $v$. Vì
$$ m(t_1) \le \int_{a - MT}^{b + MT} \big( |u(x, t_1) - g| + |g - h| + |h - v(x, t_1)| \big) \, dx , $$
ta được $m(t) \le \int_{a - MT}^{b + MT} |g - h| \, dx$ với hầu hết $t < T$. Khoảng trong $m(t)$ chứa $[a, b]$. Vậy với hầu hết $t$, tích phân của $|u - v|$ trên $[a, b]$ không vượt quá số này, với mọi $T > t$ hữu tỉ và mọi $a < b$ hữu tỉ. Ta cho $T$ giảm về $t$ và xấp xỉ các số thực $a, b$ bằng các số hữu tỉ. Các tích phân phụ thuộc liên tục vào các cận của chúng, và @eq:pcs-contraction được suy ra từ đó. Để có @eq:pcs-l1, cho $a \to -\infty$ và $b \to \infty$.
:::

::: corollary cor:pcs-unique (Tính duy nhất và so sánh) {lean="none: needs Kruzkov's contraction theorem, which Mathlib does not have"}
Cho $f \in C^1(\mathbb{R})$.

1. Với mỗi hàm đo được bị chặn $g$, bài toán @eq:pcs-law có nhiều nhất một nghiệm entropy, sai khác những thay đổi trên một tập có độ đo $0$.
2. Nếu $u$ và $v$ là các nghiệm entropy với dữ kiện $g$ và $h$, và $g \le h$ hầu khắp nơi, thì $u \le v$ hầu khắp nơi. Đặc biệt, $c \le g \le C$ kéo theo $c \le u \le C$.
:::

::: proof
Phần 1 là @eq:pcs-contraction với $g = h$. Với phần 2, nhớ lại rằng $u$ và $v$ là các nghiệm tích phân, nên $\iint \big( (u - v)\varphi_t + (f(u) - f(v))\varphi_x \big) = 0$. Ta cộng điều này với @eq:pcs-doubled và chia cho $2$. Khi đó $|u - v|$ được thay bằng $(u - v)^+ = \max(u - v, 0)$, và $Q(u, v)$ được thay bằng $f(u) - f(v)$ tại những nơi $u > v$ và bằng $0$ ở những nơi khác. Giá trị tuyệt đối của đại lượng này không vượt quá $M(u - v)^+$, nên các Bước 2 đến 4 cho
$$ \int_a^b (u - v)^+(x, t) \, dx \le \int_{a - Mt}^{b + Mt} (g - h)^+ \, dx = 0 . $$ {#eq:pcs-comparison}
Các hằng số là nghiệm entropy, và điều này cho khẳng định cuối cùng.
:::

Điều này nói gì về một bài toán đặt chỉnh (@def:pcl-well-posed)? Ta đo dữ kiện bằng $\int |g - h| \, dx$ và đo các nghiệm entropy bằng $\int |u - v| \, dx$ tại hầu hết mọi thời điểm. Khi đó có nhiều nhất một nghiệm, và nó phụ thuộc liên tục vào dữ kiện. Còn lại sự tồn tại. Với $f$ lồi đều, mục tiếp theo cho nghiệm bằng một công thức. Với $f \in C^1(\mathbb{R})$ tổng quát, sự tồn tại cũng đúng. Nó được chứng minh bằng giới hạn $\varepsilon \to 0$ trong @eq:pcs-viscous-law [@kruzkov1970; @dafermos2016, Chapter 6], và ta không dùng nó.

::: check chk:pcs-contraction
1. Cho $g = h$ trên $[-1, 1]$ và $|u|, |v| \le 1$, với $f(u) = \frac12 u^2$. Ở đâu trong mặt phẳng $(x, t)$ thì $u$ và $v$ bằng nhau?
2. Tính $\int |u - v| \, dx$ tại thời điểm $t$ cho phương trình Burgers, nếu $u$ và $v$ bắt đầu với giá trị $1$ khi $x < 0$ và khi $x < d$ tương ứng, và với $0$ ở bên phải.
3. Ở bước nào chứng minh dùng việc $u$ thỏa mãn bất đẳng thức với mọi $k$, chứ không chỉ với một giá trị?
:::
