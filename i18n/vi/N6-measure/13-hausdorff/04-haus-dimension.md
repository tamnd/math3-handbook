---
title: "Số chiều Hausdorff"
source: content/N6-measure/13-hausdorff/04-haus-dimension.md
source_hash: "0a1fe2ae"
translator: agent
reviewed_by: ""
---

Với tập Cantor, phủ bằng $C_k$ cho $\mathcal{H}^s_\delta(C) \le (2 \cdot 3^{-s})^k$ với $\delta = 3^{-k}$. @fig:haus-jump vẽ các cận này theo $s$. Khi $k$ tăng, chúng tăng tới $\infty$ ở bên trái $\log 2/\log 3$ và giảm về $0$ ở bên phải điểm đó. Định lý tiếp theo chứng tỏ rằng mọi tập đều như vậy.

::: figure fig:haus-jump {fig=n6-haus-jump width=0.8}
Các cận $(2 \cdot 3^{-s})^k$ của $\mathcal{H}^s(C)$, theo $s \in [0, 1]$, với $k = 1, 2, 4, 8, 16$, bị cắt ở độ cao $3$. Tất cả đi qua $(s_0, 1)$ với $s_0 = \log 2/\log 3 \approx 0.6309$ (nét đứt).
:::

::: theorem thm:haus-jump (Bước nhảy)
Cho $E \subseteq X$ và $0 \le s < t$. Nếu $\mathcal{H}^s(E) < \infty$, thì $\mathcal{H}^t(E) = 0$. Vậy nếu $\mathcal{H}^t(E) > 0$, thì $\mathcal{H}^s(E) = \infty$.
:::

::: proof
Với một δ-phủ $\{U_j\}$ của $E$, $\sum_j (\operatorname{diam} U_j)^t \le \delta^{t - s} \sum_j (\operatorname{diam} U_j)^s$. Vậy $\mathcal{H}^t_\delta(E) \le \delta^{t - s} \mathcal{H}^s_\delta(E) \le \delta^{t - s} \mathcal{H}^s(E)$, và vế phải dần tới $0$ cùng với $\delta$.
:::

Vậy $s \mapsto \mathcal{H}^s(E)$ bằng $\infty$ cho tới một điểm nào đó và bằng $0$ sau điểm đó. Chỉ tại điểm đó nó mới có thể nhận một giá trị trong $(0, \infty)$.

::: definition def:haus-dimension (Số chiều Hausdorff)
**Số chiều Hausdorff** của $E \subseteq X$ là
$$ \dim_H E = \sup\{ s \ge 0 : \mathcal{H}^s(E) = \infty \} = \inf\{ s \ge 0 : \mathcal{H}^s(E) = 0 \} , $$
với $\sup \varnothing = 0$ và $\inf \varnothing = \infty$.
:::

Hai công thức bằng nhau theo @thm:haus-jump. Tại chính $s = \dim_H E$, $\mathcal{H}^s(E)$ có thể bằng $0$, bằng $\infty$ hoặc bằng một số ở giữa. Nếu $0 < \mathcal{H}^s(E) < \infty$, thì $\dim_H E = s$.

::: proposition prop:haus-countable-stability
Cho $A, E, E_1, E_2, \dots \subseteq X$.

1. Nếu $A \subseteq E$, thì $\dim_H A \le \dim_H E$.
2. $\dim_H \bigcup_i E_i = \sup_i \dim_H E_i$.
3. Một tập đếm được có số chiều Hausdorff $0$.
4. Nếu $f : E \to Y$ là Lipschitz với hằng số $L$, thì $\dim_H f(E) \le \dim_H E$.
:::

::: proof
(1) $\mathcal{H}^s$ đơn điệu. (2) Bất đẳng thức $\ge$ suy ra từ (1). Nếu $s > \sup_i \dim_H E_i$, thì $\mathcal{H}^s(E_i) = 0$ với mỗi $i$, nên $\mathcal{H}^s(\bigcup_i E_i) \le \sum_i \mathcal{H}^s(E_i) = 0$. (3) Một điểm có $\mathcal{H}^0 = 1$ và do đó có số chiều $0$; dùng (2). (4) Nếu $s > \dim_H E$, thì $\mathcal{H}^s(f(E)) \le L^s \mathcal{H}^s(E) = 0$ theo @prop:haus-lipschitz.
:::

::: example ex:haus-dimension-examples
1. Trong $\mathbb{R}^n$, $\dim_H E \le n$ với mọi $E$. Thật vậy $\mathbb{R}^n$ là hợp đếm được của các khối lập phương đơn vị, mỗi khối có $\mathcal{H}^n = \kappa_n < \infty$ (@prop:haus-lebesgue-line), nên $\mathcal{H}^t(\mathbb{R}^n) = 0$ với $t > n$. Một tập mở khác rỗng chứa một khối lập phương $Q'$ với $\mathcal{H}^n(Q') = \kappa_n m_n(Q') > 0$, nên số chiều của nó là $n$.
2. Cho $\gamma : [a, b] \to \mathbb{R}^n$ có đạo hàm liên tục và không là hằng. Theo bất đẳng thức giá trị trung bình, $\gamma$ là Lipschitz, nên $\dim_H \gamma([a, b]) \le 1$. Lấy một vectơ đơn vị $v$ sao cho $t \mapsto \gamma(t) \cdot v$ không là hằng. Ánh xạ $p(x) = x \cdot v$ là Lipschitz với $L = 1$, và $p(\gamma([a, b]))$ là một khoảng có độ dài dương. Vậy $0 < m(p(\gamma([a,b]))) \le \mathcal{H}^1(\gamma([a, b]))$, và đường cong có số chiều $1$.
3. Các tập $\mathbb{Q}$, $\mathbb{Q}^n$ và tập các số đại số là đếm được, nên chúng có số chiều $0$.
:::

::: check chk:haus-dimension
1. Nếu $\mathcal{H}^1(E) = 5$, thì $\mathcal{H}^{1/2}(E)$, $\mathcal{H}^2(E)$ và $\dim_H E$ bằng bao nhiêu?
2. Tìm $\dim_H \big( ([0, 1] \times \{0\}) \cup \mathbb{Q}^2 \big)$ trong $\mathbb{R}^2$.
3. Hãy nêu một ánh xạ Lipschitz làm giảm số chiều của hình vuông đơn vị.
:::
