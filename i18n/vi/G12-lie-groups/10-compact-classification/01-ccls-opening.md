---
title: "Bốn nhóm có cùng một đại số Lie"
source: content/G12-lie-groups/10-compact-classification/01-ccls-opening.md
source_hash: "8d45435e"
translator: agent
reviewed_by: ""
---

Cho $G_0 = SU(2) \times SU(2)$ với xuyến tối đại $T_0$ gồm các cặp $(d(s), d(t))$, trong đó $d(t) = \operatorname{diag}(e^{it}, e^{-it})$. Tâm là $\{(\pm1, \pm1)\}$, đẳng cấu với $\mathbb{Z}/2 \times \mathbb{Z}/2$. Các nhóm con của nó là nhóm con tầm thường, ba nhóm con cấp $2$, và cả tâm. Một nhóm liên thông có đại số Lie $\mathfrak{su}(2) \oplus \mathfrak{su}(2)$ là $G_0/\Gamma$ với một nhóm con rời rạc $\Gamma$ nằm trong tâm, vì $G_0$ đơn liên (@thm:lcor-universal-cover-group). Vậy $\Gamma$ là một trong năm nhóm con đó.

::: proposition prop:ccls-four-groups (Các nhóm có đại số $\mathfrak{su}(2) \oplus \mathfrak{su}(2)$) {lean="none: chứng minh cần nhóm phủ phổ dụng, mà Mathlib không có"}
Mỗi nhóm Lie liên thông có đại số Lie đẳng cấu với $\mathfrak{su}(2) \oplus \mathfrak{su}(2)$ thì đẳng cấu với đúng một trong các nhóm
$$ SU(2) \times SU(2) , \quad SO(3) \times SU(2) , \quad SO(4) , \quad SO(3) \times SO(3) . $$
:::

::: proof
Theo @cor:lcor-equivalence, các nhóm $G_0/\Gamma$ và $G_0/\Gamma'$ đẳng cấu với nhau khi và chỉ khi một tự đẳng cấu của $G_0$ đưa $\Gamma$ đến $\Gamma'$. Hai nhân tử $\mathfrak{su}(2)$ là các iđêan đơn duy nhất của đại số Lie (@thm:kill-simple-ideals). Vậy một tự đẳng cấu của $G_0$ đưa mỗi nhân tử $SU(2)$ vào chính nó, hoặc đổi chỗ hai nhân tử. Trong trường hợp thứ nhất, nó giữ cố định mỗi phần tử của tâm, vì mỗi nhân tử chỉ có một phần tử cấp $2$ là $-1$. Trong trường hợp thứ hai, nó đổi chỗ $(-1, 1)$ và $(1, -1)$, và giữ cố định $(-1, -1)$. Phép đổi chỗ $(a, b) \mapsto (b, a)$ thuộc loại thứ hai. Vậy trong năm nhóm con, chỉ có hai nhóm con với các phần tử sinh $(-1, 1)$ và $(1, -1)$ là được một tự đẳng cấu đổi chỗ cho nhau.

Các thương theo hai nhóm con này là $SO(3) \times SU(2)$ và $SU(2) \times SO(3)$. Thương theo cả tâm là $SO(3) \times SO(3)$. Và thương theo nhóm con sinh bởi $(-1, -1)$ là $SO(4)$ theo @thm:lcor-low-rank.
:::

## Cũng các nhóm ấy dưới dạng các dàn

Viết một điểm của $i\mathfrak{t}$ là $(x, y)$, ứng với cặp ma trận $\operatorname{diag}(x, -x)$ và $\operatorname{diag}(y, -y)$. Với một thương $G = G_0/\Gamma$, đại số Lie và không gian $i\mathfrak{t}$ không đổi. Nhưng [[cocharacter-lattice|dàn đối đặc trưng]] $X_*(T) = \{ H \in i\mathfrak{t} : \exp(2\pi iH) = e \}$ của @def:wint-cocharacter-lattice thay đổi, vì có thêm các phần tử $\exp(2\pi iH)$ trở thành $e$ trong $G$. Trong $G_0$ ta có $\exp(2\pi iH) = (d(2\pi x), d(2\pi y))$. Phần tử này là $(\pm1, \pm1)$ khi và chỉ khi $x, y \in \tfrac{1}{2}\mathbb{Z}$. Vậy ta được @fig:ccls-lattices và bảng sau.

| Nhóm | $X_*(T)$ | $\pi_1(G)$ | Cấp của $Z(G)$ |
|---|---|---|---|
| $SU(2) \times SU(2)$ | $\mathbb{Z}^2$ | $0$ | $4$ |
| $SO(3) \times SU(2)$ | $\tfrac{1}{2}\mathbb{Z} \times \mathbb{Z}$ | $\mathbb{Z}/2$ | $2$ |
| $SO(4)$ | $\mathbb{Z}^2 \cup \big((\tfrac{1}{2}, \tfrac{1}{2}) + \mathbb{Z}^2\big)$ | $\mathbb{Z}/2$ | $2$ |
| $SO(3) \times SO(3)$ | $\tfrac{1}{2}\mathbb{Z} \times \tfrac{1}{2}\mathbb{Z}$ | $\mathbb{Z}/2 \times \mathbb{Z}/2$ | $1$ |

::: figure fig:ccls-lattices {fig=g12-ccls-lattices width=1.0}
Các dàn đối đặc trưng của ba nhóm có đại số $\mathfrak{su}(2) \oplus \mathfrak{su}(2)$. Các mũi tên là các đối nghiệm $(\pm1, 0)$ và $(0, \pm1)$, và chúng như nhau trong cả ba hình. Các điểm tô đặc là các tổng của các đối nghiệm. Các điểm rỗng là các điểm khác của dàn.
:::

Các đối nghiệm của $G_0$ là $(\pm1, 0)$ và $(0, \pm1)$, và chúng cũng không thay đổi: @thm:mtor-su2-root tìm chúng từ đại số Lie. Chúng sinh ra dàn $\mathbb{Z}^2$. Vậy trong mỗi dòng của bảng, ta có
$$ \pi_1(G) \cong X_*(T)/\mathbb{Z}\Phi^\vee , $$ {#eq:ccls-first-pi1}
trong đó $\mathbb{Z}\Phi^\vee$ là dàn mà các đối nghiệm sinh ra. Trong Mục 10.3, điều này trở thành một định lý cho mọi nhóm compact liên thông.

Bảng cũng cho thấy cách nhận ra rằng $SO(4)$ và $SO(3) \times SU(2)$ khác nhau. Trong cả hai trường hợp, $X_*(T)$ gồm $\mathbb{Z}\Phi^\vee$ và thêm một lớp nữa theo môđun $\mathbb{Z}\Phi^\vee$. Với $SO(3) \times SU(2)$, lớp mới chứa một nửa của một đối nghiệm. Với $SO(4)$ thì không. Vậy ta cần dàn cùng với vị trí của các đối nghiệm trong dàn.

::: pitfall pit:ccls-same-invariants (Các nhóm có cùng các bất biến)
Hai nhóm compact liên thông có thể có các đại số Lie đẳng cấu, các tâm đẳng cấu và các nhóm cơ bản đẳng cấu, mà vẫn khác nhau. Một ví dụ là cặp $SO(4)$ và $SO(3) \times SU(2)$.
:::

::: check chk:ccls-opening
1. Nhóm nào trong bốn nhóm là thương của $SU(2) \times SU(2)$ theo nhóm con mà $(1, -1)$ sinh ra?
2. Hãy tìm một phần tử của $X_*(T)$ với $SO(4)$ mà không phải là tổng của các đối nghiệm.
3. Điểm $(\tfrac{1}{2}, 0)$ nằm trong dàn của $SO(3) \times SU(2)$. Với $H$ này, $\exp(2\pi iH)$ là phần tử nào của $SU(2) \times SU(2)$?
:::
