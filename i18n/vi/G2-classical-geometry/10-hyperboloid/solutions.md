---
title: Lời giải
source: content/G2-classical-geometry/10-hyperboloid/solutions.md
source_hash: "ee209aa1"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hyb-lorentz
1. $(1, 1, 2)$ có giá trị $-2$ và là kiểu thời gian, $(3, 4, 5)$ có giá trị $0$ và là kiểu ánh sáng, và $(2, 0, 1)$ có giá trị $3$ và là kiểu không gian.
2. $\langle x, y \rangle = -2$, $\langle x, x \rangle = -1$ và $\langle y, y \rangle = -2$, và $4 \ge 2$.
3. Chẳng hạn $(1, 0, 0)$. Nó là kiểu không gian, vì $e_3$ là kiểu thời gian và dạng dương trên $e_3^{\perp}$.
:::

::: answer chk:hyb-model
1. $(0, 1, \sqrt{2})$, ở khoảng cách $\operatorname{arcosh} \sqrt{2} \approx 0.881$.
2. $\pm (0, 1, 0)$, vectơ này trực giao với cả hai điểm và có $\langle n, n \rangle = 1$.
3. Không, $(0, 0, 1)$ là kiểu thời gian. Có, $(1, 1, 1)$ có $\langle n, n \rangle = 1$.
:::

::: answer chk:hyb-lorentz-group
1. $J^{\mathsf{T}} J J = J$, nên $J$ thuộc $\mathrm{O}(2,1)$. Phần tử $a_{33} = -1$ của nó âm, nên nó không thuộc $\mathrm{O}^+(2,1)$.
2. $\operatorname{diag}(1, -1, 1)$, và tích là $\operatorname{diag}(-1, -1, 1) = R_\pi$.
3. Vectơ $(\sinh 2, 0, \cosh 2 - 1) = 2 \sinh 1 \, (\cosh 1, 0, \sinh 1)$ cho $n = (\cosh 1, 0, \sinh 1)$, sai khác một dấu.
:::

::: answer chk:hyb-classification
1. $\cosh(\ln 2) = 5/4$, nên vết bằng $3.5 > 3$. Nó là một phép tịnh tiến.
2. $\operatorname{diag}(-1, -1, 1) = R_\pi$, với vết $-1$. Nó là eliptic và giữ cố định $e_3$.
3. Vết bằng $3$, và $P_1$ giữ cố định $(-1, 0, 1)$.
:::

::: answer chk:hyb-trigonometry
1. $\cosh c = \cosh^2 1 \approx 2.381$, nên $c \approx 1.513$. Giá trị Euclid là $\sqrt{2} \approx 1.414$.
2. Không. Tổng các góc sẽ bằng $\pi$, trái với @thm:hyb-angle-sum.
3. Mỗi góc dần tới $0$, nên độ hụt dần tới $\pi$.
:::

::: answer chk:hyb-parallels
1. $\cosh 1 \approx 1.543 > 1$. Hai đường thẳng siêu song song, cách nhau một khoảng $1$.
2. $\langle e_3, n \rangle = -\sinh 2$, nên khoảng cách bằng $2$.
3. $\sin \Pi = 1 / \cosh(\ln 3) = 0.6$, nên $\Pi = 2 \arctan(1/3) \approx 0.644$.
:::

::: answer chk:hyb-compute
1. $n_1 = (\cosh 1, 0, \sinh 1)$, như trong @chk:hyb-lorentz-group.
2. Định thức bằng $1$ và vết bằng $-1$, nên nó báo eliptic.
3. Với các điểm gần nhau, công thức đó mất một nửa số chữ số.
:::

## Bài tập

::: solution exr:hyb-distance-example
Các điểm nâng là $(1, 0, \sqrt{2})$ và $(0, 1, \sqrt{2})$, với $\langle x, y \rangle = -2$. Vậy $d = \operatorname{arcosh} 2 \approx 1.317$.
:::

::: solution exr:hyb-vector-type
$(1, 2, 2)$ có giá trị $1$ và là kiểu không gian. $(2, 1, 3)$ có giá trị $-4$ và là kiểu thời gian, với điểm $(1, 1/2, 3/2)$. $(0, 3, 3)$ là kiểu ánh sáng.
:::

::: solution exr:hyb-reflection-branch
$\langle p(t), n \rangle = \sinh(t - s)$. Theo $2 \sinh A \cosh B = \sinh(A + B) + \sinh(A - B)$, tọa độ đầu tiên của $r_n p(t)$ là $\sinh t - 2 \sinh(t - s) \cosh s = \sinh(2s - t)$. Tương tự, tọa độ cuối là $\cosh(2s - t)$.
:::

::: solution exr:hyb-lightlike-product
Viết $\ell = (w, |w|)$ và $\ell' = (w', |w'|)$ với $w, w'$ thuộc $\mathbb{R}^2$. Khi đó $\langle \ell, \ell' \rangle = w \cdot w' - |w| \, |w'| \le 0$, với dấu bằng xảy ra khi và chỉ khi $w' = a w$ với $a > 0$.
:::

::: solution exr:hyb-transitive
Ở đây $\cosh r = \sqrt{3}$, $\sinh r = \sqrt{2}$ và $\phi = \pi / 4$. Vậy $A = R_{\pi/4} B_r$ có các hàng $(\sqrt{6}/2, -\sqrt{2}/2, 1)$, $(\sqrt{6}/2, \sqrt{2}/2, 1)$ và $(\sqrt{2}, 0, \sqrt{3})$.
:::

::: solution exr:hyb-translation-distance
$B_t x = (\sinh t \cosh y, \sinh y, \cosh t \cosh y)$, nên $-\langle x, B_t x \rangle = \cosh t \cosh^2 y - \sinh^2 y$, đây chính là điều cần chứng minh. Các điểm của trục, $y = 0$, di chuyển ít nhất, một khoảng $t$.
:::

::: solution exr:hyb-pythagoras-compare
Theo @thm:hyb-pythagoras, $f(c^2) = f(a^2) + f(b^2)$. Vì $f'(u) = \tanh(\sqrt{u}) / (2 \sqrt{u})$ giảm, $f$ lõm chặt với $f(0) = 0$. Do đó $f(u + v) < f(u) + f(v)$ với $u, v > 0$. Vậy $f(a^2 + b^2) < f(c^2)$, và $f$ tăng.
:::

::: solution exr:hyb-equilateral
Theo @ex:hyb-equilateral, $\cosh s / (1 + \cosh s) = 1 / \sqrt{2}$, nên $\cosh s = 1 + \sqrt{2}$ và $s \approx 1.529$. Độ hụt bằng $\pi / 4$.
:::

::: solution exr:hyb-two-reflections-type
Theo @prop:hyb-two-reflections: $c = \cosh 1$ cho một phép tịnh tiến một khoảng $2$. $c = 0$ cho một phép quay góc $\pi$ quanh $e_3$. $n = (1, 1, 1)$ là một pháp vectơ đơn vị với $c = 1$, nên tích là parabolic, với điểm lý tưởng chung là điểm của $(0, 1, 1)$.
:::

::: solution exr:hyb-solve-sss
Solve cho $\alpha \approx 0.3295$, $\beta \approx 0.6264$, $\gamma \approx 1.6237$ và độ hụt $0.5620$. Các góc Euclid là $0.505$, $0.812$ và $1.823$. Cả ba tỉ số $\sin \alpha / \sinh a$ đều bằng $0.27534$.
:::

::: solution exr:hyb-classification-proof
Một vectơ kiểu ánh sáng $\ell$ với $\ell_3 > 0$ có $\langle \ell, e_3 \rangle < 0$, nên $\langle A \ell, A e_3 \rangle < 0$, và $A \ell$ có tọa độ cuối dương. Vậy $A$ biến các điểm lý tưởng thành các điểm lý tưởng.

Phép tịnh tiến: giả sử $A m = m$ với $m$ kiểu không gian. Khi đó $A$ giữ $m^{\perp}$ và hai điểm lý tưởng $\ell_1, \ell_2$ của nó. Nếu $A \ell_1 = a \ell_2$ và $A \ell_2 = b \ell_1$, thì $a b = 1$ và $\ell_1 + a \ell_2$ là một vectơ kiểu thời gian cố định (@exr:hyb-lightlike-product). Vậy $A \ell_1 = e^t \ell_1$ và $A \ell_2 = e^{-t} \ell_2$, với $t > 0$ sau khi đổi chỗ. Co giãn sao cho $\langle \ell_1, \ell_2 \rangle = -2$. Ma trận $G$ biến $e_2$, $(1, 0, 1)$, $(-1, 0, 1)$ thành $m$, $\ell_1$, $\ell_2$ giữ dạng trên một cơ sở và thuộc $\mathrm{O}^+(2,1)$. Khi đó $G^{-1} A G$ tác động lên cơ sở này như $B_t$.

Parabolic: giả sử $A \ell = \ell$ với $\ell$ kiểu ánh sáng. Nếu $A$ có một giá trị riêng khác $1$, gọi $W$ là mặt phẳng mà trên đó $A - I$ khả nghịch. Từ $\langle \ell, A w \rangle = \langle A \ell, A w \rangle = \langle \ell, w \rangle$ ta được $W \subseteq \ell^{\perp}$, nên $W = \ell^{\perp}$ chứa $\ell$, mâu thuẫn. Vậy vết bằng $3$. Quay sao cho $\ell = (-1, 0, 1)$. Khi đó $A e_2 = e_2 + a \ell$ với $a \ne 0$, tức là $P_a e_2$. Vậy $P_a^{-1} A$ giữ cố định mặt phẳng $\ell^{\perp}$, và $A = P_a$ theo @lem:hyb-fixed-vector.
:::

::: solution exr:hyb-ultraparallel-distance
Vectơ $k$ trực giao với $m$ và $n$, và là kiểu không gian. Chuyển $L_k$ về trục $L_{e_2}$. Khi đó $m = \pm (\cosh u, 0, \sinh u)$ và $n = \pm (\cosh v, 0, \sinh v)$, và $\langle p(t), m \rangle = \pm \sinh(t - u)$. Vậy $L_m$ cắt trục tại $p(u)$ và $L_n$ cắt trục tại $p(v)$, cách nhau một khoảng $|u - v|$, và $|c| = \cosh(u - v)$. Các đường thẳng vuông góc vì các pháp vectơ của chúng trực giao.
:::

::: solution exr:hyb-aaa
Giải @thm:hyb-dual-law-cosines theo $\cosh c$. Vậy các góc xác định các cạnh. Chuyển $C$ về $e_3$ và quay, theo @lem:hyb-transitive, sao cho các tia xuất phát từ $C$ trùng nhau. Khi đó $A$ và $B$ trùng nhau.
:::

::: solution exr:hyb-plane-separation
Nếu đường thẳng chứa đoạn thẳng cắt $L_n$ hai lần, thì hai đường thẳng trùng nhau theo @prop:hyb-unique-line. Vậy $\langle \gamma(t), n \rangle$ có nhiều nhất một không điểm, và khẳng định suy ra từ định lý giá trị trung gian. Nếu $L_n$ không đi qua $A$, $B$, $C$ và cắt đoạn $AB$, thì các dấu tại $A$ và $B$ khác nhau. Dấu tại $C$ khác với một trong hai dấu đó, nên $L_n$ cắt $AC$ hoặc $BC$.
:::

::: solution exr:hyb-lobachevsky-unit
$\Pi(d) = 2 \arctan e^{-d}$ giảm liên tục từ $\pi / 2$ về $0$, và $e^{-d_1 - d_2} = e^{-d_1} e^{-d_2}$. Một độ dài $x$ theo đơn vị mới là $k x$ theo đơn vị của ta, nên $a^{-x} = e^{-k x}$ và $a = e^k$.
:::

::: solution exr:hyb-circle-length
Lấy $\gamma(\phi) = (\sinh r \cos \phi, \sinh r \sin \phi, \cosh r)$, mọi điểm đều cách $e_3$ một khoảng $r$. Khi đó $\langle \gamma', \gamma' \rangle = \sinh^2 r$, và độ dài là $2 \pi \sinh r > 2 \pi r$.
:::

::: solution exr:hyb-stereographic
Ánh xạ ngược là $(u, v) \mapsto (2u, 2v, 1 + \rho^2) / (1 - \rho^2)$ với $\rho^2 = u^2 + v^2 < 1$. Đường thẳng $L_n$ trở thành $2 n_1 u + 2 n_2 v = n_3 (1 + \rho^2)$. Với $n_3 = 0$, đây là một đường kính. Nếu không, đó là đường tròn có tâm $(n_1, n_2) / n_3$ và bình phương bán kính $1 / n_3^2$. Bình phương khoảng cách từ tâm của nó tới $0$ là $1 + 1/n_3^2$, nên nó cắt đường tròn đơn vị theo góc vuông. Chương 11 nghiên cứu mô hình này.
:::
