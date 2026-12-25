---
title: "Đạo hàm của ánh xạ mũ"
source: content/G8-riemannian-geometry/05-jacobi-fields/03-jac-dexp.md
source_hash: "2866cb4b"
translator: agent
reviewed_by: ""
---

Nếu mọi đường trắc địa của một họ xuất phát từ $p$, thì $J$ triệt tiêu tại đó, và các đầu mút kia là các giá trị của $\exp_p$ (@fig:jac-dexp).

::: proposition prop:jac-dexp (Đạo hàm của ánh xạ mũ)
Cho $v \in \mathcal{E}_p$, $w \in T_pM$ và $\gamma(t) = \exp_p(tv)$ với $0 \le t \le 1$. Trường Jacobi dọc theo $\gamma$ với $J(0) = 0$ và $J'(0) = w$ là
$$ J(t) = d(\exp_p)_{tv}(tw) . $$ {#eq:jac-dexp}
Nói riêng, $d(\exp_p)_v(w) = J(1)$.
:::

::: proof
Đặt $f(s, t) = \exp_p(t(v + sw))$. Tập $\mathcal{E}_p$ mở và chứa đoạn thẳng compact $\{tv : 0 \le t \le 1\}$. Vậy $f$ xác định và trơn trên $(-\delta, \delta) \times [0, 1]$ với một $\delta > 0$ nào đó. Với $s$ cố định, đường cong $t \mapsto f(s, t)$ là một đường trắc địa. Theo phần 1 của @thm:jac-equation, $J(t) = \partial_s f(0, t)$ là một trường Jacobi, và theo quy tắc dây chuyền, nó là vế phải của @eq:jac-dexp. Ta có $f(s, 0) = p$, nên $J(0) = 0$. Đường cong $s \mapsto \partial_t f(s, 0) = v + sw$ luôn nằm trong không gian vectơ $T_pM$, nên $J'(0) = D_t \partial_s f = D_s \partial_t f = w$ tại $(0, 0)$.
:::

Bổ đề Gauss là phần tiếp xúc của khẳng định này. Theo @eq:jac-tangential, $\langle J, \gamma' \rangle = \alpha + \beta t$, với $\alpha = 0$ và $\beta = \langle w, v \rangle$. Với $t = 1$, đây là @eq:rgeo-gauss.

::: figure fig:jac-dexp {fig=g8-jac-dexp width=1.0}
(a) Một hình vuông cạnh $0.3$ trong mặt phẳng tiếp xúc của mặt cầu đơn vị, với tâm ở khoảng cách $2$ từ $0$. (b) Ảnh của nó qua $\exp_p$. Độ dài các cạnh dọc theo tia không đổi. Độ dài các cạnh nằm ngang so với tia được nhân với khoảng $\frac{\sin 2}{2} = 0.455$.
:::

## Độ cong hằng

::: proposition prop:jac-constant (Độ cong hằng)
Cho $M$ có độ cong hằng $k$, và cho $\gamma$ là một đường trắc địa có tốc độ đơn vị với $\gamma(0) = p$. Cho $w \perp \gamma'(0)$, và gọi $E$ là trường song song dọc theo $\gamma$ với $E(0) = w$.

1. Trường Jacobi với $J(0) = 0$ và $J'(0) = w$ là $J(t) = \mathrm{sn}_k(t) E(t)$.
2. Giả sử $\exp_p$ là một vi phôi từ $B_\rho(0)$ lên ảnh của nó. Trong các tọa độ $(r, \xi)$ với $q = \exp_p(r\xi)$, $0 < r < \rho$ và $|\xi| = 1$, mêtric là $dr^2 + \mathrm{sn}_k(r)^2 ds^2$, trong đó $ds^2$ là mêtric của mặt cầu đơn vị trong $T_pM$.
:::

::: proof
1. Phép vận chuyển song song bảo toàn hệ thức $E \perp \gamma'$, nên $R_\gamma E = kE$. Khi đó $J'' + R_\gamma J = (\mathrm{sn}_k'' + k \, \mathrm{sn}_k) E = 0$, với $J(0) = 0$ và $J'(0) = \mathrm{sn}_k'(0) E(0) = w$.

2. Đặt $\Phi(r, \xi) = \exp_p(r\xi)$. Khi đó $d\Phi(\partial_r) = \gamma'(r)$ với đường trắc địa $\gamma$ có $\gamma'(0) = \xi$. Một vectơ $w$ tiếp xúc với mặt cầu đơn vị tại $\xi$ thì vuông góc với $\xi$, và $d\Phi(w) = d(\exp_p)_{r\xi}(rw) = J(r) = \mathrm{sn}_k(r) E(r)$. Vậy $\langle d\Phi(w), \gamma' \rangle = 0$, và $\langle d\Phi(w), d\Phi(w') \rangle = \mathrm{sn}_k(r)^2 \langle w, w' \rangle$, vì phép vận chuyển là một phép đẳng cự.
:::

Vậy gần mỗi điểm, một mêtric có độ cong hằng $k$ là mêtric mô hình của Mục 1.3.

Với một mêtric bất kỳ, gọi $J_w$ là trường Jacobi với $J_w(0) = 0$ và $J_w'(0) = w$. Cùng phép tính đó cho mêtric trong tọa độ cực,
$$ \langle d\Phi(w), d\Phi(w') \rangle = \langle J_w(r), J_{w'}(r) \rangle , \qquad |d\Phi(\partial_r)| = 1 , \quad d\Phi(\partial_r) \perp d\Phi(w) . $$ {#eq:jac-polar}
Với $n = 2$ và một vectơ đơn vị $w$, ta có $J_w = fE$, trong đó $E$ là một trường song song đơn vị và $f'' + Kf = 0$. Đây là @thm:geo-jacobi-polar.

::: example ex:jac-ellipse (Một đĩa biến thành một đoạn thẳng)
Cho $M = S^2 \times \mathbb{R}$, và cho $\gamma$ là một đường tròn lớn trong nhân tử $S^2$. Trường song song $E_1$ tiếp xúc với $S^2$ và vuông góc với $\gamma'$ có $R_\gamma E_1 = E_1$, còn $E_2 = \partial_z$ có $R_\gamma E_2 = 0$. Trường với $J'(0) = aE_1 + bE_2$ là $a \sin t \, E_1 + b t \, E_2$. Vậy $d(\exp_p)$ biến một đĩa nhỏ vuông góc với tia ở khoảng cách $t$ thành một elip, với các trục được nhân với $\frac{\sin t}{t}$ và $1$. Tại $t = \pi$, elip này là một đoạn thẳng.
:::

::: check chk:jac-dexp
1. Trên $\mathbb{H}^2$, ánh xạ $\exp_p$ kéo giãn theo tỉ số nào một vectơ ngắn đặt tại $v$ với $|v| = 2$, nếu nó vuông góc với $v$? Và nếu nó song song với $v$?
2. Trường Jacobi nào mô tả $d(\exp_p)_v(v)$?
3. Trên một đa tạp có độ cong hằng $k > 0$, số $\rho$ trong @prop:jac-constant có thể lớn nhất là bao nhiêu?
:::
