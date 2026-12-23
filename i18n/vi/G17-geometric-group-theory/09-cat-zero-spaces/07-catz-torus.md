---
title: "Định lý xuyến phẳng"
source: content/G17-geometric-group-theory/09-cat-zero-spaces/07-catz-torus.md
source_hash: "ac4bf688"
translator: agent
reviewed_by: ""
---

Một phép đẳng cự có trục cho ta một đường thẳng. Ta chứng tỏ rằng $n$ phép đẳng cự giao hoán với nhau cho một không gian phẳng có số chiều $n$ (@fig:catz-torus). Trong mục này, $A$ là một nhóm đẳng cấu với $\mathbb{Z}^n$, với $n \geq 1$.

Ta chỉ cần một dạng yếu của tính chất thứ hai trong @def:qiso-geometric-action. Một tác động lên $X$ là riêng nếu mỗi $x \in X$ có một hình cầu $B = B(x, r)$ với $r > 0$ sao cho $gB \cap B \neq \emptyset$ chỉ với hữu hạn $g$. Một tác động hình học là riêng theo nghĩa này, và thu hẹp của nó trên một nhóm con cũng vậy.

::: theorem thm:catz-flat-torus (Định lý xuyến phẳng)
Cho $A \cong \mathbb{Z}^n$ tác động riêng bằng các phép đẳng cự nửa đơn lên một không gian CAT(0) đầy đủ $X$, và đặt $M = \bigcap_{a \in A} \operatorname{Min}(a)$.

1. Tập $M$ khác rỗng và đẳng cự với $Y \times E^n$, trong đó $Y$ là một không gian CAT(0) đầy đủ.
2. Mỗi $a \in A$ tác động lên $M$ bởi $a(y, w) = (y, w + \tau(a))$, trong đó $\tau \colon A \to \mathbb{R}^n$ là một đồng cấu đơn ánh.
3. Ảnh $\tau(A)$ là một dàn, tức là $\tau(A) = \mathbb{Z}v_1 + \dots + \mathbb{Z}v_n$ với một cơ sở $v_1, \dots, v_n$ của $\mathbb{R}^n$. Vậy thương của mỗi $\{y\} \times E^n$ theo $A$ là một xuyến $n$ chiều.
:::

::: figure fig:catz-torus {fig=g17-catz-torus width=1.0}
(a) Một phần của cây $T$ của nhóm tự do trên $a, b$, với trục của $a$ và trục của $b$. (b) Một phần của $T \times \mathbb{R}$. Hai mặt phẳng nằm trên hai trục đó cắt nhau theo đường thẳng nằm trên đỉnh $1$. (c) Trên mặt phẳng nằm trên trục của $a$, nhóm $\langle a \rangle \times \mathbb{Z}$ tác động như dàn $\mathbb{Z}^2$.
:::

::: proof
Cho $a_1, \dots, a_n$ là một cơ sở của $A$. Ta dựng các tập $M_0 = X \supseteq M_1 \supseteq \dots \supseteq M_n$, mỗi lần dùng thêm một phần tử sinh.

*Khẳng định.* Tập $M_k = \operatorname{Min}(a_1) \cap \dots \cap \operatorname{Min}(a_k)$ khác rỗng, đóng và lồi, và $aM_k = M_k$ với mọi $a \in A$. Có một không gian CAT(0) đầy đủ $Y_k$, một số $m \leq k$ và một phép đẳng cự $M_k \cong Y_k \times E^m$ sao cho mỗi $a \in A$ tác động bởi
$$ a(y, w) = (a'(y), w + \tau(a)) , $$ {#eq:catz-split}
với một phép đẳng cự $a'$ của $Y_k$ và $\tau(a) \in \mathbb{R}^m$. Với $a = a_1, \dots, a_k$, ta có $a' = \mathrm{id}$.

Với $k = 0$, lấy $Y_0 = X$ và $m = 0$. Giả sử khẳng định đúng với một $k < n$, và đặt $b = a_{k+1}$. Theo @lem:catz-invariant, $b$ là nửa đơn trên $M_k$, với cùng độ dài tịnh tiến. Theo @eq:catz-split, ta có
$$ d((y, w), b(y, w))^2 = d(y, b'(y))^2 + |\tau(b)|^2 . $$
Vậy $b'$ là một phép đẳng cự nửa đơn của $Y_k$, và $M_{k+1} = \operatorname{Min}(b) \cap M_k = \operatorname{Min}(b') \times E^m$. Các phép đẳng cự $a'$ giao hoán với nhau, vì $A$ là abel. Vậy chúng biến $\operatorname{Min}(b')$ thành chính nó.

Nếu $b'$ có một điểm bất động, đặt $Y_{k+1} = \operatorname{Min}(b')$ và không đổi $m$. Trên tập này, $b'$ là ánh xạ đồng nhất. Nếu $b'$ là hyperbolic, thì @cor:catz-min cho $\operatorname{Min}(b') = Y_{k+1} \times \mathbb{R}$. Ở đó mỗi $a'$ tác động như một phép đẳng cự của $Y_{k+1}$ và một phép tịnh tiến của $\mathbb{R}$, còn $b'$ chỉ là một phép tịnh tiến của $\mathbb{R}$. Vậy $M_{k+1} = Y_{k+1} \times E^{m+1}$, và @eq:catz-split lại đúng. Trong cả hai trường hợp, $a_1, \dots, a_k$ vẫn cố định mỗi điểm của $Y_{k+1}$. Khẳng định được chứng minh.

*Dàn.* Bây giờ $M_n \cong Y \times E^m$ với $m \leq n$, và $a(y, w) = (y, w + \tau(a))$ với mọi $a \in A$, trong đó $\tau \colon A \to \mathbb{R}^m$ là một đồng cấu. Lấy một điểm $x = (y, 0)$ và một số $r$ cho điểm đó như trong định nghĩa của tác động riêng. Nếu $|\tau(a)| \leq r$, thì $ax \in aB \cap B$. Vậy chỉ có hữu hạn $a \in A$ thỏa mãn $|\tau(a)| \leq r$. Nói riêng, hạt nhân của $\tau$ là hữu hạn. Vì $A$ không xoắn, $\tau$ là đơn ánh. Một hình cầu bán kính $\frac r2$ chỉ chứa hữu hạn vectơ của $L = \tau(A)$, vì hiệu của hai vectơ như vậy có độ dài không quá $r$. Vậy mỗi tập bị chặn chỉ chứa hữu hạn vectơ như vậy.

Chọn các vectơ độc lập tuyến tính $v_1, \dots, v_k \in L$ với $k$ lớn nhất có thể, và đặt $L' = \mathbb{Z}v_1 + \dots + \mathbb{Z}v_k$. Mỗi lớp của $L$ modulo $L'$ chứa một vectơ $\sum t_i v_i$ với $0 \leq t_i < 1$, nên $L/L'$ là hữu hạn. Do đó $L \cong \mathbb{Z}^n$ và $L' \cong \mathbb{Z}^k$ có cùng hạng (@thm:fab-structure), và $n = k \leq m \leq n$. Vậy $m = n$, và $L$ sinh ra $\mathbb{R}^n$. Khi đó một cơ sở của nhóm $L$ là một cơ sở của $\mathbb{R}^n$.

*Tập $M$.* Ta có $M \subseteq M_n$. Ngược lại, mỗi $a \neq 1$ dời các điểm của $M_n$ dọc theo các đường thẳng một khoảng $|\tau(a)| > 0$. Theo phần 2 của @prop:catz-axis, $M_n \subseteq \operatorname{Min}(a)$. Vậy $M_n = M$.
:::

Đây là **định lý xuyến phẳng**. Gromoll và Wolf, và độc lập với họ là Lawson và Yau, đã chứng minh định lý này cho các đa tạp với $K \leq 0$. Hai trong số các giả thiết là cần thiết vì những lý do sau:

- *Nửa đơn.* Nhóm $\mathbb{Z}$ tác động riêng lên $\mathbb{H}^2$ bởi $z \mapsto z + n$, nhưng nó không biến đường thẳng nào thành chính nó.
- *Riêng.* Nhóm $\mathbb{Z}^2$ tác động lên $E^1$ bởi $x \mapsto x + k + l\sqrt2$. Mỗi phần tử là nửa đơn, nhưng $E^1$ không chứa mặt phẳng nào.

Chứng minh dùng tính đầy đủ của $X$ cho các phép chiếu lên các tập $M_k$.

::: corollary cor:catz-flat-planes (Các không gian phẳng trong một tác động hình học)
Cho nhóm $G$ tác động một cách hình học lên một không gian CAT(0) $X$. Nếu $G$ có một nhóm con $A \cong \mathbb{Z}^n$, thì $X$ chứa một tập con đẳng cự với $E^n$ mà trên đó $A$ tác động với thương compact.
:::

::: proof
Không gian $X$ là đầy đủ theo @lem:catz-proper, mỗi $a \in A$ là nửa đơn theo @prop:catz-geometric, và tác động của $A$ là riêng. Áp dụng @thm:catz-flat-torus.
:::

::: example ex:catz-screw (Một phép xoắn vít)
Cho $G \cong \mathbb{Z}^2 \rtimes \mathbb{Z}$ là nhóm các phép dời hình của $E^3$ sinh bởi các phép tịnh tiến $a$ và $b$ một khoảng $1$ dọc theo trục $x$ và trục $y$, và bởi $t(x, y, z) = (-y, x, z + 1)$. Nhóm này tác động một cách hình học, nhưng không như một dàn: tập $\operatorname{Min}(t)$ chỉ là trục $z$. Lũy thừa $t^4$ là một phép tịnh tiến, và nhóm con $\langle a, b, t^4 \rangle \cong \mathbb{Z}^3$ có chỉ số $4$ tác động lên $E^3$ như một dàn.
:::

::: example ex:catz-tree-line (Tích của một nhóm tự do và $\mathbb{Z}$)
Cho $F$ là nhóm tự do trên $a, b$ và $T$ là cây cho bởi đồ thị Cayley của nó. Nhóm $F \times \mathbb{Z}$ tác động một cách hình học lên $T \times \mathbb{R}$. Với $w \in F$ và $w \neq 1$, nhóm $\langle w \rangle \times \mathbb{Z}$ biến mặt phẳng $c_w \times \mathbb{R}$ thành chính nó, trong đó $c_w$ là trục của $w$. Thương là một xuyến, được dán từ một hình chữ nhật có hai cạnh $\ell(w)$ và $1$. Hai mặt phẳng ứng với $a$ và $b$ cắt nhau theo một đường thẳng (@fig:catz-torus).
:::

::: check chk:catz-torus
1. Chứng minh dùng việc $A$ không xoắn ở chỗ nào?
2. Vì sao $\pi_1(M_g)$ với $g \geq 2$ không có nhóm con nào đẳng cấu với $\mathbb{Z}^2$?
3. Cho $\mathbb{Z}^n$ tác động riêng bằng các phép đẳng cự nửa đơn lên $E^m$. Có thể nói gì về $n$ và $m$?
:::
