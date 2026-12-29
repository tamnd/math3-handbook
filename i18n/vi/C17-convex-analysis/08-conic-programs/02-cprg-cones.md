---
title: "Các nón và các quy hoạch nón"
source: content/C17-convex-analysis/08-conic-programs/02-cprg-cones.md
source_hash: "5484c0a1"
translator: agent
reviewed_by: ""
---

Một quy hoạch tuyến tính ở dạng chuẩn tìm giá trị nhỏ nhất của $\langle c, x \rangle$ trên các $x \ge 0$ với $A x = b$. Điều kiện $x \ge 0$ nói rằng $x$ nằm trong nón lồi đóng $\mathbb{R}^n_+$. Bài toán đối ngẫu của nó tìm giá trị lớn nhất của $\langle b, y \rangle$ với $c - A^{\mathsf T} y \ge 0$, nên đây cũng là một điều kiện trong $\mathbb{R}^n_+$. Mục này đặt các nón khác vào hai chỗ đó.

Trong chương này $E$ và $F$ là các không gian thực hữu hạn chiều có tích trong. Với một [[convex-cone|nón lồi]] $K \subseteq E$, [[dual-cone|nón đối ngẫu]] là $K^* = \{ y \in E : \langle x, y \rangle \ge 0 \text{ với mọi } x \in K \}$, như trong C4. Nón cực của Chương 1 là $K^\circ = -K^*$ (@def:csep-polar). Nếu $K$ đóng, thì $K^{**} = K$ (@prop:cvxs-bidual-cone).

::: definition def:cprg-proper-cone (Nón chính thường) {lean="none: ProperCone của Mathlib là một nón lồi đóng; nó không đòi hỏi nón phải nhọn và có điểm trong"}
Một nón $K \subseteq E$ là *chính thường* khi nó đóng, lồi, nhọn ($K \cap (-K) = \{0\}$) và có phần trong khác rỗng.
:::

Góc tọa độ $\mathbb{R}^n_+$ và $\mathbb{S}^n_+$ là các nón chính thường. **Nón Lorentz** $\mathbb{L}^{n+1} = \{ (x, t) \in \mathbb{R}^n \times \mathbb{R} : \lVert x \rVert \le t \}$ cũng vậy, với điểm trong $(0, 1)$. Cả ba nón đều tự đối ngẫu với các tích trong của C4, trong đó $\mathbb{S}^n$ có tích vết $\langle X, Y \rangle = \operatorname{tr}(X Y)$ (@prop:cvxs-self-dual). Một nửa mặt phẳng trong $\mathbb{R}^2$ là một nón lồi đóng có điểm trong, nhưng nó không nhọn.

## Cặp quy hoạch

::: definition def:cprg-conic-program (Quy hoạch nón) {lean="none: Mathlib không có các quy hoạch nón"}
Cho $K \subseteq E$ là một nón lồi đóng, $A \colon E \to F$ tuyến tính, $b \in F$ và $c \in E$. Cho $A^* \colon F \to E$ là ánh xạ liên hợp, $\langle A x, y \rangle = \langle x, A^* y \rangle$. **Quy hoạch nón** và quy hoạch đối ngẫu của nó là
$$ p = \inf \{ \langle c, x \rangle : A x = b , \ x \in K \} , \qquad d = \sup \{ \langle b, y \rangle : c - A^* y \in K^* \} . $$ {#eq:cprg-pair}
:::

::: proposition prop:cprg-weak-duality (Đối ngẫu yếu) {lean="none: Mathlib không có các quy hoạch nón"}
Nếu $x$ chấp nhận được cho quy hoạch thứ nhất của @eq:cprg-pair và $y$ chấp nhận được cho quy hoạch thứ hai, thì $\langle c, x \rangle - \langle b, y \rangle = \langle c - A^* y, x \rangle \ge 0$. Vậy $d \le p$. Nếu $\langle c, x \rangle = \langle b, y \rangle$, thì $x$ và $y$ tối ưu.
:::

::: proof
$\langle b, y \rangle = \langle A x, y \rangle = \langle x, A^* y \rangle$, nên hiệu bằng $\langle c - A^* y, x \rangle$. Hiệu này $\ge 0$ vì $x \in K$ và $c - A^* y \in K^*$. Khi hai giá trị bằng nhau, ta có $\langle c, x' \rangle \ge \langle b, y \rangle = \langle c, x \rangle$ với mọi $x'$ chấp nhận được, và với $y$ cũng tương tự.
:::

Ánh xạ liên hợp và nón đối ngẫu phụ thuộc vào các tích trong, và các dấu là quan trọng. Trên $E = \mathbb{S}^n$ với tích vết và $A X = (\langle A_1, X \rangle, \dots, \langle A_m, X \rangle)$ trong $\mathbb{R}^m$, ánh xạ liên hợp là $A^* y = \sum_i y_i A_i$. Khi đó @eq:cprg-pair là cặp quy hoạch nửa xác định của C4 (@def:ipm-sdp). Với tích trong $\langle x, D y \rangle$ trong đó $D \succ 0$, vectơ chi phí, ánh xạ liên hợp và nón đối ngẫu đều thay đổi bởi $D^{-1}$, và ràng buộc đối ngẫu $D^{-1}(c - A^* y) \in D^{-1} K^*$ cho cùng một tập các $y$.

Một biến tự do là một thừa số $\mathbb{R}$ của $K$ với nón đối ngẫu $\{0\}$, nên nó cho một phương trình trong quy hoạch đối ngẫu. Bài toán các thị trấn của @sec:cprg-opening có dạng thứ hai, với các biến $(x, t_1, t_2, t_3)$ và ba thừa số $\mathbb{L}^3$.

Với các ma trận đối xứng $A_0, \dots, A_m$ cỡ $n \times n$, điều kiện $A_0 + \sum_{i=1}^m x_i A_i \succeq 0$ theo $x \in \mathbb{R}^m$ là một **bất đẳng thức ma trận tuyến tính**. Quy hoạch đối ngẫu của một quy hoạch nửa xác định có một bất đẳng thức như vậy.

## Nón mũ

Cho $K_0$ là tập các $(x, y, z) \in \mathbb{R}^3$ với $y > 0$ và $y e^{x/y} \le z$. **Nón mũ** là bao đóng của nó, $K_{\exp} = \overline{K_0}$ (@fig:cprg-cones).

Bao đóng thêm vào đúng các điểm $(x, 0, z)$ với $x \le 0$ và $z \ge 0$. Chúng là giới hạn của $(x, 1/k, z + 1/k) \in K_0$, vì $\frac1k e^{k x} \le \frac1k$. Ngược lại, cho các điểm $(x_k, y_k, z_k)$ của $K_0$ dần tới $(x, y, z)$. Khi đó $y \ge 0$ và $z \ge 0$. Nếu $y > 0$, thì $y e^{x/y} \le z$ theo tính liên tục. Cho $y = 0$, và giả sử $x > 0$. Với $k$ lớn ta có $x_k > x/2$, và bất đẳng thức $e^u \ge u^2/2$ với $u \ge 0$ cho $z_k \ge y_k e^{x_k/y_k} \ge x^2/(8 y_k) \to \infty$. Điều này không thể xảy ra, nên $x \le 0$.

Hàm $(x, y) \mapsto y e^{x/y}$ trên miền $y > 0$ là phối cảnh của $e^x$, nên nó lồi (@prop:cvxf-perspective). Do đó $K_0$ lồi, và bao đóng của nó cũng lồi. Nếu $\pm (x, y, z) \in K_{\exp}$, thì $y = z = 0$ và $\pm x \le 0$, nên $K_{\exp}$ nhọn. Điểm $(0, 1, 2)$ là một điểm trong, vì tại đó $y e^{x/y} < z$ và hàm này liên tục. Vậy $K_{\exp}$ là nón chính thường.

::: proposition prop:cprg-dual-exponential (Nón đối ngẫu của nón mũ) {lean="none: Mathlib không có nón mũ"}
Với tích trong chuẩn của $\mathbb{R}^3$,
$$ K_{\exp}^* = \{ (u, v, w) : u < 0 , \ -u e^{v/u} \le e \, w \} \cup \{ (0, v, w) : v \ge 0 , \ w \ge 0 \} . $$ {#eq:cprg-exp-dual}
Một cách tương đương, $(u, v, w) \in K_{\exp}^*$ khi và chỉ khi $(-v, -u, e w) \in K_{\exp}$.
:::

::: proof
Theo tính liên tục, một hàm tuyến tính $\ge 0$ trên $K_{\exp}$ khi và chỉ khi nó $\ge 0$ trên $K_0$. Mỗi điểm của $K_0$ có dạng $y (x', 1, z')$ với $y > 0$ và $z' \ge e^{x'}$. Vậy $(u, v, w) \in K_{\exp}^*$ khi và chỉ khi $u x + v + w z \ge 0$ với mọi $x \in \mathbb{R}$ và mọi $z \ge e^x$.

Cho $z \to \infty$: điều này buộc $w \ge 0$. Khi $w \ge 0$, giá trị $z$ xấu nhất là $e^x$, nên điều kiện là $h(x) = u x + v + w e^x \ge 0$ với mọi $x$. Nếu $u > 0$, thì $h(x) \to -\infty$ khi $x \to -\infty$. Nếu $u = 0$, thì cho $x \to -\infty$ ta thấy $h \ge 0$ khi và chỉ khi $v \ge 0$. Cho $u < 0$. Nếu $w = 0$, thì $h(x) \to -\infty$ khi $x \to \infty$, nên $w > 0$. Hàm lồi $h$ đạt giá trị nhỏ nhất tại điểm có $e^x = -u/w$, và giá trị nhỏ nhất là $u \log(-u/w) + v - u$. Chia cho $-u > 0$. Giá trị nhỏ nhất $\ge 0$ khi và chỉ khi $\log(-u/w) \le 1 - v/u$, tức là $-u e^{v/u} \le e w$. Điều này chứng minh @eq:cprg-exp-dual.

Với khẳng định thứ hai, đặt $(x, y, z) = (-v, -u, e w)$. Nếu $u < 0$, thì $y > 0$ và $y e^{x/y} = -u e^{v/u}$, nên hai điều kiện trùng nhau. Nếu $u = 0$, thì $y = 0$, và điều kiện của bao đóng $x \le 0$, $z \ge 0$ chính là $v \ge 0$, $w \ge 0$.
:::

Vậy $K_{\exp}^*$ là ảnh của $K_{\exp}$ qua một ánh xạ tuyến tính, nhưng không phải chính $K_{\exp}$. Điểm $(1, 1, e)$ nằm trong $K_{\exp}$, vì $1 \cdot e^{1} = e$. Nó không nằm trong $K_{\exp}^*$, vì tọa độ đầu của nó dương. Sau đây là ba cặp $p \in K_{\exp}$, $q \in K_{\exp}^*$ với $\langle p, q \rangle = 0$:

| $p \in K_{\exp}$ | $q \in K_{\exp}^*$ | $\langle p, q \rangle$ |
| --- | --- | --- |
| $(1, 1, e)$ | $(-e, 0, 1)$ | $-e + 0 + e = 0$ |
| $(0, 1, 1)$ | $(-1, -1, 1)$ | $0 - 1 + 1 = 0$ |
| $(-1, 0, 0)$ | $(0, 0, 1)$ | $0$ |

Trong hai hàng đầu, cả hai điểm đều nằm trên phần cong của biên, và bất đẳng thức định nghĩa xảy ra dấu bằng. Cặp thứ ba dùng các tia mà bao đóng thêm vào.

## Nón lũy thừa

Cố định $0 < \alpha < 1$. **Nón lũy thừa** là
$$ K_\alpha = \{ (x, y, z) \in \mathbb{R}^3 : x \ge 0 , \ y \ge 0 , \ \lvert z \rvert \le x^\alpha y^{1 - \alpha} \} . $$
Với $x, y \ge 0$, bất đẳng thức giữa các trung bình có trọng số cho
$$ x^\alpha y^{1 - \alpha} = \inf \{ \alpha a x + (1 - \alpha) b y : a, b > 0 , \ a^\alpha b^{1 - \alpha} = 1 \} . $$ {#eq:cprg-amgm}
Thật vậy, $\alpha a x + (1 - \alpha) b y \ge (a x)^\alpha (b y)^{1 - \alpha} = x^\alpha y^{1 - \alpha}$. Với $x, y > 0$, dấu bằng xảy ra tại $a = s/x$ và $b = s/y$ với $s = x^\alpha y^{1 - \alpha}$. Nếu $x = 0$, lấy $b \to 0$ và $a = b^{-(1 - \alpha)/\alpha}$, và làm tương tự khi $y = 0$. Một infimum của các hàm tuyến tính là một hàm lõm, nên $\{ z \le x^\alpha y^{1 - \alpha} \}$ và $\{ -z \le x^\alpha y^{1 - \alpha} \}$ lồi, và do đó $K_\alpha$ lồi. Nó đóng, nó nhọn vì $\pm p \in K_\alpha$ buộc $x = y = 0$, và $(1, 1, 0)$ là một điểm trong. Vậy $K_\alpha$ là nón chính thường.

::: proposition prop:cprg-dual-power (Nón đối ngẫu của nón lũy thừa) {lean="none: Mathlib không có nón lũy thừa"}
Với tích trong chuẩn của $\mathbb{R}^3$,
$$ K_\alpha^* = \Big\{ (u, v, w) : u \ge 0 , \ v \ge 0 , \ \lvert w \rvert \le \Big( \frac{u}{\alpha} \Big)^{\alpha} \Big( \frac{v}{1 - \alpha} \Big)^{1 - \alpha} \Big\} . $$ {#eq:cprg-pow-dual}
Với $D = \operatorname{diag}(\alpha, 1 - \alpha, 1)$ và tích trong $\langle p, q \rangle_D = \alpha x u + (1 - \alpha) y v + z w$, nón $K_\alpha$ tự đối ngẫu.
:::

::: proof
Cho $(u, v, w)$ thuộc vế phải của @eq:cprg-pow-dual và $(x, y, z) \in K_\alpha$. Bất đẳng thức giữa các trung bình có trọng số cho
$$ u x + v y = \alpha \frac{u x}{\alpha} + (1 - \alpha) \frac{v y}{1 - \alpha} \ge \Big( \frac{u}{\alpha} \Big)^{\alpha} \Big( \frac{v}{1 - \alpha} \Big)^{1 - \alpha} x^\alpha y^{1 - \alpha} \ge \lvert w \rvert \lvert z \rvert , $$
nên $u x + v y + w z \ge 0$.

Ngược lại, cho $(u, v, w) \in K_\alpha^*$. Các điểm $(1, 0, 0)$ và $(0, 1, 0)$ của $K_\alpha$ cho $u \ge 0$ và $v \ge 0$. Chọn $\sigma = \pm 1$ với $\sigma w = \lvert w \rvert$. Nếu $u, v > 0$, thử với điểm $x = \alpha/u$, $y = (1 - \alpha)/v$, $z = -\sigma x^\alpha y^{1 - \alpha}$. Điểm này cho $1 - \lvert w \rvert (\alpha/u)^\alpha ((1 - \alpha)/v)^{1 - \alpha} \ge 0$, chính là bất đẳng thức của @eq:cprg-pow-dual. Nếu $u = 0$, thử với $(x, 1, -\sigma x^\alpha)$: khi đó $v - \lvert w \rvert x^\alpha \ge 0$ với mọi $x > 0$, nên $w = 0$. Trường hợp $v = 0$ làm tương tự với $(1, y, -\sigma y^{1 - \alpha})$.

Với khẳng định cuối, nón đối ngẫu ứng với $\langle \cdot, \cdot \rangle_D$ là tập các $q$ với $D q \in K_\alpha^*$. Với $q = (u, v, w)$, điều kiện @eq:cprg-pow-dual cho $D q = (\alpha u, (1 - \alpha) v, w)$ là $u, v \ge 0$ và $\lvert w \rvert \le u^\alpha v^{1 - \alpha}$, nên $q \in K_\alpha$.
:::

Với tích trong chuẩn, không nón nào trong hai nón này tự đối ngẫu. Với $K_{\exp}$, điểm $(1, 1, e)$ cho thấy điều đó. Với $K_\alpha$, điểm $(\alpha, 1 - \alpha, 1)$ nằm trong $K_\alpha^*$. Nó không nằm trong $K_\alpha$, vì bất đẳng thức giữa các trung bình cho $\alpha^\alpha (1 - \alpha)^{1 - \alpha} \le \alpha^2 + (1 - \alpha)^2 = 1 - 2 \alpha (1 - \alpha) < 1$. Ngược lại, tập $\{ z^2 \le 2 x y , \ x, y \ge 0 \}$ tự đối ngẫu. Ánh xạ trực giao $(x, y, z) \mapsto (z, (x - y)/\sqrt2, (x + y)/\sqrt2)$ biến nó thành $\mathbb{L}^3$, vì $z^2 + \frac12 (x - y)^2 \le \frac12 (x + y)^2$ chính là $z^2 \le 2 x y$.

::: check chk:cprg-cones
(a) Điểm $(-1, 2, 1)$ có nằm trong $K_{\exp}$ không? Điểm $(-1, 2, 1)$ có nằm trong $K_{\exp}^*$ không? (b) Tìm $q \in K_{1/2}^*$ với $\langle p, q \rangle = 0$ cho $p = (1, 4, 2) \in K_{1/2}$. (c) Chứng minh rằng nón đối ngẫu của một nửa mặt phẳng đóng của $\mathbb{R}^2$ đi qua $0$ có phần trong rỗng.
:::
