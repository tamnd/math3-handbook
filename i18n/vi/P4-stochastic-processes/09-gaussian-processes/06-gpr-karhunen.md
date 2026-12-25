---
title: Khai triển Karhunen-Loève
source: content/P4-stochastic-processes/09-gaussian-processes/06-gpr-karhunen.md
source_hash: "2d63c8e3"
translator: agent
reviewed_by: ""
---

Một vectơ Gauss với ma trận hiệp phương sai $\Sigma$ có các tọa độ độc lập trong cơ sở gồm các vectơ riêng của $\Sigma$ (@thm:spectral-real). Một quá trình trên $[0, 1]$ có cùng tính chất đó, với các hàm thay cho các vectơ và một tích phân thay cho tích ma trận. Trong mục này, $L^2$ là không gian các hàm bình phương khả tích trên $[0, 1]$.

::: proposition prop:gpr-mercer (Định lý Mercer) {lean="none: định lý Mercer không có trong Mathlib"}
Cho $K$ là một hàm hiệp phương sai liên tục trên $[0, 1]$. Khi đó có hữu hạn hoặc đếm được các số $\lambda_1 \ge \lambda_2 \ge \cdots > 0$ và các hàm liên tục $e_1, e_2, \ldots$, trực chuẩn trong $L^2$, với
$$ \int_0^1 K(s, t) \, e_k(t) \, dt = \lambda_k e_k(s) , \qquad K(s, t) = \sum_k \lambda_k e_k(s) e_k(t) , $$ {#eq:gpr-mercer}
trong đó chuỗi hội tụ tuyệt đối và đều trên $[0, 1]^2$.
:::

Đây là định lý Mercer năm 1909 [@mercer1909]. Ta không chứng minh nó ở đây. @exr:gpr-mercer đưa ra các bước, đi từ định lý phổ cho các toán tử tự liên hợp compact. Với $s = t$ và thêm một lần lấy tích phân, @eq:gpr-mercer cho
$$ \int_0^1 K(t, t) \, dt = \sum_k \lambda_k . $$ {#eq:gpr-trace}

::: theorem thm:gpr-karhunen-loeve (Định lý Karhunen-Loève) {lean="none: chứng minh dựa vào định lý Mercer, mà Lean chưa có"}
Cho $K$ là một hàm hiệp phương sai liên tục trên $[0, 1]$, với $\lambda_k$ và $e_k$ như trong @prop:gpr-mercer.

1. Cho $(X_t)_{0 \le t \le 1}$ là một quá trình Gauss quy tâm với hiệp phương sai $K$ và có các quỹ đạo hầu chắc chắn liên tục. Khi đó các biến
$$ Z_k = \frac{1}{\sqrt{\lambda_k}} \int_0^1 X_t \, e_k(t) \, dt $$ {#eq:gpr-coefficients}
độc lập và có phân phối chuẩn tắc, và
$$ \sup_{0 \le t \le 1} \mathbb{E}\Big[ \Big( X_t - \sum_{k \le n} \sqrt{\lambda_k} \, Z_k \, e_k(t) \Big)^2 \Big] = \sup_{0 \le t \le 1} \sum_{k > n} \lambda_k e_k(t)^2 \to 0 . $$ {#eq:gpr-kl}
2. Ngược lại, cho $Z_1, Z_2, \ldots$ độc lập và có phân phối chuẩn tắc. Với mỗi $t$, chuỗi $\sum_k \sqrt{\lambda_k} Z_k e_k(t)$ hội tụ theo trung bình bình phương, và các tổng của nó tạo thành một quá trình Gauss quy tâm với hiệp phương sai $K$.
:::

Chuỗi trong phần 1 là **khai triển Karhunen-Loève** của $X$.

::: proof
Ta dùng một sự kiện hai lần. Nếu các biến chuẩn quy tâm $V_m$ hội tụ đến $V$ hầu chắc chắn hoặc theo trung bình bình phương, và $\operatorname{Var} V_m \to v$, thì $V \sim \mathcal{N}(0, v)$, trong đó $\mathcal{N}(0, 0)$ là phân phối của hằng số $0$. Để thấy điều này, cho $m \to \infty$ ở cả hai vế của $\mathbb{E}[e^{iuV_m}] = e^{-u^2 \operatorname{Var}(V_m)/2}$.

1. Trên tập không đáng kể gồm các quỹ đạo không liên tục, ta đặt $X = 0$. Tích phân trong @eq:gpr-coefficients là giới hạn của các tổng Riemann $R_{k,m} = \frac1m \sum_{j=1}^{m} X_{j/m} e_k(j/m)$, nên $Z_k$ là một biến ngẫu nhiên. Vì $K$ và các $e_k$ liên tục, khi $m \to \infty$
$$ \mathbb{E}[R_{k,m} R_{l,m}] \to \int_0^1 \!\! \int_0^1 K(s, t) e_k(s) e_l(t) \, ds \, dt = \lambda_k \mathbf{1}\{k = l\} , \qquad \mathbb{E}[X_t R_{k,m}] \to \lambda_k e_k(t) . $$
Xét một tổ hợp tuyến tính $V$ của $X_t$, $Z_1, \ldots, Z_n$. Nó là giới hạn của các tổ hợp $V_m$ cùng dạng của $X_t$ và các $\lambda_k^{-1/2} R_{k,m}$. Các biến này là chuẩn quy tâm hoặc hằng, và các phương sai của chúng hội tụ. Vậy $V$ là chuẩn hoặc hằng, với phương sai giới hạn. Theo @prop:lind-gaussian-linear, vectơ $(X_t, Z_1, \ldots, Z_n)$ là vectơ Gauss, với
$$ \mathbb{E}[Z_k Z_l] = \mathbf{1}\{k = l\} , \qquad \mathbb{E}[X_t Z_k] = \sqrt{\lambda_k} \, e_k(t) . $$
Phương trình thứ nhất cho các biến chuẩn tắc độc lập $Z_k$ (@prop:lind-uncorrelated-independent). Với cả hai phương trình, việc khai triển bình phương cho thấy kỳ vọng trong @eq:gpr-kl bằng $K(t, t) - \sum_{k \le n} \lambda_k e_k(t)^2$. Đại lượng này bằng $\sum_{k > n} \lambda_k e_k(t)^2$, và nó tiến đến $0$ đều theo @prop:gpr-mercer.

2. Gọi $S_n(t)$ là tổng riêng. Với $m < n$ ta có $\mathbb{E}[(S_n(t) - S_m(t))^2] = \sum_{m < k \le n} \lambda_k e_k(t)^2$, nên các tổng riêng là một dãy Cauchy theo trung bình bình phương và có một giới hạn $X_t$. Mỗi tổ hợp $\sum_i a_i X_{t_i}$ là giới hạn theo trung bình bình phương của $\sum_i a_i S_n(t_i)$, nên nó là chuẩn hoặc hằng. Cuối cùng $\mathbb{E}[X_s X_t] = \lim_n \sum_{k \le n} \lambda_k e_k(s) e_k(t) = K(s, t)$.
:::

Định lý không khẳng định rằng chuỗi hội tụ đều trên hầu hết mọi quỹ đạo. Chương 10 chứng minh điều này cho chuỗi @eq:gpr-wiener-series, và do đó cho khai triển của cầu Brown.

::: example ex:gpr-bridge-expansion (Cầu Brown như một chuỗi sin)
Cho $K(s, t) = \min(s, t) - st$, cho $f$ liên tục và $u(s) = \int_0^1 K(s, t) f(t) \, dt$. Khi đó
$$ u(s) = (1 - s) \int_0^s t f(t) \, dt + s \int_s^1 (1 - t) f(t) \, dt . $$
Vậy $u(0) = u(1) = 0$, và lấy đạo hàm hai lần cho $u'' = -f$. Nếu $u = \lambda f$ với $\lambda > 0$ thì $\lambda f'' = -f$ và $f(0) = f(1) = 0$, nên $f$ là một bội của $\sin(k \pi t)$ với $k \ge 1$ và $\lambda = 1/(k^2 \pi^2)$. Ngược lại, với $f = \sin(k \pi t)$, hàm $f/(k^2\pi^2)$ có đạo hàm cấp hai $-f$ và bằng $0$ tại cả hai đầu, giống như $u$, nên hai hàm này bằng nhau. Danh sách của @prop:gpr-mercer chứa mỗi hàm như vậy. Nếu $f$ trực giao với mọi $e_k$ thì @eq:gpr-mercer sẽ cho $u = 0$. Do đó
$$ e_k(t) = \sqrt2 \sin(k \pi t) , \qquad \lambda_k = \frac{1}{k^2 \pi^2} , \qquad X_t = \sqrt2 \sum_{k \ge 1} Z_k \frac{\sin(k \pi t)}{k \pi} . $$ {#eq:gpr-bridge-series}
Ở đây @eq:gpr-trace trở thành $\frac16 = \sum_k 1/(k^2 \pi^2)$, chính là đẳng thức $\sum 1/k^2 = \pi^2/6$ của Euler.

Bây giờ cho $B$ là một chuyển động Brown trên $[0, 1]$ và $Z_0 = B_1$. Theo @prop:gpr-bridge, $B_t = t Z_0 + X_t$ với một cầu Brown $X$ độc lập với $Z_0$. Vậy với mỗi $t$, theo trung bình bình phương,
$$ B_t = t Z_0 + \sqrt2 \sum_{k \ge 1} Z_k \frac{\sin(k \pi t)}{k \pi} , $$ {#eq:gpr-wiener-series}
với các biến chuẩn tắc độc lập $Z_0, Z_1, \ldots$
:::

Khai triển Karhunen-Loève của chính chuyển động Brown thì khác. Các hàm và các số của nó là
$$ e_k(t) = \sqrt2 \sin\big( (k - \tfrac12) \pi t \big) , \qquad \lambda_k = \frac{1}{(k - \frac12)^2 \pi^2} \qquad (k \ge 1) , $$ {#eq:gpr-brownian-eigen}
theo cùng phương pháp (@exr:gpr-eigenvalues). Tổng $\int_0^1 \mathbb{E}[B_t^2] \, dt = \frac12$ bằng tổng các $\lambda_k$. Số thứ nhất, $4/\pi^2 \approx 0.405$, chiếm $81$ phần trăm tổng đó, bốn số đầu cộng lại chiếm $95$ phần trăm, và $50$ số đầu chiếm $99.6$ phần trăm (@fig:gpr-karhunen).

::: figure fig:gpr-karhunen {fig=p4-gpr-karhunen width=1.0 panels=2}
Chuyển động Brown trên $[0, 1]$. (a) Bốn hàm riêng đầu tiên $e_1, \ldots, e_4$. (b) Một quỹ đạo mô phỏng với $50$ số hạng của khai triển, và tổng của $4$ số hạng đầu, lấy từ hạt giống numpy $5$.
:::

::: check chk:gpr-karhunen
1. Các số $\lambda_k$ và các hàm $e_k$ ứng với $K(s, t) = 1$ là gì?
2. Giả thiết nào của phần 1 làm cho tích phân trong @eq:gpr-coefficients có nghĩa?
3. Vì sao @eq:gpr-wiener-series và @eq:gpr-brownian-eigen không mâu thuẫn với nhau?
:::
