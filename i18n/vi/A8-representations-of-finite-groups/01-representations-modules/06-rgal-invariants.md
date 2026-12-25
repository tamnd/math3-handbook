---
title: "Vectơ bất biến và đặc trưng tuyến tính"
source: content/A8-representations-of-finite-groups/01-representations-modules/06-rgal-invariants.md
source_hash: "0fb4322f"
translator: agent
reviewed_by: ""
---

::: definition def:rgal-invariants (Vectơ bất biến)
Các **vectơ bất biến** của một biểu diễn $V$ là các vectơ của $V^G = \{v \in V : \rho(g)v = v \text{ for all } g \in G\}$.
:::

::: lean def:rgal-invariants
:::

$V^G$ là một biểu diễn con, và mỗi $g$ tác động trên nó như ánh xạ đồng nhất. Với một biểu diễn hoán vị $k^X$, vectơ $v = \sum_x a_x e_x$ có $\rho(g)v = \sum_x a_{g^{-1}x} e_x$. Vì vậy $v$ bất biến đúng khi $a$ không đổi trên mỗi quỹ đạo. Các tổng của những $e_x$ trên từng quỹ đạo tạo thành một cơ sở của $(k^X)^G$, và $\dim (k^X)^G$ là số quỹ đạo. Với biểu diễn chính quy, $k[G]^G$ là đường thẳng của $\sum_{g} g$.

::: theorem thm:rgal-hom-invariants (Ánh xạ đan xen là bất biến)
Với các biểu diễn $V$ và $W$ của $G$, $\operatorname{Hom}_G(V, W) = \operatorname{Hom}(V, W)^G$. Do đó $\operatorname{Hom}_G(V, W) \cong (V^{*} \otimes W)^G$.
:::

::: proof
Một ánh xạ tuyến tính $f$ là bất biến khi $\sigma(g)f\rho(g)^{-1} = f$ với mọi $g$, tức là khi $\sigma(g)f = f\rho(g)$ với mọi $g$, và đó là định nghĩa của một ánh xạ đan xen. Phép tương đương $\Phi$ của @prop:rgal-dual-tensor-hom là một ánh xạ đan xen, nên nó ánh xạ các vectơ bất biến của $V^{*} \otimes W$ lên các vectơ bất biến của $\operatorname{Hom}(V, W)$.
:::

::: lean thm:rgal-hom-invariants
:::

Với $V = k$ tầm thường, một ánh xạ $f: k \to W$ được xác định bởi $w = f(1)$, và nó là một ánh xạ đan xen đúng khi $w \in W^G$. Vậy $\operatorname{Hom}_G(k, W) \cong W^G$. Chương 2 tính $\dim V^G$ từ các vết, và Chương 3 tính $\dim \operatorname{Hom}_G(V, W)$ theo cùng cách.

## Đặc trưng tuyến tính

::: definition def:rgal-linear-character (Đặc trưng tuyến tính)
Một **đặc trưng tuyến tính** của $G$ trên $k$ là một đồng cấu $\chi: G \to k^{\times}$, tức là một biểu diễn bậc $1$.
:::

::: lean def:rgal-linear-character
:::

Các biểu diễn tầm thường và biểu diễn dấu, các ánh xạ $g^j \mapsto \zeta^{mj}$ của $C_n$, và $g \mapsto \det\rho(g)$ với một biểu diễn $\rho$ bất kỳ (@exr:rgal-determinant) đều là đặc trưng tuyến tính. Vì $k^{\times}$ là nhóm abel, một đặc trưng tuyến tính không thể thấy các hoán tử của $G$. Cho $G'$ là nhóm con hoán tử.

::: proposition prop:rgal-linear-abelianization (Đặc trưng tuyến tính và abel hóa)
Mọi đặc trưng tuyến tính $\chi$ của $G$ có $G' \subseteq \ker \chi$. Ánh xạ $\bar\chi \mapsto \bar\chi \circ \pi$, với $\pi: G \to G/G'$ là ánh xạ thương, là một song ánh từ tập các đặc trưng tuyến tính của $G/G'$ lên tập các đặc trưng tuyến tính của $G$.
:::

::: proof
Với $x, y \in G$, $\chi(xyx^{-1}y^{-1}) = \chi(x)\chi(y)\chi(x)^{-1}\chi(y)^{-1} = 1$, vì $k^{\times}$ là nhóm abel. Vậy mọi hoán tử nằm trong $\ker \chi$, và $G'$, nhóm con do chúng sinh ra, cũng vậy. Theo A3, @prop:hom-abelianization, một đồng cấu có hạt nhân chứa $G'$ phân tích được thành $\chi = \bar\chi \circ \pi$ với một đồng cấu $\bar\chi: G/G' \to k^{\times}$. Điều này cho ánh xạ ngược, và $\bar\chi$ là duy nhất vì $\pi$ là toàn ánh.
:::

::: lean prop:rgal-linear-abelianization
:::

Với $A_4$, lấy một đặc trưng tuyến tính $\chi$ trên $\mathbb{C}$. Ba phần tử cấp $2$ trong $V_4$ liên hợp với nhau qua $(1\ 2\ 3)$, nên $\chi$ nhận cùng một giá trị $\varepsilon$ trên chúng. Vì $(1\ 2)(3\ 4) \cdot (1\ 3)(2\ 4) = (1\ 4)(2\ 3)$, ta có $\varepsilon^2 = \varepsilon$, nên $\varepsilon = 1$ và $V_4 \subseteq \ker\chi$. Thương $A_4/V_4$ là nhóm cyclic cấp $3$, nên $A_4$ có ba đặc trưng tuyến tính, với $\chi((1\ 2\ 3)) = 1$, $\omega$ hoặc $\omega^2$.

::: proposition prop:rgal-sign-standard (Biểu diễn dấu và biểu diễn chuẩn)
Cho $n \ge 2$ và cho $k$ là một trường có $1 + 1 \ne 0$.

1. Biểu diễn tầm thường và biểu diễn dấu là các đặc trưng tuyến tính duy nhất của $S_n$ trên $k$, và chúng khác nhau.
2. Nếu đặc số của $k$ không chia hết $n$ thì $k^n = L \oplus V_0$, trong đó $L$ là đường thẳng của $(1, \dots, 1)$, một biểu diễn tầm thường, và $V_0$ là biểu diễn chuẩn.
:::

::: proof
1. Cho $\chi$ là một đặc trưng tuyến tính. Với một phép chuyển vị $t$, $\chi(t)^2 = \chi(t^2) = 1$, nên $\chi(t) = \pm 1$. Mọi phép chuyển vị đều liên hợp với nhau trong $S_n$ (A3, @thm:alt-conjugacy), và $\chi(xtx^{-1}) = \chi(t)$, nên $\chi$ nhận cùng một giá trị $\varepsilon$ trên chúng. Các phép chuyển vị sinh ra $S_n$ (A3, @prop:alt-transpositions-generate), nên $\chi = 1$ nếu $\varepsilon = 1$, và $\chi = \operatorname{sgn}$ nếu $\varepsilon = -1$. Hai đặc trưng này khác nhau vì $-1 \ne 1$ trong $k$.
2. Cả $L$ và $V_0$ đều là biểu diễn con. Một vectơ $a(1, \dots, 1)$ của $L$ có tổng các tọa độ bằng $na$, và tổng này bằng $0$ chỉ khi $a = 0$, vì $n \ne 0$ trong $k$. Vậy $L \cap V_0 = 0$, và $\dim L + \dim V_0 = 1 + (n - 1) = n$.
:::

::: lean prop:rgal-sign-standard
:::

Điều này giải thích @fig:rgal-matrices. Vết của $P(g)$ là vết trên $L$, bằng $1$, cộng với vết trên $V_0$, và không gian này chính là mặt phẳng của tam giác. Khi đặc số chia hết $n$, vectơ $(1, \dots, 1)$ nằm trong $V_0$, và tổng không còn là tổng trực tiếp.

::: check chk:rgal-invariants
1. Tìm $\dim (k^X)^G$ khi $S_3$ tác động trên $6$ cặp có thứ tự $(i, j)$ gồm hai phần tử khác nhau của $\{1, 2, 3\}$.
2. Tìm $V^G$ cho mặt phẳng của tam giác.
3. $C_2 \times C_2$ có bao nhiêu đặc trưng tuyến tính trên $\mathbb{C}$?
:::
