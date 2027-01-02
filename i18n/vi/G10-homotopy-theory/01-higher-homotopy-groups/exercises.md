---
title: Bài tập
source: content/G10-homotopy-theory/01-higher-homotopy-groups/exercises.md
source_hash: "b5f28b10"
translator: agent
reviewed_by: ""
---

::: exercise exr:hhgp-contractible {level=1}
Cho $X$ là một không gian co rút được, và cho $x_0 \in X$.

1. Chỉ ra rằng $\pi_n(X, x_0)$ có một phần tử với mỗi $n \ge 0$.
2. Cho $C \subseteq \mathbb{R}^m$ lồi, và cho $x_0 \in C$. Với một ánh xạ $f \colon (I^n, \partial I^n) \to (C, x_0)$, hãy viết một đồng luân tương đối với $\partial I^n$ từ $f$ đến ánh xạ hằng.
3. Cho $m \ge 1$ và $x_0 \in S^{m-1}$. Chỉ ra rằng $\pi_n(\mathbb{R}^m \setminus \{ 0 \}, x_0) \cong \pi_n(S^{m-1}, x_0)$ với $n \ge 1$, và rằng nhóm này có một phần tử với $n < m - 1$.
:::

::: exercise exr:hhgp-retract {level=1}
Cho $A \subseteq X$, cho $r \colon X \to A$ là một phép co rút, cho $i \colon A \to X$ là phép nhúng, và cho $x_0 \in A$ và $n \ge 1$.

1. Chỉ ra rằng $i_* \colon \pi_n(A, x_0) \to \pi_n(X, x_0)$ đơn ánh và $r_*$ toàn ánh.
2. Cho $n \ge 2$. Chỉ ra rằng $\pi_n(X, x_0) \cong \pi_n(A, x_0) \oplus \ker r_*$.
3. Dùng phần 1 để chỉ ra rằng $S^m$ không phải là một co rút của $D^{m+1}$ với $m \ge 1$.
:::

::: exercise exr:hhgp-sphere-classes {level=1}
Cho $n \ge 1$, cho $g \colon (S^n, s_0) \to (X, x_0)$ là một ánh xạ bảo toàn điểm gốc, và cho $[g] = [g \circ \varphi_n]$ là lớp của nó trong $\pi_n(X, x_0)$, như trong @lem:hhgp-cube-sphere.

1. Chỉ ra rằng $[g] = 0$ khi và chỉ khi $g$ mở rộng được thành một ánh xạ $D^{n+1} \to X$.
2. Cho $\rho(y_1, y_2, y_3, \ldots, y_{n+1}) = (y_1, -y_2, y_3, \ldots, y_{n+1})$ trên $S^n$. Chỉ ra rằng $\rho(\varphi_n(s)) = \varphi_n(1 - s_1, s_2, \ldots, s_n)$, và suy ra rằng $-[g] = [g \circ \rho]$.
3. Tìm bậc của $-\iota_n$ theo hai cách.
:::

::: exercise exr:hhgp-disc-sequence {level=1}
Cho $n \ge 1$, và cho $x_0 \in S^{n-1}$. Dùng @thm:hhgp-pair-sequence cho cặp $(D^n, S^{n-1})$.

1. Chỉ ra rằng $\partial \colon \pi_i(D^n, S^{n-1}, x_0) \to \pi_{i-1}(S^{n-1}, x_0)$ là một đẳng cấu với $i \ge 2$.
2. Chỉ ra rằng cặp $(D^n, S^{n-1})$ là $(n - 1)$-liên thông, nhưng không $n$-liên thông.
3. Với $n = 1$ và $x_0 = 1$, chỉ ra rằng $\pi_1(D^1, S^0, 1)$ có hai phần tử.
:::

::: exercise exr:hhgp-wedge-summand {level=1}
Cho $X$ và $Y$ là các không gian với các điểm $x_0$ và $y_0$, và cho $X \vee Y = X \times \{ y_0 \} \cup \{ x_0 \} \times Y$ như trong @def:hhgp-smash, với điểm gốc $(x_0, y_0)$. Cho $i_X(x) = (x, y_0)$ và $i_Y(y) = (x_0, y)$, và cho $r_X$ và $r_Y$ là hai phép chiếu, hạn chế lên $X \vee Y$. Cho $n \ge 2$.

1. Chỉ ra rằng $\Phi(a, b) = i_{X*} a + i_{Y*} b$ là một đồng cấu đơn ánh $\pi_n(X) \oplus \pi_n(Y) \to \pi_n(X \vee Y)$, và rằng ảnh của nó là một hạng tử trực tiếp.
2. Vì sao chứng minh không đúng với $n = 1$? Tìm $\pi_1(S^1 \vee S^1)$ và ảnh của $\Phi$ trong trường hợp đó.
:::

::: exercise exr:hhgp-compute-link {level=2 compute=true}
Cho $g(z, w) = [z^2 : w^3]$ trên $S^3$.

1. Chỉ ra rằng thớ của $g$ trên $[c : 1]$, với $c \ne 0$, là một đường cong đóng trên một mặt xuyến $|z| = r$, $|w| = s$. Chỉ ra rằng trên đường cong đó, $z$ đi quanh $3$ lần và $w$ đi quanh $2$ lần.
2. Dùng hàm `FibreLink` của `examples/G10/degrees` để tìm số móc nối của các thớ trên $[i : 1]$ và $[-2 : 1]$, với $1000$ đỉnh trên mỗi đường cong. So sánh nó với $H(g)$ từ @ex:hhgp-hopf-ab.
:::

::: exercise exr:hhgp-relative-action {level=2}
Cho $n \ge 2$, cho $x_0 \in A \subseteq X$, và cho $\gamma$ là một vòng trong $A$ tại $x_0$. Cho $c = (\frac12, \ldots, \frac12, 0)$, viết $s = (s', s_n)$ và $c = (c', 0)$, và đặt $m(s) = \max(2 \| s' - c' \|_\infty, s_n)$. Với một ánh xạ giữa các bộ ba $f$, cho $\gamma f(s) = f(c' + 2(s' - c'), 2 s_n)$ tại nơi $m(s) \le \frac12$, và $\gamma f(s) = \gamma(2 - 2 m(s))$ tại nơi $m(s) \ge \frac12$.

1. Chỉ ra rằng $\gamma f$ là một ánh xạ giữa các bộ ba, và rằng $\gamma \cdot [f] = [\gamma f]$ là một tác động được định nghĩa tốt của $\pi_1(A, x_0)$ lên $\pi_n(X, A, x_0)$ bằng các tự đẳng cấu.
2. Chỉ ra rằng $\partial(\gamma \cdot a) = \gamma \cdot \partial a$ với $a \in \pi_n(X, A, x_0)$, và rằng $j_*(i_*\gamma \cdot b) = \gamma \cdot j_* b$ với $b \in \pi_n(X, x_0)$.
:::

::: exercise exr:hhgp-relative-pi1 {level=2}
Cho $A \subseteq X$ liên thông đường, và cho $x_0 \in A$. Cho $K = i_* \pi_1(A, x_0) \subseteq \pi_1(X, x_0)$.

1. Chỉ ra rằng $j_* \colon \pi_1(X, x_0) \to \pi_1(X, A, x_0)$ là toàn ánh, và rằng $j_*[\gamma] = j_*[\gamma']$ khi và chỉ khi $[\gamma] \in K [\gamma']$. Vậy $\pi_1(X, A, x_0)$ là tập các lớp ghép $K \backslash \pi_1(X, x_0)$.
2. Cho $X = S^1 \vee S^1$ và cho $A$ là đường tròn thứ nhất. Chỉ ra rằng không có luật nhóm nào trên $\pi_1(X, A, x_0)$ làm cho $j_*$ là một đồng cấu.
:::

::: exercise exr:hhgp-group-abelian {level=2}
Cho $G$ là một nhóm tôpô với phần tử đơn vị $e$. Đừng giả sử rằng $G$ liên thông đường.

1. Cho $\gamma$ là một vòng tại $e$ và $f \colon (I^n, \partial I^n) \to (G, e)$. Dùng @lem:hhgp-track với $F(s, t) = \gamma(1 - t) f(s)$ để chỉ ra rằng $\gamma \cdot [f] = [f]$.
2. Chỉ ra rằng $\pi_n(G, e) \cong \pi_n(G, g)$ với mỗi $g \in G$ và $n \ge 1$.
3. Chỉ ra rằng thành phần liên thông đường $G_0$ của $e$ là một nhóm con chuẩn tắc, và rằng $\pi_0(G)$ là nhóm $G / G_0$.
:::

::: exercise exr:hhgp-lean-product {level=2 lean=true}
Trong Mathlib, `π_ n X x` là `HomotopyGroup.Pi n X x`, thương của các ánh xạ từ hình lập phương `Ω^ (Fin n) X x` theo đồng luân tương đối với biên. Hãy dựng song ánh của @prop:hhgp-product cho hai nhân tử. Định lý `ContinuousMap.HomotopicRel.comp_continuousMap` hợp một đồng luân với một ánh xạ, và `ContinuousMap.HomotopyRel.prod` ghép cặp hai đồng luân.

```lean
import Mathlib.Topology.Homotopy.HomotopyGroup
import Mathlib.Topology.Homotopy.Product

open scoped Topology Topology.Homotopy

variable {X Y : Type*} [TopologicalSpace X] [TopologicalSpace Y] {x : X} {y : Y}

example (n : ℕ) : Nonempty (π_ n (X × Y) (x, y) ≃ π_ n X x × π_ n Y y) := by
  sorry
```
:::

::: exercise exr:hhgp-wedge-action {level=2}
(sau Chương 3) Cho $X = S^1 \vee S^2$, cho $\gamma$ sinh ra $\pi_1(X)$ như trong @ex:hhgp-wedge-pi2, và cho $\iota \in \pi_2(X)$ là lớp của phép nhúng $S^2$. Mục 3.5 chỉ ra rằng $\pi_n$ của một tổng nêm các mặt cầu $n$ chiều, với $n \ge 2$, là nhóm abel tự do trên các lớp của các phép nhúng. Hãy dùng sự kiện này.

1. Chỉ ra rằng $D \circ (p_*)^{-1}$ là một đẳng cấu. Vậy mỗi phần tử của $\pi_2(X)$ bằng $\sum_k a_k \, \gamma^k \cdot \iota$ với các số nguyên $a_k$ duy nhất, hầu hết bằng $0$.
2. Chỉ ra rằng $\gamma^k \cdot a = a$ với $a \ne 0$ kéo theo $k = 0$. Suy ra một lần nữa rằng $X$ không phải là không gian abel.
3. Chỉ ra rằng chứng minh đúng với $S^1 \vee S^n$ với $n \ge 2$.
:::

::: exercise exr:hhgp-whitehead-action {level=2}
(sau Chương 3) Cho $n \ge 2$. Chỉ ra rằng có một dấu $d = \pm 1$, chỉ phụ thuộc vào $n$, sao cho
$$ [\alpha, \beta] = d \, (\beta - \alpha^{-1} \cdot \beta) $$
với mỗi không gian $X$, mỗi $\alpha \in \pi_1(X, x_0)$ và mỗi $\beta \in \pi_n(X, x_0)$. Suy ra rằng $[\alpha^{-1}, \beta] = d \, (\beta - \alpha \cdot \beta)$. Dùng @exr:hhgp-wedge-action cho $S^1 \vee S^n$. Với $n = 1$, hãy viết vế phải dưới dạng $(\alpha^{-1} \cdot \beta)^{-1} \beta$, và so sánh nó với hoán tử của Mục 1.8.
:::

::: exercise exr:hhgp-whitehead-h-space {level=2}
Cho $(X, x_0, \mu)$ là một H-không gian, và cho $k, l \ge 1$. Chỉ ra rằng $[\alpha, \beta] = 0$ với mọi $\alpha \in \pi_k(X, x_0)$ và $\beta \in \pi_l(X, x_0)$. Dùng ánh xạ $G(a, b) = \mu(f(a), g(b))$ trên $I^{k+l}$.
:::

::: exercise exr:hhgp-wedge-s2 {level=3}
Cho $i_1, i_2 \colon S^2 \to S^2 \vee S^2$ là hai phép nhúng, cho $r_1, r_2 \colon S^2 \vee S^2 \to S^2$ co mặt cầu còn lại, và cho $\nabla$ là ánh xạ đồng nhất trên mỗi mặt cầu. Cho $w = [i_{1*} \iota_2, i_{2*} \iota_2]$.

1. Chỉ ra rằng $\Lambda(a) = (H(r_{1*} a), H(r_{2*} a), H(\nabla_* a))$ là một đồng cấu $\pi_3(S^2 \vee S^2) \to \mathbb{Z}^3$.
2. Tìm $\Lambda$ tại $i_{1*}[\eta]$, $i_{2*}[\eta]$ và $w$.
3. Suy ra rằng ba lớp này là một cơ sở của một nhóm con của $\pi_3(S^2 \vee S^2)$ đẳng cấu với $\mathbb{Z}^3$.
:::

::: exercise exr:hhgp-moore-loops {level=3}
Cho $x_0 \in X$. Cho $\Omega' X$ là tập các cặp $(\gamma, r)$ với $r \ge 0$ và $\gamma \colon [0, \infty) \to X$ là một ánh xạ với $\gamma(0) = x_0$ và $\gamma(t) = x_0$ với $t \ge r$. Cho nó tôpô của một không gian con của $C([0, \infty), X) \times [0, \infty)$. Cho $(\gamma, r) * (\delta, s) = (\varepsilon, r + s)$, trong đó $\varepsilon(t) = \gamma(t)$ với $t \le r$ và $\varepsilon(t) = \delta(t - r)$ với $t \ge r$.

1. Chỉ ra rằng $*$ liên tục và kết hợp chặt, với phần tử đơn vị chặt $(c, 0)$.
2. Chỉ ra rằng $\Omega X$ và $\Omega' X$ tương đương đồng luân.
:::

::: exercise exr:hhgp-whitehead-odd {level=3}
1. Chỉ ra rằng $S^1$, $S^3$ và $S^7$, với điểm gốc $s_0$, là các H-không gian. Với $S^7$, hãy dùng các octonion của [@hatcher2002, Example 4.47], với tích $(a_1, a_2)(b_1, b_2) = (a_1 b_1 - \bar{b}_2 a_2, a_2 \bar{b}_1 + b_2 a_1)$ trên $\mathbb{H} \times \mathbb{H}$ và sự kiện $|z w| = |z| |w|$ được phát biểu ở đó.
2. Suy ra rằng $[\iota_n, \iota_n] = 0$ với $n = 1, 3, 7$.
3. Chỉ ra rằng $S^n$ không phải là một H-không gian với $n \ge 2$ chẵn.
:::

::: exercise exr:hhgp-wedge-orbits {level=3}
(sau Chương 3) Cho $n \ge 2$ và $X = S^1 \vee S^n$. Dùng @exr:hhgp-wedge-action.

1. Tìm các quỹ đạo của $\pi_1(X)$ trên $\pi_n(X) \cong \mathbb{Z}[t, t^{-1}]$.
2. Dùng @prop:hhgp-free-classes để chỉ ra rằng có một song ánh giữa $[S^n, X]$ và tập gồm $0$ và các đa thức $q \in \mathbb{Z}[t]$ với $q(0) \ne 0$.
:::
