---
title: "Biến đổi ngặt và nón tiếp xúc"
source: content/G7-algebraic-varieties/09-blowing-up/03-blw-strict.md
source_hash: "e22769c6"
translator: agent
reviewed_by: ""
---

## Đường cong trên phép nổ

Cho $p$ là một điểm trơn của một mặt $S$, và gọi $\sigma : \widetilde{S} \to S$ là phép nổ tại $p$. Một đường cong $C$ đi qua $p$ cho hai tập hợp trên $\widetilde{S}$.

::: definition def:blw-transforms (Biến đổi toàn phần và biến đổi ngặt)
Cho $C \subseteq S$ là một tập đóng có số chiều thuần $1$. **Biến đổi toàn phần** của $C$ là $\sigma^{-1}(C)$. **Biến đổi ngặt** $\widetilde{C}$ của $C$ là bao đóng của $\sigma^{-1}(C \setminus \{ p \})$ trong $\widetilde{S}$.
:::

::: lean def:blw-transforms
:::

Nếu $p \in C$ thì biến đổi toàn phần là $\widetilde{C} \cup E$. Biến đổi ngặt cũng là phép nổ đa tạp $C$ tại $p$, vì cả hai đều là bao đóng của cùng một đồ thị.

Với một đường cong trong mặt phẳng, ta tìm biến đổi ngặt bằng một phép chia. Cho $f \in k[x, y]$ có bội $m$ tại gốc tọa độ, $f = f_m + f_{m + 1} + \cdots$ với các dạng $f_j$ bậc $j$. Một dạng thỏa mãn $f_j(x, xy_1) = x^jf_j(1, y_1)$, nên
$$ f(x, xy_1) = x^mf_1(x, y_1) , \qquad f_1 = f_m(1, y_1) + xf_{m + 1}(1, y_1) + x^2f_{m + 2}(1, y_1) + \cdots . $$ {#eq:blw-strict}
Ta gọi đa thức $f_1$ là biến đổi ngặt của $f$ trong bản đồ thứ nhất. Trong bản đồ thứ hai ta chia $f(x_1y, y)$ cho $y^m$ theo cùng một cách.

::: proposition prop:blw-strict (Phương trình của biến đổi ngặt) {lean="none: the strict transform in the first chart needs the factor x^m of f(x, xy) and the irreducibility of f_1, which Mathlib does not give as a short proof"}
Cho $f \in k[x, y]$ khác không, có bội $m$ và phần thấp nhất $f_m$ tại gốc tọa độ.

1. Nếu $f$ bất khả quy và không chia hết cho $x$ thì $f_1$ bất khả quy. Ta có $(fg)_1 = f_1g_1$ với mọi $g$ khác không. Nếu $f$ không có nhân tử bội thì $f_1$ cũng không có.
2. Trong bản đồ thứ nhất $V(f_1)$ là biến đổi ngặt của đường cong $V(f)$.
3. Biến đổi ngặt cắt $E$ tại các hướng của các tiếp tuyến của $f$ tại gốc tọa độ. Cho $q$ là điểm của $E$ có $y_1 = c$. Khi đó $m_q(f_1)$ không lớn hơn bội $r$ của tiếp tuyến $y = cx$. Nếu $m_q(f_1) = r$ thì $E$ không tiếp xúc với $f_1$ tại $q$. Nếu $r = 1$ thì $q$ là một điểm trơn của $f_1$.
:::

::: proof
*Phần 1.* Đa thức $f_m(1, y_1)$ khác $0$, nên $x$ không chia hết $f_1$. Các bội cộng lại với nhau, và điều này cho quy tắc tích. Cho $f$ bất khả quy và không chia hết cho $x$. Khi đó $f$ bất khả quy trong $k[x, 1/x, y] = k[x, 1/x, y_1]$. Ở đó $f_1 = x^{-m}f$ chỉ khác $f$ một phần tử khả nghịch. Mỗi phân tích của $f_1$ trong $k[x, y_1]$ có một nhân tử trở thành khả nghịch khi ta nghịch đảo $x$. Nhân tử này là một hằng số nhân với một lũy thừa của $x$, và vì vậy nó là một hằng số. Do đó $f_1$ bất khả quy. Ta tìm lại được $f$ từ $f_1$ và $m$, sai khác một lũy thừa của $x$. Vậy các nhân tử bất khả quy khác nhau của $f$ có các biến đổi khác nhau. Nhân tử $x$ có biến đổi là $1$.

*Phần 2.* Với $x \ne 0$ các phương trình $f_1 = 0$ và $f(x, xy_1) = 0$ tương đương. Nếu $f_1$ không phải là hằng số thì $V(f_1)$ có số chiều thuần $1$. Nó chỉ cắt đường thẳng $x = 0$ tại các không điểm của $f_m(1, y_1)$, và chỉ có hữu hạn không điểm như vậy. Vậy không thành phần nào của $V(f_1)$ nằm trong $E$, và $V(f_1)$ là bao đóng của phần nằm ngoài $E$ của nó.

*Phần 3.* Phương trình $f_1(0, y_1) = f_m(1, y_1)$ cho khẳng định thứ nhất. Cấp của không điểm $c$ của $f_m(1, y_1)$ là $r$. Bây giờ ta sắp $f_1(x, c + v)$ theo bậc đối với $x$ và $v$, rồi đặt $x = 0$. Mọi số hạng của kết quả $f_1(0, c + v)$ có bậc ít nhất $m_q(f_1)$, nên $r \ge m_q(f_1)$. Nếu có đẳng thức thì phần thấp nhất của $f_1$ tại $q$ không chia hết cho $x$.
:::

::: example ex:blw-node-cusp (Điểm nút và điểm lùi)
Cho $\operatorname{char} k \ne 2$. Với điểm nút $f = y^2 - x^2 - x^3$ ta được $f_1 = y_1^2 - 1 - x$. Đường cong này cắt $E$ tại hai điểm $y_1 = \pm 1$, mỗi điểm ứng với một tiếp tuyến.

Với điểm lùi $f = y^2 - x^3$ ta được $f_1 = y_1^2 - x$. Đường cong này trơn. Nó cắt $E$ tại một điểm, với bội $2$ của tiếp tuyến $y = 0$ tại điểm lùi, và nó tiếp xúc với $E$ ở đó (@fig:blw-cusp).
:::

::: figure fig:blw-cusp {fig=g7-blw-cusp width=0.95}
Đường cong có điểm lùi $y^2 = x^3$ và biến đổi ngặt $x = y_1^2$ của nó. Điểm lùi trở thành một điểm trơn, và biến đổi ngặt tiếp xúc với $E$ tại điểm này.
:::

## Nón tiếp xúc

Một đa tạp trong $\mathbb{A}^n$ có nhiều phương trình, và ta dùng phần thấp nhất của tất cả chúng. Với một đa thức $f \ne 0$, gọi $f_*$ là phần thấp nhất của $f$ tại gốc tọa độ.

::: definition def:blw-tangent-cone (Nón tiếp xúc)
Cho $X \subseteq \mathbb{A}^n$ đóng với $0 \in X$. **Nón tiếp xúc của đa tạp** $X$ tại $0$ là tập hợp
$$ C_0X = \{ v \in \mathbb{A}^n : f_*(v) = 0 \text{ với mọi } f \in I(X), \ f \ne 0 \} . $$
Với một điểm $p \in X$ khác, ta tịnh tiến $p$ về gốc tọa độ.
:::

::: lean def:blw-tangent-cone
:::

Tập $C_0X$ chứa $0$, và cùng với $v$ nó chứa mọi bội của $v$. Nó nằm trong không gian tiếp xúc $T_0X$, vì $f_* = d_0f$ nếu $d_0f \ne 0$. Với một đường cong phẳng $f$ không có nhân tử bội, mọi phần tử của $I(X)$ là các tích $gf$, và $(gf)_* = g_*f_*$. Vậy $C_0X$ là hợp các tiếp tuyến của $f$ tại gốc tọa độ.

::: theorem thm:blw-tangent-cone (Tập ngoại lệ là nón tiếp xúc) {lean="none: Mathlib has no blow-up of a variety with its exceptional set, so its comparison with the tangent cone has no statement there"}
Cho $X \subseteq \mathbb{A}^n$ đóng với $0 \in X$, và gọi $E \subseteq \{ 0 \} \times \mathbb{P}^{n - 1}$ là tập ngoại lệ của phép nổ $X$ tại $0$.

1. Ta có $E = \{ (0, [v]) : v \in C_0X, \ v \ne 0 \}$.
2. Nếu $X$ bất khả quy có số chiều $r \ge 1$ thì mọi thành phần của $E$ có số chiều $r - 1$, và mọi thành phần của $C_0X$ có số chiều $r$.
3. Nếu $X$ bất khả quy thì $0$ là một điểm trơn của $X$ khi và chỉ khi $C_0X = T_0X$.
:::

::: proof
Ta dùng bản đồ $v_1 = 1$ của $\mathbb{P}^{n - 1}$. Các bản đồ khác tương tự. Trên đồ thị và trên bao đóng của nó $x_j = x_1v_j$. Vậy trên bản đồ này $\widetilde{X}$ là một tập con đóng $\widetilde{X}_1$ của không gian afin với các tọa độ $x_1, v_2, \dots, v_n$, và $E$ là tập con $x_1 = 0$. Các điểm của đồ thị trong bản đồ là các điểm có $x_1 \ne 0$. Ta viết $v = (1, v_2, \dots, v_n)$.

*Phần 1, $\subseteq$.* Cho $f = f_m + f_{m + 1} + \cdots \in I(X)$ với $f_m = f_*$. Trên đồ thị
$$ 0 = f(x_1v) = x_1^m \bigl( f_m(v) + x_1f_{m + 1}(v) + \cdots \bigr) . $$
Vậy biểu thức trong ngoặc triệt tiêu trên đồ thị, và do đó trên bao đóng $\widetilde{X}_1$ của đồ thị. Tại một điểm có $x_1 = 0$, điều này nói rằng $f_*(v) = 0$.

*Phần 1, $\supseteq$.* Cho $b = (1, b_2, \dots, b_n)$ và giả sử $(0, [b]) \notin \widetilde{X}$. Khi đó có một đa thức $g(x_1, v_2, \dots, v_n)$ triệt tiêu trên $\widetilde{X}_1$, với $g(0, b_2, \dots, b_n) \ne 0$. Cho $N$ không nhỏ hơn bậc của $g$ theo $v_2, \dots, v_n$. Khi đó
$$ h = x_1^Ng \Bigl( x_1, \frac{x_2}{x_1}, \dots, \frac{x_n}{x_1} \Bigr) $$
là một đa thức. Nó triệt tiêu tại mọi điểm của $X$ có $x_1 \ne 0$, nên $x_1h \in I(X)$. Mỗi số hạng $x_1^iv^\alpha$ của $g$ cho một số hạng bậc $N + i$ trong $h$. Vậy phần thấp nhất của $x_1h$ là $x_1^{N + 1}g(0, x_2/x_1, \dots, x_n/x_1)$. Giá trị của nó tại $b$ là $g(0, b_2, \dots, b_n) \ne 0$, và do đó $b \notin C_0X$.

*Phần 2.* Ở đây $\widetilde{X}$ bất khả quy có số chiều $r$. Nếu $\widetilde{X}_1$ khác rỗng thì nó bất khả quy có số chiều $r$, và $x_1 \ne 0$ trên đồ thị. Vậy các thành phần của tập con $x_1 = 0$ của nó có số chiều $r - 1$ (@thm:vdim-hypersurface). Tập $E$ khác rỗng: $\sigma(\widetilde{X})$ đóng trong $X$, vì $\mathbb{P}^{n - 1}$ là đầy đủ (@thm:mrat-complete), và nó chứa tập trù mật $X \setminus \{ 0 \}$. Các thành phần của $C_0X$ là các nón afin trên các thành phần của $E$, và các nón này có số chiều $r$ (@lem:vdim-cone).

*Phần 3.* Nếu $X = \{ 0 \}$ thì cả hai khẳng định đều đúng. Cho $r \ge 1$. Điểm $0$ là trơn khi và chỉ khi $\dim T_0X = r$. Trong trường hợp này $C_0X$ là một tập con đóng có số chiều $r$ trong một không gian tuyến tính có số chiều $r$, và vì vậy $C_0X = T_0X$. Đảo lại, nếu hai tập này bằng nhau thì $\dim T_0X = r$ theo phần 2.
:::

::: example ex:blw-cone (Một mặt nón bậc hai)
Cho $X = V(xz - y^2) \subseteq \mathbb{A}^3$. Phương trình là một dạng, nên $C_0X = X$. Ta nổ $X$ tại $0$. Trong bản đồ với $y = xy_1$ và $z = xz_1$ phương trình trở thành $x^2z_1 = x^2y_1^2$. Vậy ở đó $\widetilde{X}$ là mặt $z_1 = y_1^2$, đẳng cấu với $\mathbb{A}^2$ với các tọa độ $x, y_1$. Bản đồ ứng với $z$ tương tự. Trong bản đồ thứ ba $x_1z_1 = 1$, nên các điểm của nó cũng nằm trong hai bản đồ kia. Do đó $\widetilde{X}$ trơn. Đường cong $E$ là đường conic $xz = y^2$ trong $\mathbb{P}^2$, mỗi điểm ứng với một đường thẳng của mặt nón (@fig:blw-cone). Trong @exr:blw-cone-resolved điều tương tự được chứng tỏ cho mặt nón trên một đường cong phẳng trơn.
:::

::: figure fig:blw-cone {fig=g7-blw-cone width=0.95}
Mặt nón $xz = y^2$ và phép nổ của nó tại đỉnh, trên $\mathbb{R}$. Mọi đường thẳng của mặt nón đi qua đỉnh. Trên phép nổ chúng rời nhau, và mỗi đường thẳng cắt đường cong $E$ tại một điểm.
:::

::: pitfall pit:blw-generators (Các phần thấp nhất của các phần tử sinh là chưa đủ)
Cho $\operatorname{char} k \ne 2$ và $X = V(x + y^2, \ x + z^2) \subseteq \mathbb{A}^3$. Cả hai phần tử sinh đều có phần thấp nhất $x$, và dạng này xác định một mặt phẳng. Nhưng $X$ là một đường cong, và nón tiếp xúc của nó có số chiều $1$. Hiệu $y^2 - z^2$ cũng nằm trong $I(X)$. Vậy $C_0X$ nằm trong hợp của hai đường thẳng $x = 0$, $y = \pm z$. Nó chính là hợp này, vì $X$ gồm hai đường cong trơn có các tiếp tuyến đó.
:::

::: check chk:blw-strict
1. Cho $f$ có bội $m$, và cho $x = 0$ không phải là tiếp tuyến của $f$ tại gốc tọa độ. Vì sao bản đồ thứ nhất chứa mọi điểm của biến đổi ngặt nằm trên gốc tọa độ?
2. Một đường cong có phần thấp nhất $x^2y$ tại gốc tọa độ. Biến đổi ngặt của nó cắt $E$ tại bao nhiêu điểm, và những điểm nào trong số đó chắc chắn là trơn?
3. Tính nón tiếp xúc của $V(z^2 - x^2y)$ tại gốc tọa độ và tại điểm $(0, 1, 0)$.
:::
