---
title: "Bất đẳng thức Blaschke-Santaló"
source: content/G26-convex-geometry/10-polar-bodies/04-plbd-inequality.md
source_hash: "70498c2b"
translator: agent
reviewed_by: ""
---

## Một bổ đề về ba hàm

Chứng minh của Meyer và Pajor [@meyerpajor1990] cho các phép đối xứng hóa Steiner tác động lên vật thể $K$, và so sánh các vật thể cực trước và sau mỗi phép. Việc so sánh diễn ra trên một đường thẳng. Bất đẳng thức Brunn-Minkowski liên hệ thể tích của các thiết diện, và bổ đề tiếp theo chuyển nó thành một bất đẳng thức giữa các thể tích toàn phần.

::: lemma lem:plbd-one-dimensional (Ba hàm trên một nửa đường thẳng) {lean="none: Mathlib không có bất đẳng thức như vậy"}
Cho $a, b > 0$. Cho $f, g : [0, \infty) \to [0, \infty)$ là các hàm đo được, trong đó $f$ liên tục và dương trên $[0, a)$ và bằng $0$ trên $(a, \infty)$, còn $g$ liên tục và dương trên $[0, b)$ và bằng $0$ trên $(b, \infty)$. Cho $A = \int_0^\infty f$ và $B = \int_0^\infty g$ đều hữu hạn. Cho $F : [0, \infty) \to [0, \infty]$ là một hàm đo được sao cho
$$ F \Big( \frac{2 s t}{s + t} \Big) \ge f(s)^{t/(s + t)} \, g(t)^{s/(s + t)} \qquad \text{với mọi } s \in (0, a), \ t \in (0, b) . $$ {#eq:plbd-three}
Khi đó:

1. $\int_0^\infty F \ge \dfrac{2AB}{A + B}$.
2. Nếu $A = B$ và $\int_0^\infty F = A$, thì $a = b$ và $f(t) = g(t)$ với mọi $t \ne a$.
:::

::: proof
Với $0 < \tau < 1$, gọi $r(\tau) \in (0, a)$ và $s(\tau) \in (0, b)$ là các điểm thỏa mãn $\int_0^r f = \tau A$ và $\int_0^s g = \tau B$. Các hàm $r \mapsto \int_0^r f$ và $s \mapsto \int_0^s g$ có các đạo hàm dương $f(r)$ và $g(s)$, nên theo @thm:inverse-derivative, $r$ và $s$ khả vi liên tục với $r' = A/f(r)$ và $s' = B/g(s)$. Đặt
$$ w = \frac{2rs}{r + s} , \qquad \lambda = \frac{s}{r + s} , \qquad \mu = \frac{r}{r + s} . $$
Khi đó $w' = 2(r' s^2 + s' r^2)/(r + s)^2 = 2(\lambda^2 A/f(r) + \mu^2 B/g(s)) > 0$. Theo @eq:plbd-three và bất đẳng thức $x^\lambda y^\mu \le \lambda x + \mu y$ của @lem:brmk-means,
$$ F(w) \, w' \ge 2 f(r)^\lambda g(s)^\mu \Big( \lambda \frac{\lambda A}{f(r)} + \mu \frac{\mu B}{g(s)} \Big) \ge 2 f(r)^\lambda g(s)^\mu \Big( \frac{\lambda A}{f(r)} \Big)^\lambda \Big( \frac{\mu B}{g(s)} \Big)^\mu = 2 (\lambda A)^\lambda (\mu B)^\mu . $$
Cũng bất đẳng thức đó cho $(\lambda A)^{-\lambda} (\mu B)^{-\mu} \le \lambda/(\lambda A) + \mu/(\mu B) = 1/A + 1/B$. Vậy $F(w) w' \ge 2AB/(A + B)$. Vì $w$ tăng từ $0$, phép đổi biến $t = w(\tau)$ (@thm:cvar-change-of-variables) cho
$$ \int_0^\infty F(t) \, dt \ge \int_0^1 F(w(\tau)) \, w'(\tau) \, d\tau \ge \frac{2AB}{A + B} . $$

Phần 2. Cho $A = B$. Khi đó $(\lambda A)^\lambda (\mu A)^\mu = A \exp(\lambda \log \lambda + \mu \log \mu)$. Hàm $x \log x$ lồi ngặt, nên $\lambda \log \lambda + \mu \log \mu \ge 2 \cdot \frac12 \log \frac12 = -\log 2$, và dấu bằng chỉ xảy ra khi $\lambda = \mu$. Nếu $\int F = A$, thì $2(\lambda A)^\lambda (\mu A)^\mu = A$ với hầu hết $\tau$, và do tính liên tục, với mọi $\tau$. Vậy $\lambda = \mu$ và $r(\tau) = s(\tau)$ với mọi $\tau$. Tập giá trị của $r$ và $s$ là $(0, a)$ và $(0, b)$, nên $a = b$, và $\int_0^x f = \int_0^x g$ với $0 < x < a$. Lấy đạo hàm ta được $f = g$ trên $[0, a)$, và cả hai hàm bằng $0$ sau $a$.
:::

Khi $f = g$, các trọng số trong @eq:plbd-three tại $s = t$ bằng $\frac12$, và bất đẳng thức nói rằng $F(t) \ge f(t)$. Trong trường hợp tổng quát, cận của bổ đề là tốt nhất: với $f = 1$ trên $[0, a]$ và $g = 1$ trên $[0, b]$, hàm $F = 1$ trên $[0, 2ab/(a + b)]$ thỏa mãn @eq:plbd-three, vì $2st/(s + t)$ tăng theo $s$ và theo $t$, và $\int F = 2AB/(A + B)$.

## Một phép đối xứng hóa

Cho $u$ là một vectơ đơn vị. Với một vật thể lồi $L$ và $t \in \mathbb{R}$, gọi $L(t) = \{ p \in u^\perp : p + tu \in L \}$ là thiết diện của $L$ ở độ cao $t$. Với một vật thể lồi $K$, đặt $K' = K|u^\perp$, và với $x \in K'$, gọi $a(x) \le b(x)$ là hai đầu mút của dây cung của $K$ phía trên $x$, tức là $x + cu \in K$ khi và chỉ khi $a(x) \le c \le b(x)$. Ảnh đối xứng hóa Steiner $\operatorname{St}_u K$ của @prop:isym-steiner có các dây cung $[-\ell(x)/2, \ell(x)/2]$ với $\ell = b - a$.

Hàm $a$ lồi và hàm $b$ lõm trên $K'$, vì $K$ lồi. Theo @thm:cbod-lipschitz, cả hai liên tục trên phần trong $U'$ của $K'$ trong $u^\perp$. Vậy tập các điểm $x + cu$ với $x \in U'$ và $a(x) < c < b(x)$ là tập mở, và nó nằm trong $\operatorname{int} K$.

::: proposition prop:plbd-steiner-step (Một phép đối xứng hóa không làm giảm M) {lean="none: Mathlib không có phép đối xứng hóa Steiner"}
Cho $n \ge 2$, cho $K \subseteq \mathbb{R}^n$ là một vật thể lồi có điểm trong, và cho $u$ là một vectơ đơn vị. Khi đó $M(\operatorname{St}_u K) \ge M(K)$.
:::

Đây là kế hoạch của chứng minh.

- Điểm Santaló $y$ của $\operatorname{St}_u K$ nằm trong $u^\perp$, do tính đối xứng.
- Trên dây cung của $K$ phía trên $y$ có một điểm $z$ sao cho siêu phẳng $u^\perp$ chia đôi thể tích của $(K - z)^\circ$.
- Một tổ hợp lồi của hai thiết diện của $(K - z)^\circ$ ở các độ cao $t_1$ và $-t_2$ nằm trong một thiết diện của $(\operatorname{St}_u K - y)^\circ$.
- Bất đẳng thức Brunn-Minkowski và @lem:plbd-one-dimensional so sánh các thể tích.

::: proof
Bước 1. Đặt $y = s(\operatorname{St}_u K)$, và gọi $\sigma_u$ là phép đối xứng qua $u^\perp$. Theo phần 6 của @prop:isym-steiner, $\sigma_u(\operatorname{St}_u K) = \operatorname{St}_u K$, nên phần 5 của @thm:plbd-santalo-point cho $\sigma_u(y) = y$, tức là $y \in u^\perp$. Một hình cầu quanh $y$ nằm trong $\operatorname{St}_u K$, nên $y \in U'$ và $\ell(y) > 0$. Dây cung mở của $K$ phía trên $y$ nằm trong $\operatorname{int} K$.

Bước 2. Với $a(y) < c < b(y)$, đặt $z_c = y + cu$, và gọi $U(c)$ và $D(c)$ là thể tích của phần của $(K - z_c)^\circ$ có $\langle p, u \rangle \ge 0$ và của phần có $\langle p, u \rangle \le 0$. Theo @thm:cvar-polar, như trong @prop:plbd-radial,
$$ U(c) = \frac1n \int_{\langle v, u \rangle > 0} \big( h_K(v) - \langle y, v \rangle - c \langle u, v \rangle \big)^{-n} \, d\sigma(v) . $$
Hàm dưới dấu tích phân tăng ngặt theo $c$, nên $U$ tăng ngặt, và nó liên tục theo @thm:mct-dominated. Cho $c \to b(y)$, khi đó $z_c \to z_b = y + b(y) u \in \partial K$. Gọi $u_0$ là một pháp tuyến ngoài đơn vị của $K$ tại $z_b$. Điểm trong $z_c$ thỏa mãn $\langle z_c, u_0 \rangle < h_K(u_0) = \langle z_b, u_0 \rangle$, nên $\langle u, u_0 \rangle > 0$. Nửa mặt cầu $\{ \langle v, u \rangle > 0 \}$ là một lân cận của $u_0$, và chứng minh của phần 2 của @thm:plbd-santalo-point, với @lem:plbd-divergent cho nửa mặt cầu này, cho $U(c) \to \infty$. Tương tự, $D$ giảm ngặt và liên tục, và $D(c) \to \infty$ khi $c \to a(y)$. Vậy $U - D$ tăng ngặt từ $-\infty$ đến $\infty$, và theo @thm:intermediate-value có một $c$ sao cho $U(c) = D(c)$.

Bước 3. Đặt $z = z_c$ với số $c$ này. Phần 6 của @prop:isym-steiner cho $\operatorname{St}_u(K - z) = \operatorname{St}_u K - y$. Ta thay $K$ bằng $K - z$. Bây giờ $0 \in \operatorname{int} K$, điểm Santaló của $\operatorname{St}_u K$ là $0$, và $u^\perp$ chia đôi thể tích của $L = K^\circ$. Đặt $L' = (\operatorname{St}_u K)^\circ$. Với $t > 0$ và $p \in u^\perp$,
$$ \begin{aligned} p + tu \in L &\iff \langle p, x \rangle + t b(x) \le 1 , \\ p - tu \in L &\iff \langle p, x \rangle - t a(x) \le 1 , \\ p \pm tu \in L' &\iff \langle p, x \rangle + \frac{t}{2} \ell(x) \le 1 , \end{aligned} $$
trong đó mỗi điều kiện ở vế phải lấy với mọi $x \in K'$. Cho $t_1, t_2 > 0$ thỏa mãn $L(t_1) \ne \varnothing$ và $L(-t_2) \ne \varnothing$, và đặt $\lambda = t_2/(t_1 + t_2)$, $\mu = t_1/(t_1 + t_2)$ và $\tau = 2t_1 t_2/(t_1 + t_2)$. Khi đó $\lambda t_1 = \mu t_2 = \tau/2$. Với $p_1 \in L(t_1)$ và $p_2 \in L(-t_2)$, lấy $\lambda$ lần điều kiện thứ nhất cộng với $\mu$ lần điều kiện thứ hai:
$$ \langle \lambda p_1 + \mu p_2, x \rangle + \frac{\tau}{2} \big( b(x) - a(x) \big) \le 1 \quad \text{với mọi } x \in K' . $$
Vậy $\lambda L(t_1) + \mu L(-t_2) \subseteq L'(\tau)$.

Bước 4. Gọi $f(t)$, $g(t)$ và $F(t)$ là thể tích $(n - 1)$ chiều của $L(t)$, $L(-t)$ và $L'(t)$ với $t \ge 0$. Dạng nhân của bất đẳng thức Brunn-Minkowski trong $u^\perp$ (@cor:brmk-measurable, phần 3) và bước 3 cho
$$ F(\tau) \ge f(t_1)^{\lambda} g(t_2)^{\mu} . $$
Gọi $a_0$ và $b_0$ lần lượt là các số $t$ lớn nhất có $L(t) \ne \varnothing$ và có $L(-t) \ne \varnothing$. Theo định lý Brunn (@thm:brmk-sections) và vì $0 \in \operatorname{int} L$, $f$ dương và liên tục trên $[0, a_0)$, còn $g$ dương và liên tục trên $[0, b_0)$. Theo @thm:fub-tonelli, $\int_0^\infty f = \int_0^\infty g = \frac12 \operatorname{vol}(L)$, và $\operatorname{vol}(L') = 2 \int_0^\infty F$, vì $L'$ đối xứng qua $u^\perp$. Phần 1 của @lem:plbd-one-dimensional với $A = B = \frac12 \operatorname{vol}(L)$ cho
$$ M(\operatorname{St}_u K) = \operatorname{vol}(L') \ge 2A = \operatorname{vol}((K - z)^\circ) \ge M(K) , $$
trong đó $K$ lại là vật thể trước phép tịnh tiến.
:::

::: example ex:plbd-half-disc-steiner (Đối xứng hóa nửa hình tròn)
Cho $H$ là nửa hình tròn của @ex:plbd-half-disc và $u = e_2$. Dây cung của $H$ phía trên $x_1$ là $[0, \sqrt{1 - x_1^2}]$, nên $\operatorname{St}_u H$ là hình elip có các bán trục $1$ và $\frac12$. Tích thể tích của nó là $\pi^2 \approx 9.8696$, còn $\mathcal{P}(H) = 8.7163$. Vậy trong trường hợp này, tích tăng $13$ phần trăm sau một bước. @fig:plbd-steiner cho thấy các vật thể cực của bước 3 trong ví dụ này.
:::

::: figure fig:plbd-steiner {fig=g26-plbd-steiner width=0.8}
Nửa hình tròn $H$ và $u = e_2$. Nét liền: vật thể cực $L = (H - z)^\circ$, với $z = (0, 0.3582)$ được chọn để trục $x_2 = 0$ chia đôi diện tích của nó. Nét đứt: vật thể cực $L'$ của ảnh đối xứng hóa, là một hình elip có các bán trục $1$ và $2$. Hình cũng vẽ thiết diện $L(t_1)$ tại $t_1 = 1$, thiết diện $L(-t_2)$ tại $t_2 = 0.5$, và tổ hợp $\frac13 L(t_1) + \frac23 L(-t_2)$ của chúng ở độ cao $\tau = \frac23$, nằm trong $L'(\tau)$. Nửa độ dài của ba đoạn thẳng này là $0.9191$, $0.8209$ và $0.8536$, còn nửa độ dài của $L'(\tau)$ là $0.9428$.
:::

## Bất đẳng thức

Định lý tiếp theo là **bất đẳng thức Blaschke-Santaló**.

::: theorem thm:plbd-blaschke-santalo (Bất đẳng thức Blaschke-Santaló) {lean="none: Mathlib không có tích thể tích và không có điểm Santaló"}
Cho $K \subseteq \mathbb{R}^n$ là một vật thể lồi có điểm trong. Khi đó
$$ \mathcal{P}(K) = \operatorname{vol}(K) \operatorname{vol}((K - s(K))^\circ) \le \kappa_n^2 . $$
:::

::: proof
Với $n = 1$, cho $K = [-p, q]$ với $p, q > 0$. Khi đó $K^\circ = [-1/p, 1/q]$ có độ dài $(p + q)/(pq)$. Khi tịnh tiến vật thể, độ dài này nhỏ nhất tại $p = q$. Vậy $M(K) = 4/(p + q)$ và $\mathcal{P}(K) = 4 = \kappa_1^2$.

Cho $n \ge 2$. Theo @thm:isym-convergence có một dãy $K_0 = K$, $K_j = \operatorname{St}_{u_j} K_{j-1}$ với $K_j \to r_K B$, trong đó $\kappa_n r_K^n = \operatorname{vol}(K)$. Theo phần 2 của @prop:isym-steiner, $\operatorname{vol}(K_j) = \operatorname{vol}(K)$, và theo @prop:plbd-steiner-step, $M(K_j) \ge M(K)$ với mọi $j$. Cho $0 < \varepsilon < r_K$. Theo @prop:cbod-metric, $h_{K_j} \to r_K$ đều trên $S^{n-1}$, nên $h_{K_j} \ge r_K - \varepsilon$ với $j$ đủ lớn, và $(r_K - \varepsilon) B \subseteq K_j$ theo phần 4 của @prop:cbod-support-rules. Khi đó $0 \in \operatorname{int} K_j$, và theo @prop:plbd-polar-rules,
$$ M(K) \le M(K_j) \le \Phi_{K_j}(0) = \operatorname{vol}(K_j^\circ) \le \operatorname{vol}\big( (r_K - \varepsilon)^{-1} B \big) = \kappa_n (r_K - \varepsilon)^{-n} . $$
Cho $\varepsilon \to 0$. Khi đó $M(K) \le \kappa_n r_K^{-n} = \kappa_n^2 / \operatorname{vol}(K)$.
:::

Khi qua giới hạn, chứng minh chỉ cần một bất đẳng thức: $M(K_j)$ không vượt quá thể tích của vật thể cực tại một điểm, và thể tích đó gần $\kappa_n r_K^{-n}$. Nó không cần tính liên tục của $M$.

Với một vật thể có $K = -K$, định lý trở thành $\operatorname{vol}(K) \operatorname{vol}(K^\circ) \le \kappa_n^2$. Với hình lập phương $[-1, 1]^n$, vật thể cực là đa diện chữ thập (cross-polytope) $\{ y : |y_1| + \dots + |y_n| \le 1 \}$, có thể tích $2^n/n!$. Vậy $\mathcal{P} = 4^n/n!$, và $4^3/3! = 10.667 < 17.546 = (4\pi/3)^2$.

::: check chk:plbd-inequality

1. Kiểm tra @eq:plbd-three với $f = g = 1$ trên $[0, 1]$ và $F = 1$ trên $[0, 1]$, và so sánh $\int F$ với phần 1 của @lem:plbd-one-dimensional.
2. Tìm $\operatorname{St}_u T$ cho tam giác $T$ có các đỉnh $(0, 0)$, $(1, 0)$, $(0, 1)$ và $u = e_2$. Trong trường hợp này @prop:plbd-steiner-step nói gì?
3. Chứng minh của @prop:plbd-steiner-step dùng ở đâu việc $y$ là điểm Santaló của $\operatorname{St}_u K$, và dùng ở đâu việc $z$ chia đôi vật thể cực?
:::
