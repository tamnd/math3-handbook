---
title: "Các phép chiếu"
source: content/N20-geometric-measure-theory/05-densities-marstrand/07-mdns-projections.md
source_hash: "0e098f07"
translator: agent
reviewed_by: ""
---

Với $\theta \in [0, \pi)$, cho $p_\theta(x) = x \cdot (\cos \theta, \sin \theta)$ là phép chiếu lên đường thẳng theo hướng $\theta$. Nó có hằng số Lipschitz $1$, nên với mọi tập $A \subset \mathbb{R}^2$ ta có
$$ \dim_H p_\theta(A) \le \min(\dim_H A, 1) . $$ {#eq:mdns-projection-above}
Một đoạn thẳng có bóng với số chiều $0$ theo một hướng. Marstrand đã chứng minh rằng một tập compact chỉ mất chiều trên một tập hướng có độ đo không. Ta theo chứng minh của Kaufman [@kaufman1968].

## Hầu hết mọi hướng

::: theorem thm:mdns-projections (Định lý phép chiếu Marstrand)
Cho $A \subset \mathbb{R}^2$ là compact.

1. Với hầu hết mọi $\theta \in [0, \pi)$ theo độ đo Lebesgue, ta có $\dim_H p_\theta(A) = \min(\dim_H A, 1)$.
2. Nếu $\dim_H A > 1$ thì $p_\theta(A)$ có độ dài dương với hầu hết mọi $\theta \in [0, \pi)$.
:::

Đây là **định lý phép chiếu Marstrand** [@marstrand1954]. Ta không cần biết hàm $\theta \mapsto \dim_H p_\theta(A)$ có đo được hay không, vì tập có độ đo không đến từ năng lượng của một độ đo.

::: proof
Với một độ đo hữu hạn $\mu$ trên $A$, cho $\mu_\theta(B) = \mu(p_\theta^{-1}(B))$ là ảnh của nó trên đường thẳng. Độ đo này tập trung trên tập compact $p_\theta(A)$ và có cùng tổng khối lượng. Với $z = |z| (\cos \alpha, \sin \alpha)$ ta có $p_\theta(z) = |z| \cos(\theta - \alpha)$.

*Phần 1.* Theo @eq:mdns-projection-above, chỉ còn phải chứng minh cận dưới. Cho $0 < t < \min(\dim_H A, 1)$. Theo @cor:mdns-energy-dimension, có một độ đo hữu hạn $\mu \ne 0$ trên $A$ với $I_t(\mu) < \infty$. Định lý Tonelli (@thm:fub-tonelli) cho
$$ \int_0^\pi I_t(\mu_\theta) \, d\theta = \int \int \int_0^\pi \frac{d\theta}{|p_\theta(x - y)|^t} \, d\mu(x) \, d\mu(y) = c_t \, I_t(\mu) , \qquad c_t = \int_0^\pi \frac{d\theta}{|\cos \theta|^t} . $$
Ở đây $|\cos \theta| \ge \frac{2}{\pi} |\theta - \frac{\pi}{2}|$ trên $[0, \pi]$, nên $c_t \le \frac{\pi}{1 - t} < \infty$. Đây là chỗ ta cần $t < 1$. Vậy $I_t(\mu_\theta) < \infty$ với hầu hết mọi $\theta$, và khi đó $\dim_H p_\theta(A) \ge t$ theo @cor:mdns-energy-dimension. Hãy lấy một dãy các số $t$ tăng tới $\min(\dim_H A, 1)$, và lấy hợp của các tập có độ đo không.

*Phần 2.* Bây giờ có một độ đo hữu hạn $\mu \ne 0$ trên $A$ với $I_1(\mu) < \infty$. Với $z \ne 0$ và $r > 0$, tập các $\theta \in [0, \pi)$ có $|p_\theta(z)| \le r$ có độ đo không quá $\pi r/|z|$, theo cùng cận đó của cosin. Với $r_j = \frac1j$, bổ đề Fatou và định lý Tonelli cho
$$ \int_0^\pi \int \liminf_{j \to \infty} \frac{\mu_\theta(\overline{B}(u, r_j))}{2 r_j} \, d\mu_\theta(u) \, d\theta \le \liminf_{j \to \infty} \frac{1}{2 r_j} \int \int \frac{\pi r_j}{|x - y|} \, d\mu(x) \, d\mu(y) = \frac{\pi}{2} I_1(\mu) , $$
vì $\mu_\theta(\overline{B}(p_\theta(x), r))$ là độ đo $\mu$ của tập các điểm $y$ có $|p_\theta(x - y)| \le r$. Vậy với hầu hết mọi $\theta$, đạo hàm dưới của $\mu_\theta$ theo độ đo Lebesgue hữu hạn tại $\mu_\theta$-hầu hết mọi $u$. Cố định một $\theta$ như vậy, và cho $N$ là một tập có độ đo không trên đường thẳng. Với $k \ge 1$, cho $N_k$ là tập các $u \in N$ mà tại đó đạo hàm dưới không quá $k$. Theo @lem:hcov-derivative-bounds, ta có $\mu_\theta(N_k) \le k \, |N_k| = 0$. Do đó $\mu_\theta(N) = 0$. Vậy mọi tập có độ đo không đều có độ đo $0$ đối với $\mu_\theta$. Nhưng $\mu_\theta(p_\theta(A)) = \mu(A) > 0$, và $p_\theta(A)$ không phải là một tập có độ đo không.
:::

::: example ex:mdns-product (Tích của các tập Cantor)
*Số chiều bằng $1$.* Tập bốn góc của @def:rcfb-four-corner là $F = C_4 \times C_4$, trong đó $C_4$ là tập Cantor với các chữ số $0$ và $3$ trong cơ số $4$. Hai phép đồng dạng với tỉ số $\frac14$ dựng nên $C_4$, nên $\dim_H C_4 = \log 2/\log 4 = \frac12$, và $\dim_H F = 1$. Theo @thm:mdns-projections, hầu hết mọi hình chiếu của $F$ có số chiều $1$. Theo @thm:rcfb-four-corner, hầu hết mọi hình chiếu có độ dài $0$, nên phần 2 không đúng cho các tập có số chiều $1$. Theo hướng $\theta = 0$ ta được $p_0(F) = C_4$, với số chiều $\frac12$.

*Số chiều lớn hơn $1$.* Tích $C \times C$ của hai tập Cantor bỏ phần ba ở giữa là tập hút của bốn phép đồng dạng với tỉ số $\frac13$. Số chiều của nó là $\log 4/\log 3 = 1.2619$. Vậy hầu hết mọi hình chiếu có độ dài dương. Nhưng $p_0(C \times C) = C$ có số chiều $0.6309$. Với $\theta = \frac{\pi}{4}$, hình chiếu là $\frac{1}{\sqrt2} (C + C)$. Vì $\frac{x + y}{2}$ với $x, y \in C$ có thể có mọi chữ số $0$, $1$, $2$ trong cơ số $3$, ta được $C + C = [0, 2]$, và hình chiếu là một đoạn có độ dài $\sqrt2$. @fig:mdns-projection cho thấy cả hai hướng.
:::

::: figure fig:mdns-projection {fig=n20-mdns-projection width=0.65}
Bước thứ ba của $C \times C$ và các hình chiếu của nó. Với $\theta = 0$, bóng là một bước của tập Cantor, và với $\theta = \frac{\pi}{4}$ nó là một đoạn.
:::

## Có bao nhiêu hướng ngoại lệ?

Một tập hướng có độ đo không vẫn có thể có số chiều lớn. Phương pháp của Kaufman cho một cận, nếu ta thay $d\theta$ bởi một độ đo trên tập ngoại lệ.

::: proposition prop:mdns-kaufman (Cận Kaufman)
Cho $A \subset \mathbb{R}^2$ là compact và $0 < u \le \min(\dim_H A, 1)$. Khi đó
$$ \dim_H \{ \theta \in [0, \pi) : \dim_H p_\theta(A) < u \} \le u . $$ {#eq:mdns-kaufman}
:::

Tập các hướng không nhất thiết compact, nên ta dùng @lem:mdns-greedy trên một tập mở chứa nó.

::: proof
Với $0 < t < u$, đặt $S_t = \{ \theta \in [0, \pi) : \mathcal{H}^t(p_\theta(A)) = 0 \}$. Nếu $\dim_H p_\theta(A) < u$ thì $\theta \in S_t$ với một số hữu tỉ $t$ có $\dim_H p_\theta(A) < t < u$. Số chiều của một hợp đếm được là cận trên đúng của các số chiều (@prop:haus-countable-stability). Vậy chỉ cần chứng minh $\dim_H S_t \le t$.

Giả sử $\dim_H S_t > t$. Khi đó có $\tau$ với $t < \tau \le 1$ và $\mathcal{H}^\tau(S_t) > 0$. Như trong @thm:mdns-frostman, ở đó bước này đúng cho mọi tập, ta có $h = \mathcal{H}^\tau_\infty(S_t) > 0$. Vì $t < \dim_H A$, có một độ đo $\mu$ trên $A$ với khối lượng $M > 0$ và $I_t(\mu) < \infty$. Cho $\varepsilon > 0$.

*Một tập mở.* Cho $G$ là tập các $\theta \in (0, \pi)$ có $\mathcal{H}^t_\infty(p_\theta(A)) < \varepsilon$. Nó chứa $S_t$, có thể trừ điểm $0$, nên $\mathcal{H}^\tau_\infty(G) \ge h$. Và $G$ là tập mở. Thật vậy, nếu $\theta \in G$ thì ta có thể nới rộng một chút các tập của một phép phủ, sao cho chúng mở và tổng của chúng vẫn nhỏ hơn $\varepsilon$. Chúng phủ tập compact $p_\theta(A)$, và cũng phủ $p_{\theta'}(A)$ với $\theta'$ ở gần $\theta$, vì $|p_\theta(x) - p_{\theta'}(x)| \le |x| \, |\theta - \theta'|$.

*Một độ đo trên $G$.* Tập $G$ là hợp của các khoảng nhị phân trong $[0, 4)$ mà nó chứa, và do đó nó là hợp rời của các khoảng tối đại trong số đó. Cho $\lambda$ là độ đo của @lem:mdns-greedy ứng với các khoảng này, với $n = 1$ và số mũ $\tau$. Nó tập trung trên $G$, và với $\kappa = 2^\tau/\omega_\tau$ ta có
$$ \kappa h \le \lambda(G) \le 4^\tau \le 4 . $$ {#eq:mdns-lambda-mass}
Một khoảng có độ dài $r$ gặp không quá hai khoảng nhị phân có cạnh $\ell \in (r, 2r]$. Vậy độ đo $\lambda$ của nó không quá $2 (2r)^\tau \le 4 r^\tau$, như trong chứng minh của @thm:mdns-frostman.

*Một trung bình theo $\lambda$.* Cho $z \ne 0$. Với $0 < \varrho < |z|$, tập các $\theta \in [0, \pi)$ có $|p_\theta(z)| \le \varrho$ gồm không quá hai khoảng có độ dài không quá $\pi \varrho/|z|$. Vậy độ đo của nó không quá $8 (\pi \varrho/|z|)^\tau$. Công thức bánh nhiều tầng với $\varrho = v^{-1/t}$ cho
$$ \int \frac{d\lambda(\theta)}{|p_\theta(z)|^t} \le \int_0^{|z|^{-t}} 4 \, dv + \int_{|z|^{-t}}^\infty \frac{8 \pi^\tau}{|z|^\tau} v^{-\tau/t} \, dv = \Big( 4 + \frac{8 \pi^\tau t}{\tau - t} \Big) \frac{1}{|z|^t} . $$
Gọi $c$ là hằng số trong ngoặc. Theo định lý Tonelli, $\int I_t(\mu_\theta) \, d\lambda(\theta) \le c \, I_t(\mu)$. Vậy có $\theta \in G$ với $I_t(\mu_\theta) \le c \, I_t(\mu)/\lambda(G)$. Theo @eq:mdns-energy-content và @eq:mdns-lambda-mass, ta có
$$ \varepsilon > \mathcal{H}^t_\infty(p_\theta(A)) \ge \frac{\omega_t}{2^t} \cdot \frac{M^2 \, \kappa h}{4 c \, I_t(\mu)} . $$
Vế phải dương và không phụ thuộc vào $\varepsilon$. Với $\varepsilon$ nhỏ, đây là một mâu thuẫn.
:::

Với $u = 1$, cận này không nói gì, vì mọi tập hướng có số chiều không quá $1$. Với $u < 1$, nó là thông tin mới. Cận tốt nhất được tìm ra hơn năm mươi năm sau đó, như mục tiếp theo kể lại.

::: check chk:mdns-projections
1. Chứng minh phần 1 của @thm:mdns-projections dùng $t < 1$ ở đâu?
2. Cho $A$ là một đoạn thẳng. Những hướng nào là ngoại lệ với $u = 1$, và @prop:mdns-kaufman nói gì với $u < 1$?
3. Phần 2 của định lý có nói rằng $p_\theta(A)$ chứa một khoảng không?
:::
