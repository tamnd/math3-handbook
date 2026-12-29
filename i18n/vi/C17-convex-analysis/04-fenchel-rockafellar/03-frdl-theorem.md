---
title: "Định lý Fenchel-Rockafellar"
source: content/C17-convex-analysis/04-fenchel-rockafellar/03-frdl-theorem.md
source_hash: "92b3786d"
translator: agent
reviewed_by: ""
---

Ta trở lại với parabol ở đầu chương, $f(x) = \frac12 (x - 2)^2$, và với $g(x) = \lvert x \rvert$. Các hàm liên hợp là $f^*(y) = 2y + \frac12 y^2$ và $g^* = \iota_{[-1, 1]}$. Vậy giá trị đối ngẫu $-f^*(y) - g^*(-y)$ là $-2y - \frac12 y^2$ trên $[-1, 1]$, và là $-\infty$ ngoài đoạn đó. Giá trị lớn nhất của nó, $\frac32$ tại $y = -1$, chính là giá trị gốc $f(1) + g(1)$. Với độ dốc $-\frac12$, giá trị chỉ là $\frac78$ (@fig:frdl-fenchel). Mục này chứng minh đẳng thức đó cho một bài toán hợp trong các không gian định chuẩn.

Trong mục này $X$ và $Z$ là các không gian định chuẩn, $A \colon X \to Z$ là một ánh xạ tuyến tính liên tục, và $A^* \colon Z^* \to X^*$ là toán tử liên hợp của nó, $\langle x, A^* y \rangle = \langle A x, y \rangle$. Các hàm liên hợp được lấy trong các cặp đối ngẫu $(X, X^*)$ và $(Z, Z^*)$.

## Định lý

::: theorem thm:frdl-fenchel-rockafellar (Đối ngẫu Fenchel-Rockafellar) {lean="none: Mathlib không có liên hợp lồi trong phiên bản mà thư viện này dùng"}
Cho $f \colon X \to (-\infty, +\infty]$ và $g \colon Z \to (-\infty, +\infty]$ chính thường và lồi. Đặt
$$ p = \inf_{x \in X} \big( f(x) + g(A x) \big) , \qquad d = \sup_{y \in Z^*} \big( -f^*(A^* y) - g^*(-y) \big) . $$ {#eq:frdl-fr-values}
Khi đó $d \le p$. Giả sử có một $x_0 \in \operatorname{dom} f$ sao cho $g$ hữu hạn và liên tục tại $A x_0$. Khi đó $d = p$, và supremum $d$ đạt được. Nếu $p$ hữu hạn, một điểm cực đại $\bar y$ thỏa mãn $-f^*(A^* \bar y) - g^*(-\bar y) = p$. Nếu $p = -\infty$, thì mọi $y$ đều cho giá trị $-\infty$.
:::

::: proof
Lấy hàm nhiễu $F(x, u) = f(x) + g(A x - u)$ trên $X \times Z$, với $U = Z$ và $Y = Z^*$. Khi đó $F(x, 0) = f(x) + g(A x)$, và $F$ lồi, vì $(x, u) \mapsto A x - u$ tuyến tính. Với $x$ cố định, ánh xạ $u \mapsto w = A x - u$ là một song ánh của $Z$. Vậy
$$ F^*(0, y) = \sup_{x, w} \big( \langle A x - w, y \rangle - f(x) - g(w) \big) = f^*(A^* y) + g^*(-y) . $$
Supremum tách thành hai supremum, vì $\langle A x, y \rangle = \langle x, A^* y \rangle$ và cả hai đều $> -\infty$. Vậy bài toán đối ngẫu của @def:frdl-perturbation-function là bài toán $d$ của @eq:frdl-fr-values, và $d \le p$ theo @prop:frdl-value-biconjugate.

Bây giờ cho $x_0$ như trong giả thiết. Khi đó $p \le f(x_0) + g(A x_0) < +\infty$. Nếu $p = -\infty$, thì $d \le p$ buộc giá trị phải là $-\infty$ tại mọi $y$. Giả sử $p$ hữu hạn. Tính liên tục của $g$ tại $A x_0$ cho một $r > 0$ với $g(w) \le g(A x_0) + 1$ khi $\lVert w - A x_0 \rVert < r$. Vậy với $\lVert u \rVert < r$, $F(x_0, u) = f(x_0) + g(A x_0 - u) \le f(x_0) + g(A x_0) + 1$. Phần 2 của @thm:frdl-stability cho $\partial v(0) \ne \emptyset$. Theo phần 1, mỗi $\bar y \in \partial v(0)$ có giá trị đối ngẫu $p$.
:::

Đẳng thức $d = p$, cùng với việc giá trị đối ngẫu đạt được, là **đối ngẫu Fenchel-Rockafellar**. Tính liên tục của $g$ chỉ dùng để làm cho $F(x_0, \cdot)$ bị chặn trên gần $0$, và ta không cần tính đầy đủ hay tính đóng nào. Vai trò của hai hàm khác nhau: $g$ phải liên tục tại $A x_0$, còn $x_0$ chỉ cần thuộc $\operatorname{dom} f$.

Với $A = I$, định lý là [[fenchel-duality|đối ngẫu Fenchel]] trên một không gian định chuẩn: $\inf (f + g) = \max_y (-f^*(y) - g^*(-y))$.

::: corollary cor:frdl-optimality (Điều kiện tối ưu) {lean="none: Mathlib không có liên hợp lồi trong phiên bản mà thư viện này dùng"}
Cho $f$ và $g$ chính thường và lồi, và cho $\bar x \in X$ và $\bar y \in Z^*$. Các điều sau tương đương:

1. $\bar x$ là một nghiệm gốc, $\bar y$ là một nghiệm đối ngẫu, và $p = d$ hữu hạn;
2. $A^* \bar y \in \partial f(\bar x)$ và $-\bar y \in \partial g(A \bar x)$.

Ta không cần điều kiện chính quy nào của ràng buộc.
:::

::: proof
Vì $\langle \bar x, A^* \bar y \rangle + \langle A \bar x, -\bar y \rangle = 0$,
$$ f(\bar x) + g(A \bar x) + f^*(A^* \bar y) + g^*(-\bar y) = \big[ f(\bar x) + f^*(A^* \bar y) - \langle \bar x, A^* \bar y \rangle \big] + \big[ g(A \bar x) + g^*(-\bar y) - \langle A \bar x, -\bar y \rangle \big] . $$
Theo bất đẳng thức Fenchel-Young, mỗi biểu thức trong ngoặc vuông thuộc $[0, +\infty]$, và theo @prop:cvsd-inverse nó bằng $0$ khi và chỉ khi hệ thức tương ứng của điều 2 đúng. Vậy điều 2 đúng khi và chỉ khi giá trị gốc tại $\bar x$ bằng giá trị đối ngẫu tại $\bar y$. Theo đối ngẫu yếu, đây chính là điều 1.
:::

Với bài toán mở đầu, lấy $X = \mathbb{R}^4$, $Z = \mathbb{R}^3$, $f(u) = \frac12 \lVert u - b \rVert^2$, $g = \lambda \lVert \cdot \rVert_1$ và $A = D$. Ở đây $f^*(w) = \langle b, w \rangle + \frac12 \lVert w \rVert^2$ và $g^*$ là hàm chỉ của $\{ \lVert y \rVert_\infty \le \lambda \}$. Với $y = -p$, giá trị đối ngẫu là $\frac12 \lVert b \rVert^2 - \frac12 \lVert b - D^{\mathsf T} p \rVert^2$, tức là hàm $Q$ của @eq:frdl-opening-dual. Các hệ thức của @cor:frdl-optimality trở thành $-D^{\mathsf T} p = \bar u - b$ và $p \in \lambda \, \partial \lVert \cdot \rVert_1 (D \bar u)$, và đó là @eq:frdl-opening-relations. Vì $g$ liên tục, có một chứng chỉ chính xác $p$ với mọi $b$ và mọi $\lambda \ge 0$.

## Khoảng cách tới một tập lồi

Hàm tựa của một tập $C \subseteq X$ là $\sigma_C(y) = \sup_{c \in C} \langle c, y \rangle$ với $y \in X^*$. Nó là hàm liên hợp của $\iota_C$.

::: corollary cor:frdl-distance (Khoảng cách là một giá trị lớn nhất) {lean="none: Mathlib không có liên hợp lồi trong phiên bản mà thư viện này dùng"}
Cho $C \subseteq X$ khác rỗng và lồi, và cho $x_0 \in X$. Khi đó
$$ \operatorname{dist}(x_0, C) = \max_{y \in X^*, \, \lVert y \rVert \le 1} \big( \langle x_0, y \rangle - \sigma_C(y) \big) , $$ {#eq:frdl-distance}
và giá trị lớn nhất đạt được.
:::

::: proof
Lấy $Z = X$, $A = I$, $f = \iota_C$ và $g(x) = \lVert x_0 - x \rVert$. Khi đó $p = \operatorname{dist}(x_0, C)$ hữu hạn, và $g$ liên tục khắp nơi. Với $w = x - x_0$,
$$ g^*(z) = \langle x_0, z \rangle + \sup_{w} \big( \langle w, z \rangle - \lVert w \rVert \big) = \langle x_0, z \rangle + \iota_{\{ \lVert z \rVert \le 1 \}}(z) . $$
Vậy $-f^*(y) - g^*(-y) = \langle x_0, y \rangle - \sigma_C(y)$ với $\lVert y \rVert \le 1$, và bằng $-\infty$ trong trường hợp khác. Áp dụng @thm:frdl-fenchel-rockafellar.
:::

Với hình cầu $C = \{ \lVert c \rVert \le r \}$ và $\lVert x_0 \rVert > r$, ta có $\sigma_C(y) = r \lVert y \rVert$, và một phiếm hàm đạt chuẩn $y$ của $x_0$ (@thm:hahn-norming) cho khoảng cách $\lVert x_0 \rVert - r$. Với một không gian con $M$, $\sigma_M$ là hàm chỉ của linh hóa tử $M^\perp$, và @eq:frdl-distance là @prop:hahn-distance.

Giá trị lớn nhất ở phía đối ngẫu tồn tại, nhưng một điểm gần nhất có thể không tồn tại. Trong $c_0$, cho $a = (2^{-n})_{n \ge 1} \in \ell^1 = c_0^*$ và $C = \{ x : \sum_n 2^{-n} x_n = 1 \}$. Mỗi $x \in C$ có $1 = \sum_n 2^{-n} x_n \le \lVert x \rVert_\infty$, với đẳng thức chỉ khi mọi $x_n = 1$, và dãy này không thuộc $c_0$. Các điểm có $N$ số một rồi toàn số không, được co giãn để vào $C$, có chuẩn $1/(1 - 2^{-N}) \to 1$. Vậy $\operatorname{dist}(0, C) = 1$, và không điểm nào của $C$ đạt khoảng cách này. Ở phía đối ngẫu, $\sigma_C(y)$ chỉ hữu hạn với $y = t a$, và khi đó nó bằng $t$. Giá trị lớn nhất của $-t$ trên $\lvert t \rvert \lVert a \rVert_1 \le 1$ là $1$, tại $y = -a$.

## Khi điều kiện chính quy không được thỏa mãn

Cho $f(x) = -\sqrt{x}$ với $x \ge 0$ và $f = +\infty$ với $x < 0$, và cho $g = \iota_{(-\infty, 0]}$, trên $X = Z = \mathbb{R}$ với $A = I$. Chỉ $x = 0$ chấp nhận được, nên $p = 0$. Hàm $g$ chỉ hữu hạn và liên tục trên $(-\infty, 0)$, và khoảng này không gặp $\operatorname{dom} f$, nên định lý không áp dụng được. Ở đây $f^*(y) = 1/(4 \lvert y \rvert)$ với $y < 0$, $f^* = +\infty$ với $y \ge 0$, và $g^*(z) = 0$ với $z \ge 0$, $+\infty$ với $z < 0$. Vậy giá trị đối ngẫu là $-1/(4 \lvert y \rvert)$ với $y < 0$ và là $-\infty$ trong trường hợp khác. Do đó $d = 0 = p$, nhưng không $y$ nào đạt giá trị này. Hàm giá trị $v(u) = \inf \{ -\sqrt{x} : 0 \le x \le u \} = -\sqrt{u}$ có độ dốc vô hạn tại $0$, nên $\partial v(0) = \emptyset$, đúng như phần 1 của @thm:frdl-stability dự báo.

::: check chk:frdl-theorem
Trong mặt phẳng Euclid, cho $C$ là hình cầu đơn vị đóng và $x_0 = (3, 4)$. (a) Tính $\operatorname{dist}(x_0, C)$ từ @eq:frdl-distance, và tìm điểm cực đại $y$. (b) Kiểm tra các hệ thức của @cor:frdl-optimality tại điểm gần nhất.
:::
