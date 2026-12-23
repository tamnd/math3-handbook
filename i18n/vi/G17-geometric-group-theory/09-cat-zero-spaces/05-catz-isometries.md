---
title: "Các phép đẳng cự"
source: content/G17-geometric-group-theory/09-cat-zero-spaces/05-catz-isometries.md
source_hash: "512967b7"
translator: agent
reviewed_by: ""
---

Một phép tịnh tiến của mặt phẳng dời mọi điểm đi những khoảng bằng nhau. Một phép quay có một điểm bất động, và các điểm khác càng ở xa điểm này thì bị dời càng xa. Hàm $x \mapsto d(x, gx)$ phân biệt các trường hợp này.

::: definition def:catz-translation-length (Độ dài tịnh tiến)
Cho $g$ là một phép đẳng cự của một không gian mêtric $X$. **Độ dài tịnh tiến** của nó là $\ell(g) = \inf_{x \in X} d(x, gx)$, và $\operatorname{Min}(g)$ là tập mọi $x$ với $d(x, gx) = \ell(g)$.
:::

Nếu $h$ là một phép đẳng cự khác, thì $d(hx, hgh^{-1}hx) = d(x, gx)$. Vậy
$$ \ell(hgh^{-1}) = \ell(g) , \qquad \operatorname{Min}(hgh^{-1}) = h \operatorname{Min}(g) . $$ {#eq:catz-conjugate}
Nếu $h$ giao hoán với $g$, thì $h$ biến $\operatorname{Min}(g)$ thành chính nó. Trong một không gian CAT(0), $g$ biến các đường trắc địa thành các đường trắc địa. Vậy theo @eq:catz-convex, hàm $x \mapsto d(x, gx)$ là lồi trên mỗi đường trắc địa. Do đó $\operatorname{Min}(g)$ là đóng và lồi.

::: definition def:catz-semisimple (Phép đẳng cự nửa đơn)
Một phép đẳng cự $g$ là một **phép đẳng cự nửa đơn** nếu $\operatorname{Min}(g) \neq \emptyset$. Nó là elliptic nếu nó có một điểm bất động, và là hyperbolic nếu nó nửa đơn với $\ell(g) > 0$.
:::

::: example ex:catz-isometries (Ba phép đẳng cự)
1. Phép đối xứng trượt $g(x, y) = (x + 1, -y)$ của mặt phẳng có $d(p, gp) = \sqrt{1 + 4y^2}$ với $p = (x, y)$. Vậy $\ell(g) = 1$, và $\operatorname{Min}(g)$ là đường thẳng $y = 0$ (@fig:catz-axis).
2. Cho $g(z) = 2z$ trên $\mathbb{H}^2$. Theo @eq:qiso-half-plane, $\cosh d(z, 2z) = 1 + \frac{|z|^2}{4 (\operatorname{Im} z)^2}$. Giá trị này nhỏ nhất trên trục ảo, và ở đó nó là $\frac54 = \cosh \log 2$. Vậy $\ell(g) = \log 2 = 0.693$.
3. Với $g(z) = z + 1$ trên $\mathbb{H}^2$, ta có $\cosh d(z, z + 1) = 1 + \frac{1}{2(\operatorname{Im} z)^2}$. Vậy $\ell(g) = 0$, nhưng $g$ không có điểm bất động và không nửa đơn.
:::

::: figure fig:catz-axis {fig=g17-catz-axis width=1.0}
(a) Một phép đối xứng trượt với $\ell(g) = 1$. Điểm $x$ bị dời một khoảng $1.887$. Đường đi từ trung điểm $m$ của $[x, gx]$ qua $gx$ đến $gm$ có một chỗ gãy, nên $m$ bị dời ít hơn. (b) Ánh xạ $z \mapsto 2z$ của $\mathbb{H}^2$ dời $i$ một khoảng $0.693$ dọc theo trục và dời $1 + i$ một khoảng $0.962$.
:::

Một đường trắc địa hai phía mà $g$ dời dọc theo chính nó một khoảng dương, $g c(t) = c(t + a)$, là một trục của $g$.

::: proposition prop:catz-axis (Các trục)
Cho $g$ là một phép đẳng cự của một không gian CAT(0) $X$.

1. Nếu $g$ là hyperbolic, thì mỗi điểm của $\operatorname{Min}(g)$ nằm trên một đường trắc địa hai phía $c$ sao cho $g c(t) = c(t + \ell(g))$ với mọi $t$.
2. Nếu có $a > 0$ và một đường trắc địa hai phía $c$ thỏa mãn $g c(t) = c(t + a)$ với mọi $t$, thì $g$ là hyperbolic, $\ell(g) = a$, và $c$ nằm trong $\operatorname{Min}(g)$.
3. Nếu $g$ là nửa đơn, thì $g^n$ là nửa đơn và $\ell(g^n) = |n|\,\ell(g)$ với mỗi $n \in \mathbb{Z}$.
:::

::: proof
1. Cho $x \in \operatorname{Min}(g)$ và $\ell = \ell(g)$. Các đường trắc địa $g^n[x, gx]$ với $n \in \mathbb{Z}$ ghép lại với nhau thành một đường đi $c \colon \mathbb{R} \to X$ với $c(0) = x$ và $gc(t) = c(t + \ell)$. Cho $m = c(\frac{\ell}{2})$ là trung điểm của $[x, gx]$. Đoạn của $c$ từ $m$ qua $gx$ đến $gm$ gồm hai đường trắc địa có độ dài $\frac{\ell}{2}$. Vì $d(m, gm) \geq \ell$, bất đẳng thức tam giác ở đây là một đẳng thức, và đoạn này của $c$ là một đường trắc địa. Vậy $c$ bảo toàn khoảng cách ở gần tham số $\ell$, và nhờ các lũy thừa của $g$, cũng ở gần mọi bội của $\ell$. Giữa các bội này, $c$ là một đường trắc địa theo định nghĩa của nó. Vậy $c$ là một đường trắc địa địa phương, và theo @prop:catz-geodesics nó là một đường trắc địa hai phía.
2. Cho $y \in X$ và $n \geq 1$. Khi đó
$$ n\, d(y, gy) \geq d(y, g^n y) \geq d(c(0), g^n c(0)) - 2d(y, c(0)) = na - 2d(y, c(0)) . $$
Chia cho $n$ rồi cho $n \to \infty$. Vậy $d(y, gy) \geq a$, với dấu bằng trên $c$.
3. Nếu $g$ có một điểm bất động, thì $g^n$ cũng có điểm bất động đó. Bây giờ cho $g$ là hyperbolic, với đường $c$ của phần 1. Với $n > 0$, ta có $g^n c(t) = c(t + n\ell)$, và phần 2 áp dụng được cho $g^n$. Với $n < 0$, dùng đường $t \mapsto c(-t)$. Trường hợp $n = 0$ là tầm thường.
:::

::: lemma lem:catz-invariant (Các tập con bất biến)
Cho $g$ là một phép đẳng cự của một không gian CAT(0) $X$, và cho $C \subseteq X$ là một tập lồi, đầy đủ và khác rỗng với $gC = C$. Thu hẹp của $g$ trên $C$ có độ dài tịnh tiến $\ell(g)$. Nếu $g$ là nửa đơn, thì thu hẹp này cũng vậy.
:::

::: proof
Cho $\pi$ là phép chiếu lên $C$. Điểm của $gC = C$ gần $gx$ nhất là $g\pi(x)$, nên $\pi(gx) = g\pi(x)$. Theo @prop:catz-projection, $d(\pi(x), g\pi(x)) \leq d(x, gx)$. Vậy cận dưới đúng trên $C$ không lớn hơn $\ell(g)$, và $\pi$ biến $\operatorname{Min}(g)$ thành $\operatorname{Min}(g) \cap C$.
:::

::: proposition prop:catz-geometric (Các phần tử trong một tác động hình học)
Cho một nhóm $G$ tác động một cách hình học lên một không gian CAT(0) $X$. Khi đó mỗi $g \in G$ là nửa đơn. Nó có một điểm bất động khi và chỉ khi cấp của nó hữu hạn. Vậy $\ell(g) > 0$ với mỗi phần tử $g$ có cấp vô hạn.
:::

::: proof
Cho $X = \bigcup_{h \in G} hK$ với một tập compact $K$. Chọn $x_n$ với $d(x_n, gx_n) \to \ell(g)$ và $h_n \in G$ với $y_n = h_n^{-1}x_n \in K$. Với $g_n = h_n^{-1}gh_n$, ta có $d(y_n, g_n y_n) = d(x_n, gx_n)$. Vậy có một hình cầu $B$ chứa mọi $y_n$ và mọi $g_n y_n$, và chỉ có hữu hạn phần tử của $G$ xuất hiện trong các $g_n$. Ta chuyển sang một dãy con mà trên đó $g_n = g'$ không đổi và $y_n$ hội tụ đến một điểm $y \in K$. Khi đó $d(y, g'y) = \ell(g) = \ell(g')$ theo @eq:catz-conjugate, nên $g'$ là nửa đơn. Vì $g$ liên hợp với $g'$, nó cũng nửa đơn.

Nếu cấp của $g$ hữu hạn, thì $g$ có một điểm bất động theo @thm:catz-fixed-point, vì $X$ là đầy đủ (@lem:catz-proper). Ngược lại, giả sử $gx = x$. Mọi lũy thừa $g^n$ đều cố định $x$. Chúng chỉ gồm hữu hạn phần tử, vì tác động là hình học. Vậy cấp của $g$ hữu hạn.
:::

::: check chk:catz-isometries
1. Tìm $\ell(g)$ và $\operatorname{Min}(g)$ cho phép quay của mặt phẳng một góc $90$ độ quanh $0$, và cho phép xoắn vít $g(x, y, z) = (-y, x, z + 1)$ của $E^3$.
2. Cho $g(z, t) = (z + 1, t + 1)$ trên $\mathbb{H}^2 \times \mathbb{R}$. Phép đẳng cự $g$ có nửa đơn không?
:::
