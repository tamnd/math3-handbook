---
title: Nhóm tôpô và không gian quỹ đạo
source: content/G1-topology/03-subspaces-products-quotients/05-spq-groups.md
source_hash: "761708cd"
translator: agent
reviewed_by: ""
---

Nhiều không gian mang một phép toán nhóm, và phép toán đó liên tục. Đường thẳng cộng các số, đường tròn các số phức có môđun $1$ nhân chúng, và các ma trận $n \times n$ khả nghịch nhân với nhau. Tích cho phép ta nói tính liên tục của phép toán nghĩa là gì.

::: definition def:spq-topological-group (Nhóm tôpô)
Một **nhóm tôpô** là một nhóm $G$ với một tôpô sao cho phép nhân $G \times G \to G$, $(g, h) \mapsto g h$, liên tục đối với tôpô tích, và phép lấy nghịch đảo $G \to G$, $g \mapsto g^{-1}$, liên tục.
:::

::: lean def:spq-topological-group
:::

Các ví dụ là $(\mathbb{R}^n, +)$, các số thực khác không với phép nhân, đường tròn $S^1 = \{ z \in \mathbb{C} : |z| = 1 \}$ với phép nhân, và nhóm $GL_n(\mathbb{R})$ các ma trận khả nghịch như một không gian con của $\mathbb{R}^{n^2}$. Trong $GL_n(\mathbb{R})$, các phần tử của một tích là các đa thức theo các phần tử của các nhân tử, và các phần tử của ma trận nghịch đảo là thương của các đa thức cho định thức, vốn khác không. Mỗi nhóm là một nhóm tôpô với tôpô rời rạc. Một nhóm con của một nhóm tôpô, với tôpô con, lại là một nhóm tôpô, theo @thm:spq-subspace-universal.

Với $g \in G$, phép tịnh tiến trái $x \mapsto g x$ là liên tục, vì nó là hợp của $x \mapsto (g, x)$ và phép nhân. Nghịch đảo của nó là phép tịnh tiến bởi $g^{-1}$, nên nó là một phép đồng phôi của $G$. Nó gửi phần tử đơn vị $e$ vào $g$. Vậy một nhóm tôpô trông giống nhau gần mỗi điểm: các lân cận của $g$ là các tập $g N$ với $N$ là một lân cận của $e$.

Một nhóm $G$ tác động lên một không gian $X$ bằng các phép đồng phôi khi mỗi $g \in G$ cho một phép đồng phôi $x \mapsto g \cdot x$ của $X$, với $e \cdot x = x$ và $(g h) \cdot x = g \cdot (h \cdot x)$. Các quỹ đạo $G \cdot x = \{ g \cdot x : g \in G \}$ là các lớp của quan hệ $x \sim g \cdot x$.

::: definition def:spq-orbit-space (Không gian quỹ đạo)
Cho một nhóm $G$ tác động lên một không gian $X$ bằng các phép đồng phôi. **Không gian quỹ đạo** $X/G$ là tập các quỹ đạo với tôpô thương.
:::

::: lean def:spq-orbit-space
:::

Ánh xạ thương của một không gian quỹ đạo có một tính chất mà các ánh xạ thương nói chung không có.

::: proposition prop:spq-orbit-open (Ánh xạ quỹ đạo là ánh xạ mở)
Cho $G$ tác động lên $X$ bằng các phép đồng phôi. Ánh xạ thương $q \colon X \to X/G$ là ánh xạ mở.
:::

::: proof
Cho $U$ mở trong $X$. Hợp của các quỹ đạo giao $U$ là $q^{-1}(q(U)) = \bigcup_{g \in G} g \cdot U$, một hợp của các tập mở, vì mỗi $x \mapsto g \cdot x$ là một phép đồng phôi. Vậy $q(U)$ mở trong $X/G$.
:::

::: lean prop:spq-orbit-open
:::

Ví dụ đầu tiên lại là đường tròn. Nhóm $\mathbb{Z}$ tác động lên $\mathbb{R}$ bằng các phép tịnh tiến $x \mapsto x + n$, và không gian quỹ đạo là $\mathbb{R}/\mathbb{Z}$.

::: example ex:spq-r-mod-z (Đường tròn như R/Z)
Ánh xạ $e(t) = (\cos 2\pi t, \sin 2\pi t)$ từ $\mathbb{R}$ lên $S^1$ là liên tục, và $e(t) = e(t')$ đúng khi $t - t' \in \mathbb{Z}$. Nó là ánh xạ mở: nó gửi mỗi khoảng mở có độ dài nhỏ hơn $1$ lên một cung mở, và mỗi tập mở của $\mathbb{R}$ là một hợp của những khoảng như thế. Vậy $e$ là một ánh xạ thương theo @prop:spq-closed-surjection, và $\mathbb{R}/\mathbb{Z} \cong S^1$ theo @thm:spq-quotient-universal. Nhóm $\mathbb{Z}^2$ tác động lên $\mathbb{R}^2$ bằng các phép tịnh tiến, và tương tự $\mathbb{R}^2/\mathbb{Z}^2 \cong S^1 \times S^1$, mặt xuyến.
:::

Các không gian xạ ảnh đến từ nhóm $\{ 1, -1 \}$, tác động lên mặt cầu $S^n \subseteq \mathbb{R}^{n+1}$ bằng $x \mapsto -x$. Không gian quỹ đạo $\mathbb{R}P^n = S^n/\{ \pm 1 \}$ là không gian xạ ảnh thực chiều $n$. Mỗi quỹ đạo $\{ x, -x \}$ là cặp điểm nơi một đường thẳng qua gốc tọa độ cắt mặt cầu, nên $\mathbb{R}P^n$ là không gian các đường thẳng qua gốc tọa độ của $\mathbb{R}^{n+1}$. Với $n = 1$, ánh xạ $z \mapsto z^2$ trên các số phức có môđun $1$ dán đúng $z$ với $-z$, và nó cho $\mathbb{R}P^1 \cong S^1$. Với $n = 2$, ta được mặt phẳng xạ ảnh của @fig:spq-gluing-words, theo @exr:spq-projective-plane.

Một nhóm con $H$ của một nhóm tôpô $G$ tác động lên $G$ bằng $h \cdot x = x h^{-1}$, một phép tịnh tiến phải. Các quỹ đạo là các lớp kề $x H$, và không gian quỹ đạo là không gian các lớp kề $G/H$. Ánh xạ thương của nó là ánh xạ mở theo @prop:spq-orbit-open. Không gian $G/H$ có thể nghèo nàn: $\mathbb{R}/\mathbb{Q}$ có tôpô thô (@exr:spq-r-mod-q). Khi $H$ đóng, hai điểm của $G/H$ có những lân cận rời nhau (@exr:spq-closed-subgroup).

::: check chk:spq-groups
1. Chứng tỏ rằng $(\mathbb{Z}, +)$ với tôpô đối hữu hạn không là một nhóm tôpô. Dùng ánh xạ $(m, n) \mapsto m + n$ và tập mở $\mathbb{Z} \setminus \{ 0 \}$.
2. Nhóm $\{ 1, -1 \}$ tác động lên $\mathbb{R}$ bằng $x \mapsto -x$. Chứng tỏ rằng $\mathbb{R}/\{ \pm 1 \}$ đồng phôi với $[0, \infty)$.
3. Cho $G$ là một nhóm tôpô và $U$ mở trong $G$. Chứng tỏ rằng $U A = \{ u a : u \in U, a \in A \}$ mở với mỗi $A \subseteq G$.
:::
