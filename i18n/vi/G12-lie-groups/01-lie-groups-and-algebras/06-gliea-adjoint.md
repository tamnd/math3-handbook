---
title: "Biểu diễn phụ hợp"
source: content/G12-lie-groups/01-lie-groups-and-algebras/06-gliea-adjoint.md
source_hash: "d68484fd"
translator: agent
reviewed_by: ""
---

A9 có ánh xạ $\operatorname{ad} X = [X, \cdot\,]$ của một đại số Lie (@prop:lalg-adjoint). Điều mới ở đây là ánh xạ của nhóm mà nó thuộc về. Ánh xạ này biến một câu hỏi về các tích trong $G$ thành đại số tuyến tính trên $\mathfrak{g}$.

Với $g \in G$, cho $C_g(h) = ghg^{-1}$. Đó là một tự đẳng cấu của $G$, và nó giữ cố định $e$.

::: definition def:gliea-adjoint (Biểu diễn phụ hợp của nhóm Lie) {lean="none: Mathlib có đại số Lie của một nhóm Lie, nhưng không có biểu diễn phụ hợp"}
**Biểu diễn phụ hợp của nhóm Lie** $G$ là ánh xạ $\operatorname{Ad} \colon G \to GL(\mathfrak{g})$ với $\operatorname{Ad}(g) = d(C_g)_e$.
:::

Với một nhóm ma trận, $C_g$ là thu hẹp của một ánh xạ tuyến tính, nên $\operatorname{Ad}(g)X = gXg^{-1}$.

::: example ex:gliea-ad-so3 (Các phép quay)
Cho $R \in SO(3)$ và $\mathbf{w} \in \mathbb{R}^3$. Với mỗi $\mathbf{v}$, $R\hat{\mathbf{w}}R^{-1}\mathbf{v} = R(\mathbf{w} \times R^{-1}\mathbf{v}) = (R\mathbf{w}) \times \mathbf{v}$, vì $R$ bảo toàn tích có hướng. Vậy $\operatorname{Ad}(R)\hat{\mathbf{w}} = (R\mathbf{w})^\wedge$. Trên $\mathfrak{so}(3) = \mathbb{R}^3$, $\operatorname{Ad}(R)$ là chính $R$. Nếu $\hat{\mathbf{w}}$ sinh ra các phép xoay quanh một trục thì $\operatorname{Ad}(R)\hat{\mathbf{w}}$ sinh ra các phép xoay quanh trục đã bị xoay (@fig:gliea-adjoint).
:::

::: figure fig:gliea-adjoint {fig=g12-gliea-adjoint width=1.0}
Biểu diễn phụ hợp của $SO(3)$. (a) Vectơ $\mathbf{w}$ và một đường tròn mà trên đó các phép xoay quanh $\mathbf{w}$ di chuyển các điểm. (b) Cũng hình đó sau phép quay $R$ góc $70^\circ$ quanh trục thẳng đứng. Vectơ là $R\mathbf{w}$, và các phép xoay quanh nó là $R \, e^{t\hat{\mathbf{w}}} R^{-1}$.
:::

::: theorem thm:gliea-ad (Đạo hàm của Ad là ad) {lean="none: Mathlib không có biểu diễn phụ hợp của một nhóm Lie"}
Cho $G$ là một nhóm Lie.

1. $\operatorname{Ad} \colon G \to GL(\mathfrak{g})$ là một đồng cấu giữa các nhóm Lie, và mỗi $\operatorname{Ad}(g)$ là một tự đẳng cấu của đại số Lie $\mathfrak{g}$.
2. Vi phân của $\operatorname{Ad}$ tại $e$ là $\operatorname{ad}$. Điều này nghĩa là với $X, Y \in \mathfrak{g}$
$$ \frac{d}{dt}\Big|_{t=0} \operatorname{Ad}(\exp tX) \, Y = [X, Y] . $$ {#eq:gliea-ad}
3. Với $g \in G$ và $X \in \mathfrak{g}$,
$$ \operatorname{Ad}(\exp X) = e^{\operatorname{ad} X} , \qquad g \, (\exp X) \, g^{-1} = \exp(\operatorname{Ad}(g)X) . $$ {#eq:gliea-ad-exp}
:::

::: proof
1. Vì $C_{gh} = C_gC_h$, quy tắc dây chuyền cho $\operatorname{Ad}(gh) = \operatorname{Ad}(g)\operatorname{Ad}(h)$. Ánh xạ $c(g, h) = ghg^{-1}$ trơn trên $G \times G$. Theo @prop:tgt-global-differential, vi phân toàn cục của nó trơn. Tại vectơ $(0, X)$ trên $(g, e)$, nó có giá trị $\operatorname{Ad}(g)X$. Vậy $\operatorname{Ad}(g)X$ phụ thuộc trơn vào $g$. Theo @thm:lgp-homomorphism, áp dụng cho $C_g$, $\operatorname{Ad}(g)$ bảo toàn các móc.
2. Theo @thm:lgp-exponential, dòng của $X^L$ là $\theta_t(g) = g\exp(tX)$. Vậy $\theta_{-t}$ là phép tịnh tiến phải theo $\exp(-tX)$. Trường $Y^L$ có tại $\exp(tX)$ giá trị $d(L_{\exp tX})_eY$. Hợp thành của hai phép tịnh tiến là $h \mapsto \exp(tX) \, h \exp(-tX)$. Do đó
$$ d(\theta_{-t})\big( Y^L_{\exp tX} \big) = d(C_{\exp tX})_eY = \operatorname{Ad}(\exp tX)Y . $$
Theo @prop:vff-lie-derivative tại $p = e$, đạo hàm của vế trái tại $t = 0$ là $[X^L, Y^L](e) = [X, Y]$.
3. Áp dụng phần 1 của @thm:lgp-homomorphism cho các đồng cấu $\operatorname{Ad}$ và $C_g$. Ánh xạ mũ của $GL(\mathfrak{g})$ là chuỗi các ma trận.
:::

Với các ma trận, phần 2 là đạo hàm của $e^{tX}Ye^{-tX}$, tức là $XY - YX$. Cho $\mathfrak{z}(\mathfrak{g}) = \{ X : [X, Y] = 0 \text{ với mọi } Y \}$ là tâm của $\mathfrak{g}$.

::: corollary cor:gliea-center (Tâm và đại số Lie) {lean="none: chứng minh cần biểu diễn phụ hợp của một nhóm Lie, mà Mathlib không có"}
Cho $G$ là một nhóm Lie liên thông.

1. $\ker \operatorname{Ad} = Z(G)$. Vậy $Z(G)$ là một đa tạp con nhúng đóng và là một nhóm Lie, với đại số Lie $\mathfrak{z}(\mathfrak{g})$.
2. $G$ abel đúng khi $\mathfrak{g}$ abel.
:::

::: proof
Nếu $g \in Z(G)$ thì $C_g$ là ánh xạ đồng nhất, và $\operatorname{Ad}(g) = I$. Đảo lại, cho $\operatorname{Ad}(g) = I$. Khi đó $C_g$ và ánh xạ đồng nhất của $G$ là các đồng cấu có cùng vi phân tại $e$. Vì $G$ liên thông, chúng bằng nhau theo @thm:lgp-homomorphism, và $g \in Z(G)$. Phần còn lại của phần 1 là @prop:gliea-constant-rank cho $\operatorname{Ad}$, vì hạt nhân của $\operatorname{ad}$ là $\mathfrak{z}(\mathfrak{g})$.

Nếu $G$ abel thì $\mathfrak{z}(\mathfrak{g}) = \mathfrak{g}$ theo phần 1. Nếu $\mathfrak{g}$ abel thì $Z(G)$ có số chiều của $G$, nên nó là một nhóm con mở. Theo phần 2 của @prop:gliea-components, nó là $G$.
:::

::: pitfall pit:gliea-ad-not-connected
Nếu không có tính liên thông thì cả hai phần đều sai. Mỗi nhóm hữu hạn có đại số Lie $0$, một đại số abel, và khi đó $\ker \operatorname{Ad}$ là toàn bộ nhóm. Trong $O(2)$, hạt nhân của $\operatorname{Ad}$ là $SO(2)$, còn tâm là $\{I, -I\}$ (@exr:gliea-ker-ad).
:::

::: example ex:gliea-ad-affine (Các ánh xạ $ax + b$)
Viết $(x, y)$ cho $xv_1 + yv_2$, ma trận có hàng thứ nhất $(x, y)$ và hàng thứ hai $0$. Khi đó
$$ \begin{pmatrix} a & b \\ 0 & 1 \end{pmatrix} \begin{pmatrix} x & y \\ 0 & 0 \end{pmatrix} \begin{pmatrix} a^{-1} & -a^{-1}b \\ 0 & 1 \end{pmatrix} = \begin{pmatrix} x & ay - bx \\ 0 & 0 \end{pmatrix} . $$
Vậy $\operatorname{Ad}(a, b)(x, y) = (x, ay - bx)$. Hạt nhân của $\operatorname{Ad}$ là $\{e\}$, và tâm cũng vậy. Các trị riêng của $\operatorname{Ad}(a, b)$ là $1$ và $a$. Vậy $\operatorname{Ad}$ có các định thức khác $1$, và Chương 5 cho thấy điều này có nghĩa gì với các diện tích trong nhóm.
:::

::: check chk:gliea-adjoint
1. Suy ra $\operatorname{ad}(x, y)(x', y') = (0, xy' - yx')$ từ @ex:gliea-ad-affine.
2. Cho $X \in \mathfrak{g}$ và $g = \exp X$. Chứng minh rằng $\operatorname{Ad}(g)X = X$.
3. Nhóm $SU(2)$ tác động lên $\mathfrak{su}(2)$ bởi $\operatorname{Ad}$. Hạt nhân là gì?
:::
