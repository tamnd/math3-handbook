---
title: "Bài tập"
source: content/N11-elliptic-equations/02-sobolev-embeddings/exercises.md
source_hash: "fecfdaf2"
translator: agent
reviewed_by: ""
---

::: exercise exr:esm-pairs {level=1}
Hãy tính $p^*$ với $(n, p) = (2, 1)$, $(3, 1)$, $(3, 2)$, $(4, 2)$ và $(5, 3)$. Khi số chiều là $n$, với $p$ nào thì $p^* = 2$?
:::

::: exercise exr:esm-holder-plane {level=1}
Bất đẳng thức Morrey cho số mũ Hölder nào đối với $W^{1,4}(\mathbb{R}^2)$? Với một miền Lipschitz $U \subset \mathbb{R}^2$, $W^{2,4}(U)$ nằm trong không gian $C^{m,\gamma}(\bar U)$ nào?
:::

::: exercise exr:esm-h1-space {level=1}
Hãy tìm mọi $q \ge 1$ sao cho $H^1(\mathbb{R}^3) \subset L^q(\mathbb{R}^3)$. Với mỗi $q$ còn lại, hãy cho một hàm trong $H^1(\mathbb{R}^3)$ không thuộc $L^q(\mathbb{R}^3)$.
:::

::: exercise exr:esm-interval {level=1}
Hãy tìm hằng số tốt nhất $C$ trong $\lVert u - u_U \rVert_{L^2(U)} \le C \lVert u' \rVert_{L^2(U)}$ với $U = (0, L)$, và một hàm khác hằng số cho dấu bằng.
:::

::: exercise exr:esm-box {level=2}
1. Hãy chứng tỏ rằng @eq:esm-shadows là đẳng thức với một hình hộp có các cạnh $a_1, \dots, a_n$.
2. Hãy tính hai vế với hình cầu đơn vị của $\mathbb{R}^3$.
:::

::: exercise exr:esm-plane {level=2}
Cho $u \in C_c^1(\mathbb{R}^2)$. Không dùng bổ đề của Loomis và Whitney, hãy chứng minh rằng $\int u^2 \, dx \le \frac14 \int |\partial_1 u| \, dx \int |\partial_2 u| \, dx$. Suy ra rằng $\lVert u \rVert_{L^2} \le \frac{1}{2\sqrt2} \lVert \nabla u \rVert_{L^1}$.
:::

::: exercise exr:esm-strip {level=2}
Cho $S = \mathbb{R} \times (0, 1)$. Hãy chứng tỏ rằng $\lVert u \rVert_{L^2(S)} \le \frac1\pi \lVert \nabla u \rVert_{L^2(S)}$ với $u \in H_0^1(S)$, và rằng $H_0^1(S)$ nằm trong $L^q(S)$ với $2 \le q < \infty$. Sau đó hãy chứng tỏ rằng không phép nhúng nào trong số này là compact.
:::

::: exercise exr:esm-nash {level=2}
Cho $n \ge 3$. Hãy chứng minh bất đẳng thức Nash cho các hàm thử trên $\mathbb{R}^n$:
$$ \lVert u \rVert_{L^2}^{1 + 2/n} \le K_{n,2} \, \lVert \nabla u \rVert_{L^2} \, \lVert u \rVert_{L^1}^{2/n} . $$
Hãy kiểm tra rằng hai vế biến đổi như nhau khi thay đổi tỉ lệ.
:::

::: exercise exr:esm-zero-set {level=2}
Hãy chứng minh @prop:esm-zero-set.
:::

::: exercise exr:esm-differentiable {level=3}
Cho $p > n$ và cho $u \in W^{1,p}(\mathbb{R}^n)$ liên tục.

1. Hãy chứng tỏ rằng $r^{-n} \int_{B_r(x)} |\nabla u(z) - \nabla u(x)|^p \, dz \to 0$ khi $r \to 0$ với hầu hết mọi $x$.
2. Với một $x$ như vậy, hãy áp dụng bất đẳng thức Morrey gần $x$ cho $w(y) = u(y) - u(x) - \nabla u(x) \cdot (y - x)$. Suy ra rằng $u$ khả vi tại $x$ theo nghĩa cổ điển, với gradient $\nabla u(x)$.
:::

::: exercise exr:esm-radial {level=3}
Cho $n \ge 2$, và cho $H$ là bao đóng trong $H^1(\mathbb{R}^n)$ của các hàm thử xuyên tâm.

1. Với $u \in H$, hãy chứng tỏ rằng $|x|^{n-1} u(x)^2 \le \frac{2}{n \omega_n} \lVert u \rVert_{L^2} \lVert \nabla u \rVert_{L^2}$ với hầu hết mọi $x$.
2. Hãy chứng tỏ rằng phép nhúng $H \to L^q(\mathbb{R}^n)$ là compact khi $2 < q < 2^*$, trong đó $2^* = \infty$ khi $n = 2$.
3. Tính đối xứng ngăn chặn cách mất tính compact nào? Phép nhúng có compact khi $q = 2$ không?
:::

::: exercise exr:esm-convex {level=3}
Cho $K \subset \mathbb{R}^n$ mở, bị chặn và lồi với đường kính $d$, và cho $1 \le p < \infty$. Hãy chứng minh $\lVert u - u_K \rVert_{L^p(K)} \le 2^{n/p} d \, \lVert \nabla u \rVert_{L^p(K)}$ với $u \in W^{1,p}(K)$. Bắt đầu từ $|u(x) - u(y)|^p \le d^p \int_0^1 |\nabla u(x + t(y - x))|^p \, dt$ với $u$ trơn. Hãy chứng tỏ rằng chỉ cần lấy $t \ge \frac12$, rồi đổi biến $y$ thành $z = x + t(y - x)$.
:::

::: exercise exr:esm-iso-constant {level=3}
1. Hãy chia hằng số trong @eq:esm-isoperimetric cho hằng số tốt nhất @eq:esm-ball-quotient. Hãy tính tỉ số này với $n = 2$ và $n = 3$, và tìm giới hạn của nó khi $n \to \infty$.
2. Hãy xem lại các chứng minh và chứng tỏ rằng $|E|^{(n-1)/n} \le \frac12 \prod_{i=1}^n \big( \int_{\partial E} |\nu_i| \, dS \big)^{1/n}$. Với vật thể đơn giản nào thì đây là đẳng thức?
:::

::: exercise exr:esm-trudinger-sharp {level=3}
Với $k \ge 2$, đặt $w_k(x) = (n \omega_n \log k)^{-1/n} \min \big( \log \frac{1}{|x|}, \log k \big)$ trên hình cầu đơn vị của $\mathbb{R}^n$, $n \ge 2$.

1. Hãy chứng tỏ rằng $w_k \in W_0^{1,n}(B_1)$ và $\lVert \nabla w_k \rVert_{L^n} = 1$.
2. Cho $\beta > \frac{n}{n-1}$ và $c > 0$. Hãy chứng tỏ rằng $\int_{B_1} \exp(c \, w_k^\beta) \, dx$ không bị chặn theo $k$.
3. Cho $\beta = \frac{n}{n-1}$. Với những $c$ nào thì lập luận này cũng cho thấy các tích phân không bị chặn?
:::

::: exercise exr:esm-talenti {level=4 source=talenti1976}
Talenti dùng bất đẳng thức đẳng chu để chứng tỏ rằng cận trên đúng trong @eq:esm-best-constant không đổi nếu chỉ xét $u$ là hàm giảm của $|x|$. Hãy thừa nhận điều này, và cho $n = 3$. Cho $u \ge 0$ là một hàm như vậy, Lipschitz với giá compact và khác $0$.

1. Đặt $u(r) = e^{-s/2} v(s)$ với $r = e^s$. Hãy chứng tỏ rằng $\int |\nabla u|^2 \, dx = 4\pi A$ và $\int u^6 \, dx = 4\pi B$ với $A = \int_{\mathbb{R}} (v'^2 + \frac14 v^2) \, ds$ và $B = \int_{\mathbb{R}} v^6 \, ds$.
2. Cho $m = \max v$. Hãy dùng $v'^2 + g(v)^2 \ge 2 |v'| \, g(v)$ với $g(t) = \frac t2 \sqrt{1 - t^4/m^4}$ để chứng minh $A \ge \frac{B}{4m^4} + \frac{\pi m^2}{4}$.
3. Suy ra rằng $A^3 \ge \frac{27 \pi^2}{256} B$, và so sánh với $S_3$. Với $v$ nào thì có dấu bằng trong phần 2?
:::

::: exercise exr:esm-rellich {level=4 source=rellich1930}
Rellich chứng minh định lý của ông vào năm 1930, trước định lý của Kolmogorov và Riesz. Hãy chứng minh nó bằng các trung bình trên những hình lập phương nhỏ. Cho $U$ bị chặn và cho $(u_j)$ bị chặn trong $H_0^1(U)$, thác triển bằng $0$.

1. Cho $Q$ là một hình lập phương cạnh $h$. Hãy chứng tỏ rằng $\int_Q u^2 \, dx \le h^{-n} \big( \int_Q u \, dx \big)^2 + 2^n n h^2 \int_Q |\nabla u|^2 \, dx$ với $u \in H^1(Q)$. Hãy dùng @exr:esm-convex.
2. Hãy tìm một dãy con sao cho $\int_Q u_j \, dx$ hội tụ với mọi hình lập phương $Q$ của các lưới có cạnh $h = 1, \frac12, \frac14, \dots$.
3. Hãy chứng tỏ rằng dãy con này hội tụ trong $L^2(U)$.
:::

::: exercise exr:esm-compute-dumbbell {level=2 compute=true}
Hai hình vuông đơn vị được nối bằng một hành lang có chiều dài $1$ và chiều rộng $w$. Hãy tính trị riêng Neumann đầu tiên $\lambda > 0$ với $w = \frac14, \frac18, \frac1{16}$ bằng các ô cạnh $\frac{1}{64}$, và hằng số $\lambda^{-1/2}$ của bất đẳng thức Poincaré-Wirtinger. Hãy so sánh với @eq:esm-dumbbell. $\frac{\lambda}{2w}$ có tiến tới một giới hạn không?
:::

::: exercise exr:esm-lean-exponent {level=2 lean=true}
Theo @eq:esm-scaling, thương của hai chuẩn của $u(rx)$ chứa lũy thừa $r^{1 - n/p + n/q}$ ở phía gradient. Trong Lean với Mathlib, cho `n p q : ℝ` với `0 < p`, `p < n` và `0 < q`. Hãy chứng minh `1 - n / p + n / q = 0 ↔ q = n * p / (n - p)`. Hãy dùng `field_simp`.
:::

## Thảo luận

- Hãy giải thích cho một người bạn vì sao một đỉnh hẹp gần như không tốn năng lượng trong không gian nhưng lại rất tốn trên đường thẳng.
- Bạn sẽ trình bày bước nào trong chứng minh của @thm:esm-sobolev cho một người chỉ có hai phút?
- Một chứng minh bằng tính compact cho một hằng số mà không cho giá trị của nó. Khi nào thì điều này là đủ với bạn, và khi nào thì không?
- Dự án: hãy dựng hai căn phòng và hành lang bằng bìa cứng, làm ấm một phòng bằng đèn, và đo nhiệt độ trong cả hai phòng. Thời gian để đạt cân bằng thay đổi thế nào theo chiều rộng của hành lang?
