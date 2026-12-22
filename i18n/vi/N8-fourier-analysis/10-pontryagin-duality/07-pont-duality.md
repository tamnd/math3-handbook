---
title: "Đối ngẫu Pontryagin"
source: content/N8-fourier-analysis/10-pontryagin-duality/07-pont-duality.md
source_hash: "0b375718"
translator: agent
reviewed_by: ""
---

Đối ngẫu $\hat G$ là một nhóm LCA, nên nó có một đối ngẫu $\hat{\hat G}$. Với $x \in G$ cho
$$ e_x \colon \hat G \to \mathbb{T} , \qquad e_x(\chi) = \chi(x) . $$ {#eq:pont-evaluation}
Đây là một đồng cấu theo định nghĩa của tích trong $\hat G$. Nó liên tục, vì $\chi \in W(\{x\}, \varepsilon)$ cho $|e_x(\chi) - 1| < \varepsilon$. Vậy $e_x$ là một đặc trưng của $\hat G$, và $e_{x+y} = e_x e_y$. @fig:pont-double-dual cho thấy cả hai vai trò của các giá trị $\chi(x)$.

::: figure fig:pont-double-dual {fig=n8-pont-double-dual width=0.95}
Các giá trị $\chi_k(j) = e^{2\pi i jk/8}$ với $\mathbb{Z}/8\mathbb{Z}$, mỗi giá trị được vẽ thành một kim chỉ theo hướng $e^{2\pi i jk/8}$. Hàng $k = 3$ là đặc trưng $\chi_3$ của nhóm. Cột $j = 2$ là đặc trưng $e_2$ của nhóm đối ngẫu.
:::

::: theorem thm:pont-duality (Đối ngẫu Pontryagin) {lean="none: Mathlib has the Pontryagin dual but not the duality theorem"}
Cho $G$ là một nhóm LCA. Ánh xạ $x \mapsto e_x$ là một đẳng cấu nhóm tôpô từ $G$ lên $\hat{\hat G}$.
:::

Đây là **định lý đối ngẫu Pontryagin**. Chúng tôi chứng minh nó cho các nhóm
$$ G = \mathbb{R}^n \times \mathbb{T}^m \times \mathbb{Z}^k \times F \qquad (F \text{ hữu hạn}) . $$ {#eq:pont-elementary}

::: proof
Trước hết cho $G$ là một trong bốn nhóm của @thm:pont-dual-examples.

- $G = \mathbb{R}$. Ở đây $\hat G$ là $\mathbb{R}$, và $e_x$ là hàm $\xi \mapsto e^{2\pi i x \xi}$. Phần 1 của định lý, áp dụng cho đường thẳng thứ hai này, là khẳng định.
- $G = \mathbb{T}$. Ở đây $\hat G$ là $\mathbb{Z}$, và $e_\theta$ là hàm $n \mapsto e^{in\theta}$. Phần 3 của định lý là khẳng định.
- $G = \mathbb{Z}$. Ở đây $\hat G$ là $\mathbb{T}$, và $e_n$ là hàm $\theta \mapsto e^{in\theta}$. Phần 2 là khẳng định.
- $G = \mathbb{Z}/N\mathbb{Z}$. Ở đây $\hat G$ là $\mathbb{Z}/N\mathbb{Z}$, và $e_j$ là hàm $k \mapsto e^{2\pi i jk/N}$. Phần 4 là khẳng định.

Bây giờ giả sử khẳng định đúng cho $G$ và $H$. Theo @prop:pont-dual-product, dùng hai lần, đối ngẫu của $\widehat{G \times H} \cong \hat G \times \hat H$ là $\hat{\hat G} \times \hat{\hat H}$. Cặp $(e_x, e_y)$ tương ứng với $e_{(x, y)}$, vì $(\chi \otimes \psi)(x, y) = \chi(x) \psi(y)$. Vậy khẳng định đúng cho $G \times H$. Một nhóm abel hữu hạn là một tích của các nhóm cyclic, và @eq:pont-elementary suy ra bằng quy nạp.
:::

Với $G$ tổng quát chúng tôi phát biểu định lý không chứng minh. Pontryagin đã chứng minh nó cho các nhóm compact và cho các nhóm rời rạc với một cơ sở đếm được [@pontryagin1934], và van Kampen mở rộng nó cho các nhóm LCA [@vankampen1935]. Sách của Weil có một chứng minh bằng tích phân [@weil1940]. Một chứng minh cổ điển dùng định lý cấu trúc: mọi nhóm LCA có một nhóm con mở đẳng cấu với $\mathbb{R}^n \times K$ với $K$ compact.

Tính đối ngẫu biến @thm:pont-compact-discrete thành một tương đương: nếu $\hat G$ rời rạc, thì $G \cong \hat{\hat G}$ là compact, và nếu $\hat G$ là compact, thì $G$ rời rạc. Nó cũng giải thích dấu trong công thức nghịch đảo. Nếu $f$ và $\hat f$ khả tích, thì
$$ \hat{\hat f}(e_x) = \int_{\hat G} \hat f(\chi) \, \overline{\chi(x)} \, d\chi = f(-x) $$ {#eq:pont-twice}
với hầu hết mọi $x$.

## Nhóm con và nhóm thương

Cho $H$ là một nhóm con đóng của $G$, và cho $\pi \colon G \to G/H$ là phép chiếu. Nhóm thương $G/H$ là một nhóm LCA: nó là Hausdorff vì $H$ đóng, và ánh xạ mở $\pi$ đưa các lân cận compact đến các lân cận compact. Linh hóa tử của $H$ là
$$ H^\perp = \{ \chi \in \hat G : \chi(x) = 1 \text{ với mọi } x \in H \} , $$ {#eq:pont-annihilator}
một nhóm con đóng của $\hat G$.

::: proposition prop:pont-subgroups (Nhóm con và nhóm thương) {lean="none: Mathlib has no annihilators of closed subgroups in the Pontryagin dual"}
Cho $H$ là một nhóm con đóng của nhóm LCA $G$.

1. Ánh xạ $\omega \mapsto \omega \circ \pi$ là một đẳng cấu nhóm tôpô $\widehat{G/H} \cong H^\perp$.
2. Các điểm của $G$ mà tại đó mọi $\chi \in H^\perp$ bằng $1$ là các điểm của $H$, nên $(H^\perp)^\perp = H$ khi ta đồng nhất $\hat{\hat G}$ với $G$. Phép hạn chế các đặc trưng xuống $H$ cho một đẳng cấu $\hat G / H^\perp \cong \hat H$.
:::

::: proof
1. Một đặc trưng của $G$ bằng $1$ trên $H$ phân tích được qua $\pi$, và nhân tử này liên tục theo tôpô thương. Vậy ánh xạ là một đồng cấu song ánh. Với $K \subseteq G$ compact, $\omega \circ \pi \in W(K, \varepsilon)$ nghĩa là $\omega \in W(\pi(K), \varepsilon)$. Vậy hai tôpô trùng nhau nếu mỗi tập compact $C \subseteq G/H$ là $\pi(K)$ với một tập compact $K$. Hữu hạn tịnh tiến của ảnh của một lân cận compact $L$ của $0$ phủ $C$, chẳng hạn các tịnh tiến bởi $\pi(x_1), \dots, \pi(x_r)$. Khi đó $K = \pi^{-1}(C) \cap \bigcup_i (x_i + L)$ là compact với $\pi(K) = C$.
2. Phần này dùng @thm:pont-duality cho $G$, $G/H$ và $\hat G / H^\perp$, nên ở đây nó chỉ được chứng minh trong phạm vi mà định lý đó được chứng minh. Cho $x \notin H$. Khi đó $\pi(x) \ne 0$, và theo tính đối ngẫu cho $G/H$ có một đặc trưng $\omega$ với $\omega(\pi(x)) \ne 1$. Vậy $\omega \circ \pi \in H^\perp$ không bằng $1$ tại $x$, và khẳng định thứ nhất đúng. Bây giờ áp dụng phần 1 cho nhóm con $H^\perp$ của $\hat G$. Đối ngẫu của $\hat G / H^\perp$ là linh hóa tử $(H^\perp)^\perp = H$, trong đó $x \in H$ là đặc trưng $\chi H^\perp \mapsto \chi(x)$. Lấy đối ngẫu một lần nữa, từ tính đối ngẫu cho $\hat G / H^\perp$ ta được rằng nhóm này là $\hat H$, và $\chi H^\perp$ tương ứng với hạn chế của $\chi$ xuống $H$.
:::

@fig:pont-subgroups cho thấy một trường hợp hữu hạn, ở đó cả hai phần đều được chứng minh.

::: figure fig:pont-subgroups {fig=n8-pont-subgroups width=0.9}
Bên trái: $G = \mathbb{Z}/12\mathbb{Z}$ trên một đường tròn và nhóm con $H = \{0, 3, 6, 9\}$ (tô đặc). Bên phải: đối ngẫu $\hat G = \mathbb{Z}/12\mathbb{Z}$ và linh hóa tử $H^\perp = \{0, 4, 8\}$ (tô đặc). Mỗi đa giác nối các điểm của một lớp kề, nên $G/H$ có $3$ phần tử như $H^\perp$, và $\hat G/H^\perp$ có $4$ phần tử như $H$.
:::

::: example ex:pont-subgroups (Các dàn)
Cho $G = \mathbb{R}^n$ và cho $L$ là một dàn. Đặc trưng $e^{2\pi i x \cdot \xi}$ bằng $1$ trên $L$ khi và chỉ khi $\xi$ thuộc dàn đối ngẫu $L^*$ (@def:psum-lattice-dual), nên $L^\perp = L^*$. Đối ngẫu của hình xuyến $\mathbb{R}^n / L$ là $L^*$, và đối ngẫu của $L$ là $\mathbb{R}^n / L^*$. Trong công thức tổng Poisson (@thm:psum-lattice) tổng của $f$ trên $L$ là tổng của $\hat f$ trên $L^\perp$, sai khác thừa số của các độ đo.
:::

::: check chk:pont-duality
1. Các $e_x$ và luật nhóm trên các đặc trưng $e_x$ là gì khi $G = \mathbb{T}$?
2. Cho $G = \mathbb{Z}$ và $H = 5\mathbb{Z}$. Tìm $H^\perp \subseteq \mathbb{T}$ và $\hat G / H^\perp$.
3. Có một nhóm LCA $G$ với $\hat G \cong \mathbb{Q}$, trong đó $\mathbb{Q}$ có tôpô rời rạc, hay không, và nó có compact không?
:::
