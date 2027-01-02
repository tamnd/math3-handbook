---
title: "Định lý Harris"
source: content/C13-monte-carlo-methods/08-drift-minorization-coupling/03-drmc-harris.md
source_hash: "840e9198"
translator: agent
reviewed_by: ""
---

Mục này chứng minh rằng một điều kiện trôi và một điều kiện chặn dưới trên một tập mức của $V$ làm cho $P$ là một phép co ngặt đối với $\rho_\beta$, với một $\beta > 0$ thích hợp. Chứng minh là chứng minh ngắn của Hairer và Mattingly [@hairermattingly2011], và mọi hằng số trong đó đều tường minh.

## Phép co

::: theorem thm:drmc-harris-contraction (Định lý Harris, dạng phép co) {lean="none: not in Mathlib; Mathlib has no weighted distance for kernels"}
Cho $P$ thỏa mãn điều kiện trôi hình học @eq:drmc-drift với $V$, $\gamma \in (0, 1)$ và $K > 0$. Cho $R > 2K/(1 - \gamma)$, và cho tập mức $C = \{V \le R\}$ là $(1, \varepsilon, \nu)$-nhỏ (@def:gssc-small-set) với $0 < \varepsilon \le 1$:
$$ P(x, \cdot) \ge \varepsilon \, \nu \qquad \text{với mọi } x \in C . $$
Cố định $\varepsilon_0 \in (0, \varepsilon)$ và đặt
$$ \beta = \frac{\varepsilon_0}{K} , \qquad \gamma_0 = \gamma + \frac{2K}{R} , \qquad \bar\alpha = \max\Bigl( 1 - \varepsilon + \varepsilon_0 , \ \frac{2 + \beta \gamma_0 R}{2 + \beta R} \Bigr) . $$ {#eq:drmc-harris-constants}
Khi đó $\gamma < \gamma_0 < 1$ và $\bar\alpha < 1$, và với mọi $\mu_1, \mu_2 \in \mathcal{P}_V$,
$$ \rho_\beta(\mu_1 P, \mu_2 P) \le \bar\alpha \, \rho_\beta(\mu_1, \mu_2) . $$
:::

::: proof
*Kế hoạch.* (i) Theo @lem:drmc-lipschitz-norm, chỉ cần chỉ ra $|P\varphi(x) - P\varphi(y)| \le \bar\alpha \, d_\beta(x, y)$ khi $[\varphi]_\beta \le 1$, và ta có thể lấy $\|\varphi\|_\beta \le 1$. (ii) Nếu $V(x) + V(y) \ge R$, độ trôi cho cận. (iii) Nếu $V(x) + V(y) < R$, thì $x, y \in C$, và phần chung $\varepsilon \nu$ của $P(x, \cdot)$ và $P(y, \cdot)$ triệt tiêu. (iv) Tính đối ngẫu biến cận trên các hàm thành cận trên các độ đo.

*Các hằng số.* Vì $R > 2K/(1 - \gamma)$, ta có $2K/R < 1 - \gamma$, nên $\gamma < \gamma_0 < 1$. Khi đó $\frac{2 + \beta\gamma_0 R}{2 + \beta R} < 1$ và $1 - \varepsilon + \varepsilon_0 < 1$, nên $\bar\alpha < 1$. Số hạng thứ hai trong $\bar\alpha$ là một trung bình có trọng của $1$ và $\gamma_0$, nên nó ít nhất bằng $\gamma_0$, và $\gamma < \bar\alpha$.

*Rút gọn.* Cho $\varphi$ đo được với $[\varphi]_\beta \le 1$. Theo Phần 2 của @lem:drmc-lipschitz-norm, có $c$ với $\|\varphi + c\|_\beta \le 1$. Thay $\varphi$ bằng $\varphi + c$ không làm thay đổi $[\varphi]_\beta$ và cũng không làm thay đổi các hiệu $P\varphi(x) - P\varphi(y)$, nên cho $\|\varphi\|_\beta \le 1$, tức là $|\varphi| \le 1 + \beta V$. Khi đó $P|\varphi| \le 1 + \beta PV < \infty$ ở mọi nơi, nên $P\varphi$ là một hàm đo được hữu hạn. Cố định $x \ne y$. Ta chỉ ra
$$ |P\varphi(x) - P\varphi(y)| \le \bar\alpha \bigl( 2 + \beta V(x) + \beta V(y) \bigr) . $$ {#eq:drmc-two-point}

*Trường hợp A: $V(x) + V(y) \ge R$.* Theo độ trôi,
$$ |P\varphi(x) - P\varphi(y)| \le P(1 + \beta V)(x) + P(1 + \beta V)(y) \le 2 + 2\beta K + \beta\gamma s , \qquad s = V(x) + V(y) . $$
Hàm $f(s) = (2 + 2\beta K + \beta\gamma s)/(2 + \beta s)$ có đạo hàm cùng dấu với $\beta\gamma(2 + \beta s) - \beta(2 + 2\beta K + \beta\gamma s) = -2\beta(1 - \gamma + \beta K) < 0$. Vậy với $s \ge R$,
$$ f(s) \le f(R) = \frac{2 + \beta R (\gamma + 2K/R)}{2 + \beta R} = \frac{2 + \beta \gamma_0 R}{2 + \beta R} \le \bar\alpha , $$
và đây là @eq:drmc-two-point.

*Trường hợp B: $V(x) + V(y) < R$.* Khi đó $V(x) < R$ và $V(y) < R$, nên $x, y \in C$. Các độ đo $Q_x = P(x, \cdot) - \varepsilon\nu$ và $Q_y = P(y, \cdot) - \varepsilon\nu$ không âm, với tổng khối lượng $1 - \varepsilon$. Hơn nữa $\nu(1 + \beta V) \le P(1 + \beta V)(x)/\varepsilon < \infty$, nên $\nu(\varphi)$ tồn tại, và các số hạng $\varepsilon\nu(\varphi)$ triệt tiêu:
$$ P\varphi(x) - P\varphi(y) = Q_x(\varphi) - Q_y(\varphi) . $$
Vì $Q_x \le P(x, \cdot)$, ta được $|Q_x(\varphi)| \le Q_x(1 + \beta V) \le (1 - \varepsilon) + \beta PV(x) \le 1 - \varepsilon + \beta\gamma V(x) + \beta K$, và điều tương tự với $y$. Với $\beta K = \varepsilon_0$,
$$ |P\varphi(x) - P\varphi(y)| \le 2(1 - \varepsilon + \varepsilon_0) + \beta\gamma \bigl( V(x) + V(y) \bigr) \le \bar\alpha \bigl( 2 + \beta V(x) + \beta V(y) \bigr) , $$
theo $1 - \varepsilon + \varepsilon_0 \le \bar\alpha$ và $\gamma < \bar\alpha$. Khi $\varepsilon = 1$, các độ đo $Q_x$ và $Q_y$ bằng $0$, và cùng cận đó vẫn đúng.

*Các độ đo.* Cho $\mu_1, \mu_2 \in \mathcal{P}_V$. Theo độ trôi, $\mu_i P(V) \le \gamma \mu_i(V) + K < \infty$, nên $\mu_i P \in \mathcal{P}_V$. Cho $\|\varphi\|_\beta \le 1$. Khi đó $[\varphi]_\beta \le 1$, và hai trường hợp cho $[P\varphi]_\beta \le \bar\alpha$. Vì $|P\varphi| \le 1 + \beta PV$ khả tích đối với $\mu_i$, định lý Tonelli cho $(\mu_i P)(\varphi) = \mu_i(P\varphi)$. Phần 3 của @lem:drmc-lipschitz-norm, áp dụng cho $\bar\alpha^{-1} P\varphi$, cho
$$ |(\mu_1 P)(\varphi) - (\mu_2 P)(\varphi)| = |\mu_1(P\varphi) - \mu_2(P\varphi)| \le \bar\alpha \, \rho_\beta(\mu_1, \mu_2) . $$
Lấy cận trên đúng theo $\varphi$.
:::

Đây là Theorem 1.3 của Hairer và Mattingly, với $\alpha$ và $\alpha_0$ của các tác giả được viết là $\varepsilon$ và $\varepsilon_0$ [@hairermattingly2011, Theorem 1.3]. $\bar\alpha$ của các tác giả có thêm số hạng thứ ba $\gamma$ trong cực đại, và chứng minh cho thấy số hạng này không bao giờ lớn nhất. Hai trường hợp chia mặt phẳng các cặp điểm như trong @fig:drmc-two-cases. Ở xa, độ trôi kéo cả hai xích vào trong; trên $C \times C$, hai xích có thể gặp nhau.

::: figure fig:drmc-two-cases {fig=c13-drmc-two-cases width=0.6}
Hai trường hợp của chứng minh cho xích AR(1) với $V(x) = 1 + x^2$ và $R = 7$. Trường hợp A là miền tô bóng $V(x) + V(y) \ge 7$, ở ngoài đường tròn $x^2 + y^2 = 5$. Trường hợp B là hình tròn ở trong đường tròn đó, hình tròn này nằm trong hình vuông $C \times C$ với $C = [-\sqrt 6, \sqrt 6]$.
:::

## Phân phối bất biến và tốc độ

::: proposition prop:drmc-invariant-exists (Phân phối bất biến) {lean="none: not in Mathlib; Mathlib has ProbabilityTheory.Kernel.Invariant but no existence theorem of this kind"}
Dưới các giả thiết của @thm:drmc-harris-contraction, $P$ có đúng một xác suất bất biến $\pi$, và $\pi(V) \le K/(1 - \gamma)$. Mọi xác suất bất biến $\pi'$ của $P$ đều thỏa mãn $\pi'(V) \le K/(1 - \gamma)$.
:::

::: proof
*Các mômen.* Bằng quy nạp, $P^n V \le \gamma P^{n-1} V + K$ cho
$$ P^n V \le \gamma^n V + K \, \frac{1 - \gamma^n}{1 - \gamma} \le \gamma^n V + \frac{K}{1 - \gamma} . $$ {#eq:drmc-iterated-drift}

*Một cận cho mọi phân phối bất biến.* Cho $\pi'$ là một xác suất bất biến và $M > 0$. Khi đó $P^n(V \wedge M) \le \min(P^n V, M) \le \min(\gamma^n V + K/(1 - \gamma), M)$. Vì $\pi' P^n = \pi'$,
$$ \pi'(V \wedge M) = \pi'\bigl( P^n (V \wedge M) \bigr) \le \pi'\Bigl( \min\bigl( \gamma^n V + \tfrac{K}{1 - \gamma}, M \bigr) \Bigr) . $$
Hàm dưới dấu tích phân không vượt quá $M$ và hội tụ từng điểm về $\min(K/(1 - \gamma), M)$ khi $n \to \infty$, vì $V$ hữu hạn. Theo định lý hội tụ bị trội, $\pi'(V \wedge M) \le K/(1 - \gamma)$. Cho $M \to \infty$; định lý hội tụ đơn điệu cho $\pi'(V) \le K/(1 - \gamma)$.

*Tính duy nhất.* Nếu $\pi$ và $\pi'$ bất biến, thì cả hai đều nằm trong $\mathcal{P}_V$, và $\rho_\beta(\pi, \pi') = \rho_\beta(\pi P, \pi' P) \le \bar\alpha \rho_\beta(\pi, \pi')$. Số hữu hạn này bằng $0$, nên $\pi(\varphi) = \pi'(\varphi)$ với mọi hàm đo được bị chặn $\varphi$, và $\pi = \pi'$.

*Một dãy Cauchy.* Cố định $x \in E$ và cho $\mu_n = \delta_x P^n$. Theo @eq:drmc-iterated-drift, $\mu_n \in \mathcal{P}_V$. Theo @thm:drmc-harris-contraction và @eq:drmc-rho-point,
$$ \rho_\beta(\mu_{n+1}, \mu_n) = \rho_\beta(\mu_1 P^n, \mu_0 P^n) \le \bar\alpha^n \rho_\beta(\mu_1, \delta_x) \le \bar\alpha^n \bigl( 2 + \beta V(x) + \beta PV(x) \bigr) . $$
Vì $2 d_{TV} = \rho_0 \le \rho_\beta$, các số $t_n = \sum_{k \ge n} d_{TV}(\mu_{k+1}, \mu_k)$ hữu hạn và tiến về $0$. Với $m \ge n$ và $B \in \mathcal{E}$, $|\mu_m(B) - \mu_n(B)| \le t_n$.

*Giới hạn.* Vậy $\pi(B) = \lim_n \mu_n(B)$ tồn tại với mọi $B \in \mathcal{E}$, và $|\pi(B) - \mu_n(B)| \le t_n$. Là giới hạn của các độ đo xác suất, $\pi \ge 0$, $\pi(E) = 1$ và $\pi$ cộng tính hữu hạn. Cho $B_1, B_2, \ldots$ rời nhau, và cho $D_J = \bigcup_{j > J} B_j$. Cho trước $\eta > 0$, chọn $n$ với $t_n < \eta$, rồi chọn $J_0$ với $\mu_n(D_J) < \eta$ khi $J \ge J_0$; bước này dùng tính cộng tính đếm được của $\mu_n$. Khi đó $\pi(D_J) \le \mu_n(D_J) + t_n < 2\eta$ khi $J \ge J_0$. Theo tính cộng tính hữu hạn, $\pi(\bigcup_j B_j) = \sum_{j \le J} \pi(B_j) + \pi(D_J)$, và $\pi(D_J) \to 0$. Vậy $\pi$ là một độ đo xác suất, và $d_{TV}(\mu_n, \pi) \le t_n \to 0$.

*Tính bất biến.* Với các độ đo xác suất $\mu$ và $\mu'$ và $B \in \mathcal{E}$, hàm $\psi = P(\cdot, B)$ nhận giá trị trong $[0, 1]$, và @eq:drmc-tv-functions cho $|\mu P(B) - \mu' P(B)| = |\mu(\psi) - \mu'(\psi)| \le d_{TV}(\mu, \mu')$. Do đó $d_{TV}(\mu_{n+1}, \pi P) \le d_{TV}(\mu_n, \pi) \to 0$. Vì ta cũng có $d_{TV}(\mu_{n+1}, \pi) \to 0$, nên $\pi P = \pi$. Cận của $\pi(V)$ là bước thứ hai.
:::

::: corollary cor:drmc-geometric (Hội tụ hình học) {lean="none: not in Mathlib"}
Dưới các giả thiết của @thm:drmc-harris-contraction, cho $\pi$ là xác suất bất biến. Với mọi $\mu \in \mathcal{P}_V$ và $n \ge 0$,
$$ \rho_\beta(\mu P^n, \pi) \le \bar\alpha^n \rho_\beta(\mu, \pi) , \qquad d_{TV}\bigl( P^n(x, \cdot), \pi \bigr) \le \tfrac12 \bar\alpha^n \Bigl( 2 + \beta V(x) + \frac{\beta K}{1 - \gamma} \Bigr) . $$ {#eq:drmc-geometric}
Với mọi hàm đo được $\varphi$ có $\|\varphi\|_\beta < \infty$,
$$ \bigl\| P^n\varphi - \pi(\varphi) \bigr\|_\beta \le C_\pi \bar\alpha^n \, \bigl\| \varphi - \pi(\varphi) \bigr\|_\beta , \qquad C_\pi = 2 + \beta \pi(V) \le 2 + \frac{\beta K}{1 - \gamma} . $$ {#eq:drmc-geometric-functions}
Nói riêng, $P$ ergodic hình học, với $r = \bar\alpha$ và $M(x)$ hữu hạn với mọi $x$.
:::

::: proof
Cận thứ nhất là @thm:drmc-harris-contraction áp dụng $n$ lần, với $\pi P = \pi$. Với $\mu = \delta_x$, @eq:drmc-rho-point, $\pi(V) \le K/(1 - \gamma)$ và $2 d_{TV} \le \rho_\beta$ cho cận thứ hai. Với cận thứ ba, cho $\psi = \varphi - \pi(\varphi)$ và $a = \|\psi\|_\beta$. Khi đó $\pi(\psi) = 0$, $\pi P^n = \pi$, và $|\psi| \le a(1 + \beta V)$, nên
$$ |P^n\varphi(x) - \pi(\varphi)| = \bigl| (\delta_x P^n)(\psi) - \pi(\psi) \bigr| \le a \, \rho_\beta(\delta_x P^n, \pi) \le a \, \bar\alpha^n \bigl( 2 + \beta V(x) + \beta\pi(V) \bigr) . $$
Cuối cùng $2 + \beta V + \beta\pi(V) \le (2 + \beta\pi(V))(1 + \beta V)$, vì vế phải bằng vế trái cộng thêm $\beta V + \beta^2 \pi(V) V$.
:::

Chứng minh cần đến hằng số $C_\pi$, và chương này không chỉ ra liệu có bỏ được nó hay không. Phép co đúng cho nửa chuẩn $[\cdot]_\beta$, và theo @lem:drmc-lipschitz-norm, nửa chuẩn này bằng $\|\varphi + c\|_\beta$ với hằng số $c$ tốt nhất, mà nói chung hằng số đó không phải là $-\pi(\varphi)$. Hairer và Mattingly phát biểu cận với một hằng số như vậy [@hairermattingly2011, Theorem 1.2].

Thường thì chỉ một lũy thừa $P^m$ mới có một điều kiện chặn dưới trên tập mức, như với Metropolis bước ngẫu nhiên trong Mục 8.5.

::: corollary cor:drmc-m-step (Điều kiện chặn dưới cho một lũy thừa của hạch) {lean="none: not in Mathlib"}
Cho $P$ thỏa mãn điều kiện trôi hình học với $V$, $\gamma \in (0, 1)$ và $K > 0$, cho $R > 2K/(1 - \gamma)$, và cho $C = \{V \le R\}$ là $(m, \varepsilon, \nu)$-nhỏ với một số nguyên $m \ge 1$. Cho $K_m = K(1 - \gamma^m)/(1 - \gamma)$, và cho $\beta$ và $\bar\alpha_m$ là các hằng số @eq:drmc-harris-constants ứng với $\gamma^m$, $K_m$, $R$, $\varepsilon$ và một $\varepsilon_0 \in (0, \varepsilon)$ nào đó. Khi đó $P$ có đúng một xác suất bất biến $\pi$, $\pi(V) \le K/(1 - \gamma)$, và với $\mu \in \mathcal{P}_V$, $n \ge 0$ và $\|\varphi\|_\beta < \infty$,
$$ \begin{aligned} \rho_\beta(\mu P^n, \pi) &\le (1 + \beta K)^{m-1} \, \bar\alpha_m^{\lfloor n/m \rfloor} \rho_\beta(\mu, \pi) , \\ \bigl\| P^n\varphi - \pi(\varphi) \bigr\|_\beta &\le (1 + \beta K)^{m-1} (2 + \beta\pi(V)) \, \bar\alpha_m^{\lfloor n/m \rfloor} \bigl\| \varphi - \pi(\varphi) \bigr\|_\beta . \end{aligned} $$
:::

::: proof
Theo @eq:drmc-iterated-drift, $P^m V \le \gamma^m V + K_m$, và $2K_m/(1 - \gamma^m) = 2K/(1 - \gamma) < R$. Vậy @thm:drmc-harris-contraction, @prop:drmc-invariant-exists và @cor:drmc-geometric áp dụng được cho $P^m$. Cho $\pi$ là xác suất bất biến duy nhất của $P^m$. Khi đó $\pi P$ bất biến đối với $P^m$, vì $(\pi P) P^m = (\pi P^m) P = \pi P$, nên $\pi P = \pi$. Mọi xác suất bất biến của $P$ đều bất biến đối với $P^m$, nên $\pi$ là xác suất bất biến duy nhất, và $\pi(V) \le K_m/(1 - \gamma^m) = K/(1 - \gamma)$.

Với $\|\varphi\|_\beta \le 1$, $|P\varphi| \le 1 + \beta\gamma V + \beta K \le (1 + \beta K)(1 + \beta V)$. Vậy $\|P\varphi\|_\beta \le 1 + \beta K$, và $\rho_\beta(\mu P, \mu' P) \le (1 + \beta K) \rho_\beta(\mu, \mu')$ với $\mu, \mu' \in \mathcal{P}_V$. Viết $n = qm + j$ với $0 \le j < m$. Khi đó
$$ \rho_\beta(\mu P^n, \pi) = \rho_\beta\bigl( (\mu P^{qm}) P^j, \pi P^j \bigr) \le (1 + \beta K)^j \, \bar\alpha_m^q \, \rho_\beta(\mu, \pi) . $$
Cận cho các hàm suy ra từ đây như trong chứng minh của @cor:drmc-geometric.
:::

## Xích AR(1)

Với xích AR(1), $V(x) = 1 + x^2$, $\gamma = \rho^2$ và $K = 2(1 - \rho^2)$, nên mọi $R > 4$ đều dùng được. Tập mức $C = \{V \le R\}$ là đoạn $[-c, c]$ với $c = \sqrt{R - 1}$. Theo @prop:gssc-ar1-small, nó là $(1, \varepsilon, \nu)$-nhỏ với $\varepsilon = 2\Phi(-|\rho| c / s)$, trong đó $\Phi$ là hàm phân phối chuẩn tắc. Với mỗi $R$, chương trình chọn $\varepsilon_0$ sao cho hai số hạng của $\bar\alpha$ bằng nhau. Với $\rho = 0.5$, nó cho các giá trị sau.

| $R$ | $\varepsilon$ | $\varepsilon_0$ | $\beta$ | $\gamma_0$ | $\bar\alpha$ | $C_\pi$ |
| --- | --- | --- | --- | --- | --- | --- |
| $5$ | $0.2482$ | $0.2094$ | $0.1396$ | $0.8500$ | $0.9612$ | $2.279$ |
| $7$ | $0.1573$ | $0.0977$ | $0.0651$ | $0.6786$ | $0.9404$ | $2.130$ |
| $10$ | $0.0833$ | $0.0356$ | $0.0237$ | $0.5500$ | $0.9523$ | $2.047$ |

Ở đây $C_\pi = 2 + 2\beta$, vì $\pi = \mathcal{N}(0, 1)$ có $\pi(V) = 2$. Một $R$ nhỏ giữ cho $\varepsilon$ lớn nhưng đẩy $\gamma_0$ về phía $1$; một $R$ lớn làm điều ngược lại. Trên $R \in (4, 84]$, giá trị tốt nhất là $\bar\alpha = 0.9403$, tại $R = 7.13$. Tốc độ chính xác tốt hơn nhiều. Theo @prop:gssc-ar1-invariant, $P^n(x, \cdot) = \mathcal{N}(\rho^n x, 1 - \rho^{2n})$, và với $x \ne 0$, khoảng cách của nó đến $\mathcal{N}(0, 1)$ cỡ $0.5^n |x|$. Định lý đánh đổi độ sắc để có tính tổng quát: nó chỉ nhìn thấy $P$ qua $\gamma$, $K$, $R$ và $\varepsilon$. @exr:drmc-harris-ar1 so sánh hai tốc độ với các giá trị $\rho$ khác.

::: check chk:drmc-harris

1. Trong @thm:drmc-harris-contraction, cho $\gamma = 1/2$, $K = 1$, $R = 8$ và $\varepsilon = 1/2$. Hãy tính $\gamma_0$, và tính $\bar\alpha$ với $\varepsilon_0 = 1/4$.
2. Chứng minh dùng $R > 2K/(1 - \gamma)$ ở đâu?
3. Vì sao tính duy nhất trong @prop:drmc-invariant-exists cần cận của $\pi'(V)$ với mọi $\pi'$ bất biến?
:::
