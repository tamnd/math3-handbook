---
title: "Các toán tử phụ thuộc vào $z$"
source: content/N13-harmonic-analysis/02-interpolation-of-operators/08-hip-stein.md
source_hash: "1ef5158e"
translator: agent
reviewed_by: ""
---

Trong chứng minh của @thm:hip-riesz-thorin các hàm $f_z$ và $h_z$ thay đổi theo $z$, còn $T$ thì không. Stein nhận ra rằng $T$ cũng có thể phụ thuộc giải tích vào $z$.

::: definition def:hip-analytic-family (Họ giải tích) {lean="none: Mathlib has no families of operators on simple functions"}
Với mỗi $z$ trong dải $S$, cho $T_z$ là một ánh xạ tuyến tính từ $S(\mu)$ vào các hàm trên $Y$ khả tích trên mỗi tập có độ đo hữu hạn. Các ánh xạ $T_z$ tạo thành một **họ giải tích các toán tử** có độ tăng chấp nhận được nếu điều sau đúng với mọi $f \in S(\mu)$ và $h \in S(\nu)$. Hàm $H(z) = \int_Y (T_z f) \, h \, d\nu$ liên tục trên $S$ và chỉnh hình bên trong $S$, và $|H(z)| \le \exp( A e^{a |\operatorname{Im} z|} )$. Các hằng số $A \ge 0$ và $0 \le a < \pi$ có thể phụ thuộc vào $f$ và $h$.
:::

Điều kiện về độ tăng là điều kiện của @prop:hip-growth.

::: theorem thm:hip-stein (Định lý nội suy Stein) {lean="none: Mathlib has no interpolation theorem for operators"}
Cho $\nu$ là $\sigma$-hữu hạn, cho $1 \le p_0, p_1, q_0, q_1 \le \infty$, và cho $(T_z)$ là một họ giải tích có độ tăng chấp nhận được. Giả sử có $c \ge 0$ với
$$ \lVert T_{iy} f \rVert_{q_0} \le M_0 \, e^{c|y|} \lVert f \rVert_{p_0} , \qquad \lVert T_{1 + iy} f \rVert_{q_1} \le M_1 \, e^{c|y|} \lVert f \rVert_{p_1} $$
với mọi $f \in S(\mu)$ và $y \in \mathbb{R}$. Khi đó với $0 < \theta < 1$ và $p, q$ như trong @eq:hip-theta
$$ \lVert T_\theta f \rVert_q \le e^{c \sqrt{\theta (1 - \theta)}} \, M_0^{1-\theta} M_1^{\theta} \, \lVert f \rVert_p \qquad (f \in S(\mu)) . $$ {#eq:hip-stein}
:::

Điểm mới là thừa số $e^{c|y|}$ trên các cạnh (@fig:hip-strip). Ta loại bỏ nó bằng một hàm nhỏ khi $|y|$ lớn và có giá trị $1$ tại $\theta$.

::: figure fig:hip-strip {fig=n13-hip-strip width=0.8}
Dải của định lý Stein, với các cận trên hai cạnh của nó. Thừa số $e^{\kappa (z - \theta)^2}$ bằng $1$ tại điểm $\theta$, và độ đậm nhạt của phần tô cho thấy môđun của nó giảm thế nào khi $|y|$ lớn.
:::

::: proof
Cho $f \in S(\mu)$ và $h \in S(\nu)$ với $\lVert f \rVert_p = \lVert h \rVert_{q'} = 1$. Cho $f_z$ và $h_z$ như trong chứng minh của @thm:hip-riesz-thorin, với $f_z = f$ nếu $p = \infty$. Đặt
$$ F(z) = \int_Y (T_z f_z) \, h_z \, d\nu = \sum_{k,l} |a_k|^{P(z)} |b_l|^{Q(z)} e^{i(\alpha_k + \beta_l)} \int_{B_l} T_z 1_{A_k} \, d\nu . $$
Mỗi hạng tử là một hàm mũ bị chặn nhân với một hàm trong định nghĩa. Vậy $F$ liên tục trên $S$, chỉnh hình bên trong, và thỏa mãn @eq:hip-growth với một $A$ nào đó và một $a < \pi$ nào đó. Trên hai cạnh, như trước, bất đẳng thức Hölder cho $|F(iy)| \le M_0 e^{c|y|}$ và $|F(1 + iy)| \le M_1 e^{c|y|}$.

Cho $\kappa > 0$ và $G(z) = F(z) \, e^{\kappa (z - \theta)^2}$. Với $z = x + iy$ thừa số mới có môđun $e^{\kappa (x - \theta)^2 - \kappa y^2} \le e^{\kappa}$, nên $G$ cũng thỏa mãn điều kiện về độ tăng. Vì $c|y| - \kappa y^2 \le \frac{c^2}{4\kappa}$,
$$ |G(iy)| \le M_0 \, e^{\kappa \theta^2 + \frac{c^2}{4\kappa}} , \qquad |G(1 + iy)| \le M_1 \, e^{\kappa (1 - \theta)^2 + \frac{c^2}{4\kappa}} . $$
Theo @prop:hip-growth và $(1 - \theta) \theta^2 + \theta (1 - \theta)^2 = \theta (1 - \theta)$,
$$ |F(\theta)| = |G(\theta)| \le M_0^{1-\theta} M_1^\theta \, \exp\Big( \kappa \, \theta (1 - \theta) + \frac{c^2}{4\kappa} \Big) . $$
Với $c > 0$ số mũ nhỏ nhất tại $\kappa = \frac{c}{2 \sqrt{\theta(1 - \theta)}}$, và ở đó nó là $c \sqrt{\theta (1 - \theta)}$. Với $c = 0$ cho $\kappa \to 0$. Bây giờ $F(\theta) = \int (T_\theta f) h \, d\nu$, và @lem:hip-converse cho @eq:hip-stein.
:::

Đây là **định lý nội suy Stein**. Thừa số này không quá $e^{c/2}$.

::: example ex:hip-bessel (Các lũy thừa của một nhân tử)
Trên $\mathbb{R}$ cho $T_z f$ là hàm có biến đổi $(1 + \xi^2)^{-z} \hat f(\xi)$. Với $f, h \in S(\mu)$ định lý Plancherel cho $\int (T_z f) \overline{h} \, dx = \int (1 + \xi^2)^{-z} \hat f \, \overline{\hat h} \, d\xi$. Hàm này của $z$ có môđun không quá $\lVert f \rVert_2 \lVert h \rVert_2$ trên $S$. Nó liên tục theo định lý hội tụ bị trội, và nó chỉnh hình bên trong $S$ theo định lý Fubini và @thm:cif-morera.

Với $\operatorname{Re} z = 0$ nhân tử có môđun $1$, nên $\lVert T_{iy} f \rVert_2 = \lVert f \rVert_2$. Với $\operatorname{Re} z = 1$ hàm $T_{1+iy} f$ là tích chập của $f$ với một hàm có môđun không quá $\int \frac{d\xi}{1 + \xi^2} = \pi$. Vậy $\lVert T_{1+iy} f \rVert_\infty \le \pi \lVert f \rVert_1$. Với $c = 0$ định lý cho $\lVert T_\theta f \rVert_{p'} \le \pi^\theta \lVert f \rVert_p$ với $\frac1p = \frac{1 + \theta}{2}$. Với $\theta = \frac12$ chuẩn từ $L^{4/3}$ đến $L^4$ không quá $\sqrt\pi = 1.7725$.
:::

::: check chk:hip-stein
1. Cho $T_z = e^{z^2} T$, ở đó $T$ có chuẩn $1$ trên $L^2$. Tìm $M_0$, $M_1$ tốt nhất với $c = 0$, và so sánh cận cho $T_\theta$ với chuẩn của nó.
2. Vì sao ta không được dùng họ $T_z = \exp(-i e^{\pi i z}) \, T$ trong định lý?
:::
