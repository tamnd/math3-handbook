---
title: "Bài tập"
source: content/A11-algebraic-groups/02-linear-algebraic-groups/exercises.md
source_hash: "bc1f6681"
translator: agent
reviewed_by: ""
---

Trong mọi bài tập, $k$ là một trường đóng đại số có số mũ đặc số $p$, và mọi nhóm là nhóm đại số tuyến tính trên $k$.

::: exercise exr:lnag-gln-affine {level=1}
Cho $Y = V(t\det(x) - 1) \subseteq k^{n^2 + 1}$, với các tọa độ $x_{ij}$ và $t$. Chứng minh rằng $g \mapsto (g, 1/\det g)$ là một song ánh từ $\mathrm{GL}_n$ lên $Y$. Chứng minh rằng phép nhân và phép lấy nghịch đảo trở thành các cấu xạ của $Y$, nên $\mathrm{GL}_n$ là một nhóm đại số tuyến tính. Chứng minh rằng $k[Y] = k[x_{ij}, t]/(t\det(x) - 1)$.
:::

::: exercise exr:lnag-frobenius-inverse {level=1}
Cho $p > 1$, và cho $F \colon \mathbb{G}_a \to \mathbb{G}_a$ là ánh xạ $F(x) = x^p$. Chứng minh rằng ánh xạ ngược $x \mapsto x^{1/p}$ của song ánh $F$ không phải là một cấu xạ.
:::

::: exercise exr:lnag-lie-diagonal {level=1}
Cho $D_n \subseteq \mathrm{GL}_n$ là nhóm các ma trận đường chéo khả nghịch. Chứng minh rằng iđêan của nhóm này trong $k[\mathrm{GL}_n]$ sinh bởi các $x_{ij}$ với $i \neq j$. Từ @thm:lnag-lie-algebra, suy ra rằng $\operatorname{Lie}(D_n)$ là không gian các ma trận đường chéo.
:::

::: exercise exr:lnag-closure-powers {level=1}
Cho $\operatorname{char} k = 0$ và $g = \operatorname{diag}(2, 4) \in \mathrm{GL}_2$. Tìm bao đóng của nhóm con $\{ g^n : n \in \mathbb{Z} \}$. Câu trả lời là gì khi $\operatorname{char} k$ là một số nguyên tố lẻ?
:::

::: exercise exr:lnag-dim-zero {level=2}
Chứng minh rằng một nhóm đại số $G$ có số chiều $0$ khi và chỉ khi nhóm đó hữu hạn. Suy ra rằng một nhóm liên thông có số chiều $0$ là tầm thường, và rằng $\dim G = 0$ khi và chỉ khi $G^\circ = \{e\}$.
:::

::: exercise exr:lnag-sp-connected {level=2}
Cho $\omega(x, y) = x^{\mathsf T}J_my$ trên $k^{2m}$. Với $v \in k^{2m}$ và $a \in k$, cho $\tau_{v, a}(x) = x + a\,\omega(v, x)\,v$, đó là *phép co dịch symplectic*.

1. Chứng minh rằng $\omega(x, x) = 0$, và $\tau_{v, a} \in \mathrm{Sp}_{2m}$.
2. Chứng minh rằng $\tau_{v, a}\tau_{v, b} = \tau_{v, a + b}$, và ma trận của $\tau_{v, a}$ là $1 + a\,vv^{\mathsf T}J_m$.
3. Thừa nhận, không chứng minh, rằng các phép co dịch symplectic sinh ra $\mathrm{Sp}_{2m}$. Từ @prop:lnag-generation, suy ra rằng $\mathrm{Sp}_{2m}$ liên thông.
:::

::: exercise exr:lnag-borel-derived {level=2}
Cho $B_n$ là nhóm các ma trận tam giác trên khả nghịch và $U_n$ là nhóm con của nhóm đó gồm các ma trận có các phần tử đường chéo bằng $1$.

1. Chứng minh rằng $(B_n, B_n) = U_n$.
2. Cho $B_n(\mathbb{F}_q)$ và $U_n(\mathbb{F}_q)$ là các nhóm gồm các ma trận như vậy có các phần tử trong trường hữu hạn $\mathbb{F}_q$. Chứng minh rằng nhóm con hoán tử của $B_2(\mathbb{F}_2)$ là tầm thường, nên phần 1 không đúng trên $\mathbb{F}_2$. Bước nào trong chứng minh của bạn cho phần 1 không đúng?
:::

::: exercise exr:lnag-ad-eigenvalues {level=2}
Dùng cơ sở $e, h, f$ của $\mathfrak{sl}_2$ trong @ex:lnag-ad-sl2.

1. Cho $g \in \mathrm{SL}_2$ có các hàng $(a, b)$ và $(0, a^{-1})$. Tìm ma trận của $\operatorname{Ad}(g)$.
2. Cho $g \in \mathrm{SL}_2$ có các trị riêng $a$ và $a^{-1}$. Chứng minh rằng $\operatorname{Ad}(g)$ có các trị riêng $a^2$, $1$ và $a^{-2}$.
3. Kiểm tra ma trận của bạn với $a = b = 1$ bằng cách so sánh với $\operatorname{Ad}(u)$ trong @eq:lnag-ad-sl2.
:::

::: exercise exr:lnag-nilpotent-orbits {level=2}
Cho $\mathrm{GL}_n$ tác động bằng phép liên hợp lên tập $\mathcal{N}_n$ các ma trận lũy linh cỡ $n \times n$. Với một ma trận $N$, cho $C(N) = \{ Y \in \mathfrak{gl}_n : YN = NY \}$.

1. Cho $N \in \mathcal{N}_n$ và $t \in k^\times$. Chứng minh rằng $tN$ nằm trong quỹ đạo của $N$. Suy ra rằng quỹ đạo của $0$ là quỹ đạo đóng duy nhất.
2. Chứng minh rằng quỹ đạo của $N$ có số chiều $n^2 - \dim C(N)$.
3. Cho $N$ là một khối Jordan cỡ $n$. Chứng minh rằng $C(N)$ là không gian các đa thức theo $N$, và quỹ đạo của $N$ có số chiều $n^2 - n$.
:::

::: exercise exr:lnag-finite-kernel-surjective {level=2}
Cho $\varphi \colon G \to H$ là một đồng cấu giữa các nhóm liên thông với $\dim G = \dim H$ và hạt nhân hữu hạn. Chứng minh rằng $\varphi$ là toàn ánh. Cho $p \neq 2$. Dùng đồng cấu $\mathbb{G}_m \to \mathbb{G}_m \times \mu_2$, $t \mapsto (t, 1)$, để chứng minh rằng tính liên thông của $H$ là cần thiết.
:::

::: exercise exr:lnag-nilpotent-compute {level=2 compute=true}
Dùng hàm `NilpotentOrbits` của gói `examples/A11/lie` để liệt kê các quỹ đạo của $\mathrm{GL}_4$ trên các ma trận lũy linh cỡ $4 \times 4$, cùng với số chiều của các tâm hóa tử và của các quỹ đạo. Kiểm tra trường hợp $n = 3$ bằng cách so sánh với @ex:lnag-nilpotent-dimension. Sau đó tìm tâm hóa tử cho kiểu Jordan $(2, 2)$ bằng tay.
:::

::: exercise exr:lnag-so-connected {level=3}
Cho $\operatorname{char} k \neq 2$, $n \ge 1$, và $K_n = \{ g \in \mathrm{O}(q_n) : \det g = 1 \}$. Chứng minh rằng $K_n$ liên thông, nên $K_n = \mathrm{SO}_n$, có chỉ số $2$ trong $\mathrm{O}(q_n)$. Bạn có thể làm theo các bước sau.

1. Với $q_n(u) \neq 0$, phép phản xạ $s_u(x) = x - \frac{b(x, u)}{q_n(u)}u$ nằm trong $\mathrm{O}(q_n)$ và có định thức $-1$.
2. Với $n \ge 2$, nhóm $K_n$ tác động bắc cầu lên đa tạp bất khả quy $X = \{ v : q_n(v) = 1 \}$.
3. Nhóm con ổn định của $e_1 + e_{m+1}$ trong $K_n$ đẳng cấu với $K_{n-1}$.
4. Nếu một nhóm $G$ tác động bắc cầu lên một đa tạp bất khả quy với một nhóm con ổn định liên thông, thì $G$ liên thông.
:::

::: exercise exr:lnag-intersection-char-p {level=3}
Cho $p > 1$, và cho $H = \{(x, x^p)\}$ và $K = \{(x, 0)\}$ trong $G = \mathbb{G}_a^2$, như trong @ex:lnag-strict.

1. Tìm iđêan $J = J_H + J_K$ và lược đồ nhóm con đóng $M$ mà iđêan này xác định. Chứng minh rằng $M$ là lược đồ nhóm $\alpha_p$ trên tọa độ thứ nhất.
2. Trong đặc số $0$, @prop:lnag-char-zero-intersection cho $\operatorname{Lie}(H \cap K) = \operatorname{Lie}(H) \cap \operatorname{Lie}(K)$. Đi lại từng bước chứng minh của mệnh đề đó cho các nhóm $H$ và $K$ này. Bước nào trong các Bước 1, 2 và 3 không đúng, và những phần nào của các bước khác vẫn đúng?
3. Cho $p = 2$, cho $H$ là nhóm các ma trận vô hướng trong $\mathrm{GL}_2$ và $K = \mathrm{SL}_2$. Chứng minh rằng $\operatorname{Lie}(H \cap K) \neq \operatorname{Lie}(H) \cap \operatorname{Lie}(K)$.
:::

::: exercise exr:lnag-u3-derived {level=3}
1. Cho $x = 1 + aE_{12} + bE_{13} + cE_{23}$ và $x' = 1 + a'E_{12} + b'E_{13} + c'E_{23}$ trong $U_3$. Chứng minh rằng $(x, x') = 1 + (ac' - a'c)E_{13}$. Suy ra rằng $(U_3, U_3)$ là tâm $Z = \{1 + bE_{13}\}$ của $U_3$, có số chiều $1$.
2. Cho $n \ge 3$. Chứng minh rằng $(U_n, U_n)$ là nhóm các $u \in U_n$ với $u_{i, i+1} = 0$ với mọi $i$, có số chiều $(n - 1)(n - 2)/2$.
:::

::: exercise exr:lnag-generation-subgroups {level=3}
Cho $(H_i)_{i \in I}$ là một họ các nhóm con đóng liên thông của $G$, và cho $H$ là nhóm con mà các nhóm con đó sinh ra.

1. Chứng minh rằng $H$ đóng và liên thông, và $H = H_{a_1} \cdots H_{a_m}$ với các chỉ số $a_j$ nào đó và $m \le 2\dim H$.
2. Chứng minh rằng $H$ sinh bởi nhiều nhất $\dim H$ nhóm trong các nhóm $H_i$.
3. Cho $U = \{1 + aE_{12}\}$ và $U^- = \{1 + bE_{21}\}$ trong $\mathrm{SL}_2$. Chứng minh rằng $UU^-U$ chứa các ma trận có phần tử khác không tại vị trí $(2, 1)$. Suy ra rằng $\mathrm{SL}_2 = UU^-UU^-U$.
:::

::: exercise exr:lnag-trace-lean {level=2 lean=true}
Trong Mathlib, mỗi vành, nên cả `Matrix n n ℚ`, có móc `⁅X, Y⁆ = X * Y - Y * X` (`Ring.lie_def`). Chứng minh rằng vết của một móc bằng $0$, nên móc nhận giá trị trong $\mathfrak{sl}_n$, đại số Lie của $\mathrm{SL}_n$ (@ex:lnag-lie-classical).

```lean
import Mathlib

example (n : Type) [Fintype n] [DecidableEq n] (X Y : Matrix n n ℚ) :
    Matrix.trace ⁅X, Y⁆ = 0 := by
  sorry
```
:::
