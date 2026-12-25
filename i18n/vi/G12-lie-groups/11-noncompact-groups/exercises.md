---
title: "Bài tập"
source: content/G12-lie-groups/11-noncompact-groups/exercises.md
source_hash: "7f6521e8"
translator: agent
reviewed_by: ""
---

::: exercise exr:ncss-shear {level=1}
Tìm các phân tích thành thừa số $kan$, $kp$ và $k_1Dk_2$ của $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$.
:::

::: exercise exr:ncss-sopq {level=1}
Cho $p, q \ge 1$, $p + q \ge 3$ và $S = \operatorname{diag}(1, \dots, 1, -1, \dots, -1)$ với $p$ dấu $+$. Chứng minh rằng $\theta X = SXS$ là một phép đối hợp Cartan của $\mathfrak{so}(p, q)$. Tìm $\mathfrak{k}$, $\mathfrak{p}$ và các số chiều của chúng.
:::

::: exercise exr:ncss-ranks {level=1}
Tìm một không gian con abel tối đại của $\mathfrak{p}$ và hạng thực của $SL(n, \mathbb{C})$, $SO(1, n)_0$ và $SU(p, q)$, mà không dùng bảng của Mục 11.8.
:::

::: exercise exr:ncss-permutation {level=1}
Tìm $w$ có $g \in BwB$ với $g = \begin{pmatrix} 1 & 0 & 1 \\ 2 & 2 & 1 \\ 1 & 1 & 1 \end{pmatrix}$, từ các hạng của các góc và cả bằng các phép biến đổi cột. Ô của nó có số chiều là bao nhiêu?
:::

::: exercise exr:ncss-so12 {level=2}
Cho $G = SO(1, 2)_0$ với các tọa độ $x_0, x_1, x_2$ và $v = e_0 + e_1$. Cho $a_s$ là phép tăng tốc có $a_sv = e^sv$ và $a_se_2 = e_2$, và cho
$$ n_x = \begin{pmatrix} 1 + \frac{x^2}{2} & -\frac{x^2}{2} & x \\ \frac{x^2}{2} & 1 - \frac{x^2}{2} & x \\ x & -x & 1 \end{pmatrix} . $$

1. Chứng minh rằng các $n_x$ tạo thành một nhóm con của $G$, rằng $n_xv = v$ và rằng $a_sn_xa_s^{-1} = n_{e^sx}$. Vì sao $G = KAN$ với các nhóm này?
2. Với $g = ka_sn_x$, chứng minh rằng $e^s$ là tọa độ thứ nhất của $gv$. Tìm các thừa số của phép tăng tốc với tham số $u$ trong mặt phẳng của $e_0$ và $e_2$.
:::

::: exercise exr:ncss-half-plane {level=2}
Cho $G = SL(2, \mathbb{R})$ tác động trên nửa mặt phẳng và trên $\mathbb{R} \cup \{\infty\}$ bởi $\tau \mapsto \frac{a\tau + b}{c\tau + d}$.

1. Chứng minh rằng $B$ là nhóm con ổn định của $\infty$, và rằng $K$ tác động bắc cầu trên $\mathbb{R} \cup \{\infty\}$. Vậy $G/B$ là một đường tròn.
2. Chứng minh rằng với mỗi $\tau$ trong nửa mặt phẳng, có đúng một phần tử của $AN$ đưa $i$ đến $\tau$. Tìm phần tử này với $\tau = 3 + 4i$.
:::

::: exercise exr:ncss-roots-su21 {level=2}
Cho $H = E_{13} + E_{31} \in \mathfrak{su}(2, 1)$. Tìm các không gian riêng của $\operatorname{ad} H$, và kiểm tra các khẳng định của @ex:ncss-su21.
:::

::: exercise exr:ncss-order-three {level=2}
Ma trận $c = \begin{pmatrix} 0 & -1 \\ 1 & -1 \end{pmatrix}$ sinh ra một nhóm $C$ có cấp $3$ trong $SL(2, \mathbb{R})$. Tính $S = \frac13\sum_{b \in C} bb^T$, và tìm giá trị nhỏ nhất của $p \mapsto \operatorname{tr}(Sp^{-1})$ trên các ma trận dương có định thức $1$, cùng với điểm đạt giá trị đó. Dùng điểm này để đưa $C$ vào $SO(2)$ bằng phép liên hợp.
:::

::: exercise exr:ncss-finite-field {level=2}
Cho $\mathbb{F}$ là một trường có $q$ phần tử. Chứng minh rằng $|BwB| = q^{\ell(w)}|B|$ trong $SL(n, \mathbb{F})$. Đếm các cờ của $\mathbb{F}^n$ theo hai cách, và chứng minh rằng
$$ \sum_w q^{\ell(w)} = \prod_{i = 1}^n \frac{q^i - 1}{q - 1} . $$ {#eq:ncss-flag-count}
:::

::: exercise exr:ncss-ball-growth {level=2}
Chứng minh rằng $\mu_G(B_r)/(\pi e^{2r}) \to 1$ với các quả cầu của @ex:ncss-ball. Sau đó dùng $|g| = (\sum g_{ij}^2)^{1/2}$ thay cho $\lVert g \rVert$ và tính chính xác thể tích của $\{g : \log|g| \le r\}$.
:::

::: exercise exr:ncss-big-cell {level=2}
Cho $w_0$ là hoán vị $j \mapsto n + 1 - j$. Chứng minh rằng $g \in SL(n, \mathbb{R})$ nằm trong $Bw_0B$ đúng khi với mỗi $j < n$, định thức của góc dưới bên trái cỡ $j \times j$ của nó khác $0$.
:::

::: exercise exr:ncss-p-generates {level=3}
Cho $\mathfrak{g}$ đơn và không compact. Chứng minh rằng $[\mathfrak{p}, \mathfrak{p}] = \mathfrak{k}$. Vậy $\mathfrak{p}$ sinh ra $\mathfrak{g}$. Điều gì xảy ra với $\mathfrak{su}(2) \oplus \mathfrak{sl}(2, \mathbb{R})$?
:::

::: exercise exr:ncss-overgroups {level=3}
Cho $G = SL(3, \mathbb{R})$. Chứng minh rằng một nhóm con đóng $Q$ của $G$ chứa $B = MAN$ là một trong bốn nhóm $P_I$.
:::

::: exercise exr:ncss-normalizer {level=3}
Chứng minh rằng $K$ là chuẩn hóa tử của chính nó trong $G$.
:::

::: exercise exr:ncss-kostant {level=4 source=kostant1973}
Cho $a = \exp H$ với $H = \operatorname{diag}(t_1, \dots, t_n)$ và $t_1 \ge \dots \ge t_n$ trong $SL(n, \mathbb{R})$. Với $k \in K$, cho $y(k) \in \mathfrak{a}$ là lôgarit của phần $A$ của $ak$.

1. Với $n = 2$, chứng minh rằng các $y(k)$ lấp đầy đúng đoạn thẳng giữa $\operatorname{diag}(t_1, t_2)$ và $\operatorname{diag}(t_2, t_1)$.
2. Với mỗi $n$, chứng minh rằng $y(k)$ nằm trong bao lồi của các điểm $wH$ với $w \in W$.

Kostant chứng minh rằng các $y(k)$ lấp đầy toàn bộ bao lồi, và điều này đúng với mỗi $G$ nửa đơn.
:::

::: exercise exr:ncss-self-adjoint {level=4 source=mostow1955}
Cho $G \subseteq GL(n, \mathbb{R})$ là một nhóm con Lie liên thông có đại số Lie $\mathfrak{g} \ne 0$ nửa đơn. Chứng minh rằng có một $h \in GL(n, \mathbb{R})$ sao cho $hGh^{-1}$ chứa $g^T$ cùng với mỗi $g$. (Hãy xét $\mathfrak{k} \oplus i\mathfrak{p}$. Dùng @thm:ccls-weyl-finite.) Mostow chứng minh điều này với mọi nhóm đại số gồm các ma trận thực mà hoàn toàn khả quy.
:::

::: exercise exr:ncss-hexagon {level=2 compute=true}
Với $a = \exp\operatorname{diag}(1, \frac14, -\frac54)$ trong $SL(3, \mathbb{R})$, tính các phần $A$ của $ak$ với $2000$ phép quay ngẫu nhiên $k$. Vẽ các lôgarit của chúng trong mặt phẳng $y_1 + y_2 + y_3 = 0$, và so sánh với @exr:ncss-kostant.
:::

::: exercise exr:ncss-lean {level=2 lean=true}
Cho $F$ là một trường và $g \in SL(2, F)$. Chứng minh trong Lean rằng $g$ là tam giác trên, hoặc $g = bwb'$ với $w = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ và $b, b'$ tam giác trên có định thức $1$.
:::

::: lean exr:ncss-lean
:::
