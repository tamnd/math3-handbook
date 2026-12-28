---
title: "Cặp đối ngẫu và sự tách"
source: content/C17-convex-analysis/01-separation/02-csep-dual-pairs.md
source_hash: "9c1629a4"
translator: agent
reviewed_by: ""
---

Một không gian định chuẩn $X$ và đối ngẫu $X^*$ của nó tác động lên nhau. Mỗi $f \in X^*$ là một hàm trên $X$, và theo @def:wtop-weak-star, mỗi $x \in X$ là một hàm trên $X^*$. Một cặp đối ngẫu chỉ giữ lại tác động này, và quên các chuẩn.

## Cặp đối ngẫu

Trên $\mathbb{R}^2$, phép ghép cặp $\langle x, y \rangle = x_1 y_1 + x_2 y_2$ cho mọi phiếm hàm tuyến tính $x \mapsto \langle x, y \rangle$, và tôpô nhỏ nhất làm cho chúng liên tục là tôpô thông thường.

::: definition def:csep-dual-pair (Cặp đối ngẫu) {lean="none: không dự định nối với Lean"}
Một **cặp đối ngẫu** $(X, Y)$ là một cặp không gian vectơ thực với một ánh xạ song tuyến tính $\langle \cdot , \cdot \rangle : X \times Y \to \mathbb{R}$ có hai tính chất.

1. Với mỗi $x \ne 0$ trong $X$ có một $y \in Y$ sao cho $\langle x, y \rangle \ne 0$.
2. Với mỗi $y \ne 0$ trong $Y$ có một $x \in X$ sao cho $\langle x, y \rangle \ne 0$.

Tôpô yếu $\sigma(X, Y)$ là tôpô trên $X$ của họ các nửa chuẩn $x \mapsto \lvert \langle x, y \rangle \rvert$ với $y \in Y$. Tôpô $\sigma(Y, X)$ trên $Y$ được định nghĩa theo cùng cách đó.
:::

Theo tính chất 1, họ các nửa chuẩn tách điểm, nên $X$ với $\sigma(X, Y)$ là một không gian lồi địa phương (@def:lcvx-locally-convex). Các tập
$$ U(y_1, \dots, y_n; \varepsilon) = \{ x \in X : \lvert \langle x, y_i \rangle \rvert < \varepsilon \text{ với } i \le n \} $$ {#eq:csep-basic-nbhd}
với $y_1, \dots, y_n \in Y$ và $\varepsilon > 0$ tạo thành một cơ sở của các lân cận của $0$. Một lưới $(x_\alpha)$ hội tụ tới $x$ theo $\sigma(X, Y)$ khi và chỉ khi $\langle x_\alpha, y \rangle \to \langle x, y \rangle$ với mỗi $y \in Y$. Tôpô $\sigma(X, Y)$ là tôpô nhỏ nhất trên $X$ mà đối với nó mỗi ánh xạ $x \mapsto \langle x, y \rangle$ là liên tục.

Có hai ví dụ chính.

1. Với một không gian định chuẩn $X$, cặp $(X, X^*)$ với $\langle x, f \rangle = f(x)$ là một cặp đối ngẫu. Tính chất 1 đúng theo @thm:hahn-norming. Ở đây $\sigma(X, X^*)$ là tôpô yếu của @def:wtop-weak, và $\sigma(X^*, X)$ là tôpô yếu-sao của @def:wtop-weak-star.
2. Với một không gian lồi địa phương $X$, cặp $(X, X^*)$ là một cặp đối ngẫu. Tính chất 1 đúng theo @thm:lcvx-hahn-banach.

## Các phiếm hàm của một tôpô yếu

::: lemma lem:csep-kernels (Hạt nhân và tổ hợp tuyến tính) {lean="none: không dự định nối với Lean"}
Cho $f, f_1, \dots, f_n$ là các phiếm hàm tuyến tính trên một không gian vectơ thực $X$. Giả sử $f(x) = 0$ với mỗi $x$ có $f_1(x) = \dots = f_n(x) = 0$. Khi đó có $c_1, \dots, c_n \in \mathbb{R}$ sao cho $f = c_1 f_1 + \dots + c_n f_n$.
:::

::: proof
Cho $T : X \to \mathbb{R}^n$ là ánh xạ tuyến tính $T x = (f_1(x), \dots, f_n(x))$. Nếu $T x = T x'$, thì $f_i(x - x') = 0$ với mỗi $i$, nên $f(x - x') = 0$. Do đó $g(T x) = f(x)$ xác định một phiếm hàm tuyến tính $g$ trên không gian con $T(X)$ của $\mathbb{R}^n$. Mở rộng $g$ thành một phiếm hàm tuyến tính trên $\mathbb{R}^n$, bằng cách bổ sung một cơ sở của $T(X)$ thành một cơ sở của $\mathbb{R}^n$. Khi đó $g(t) = c_1 t_1 + \dots + c_n t_n$ với các số $c_i$ nào đó, và $f(x) = g(T x) = \sum_i c_i f_i(x)$.
:::

::: theorem thm:csep-dual-pair (Đối ngẫu của một tôpô yếu) {lean="none: không dự định nối với Lean"}
Cho $(X, Y)$ là một cặp đối ngẫu, và cho $f : X \to \mathbb{R}$ tuyến tính. Khi đó $f$ liên tục đối với $\sigma(X, Y)$ khi và chỉ khi có một $y \in Y$ sao cho $f(x) = \langle x, y \rangle$ với mỗi $x \in X$. Phần tử $y$ này là duy nhất.
:::

::: proof
Mỗi ánh xạ $x \mapsto \langle x, y \rangle$ liên tục đối với $\sigma(X, Y)$ theo định nghĩa. Ngược lại, giả sử $f$ liên tục tại $0$. Khi đó có một lân cận $U = U(y_1, \dots, y_n; \varepsilon)$ của @eq:csep-basic-nbhd với $\lvert f \rvert < 1$ trên $U$. Giả sử $\langle x, y_i \rangle = 0$ với mỗi $i$. Khi đó $t x \in U$ với mỗi $t \in \mathbb{R}$, nên $\lvert t f(x) \rvert < 1$ với mỗi $t$, và $f(x) = 0$. @lem:csep-kernels với $f_i = \langle \cdot , y_i \rangle$ cho các số $c_i$ với $f = \sum_i c_i \langle \cdot , y_i \rangle = \langle \cdot , y \rangle$ với $y = \sum_i c_i y_i$. Nếu $\langle \cdot , y \rangle = \langle \cdot , y' \rangle$, thì $\langle x, y - y' \rangle = 0$ với mỗi $x$, và $y = y'$ theo tính chất 2.
:::

Vậy đối ngẫu của $X$ với $\sigma(X, Y)$ là $Y$. Với một không gian định chuẩn $X$, tôpô yếu có đối ngẫu $X^*$, và tôpô yếu-sao có đối ngẫu $X$.

## Sự tách trong một không gian lồi địa phương

Các định lý tách ở Chương 4 của N7 mở rộng được sang các không gian lồi địa phương. Trong đó, các tập $\{ x : p_i(x) < \varepsilon \text{ với } i \le k \}$ với $p_i$ thuộc họ nửa chuẩn tạo thành một cơ sở gồm các lân cận mở, lồi và đối xứng của $0$.

::: theorem thm:csep-separation (Sự tách trong một không gian lồi địa phương) {lean="none: Mathlib có các phần dưới tên geometric_hahn_banach_open và geometric_hahn_banach_closed_compact, và việc nối được để lại cho một lượt làm sau"}
Cho $A$ và $B$ là hai tập con lồi khác rỗng rời nhau của một không gian lồi địa phương $X$.

1. Nếu $A$ mở, thì có một $f \in X^*$ và một $\alpha \in \mathbb{R}$ sao cho $f(a) < \alpha \le f(b)$ với mọi $a \in A$ và $b \in B$.
2. Nếu $A$ compact và $B$ đóng, thì có một $f \in X^*$ sao cho $\sup_A f < \inf_B f$.
:::

::: proof
Phần 1. Cố định $a_0 \in A$ và $b_0 \in B$, đặt $z_0 = b_0 - a_0$, và cho $C = A - B + z_0$. Tập $C$ lồi, nó chứa $0$, và nó mở vì là hợp của các tập mở $A - b + z_0$. Ngoài ra $z_0 \notin C$, vì $A \cap B = \emptyset$.

Tập $C$ là tập hút: với $x \in X$, ánh xạ $t \mapsto t x$ liên tục, nên $t x \in C$ với $t > 0$ nhỏ. Cho $p$ là phiếm hàm Minkowski của nó, vốn dưới tuyến tính theo @prop:hahn-gauge. Ta khẳng định rằng $C = \{ x : p(x) < 1 \}$. Nếu $p(x) < 1$, thì $x \in C$ theo @prop:hahn-gauge. Nếu $x \in C$, thì $(1 + \delta) x \in C$ với một $\delta > 0$ nào đó, vì $C$ mở, và do đó $p(x) \le 1/(1 + \delta) < 1$.

Đặt $g(s z_0) = s$ trên đường thẳng $\mathbb{R} z_0$. Với $s > 0$ ta có $p(s z_0) = s \, p(z_0) \ge s$, vì $z_0 \notin C$. Với $s \le 0$ ta có $g(s z_0) \le 0 \le p(s z_0)$. Vậy $g \le p$ trên đường thẳng, và @thm:hahn-dominated cho một $f$ tuyến tính trên $X$ với $f \le p$ và $f(z_0) = 1$. Trên lân cận $V = C \cap (-C)$ của $0$ ta có $f < 1$ và $-f < 1$. Vậy $\lvert f(x) - f(x') \rvert < \varepsilon$ khi $x - x' \in \varepsilon V$, và $f$ liên tục.

Với $a \in A$ và $b \in B$, điểm $a - b + z_0$ thuộc $C$, nên $f(a) - f(b) + 1 < 1$. Do đó $\sup_A f \le \alpha = \inf_B f$. Sau cùng, $f(A)$ mở trong $\mathbb{R}$: nếu $a \in A$, thì $a + t z_0 \in A$ với $\lvert t \rvert$ nhỏ, và $f(a + t z_0) = f(a) + t$. Vậy supremum của $f$ trên $A$ không đạt được, và $f(a) < \alpha$ với mỗi $a \in A$.

Phần 2. Với $a \in A$ ta có $a \notin B$, và $X \setminus B$ mở. Theo tính liên tục của $(u, v, w) \mapsto a + u + v + w$, có một lân cận mở lồi đối xứng $V_a$ của $0$ với $a + V_a + V_a + V_a \subseteq X \setminus B$. Các tập $a + V_a$ phủ tập compact $A$, nên hữu hạn tập trong số đó phủ nó, chẳng hạn ứng với $a_1, \dots, a_m$. Cho $V = V_{a_1} \cap \dots \cap V_{a_m}$.

Mỗi $a \in A$ thuộc một $a_i + V_{a_i}$ nào đó, nên $a + V + V \subseteq a_i + V_{a_i} + V_{a_i} + V_{a_i}$, tập này không gặp $B$. Vì $V = -V$, tập lồi mở $A + V$ không gặp $B + V$, và nói riêng không gặp $B$. Phần 1 cho $f \in X^*$ và $\alpha$ với $f(a + v) < \alpha \le f(b)$ với mọi $a \in A$, $v \in V$, $b \in B$. Vì $f \ne 0$ và $V$ là tập hút đối xứng, một $v_0 \in V$ nào đó có $f(v_0) > 0$. Khi đó $f(a) < \alpha - f(v_0)$ với mỗi $a \in A$, nên $\sup_A f \le \alpha - f(v_0) < \inf_B f$.
:::

Với $X$ mang tôpô $\sigma(X, Y)$, phiếm hàm $f$ là $\langle \cdot , y \rangle$ với một $y \in Y$ nào đó, theo @thm:csep-dual-pair.

## Tập lồi đóng và đối ngẫu

::: corollary cor:csep-mazur (Các tập lồi đóng chỉ phụ thuộc vào đối ngẫu) {lean="none: phát biểu về hai tôpô có cùng đối ngẫu được để lại cho một lượt làm sau"}
Cho $\tau_1$ và $\tau_2$ là hai tôpô lồi địa phương trên một không gian vectơ $X$ với cùng các phiếm hàm tuyến tính liên tục. Khi đó một tập lồi $C \subseteq X$ đóng đối với $\tau_1$ khi và chỉ khi nó đóng đối với $\tau_2$. Mỗi tập lồi đóng là giao của các nửa không gian đóng $\{ x : f(x) \le \beta \}$ với $f \in X^*$ chứa nó.
:::

::: proof
Tập rỗng đóng đối với cả hai tôpô, và nó là nửa không gian $\{ x : 0 \le -1 \}$. Vậy giả sử $C$ đóng đối với $\tau_1$ và khác rỗng, và lấy $x_0 \notin C$. Phần 2 của @thm:csep-separation, với $A = \{ x_0 \}$ và $B = C$ trong tôpô $\tau_1$, cho một phiếm hàm tuyến tính $f$ liên tục đối với $\tau_1$ và có $f(x_0) < \inf_C f$. Khi đó $\{ x : -f(x) \le -\inf_C f \}$ là một nửa không gian chứa $C$ và không chứa $x_0$. Vậy $C$ là giao của các nửa không gian như vậy. Phiếm hàm $f$ cũng liên tục đối với $\tau_2$, nên mỗi nửa không gian đóng đối với $\tau_2$, và $C$ cũng vậy. Vai trò của $\tau_1$ và $\tau_2$ là đối xứng.
:::

Với một không gian định chuẩn $X$, tôpô chuẩn và $\sigma(X, X^*)$ có cùng đối ngẫu $X^*$, theo @thm:csep-dual-pair. Vậy một tập lồi đóng theo chuẩn khi và chỉ khi nó đóng yếu, và đó là định lý Mazur (@thm:wtop-mazur).

Đối ngẫu có vai trò quan trọng, chứ không chỉ không gian. Trong $\ell^1$, tập $H = \{ x : \sum_n x_n = 1 \}$ là một tập mức của một phiếm hàm trong $\ell^\infty = (\ell^1)^*$, nên nó đóng yếu. Nhưng $\ell^1 = c_0^*$ (@sec:bop-dual), và $e_n \to 0$ theo $\sigma(\ell^1, c_0)$, vì $\langle e_n, y \rangle = y_n \to 0$ với mỗi $y \in c_0$. Mỗi $e_n$ thuộc $H$, và $0 \notin H$. Vậy $H$ không đóng đối với $\sigma(\ell^1, c_0)$, một tôpô có đối ngẫu $c_0$ theo @thm:csep-dual-pair.

Tính lồi cũng quan trọng. Trong $\ell^2$, mặt cầu đơn vị đóng theo chuẩn, và bao đóng yếu của nó là hình cầu đơn vị đóng (@prop:wtop-sphere-dense).

::: check chk:csep-dual-pairs
1. Trong cặp đối ngẫu $(\ell^2, c_{00})$ với $\langle x, y \rangle = \sum_n x_n y_n$, những phiếm hàm tuyến tính nào trên $\ell^2$ liên tục đối với $\sigma(\ell^2, c_{00})$? $x \mapsto \sum_n x_n / n$ có phải là một trong số đó không?
2. Cho $A$ là hình cầu đơn vị đóng của $\ell^2$ và $B = \{ 2 e_1 \}$. Tìm một $f$ sao cho $\sup_A f < \inf_B f$.
3. Tập $\{ x \in \ell^2 : x_n \ge 0 \text{ với mỗi } n \}$ có đóng yếu không?
:::
