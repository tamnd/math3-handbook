---
title: "Toán tử đơn điệu và toán tử đơn điệu cực đại"
source: content/C17-convex-analysis/05-monotone-operators/02-mxmn-monotone.md
source_hash: "7a902685"
translator: agent
reviewed_by: ""
---

Trên $\mathbb{R}$, xét hàm dấu $s(x) = x / \lvert x \rvert$ với $x \ne 0$, không có giá trị tại $0$. Đồ thị của nó đi lên, và phương trình $x + s(x) = y$ không có nghiệm với $\lvert y \rvert \le 1$. Bây giờ thêm đoạn thẳng đứng $\{ 0 \} \times [-1, 1]$ vào đồ thị. Đồ thị vẫn đi lên, và phương trình $x + s(x) \ni y$ có đúng một nghiệm với mỗi $y$. Mục này chứng tỏ rằng đồ thị thứ hai không thể nới thành một đồ thị đi lên lớn hơn, và đó chính là lý do.

## Toán tử và đồ thị của chúng

Một toán tử đa trị $A \colon H \rightrightarrows H$ cho mỗi $x \in H$ một tập $A x \subseteq H$. Ta đồng nhất $A$ với đồ thị của nó
$$ \operatorname{gra} A = \{ (x, u) \in H \times H : u \in A x \} . $$
Miền hữu hiệu là $\operatorname{dom} A = \{ x : A x \ne \emptyset \}$, miền giá trị là $\operatorname{ran} A = \bigcup_x A x$, và các không điểm tạo thành $\operatorname{zer} A = \{ x : 0 \in A x \}$. Toán tử ngược $A^{-1}$ có đồ thị $\{ (u, x) : (x, u) \in \operatorname{gra} A \}$, nên nó luôn tồn tại. Ta đặt $(A + B) x = A x + B x = \{ u + v : u \in A x, \ v \in B x \}$ và $(\lambda A) x = \{ \lambda u : u \in A x \}$. Một ánh xạ $T \colon D \to H$ là toán tử với $T x = \{ T(x) \}$ khi $x \in D$ và $T x = \emptyset$ trong trường hợp khác. Tích $H \times H$ là một không gian Hilbert với $\langle (x, u), (y, v) \rangle = \langle x, y \rangle + \langle u, v \rangle$.

::: definition def:mxmn-monotone (Toán tử đơn điệu) {lean="none: Mathlib không có toán tử đơn điệu đa trị trên một không gian Hilbert"}
Một toán tử $A \colon H \rightrightarrows H$ là một **toán tử đơn điệu** khi
$$ \langle x - y, u - v \rangle \ge 0 \qquad \text{với mọi } (x, u), (y, v) \in \operatorname{gra} A . $$ {#eq:mxmn-monotone}
:::

Có nhiều ví dụ. Một hàm không giảm trên $\mathbb{R}$ là đơn điệu. Phép quay của @sec:mxmn-opening là đơn điệu, với giá trị $0$ trong @eq:mxmn-monotone. Một ma trận $M$ với $\langle M x, x \rangle \ge 0$ với mọi $x$ là đơn điệu. Với $f$ lồi, toán tử $\partial f$ là đơn điệu: cộng hai bất đẳng thức $f(y) \ge f(x) + \langle y - x, u \rangle$ và $f(x) \ge f(y) + \langle x - y, v \rangle$. Nếu $A$ và $B$ đơn điệu, thì $A^{-1}$, $A + B$ và $\lambda A$ với $\lambda \ge 0$ cũng đơn điệu.

::: definition def:mxmn-maximal (Toán tử đơn điệu cực đại) {lean="none: Mathlib không có toán tử đơn điệu đa trị trên một không gian Hilbert"}
Một toán tử đơn điệu $A$ là một **toán tử đơn điệu cực đại** khi không có toán tử đơn điệu nào có đồ thị chứa thực sự $\operatorname{gra} A$. Một cách tương đương: nếu $(x, u) \in H \times H$ thỏa mãn $\langle x - a, u - b \rangle \ge 0$ với mọi $(a, b) \in \operatorname{gra} A$, thì $(x, u) \in \operatorname{gra} A$.
:::

Hai dạng này trùng nhau. Một cặp $(x, u)$ có tính chất đó có thể được thêm vào đồ thị, và đồ thị lớn hơn vẫn đơn điệu. Toán tử rỗng, với $\operatorname{gra} A = \emptyset$, là đơn điệu, và nó không cực đại: $\{ (0, 0) \}$ là một đồ thị đơn điệu lớn hơn. Vậy một toán tử đơn điệu cực đại có miền hữu hiệu khác rỗng. Trên $\mathbb{R}$, hàm dấu không có đoạn thẳng đứng là đơn điệu và không cực đại, vì có thể thêm $(0, 0)$. Khi có đoạn đó, nó là $\partial \lvert \cdot \rvert$, và @thm:mxmn-subdifferential chứng minh rằng nó cực đại.

::: proposition prop:mxmn-closed-graph (Các giá trị và các giới hạn của một toán tử cực đại) {lean="none: Mathlib không có toán tử đơn điệu đa trị trên một không gian Hilbert"}
Cho $A$ đơn điệu cực đại.

1. Với mỗi $x$, tập $A x$ đóng và lồi. Tập $\operatorname{zer} A$ cũng vậy.
2. Cho $(x_n, u_n) \in \operatorname{gra} A$. Nếu $x_n \to x$ và $u_n \rightharpoonup u$, hoặc nếu $x_n \rightharpoonup x$ và $u_n \to u$, thì $(x, u) \in \operatorname{gra} A$.
:::

::: proof
(1) Theo tính cực đại, $A x = \bigcap_{(a, b) \in \operatorname{gra} A} \{ u : \langle x - a, u - b \rangle \ge 0 \}$. Mỗi tập trong giao này là $H$ khi $a = x$, và là một nửa không gian đóng trong trường hợp khác. Tương tự, $\operatorname{zer} A = \bigcap_{(a, b)} \{ x : \langle x - a, -b \rangle \ge 0 \}$, một giao của các nửa không gian đóng và của các bản sao của $H$.

(2) Cho $x_n \to x$ và $u_n \rightharpoonup u$, và cố định $(a, b) \in \operatorname{gra} A$. Khi đó
$$ 0 \le \langle x_n - a, u_n - b \rangle = \langle x - a, u_n - b \rangle + \langle x_n - x, u_n - b \rangle . $$
Số hạng thứ nhất dần tới $\langle x - a, u - b \rangle$. Dãy $(u_n)$ bị chặn theo @prop:wtop-bounded, nên số hạng thứ hai không vượt quá $\lVert x_n - x \rVert \sup_n \lVert u_n - b \rVert$, và cận này dần tới $0$. Do đó $\langle x - a, u - b \rangle \ge 0$ với mọi $(a, b) \in \operatorname{gra} A$, và tính cực đại cho $(x, u) \in \operatorname{gra} A$. Trường hợp kia cũng như vậy, với vai trò của hai thừa số đổi cho nhau.
:::

Trong (2), bạn không thể chỉ giả thiết rằng cả hai dãy hội tụ yếu. @sec:mxmn-splitting cần một kết quả thay thế cho trường hợp này.

## Hàm Fitzpatrick

Một đồ thị đơn điệu nói rằng $\langle x - a, u - b \rangle \ge 0$ với các cặp thuộc đồ thị. Hàm sau đây biến điều này thành một hàm lồi trên $H \times H$.

::: definition def:mxmn-fitzpatrick (Hàm Fitzpatrick) {lean="none: Mathlib không có toán tử đơn điệu đa trị trên một không gian Hilbert"}
**Hàm Fitzpatrick** của một toán tử $A$ là hàm $F_A \colon H \times H \to [-\infty, +\infty]$ với
$$ F_A(x, u) = \sup_{(a, b) \in \operatorname{gra} A} \bigl( \langle x, b \rangle + \langle a, u \rangle - \langle a, b \rangle \bigr) = \langle x, u \rangle - \inf_{(a, b) \in \operatorname{gra} A} \langle x - a, u - b \rangle . $$ {#eq:mxmn-fitzpatrick}
:::

Hai dạng này trùng nhau vì $\langle x - a, u - b \rangle = \langle x, u \rangle - \langle x, b \rangle - \langle a, u \rangle + \langle a, b \rangle$. Với toán tử rỗng, $F_A \equiv -\infty$.

::: proposition prop:mxmn-fitzpatrick (Bất đẳng thức Fitzpatrick) {lean="none: Mathlib không có toán tử đơn điệu đa trị trên một không gian Hilbert"}
Cho $A$ đơn điệu với $\operatorname{gra} A \ne \emptyset$.

1. $F_A$ lồi và nửa liên tục dưới, và $F_A(x, u) = \langle x, u \rangle$ với $(x, u) \in \operatorname{gra} A$. Vậy $F_A \in \Gamma_0(H \times H)$.
2. Nếu $A$ đơn điệu cực đại, thì $F_A(x, u) \ge \langle x, u \rangle$ với mọi $(x, u) \in H \times H$, và dấu bằng xảy ra khi và chỉ khi $(x, u) \in \operatorname{gra} A$.
:::

::: proof
(1) Với $(a, b)$ cố định, ánh xạ $(x, u) \mapsto \langle x, b \rangle + \langle a, u \rangle - \langle a, b \rangle$ là afin và liên tục. Trên đồ thị của supremum của các ánh xạ như vậy là một giao của các nửa không gian đóng, nên supremum đó lồi và nửa liên tục dưới. Vì đồ thị khác rỗng, $F_A > -\infty$ ở mọi nơi. Với $(x, u) \in \operatorname{gra} A$, tính đơn điệu cho $\langle x - a, u - b \rangle \ge 0$ với mọi $(a, b)$ thuộc đồ thị, và giá trị này bằng $0$ tại $(a, b) = (x, u)$. Vậy infimum trong @eq:mxmn-fitzpatrick bằng $0$, và $F_A(x, u) = \langle x, u \rangle$ hữu hạn.

(2) Cho $(x, u) \notin \operatorname{gra} A$. Theo tính cực đại, có $(a, b) \in \operatorname{gra} A$ với $\langle x - a, u - b \rangle < 0$, nên infimum là số âm và $F_A(x, u) > \langle x, u \rangle$. Trên đồ thị, (1) cho dấu bằng.
:::

Khi thiếu tính cực đại, bất đẳng thức có thể không còn đúng. Trên $\mathbb{R}$, cho $\operatorname{gra} A = \{ (0, 0) \}$. Khi đó $F_A \equiv 0$, và hàm này nằm dưới $x u$ tại $(1, 1)$.

## Định lý Minty

Với hàm dấu, phương trình $x + A x \ni y$ có nghiệm với mỗi $y$ khi và chỉ khi đồ thị là cực đại. Đây là một sự kiện tổng quát.

::: theorem thm:mxmn-minty (Định lý Minty) {lean="none: Mathlib không có toán tử đơn điệu đa trị trên một không gian Hilbert"}
Cho $A \colon H \rightrightarrows H$ đơn điệu. Khi đó $A$ đơn điệu cực đại khi và chỉ khi $\operatorname{ran}(I + A) = H$.
:::

Kế hoạch của chứng minh. Chiều "khi" là một phép tính ngắn. Với chiều "chỉ khi", ta có thể tịnh tiến điểm đã cho về $0$, nên ta cần $(a, b) \in \operatorname{gra} A$ với $a + b = 0$. Ta áp dụng định lý Fenchel-Rockafellar cho $F_A$ và một hàm bậc hai trên $H \times H$. Bài toán đối ngẫu có một nghiệm $(y, v)$, và @prop:mxmn-fitzpatrick buộc $v = -y$ và $(-y, y) \in \operatorname{gra} A$.

::: proof
"Khi". Cho $\operatorname{ran}(I + A) = H$, và cho $(x, u)$ thỏa mãn $\langle x - a, u - b \rangle \ge 0$ với mọi $(a, b) \in \operatorname{gra} A$. Chọn $(a, b) \in \operatorname{gra} A$ với $a + b = x + u$. Khi đó $u - b = a - x$, và $0 \le \langle x - a, a - x \rangle = -\lVert x - a \rVert^2$. Vậy $x = a$ và $u = b$, và $(x, u) \in \operatorname{gra} A$.

"Chỉ khi". Cho $A$ đơn điệu cực đại, và cho $w \in H$. Toán tử $B$ với $\operatorname{gra} B = \{ (a - w, b) : (a, b) \in \operatorname{gra} A \}$ là đơn điệu cực đại, vì phép tịnh tiến không làm thay đổi các hiệu $a - a'$. Nếu $(a', b) \in \operatorname{gra} B$ có $a' + b = 0$, thì $a = a' + w$ thỏa mãn $a + b = w$ và $b \in A a$. Vậy ta có thể giả sử $w = 0$, và ta cần $(a, b) \in \operatorname{gra} A$ với $a + b = 0$.

Ta dùng @thm:frdl-fenchel-rockafellar trên $X = Y = H \times H$ với ánh xạ đồng nhất. Theo @thm:hilb-riesz-frechet, ta đồng nhất $(H \times H)^*$ với $H \times H$ qua tích trong, và ta tính các hàm liên hợp với tích trong đó. Cho $f = F_A$ và $g(x, u) = \frac12 \lVert x \rVert^2 + \frac12 \lVert u \rVert^2$. Đồ thị của $A$ khác rỗng, nên $f$ chính thường, lồi và nửa liên tục dưới theo @prop:mxmn-fitzpatrick. Hàm $g$ lồi và liên tục ở mọi nơi, nên nó liên tục tại một điểm của $\operatorname{dom} f$. Tách thành bình phương đủ, ta được $g^*(y, v) = \frac12 \lVert y \rVert^2 + \frac12 \lVert v \rVert^2$. Định lý cho $(y, v) \in H \times H$ với
$$ \inf_{(x, u)} \bigl( F_A(x, u) + g(x, u) \bigr) = - F_A^*(y, v) - g^*(-y, -v) . $$
Theo @prop:mxmn-fitzpatrick, $F_A(x, u) + g(x, u) \ge \langle x, u \rangle + \frac12 \lVert x \rVert^2 + \frac12 \lVert u \rVert^2 = \frac12 \lVert x + u \rVert^2 \ge 0$. Vậy vế trái không nhỏ hơn $0$, và
$$ F_A^*(y, v) + \tfrac12 \lVert y \rVert^2 + \tfrac12 \lVert v \rVert^2 \le 0 . $$ {#eq:mxmn-minty-dual}
Trong supremum định nghĩa $F_A^*(y, v)$, chỉ giữ lại các điểm $(a, b) \in \operatorname{gra} A$, tại đó $F_A(a, b) = \langle a, b \rangle$:
$$ F_A^*(y, v) \ge \sup_{(a, b) \in \operatorname{gra} A} \bigl( \langle a, y \rangle + \langle b, v \rangle - \langle a, b \rangle \bigr) = F_A(v, y) \ge \langle v, y \rangle . $$
Bước cuối lại là @prop:mxmn-fitzpatrick. Cùng với @eq:mxmn-minty-dual, điều này cho $\frac12 \lVert y + v \rVert^2 \le 0$, nên $v = -y$. Khi đó chuỗi bất đẳng thức trở thành $-\lVert y \rVert^2 = \langle v, y \rangle \le F_A(v, y) \le F_A^*(y, v) \le -\lVert y \rVert^2$. Vậy $F_A(v, y) = \langle v, y \rangle$, và @prop:mxmn-fitzpatrick cho $(v, y) = (-y, y) \in \operatorname{gra} A$. Cặp $a = -y$, $b = y$ có $a + b = 0$.
:::

@ex:mxmn-derivative ở mục sau dùng định lý này trên một không gian hàm. Dưới đây là một trường hợp tính được bằng tay.

::: example ex:mxmn-ramp (Hàm dốc có một bước nhảy)
Trên $\mathbb{R}$, cho $A x = \{ x - 1 \}$ với $x < 0$, $A 0 = [-1, 1]$ và $A x = \{ x + 1 \}$ với $x > 0$. Đồ thị đi lên, nên $A$ đơn điệu. Với $y \in \mathbb{R}$, phương trình $x + A x \ni y$ có nghiệm $x = (y + 1)/2$ khi $y < -1$, $x = 0$ khi $\lvert y \rvert \le 1$, và $x = (y - 1)/2$ khi $y > 1$. Vậy $\operatorname{ran}(I + A) = \mathbb{R}$, và $A$ đơn điệu cực đại theo @thm:mxmn-minty. Nếu ta thu nhỏ $A 0$ thành $(-1, 1]$, thì với giá trị $y = -1$ không có nghiệm, và toán tử nhỏ hơn này không cực đại.
:::

::: check chk:mxmn-monotone
1. Ánh xạ $x \mapsto x^3$ trên $\mathbb{R}$ có đơn điệu không? Ánh xạ $x \mapsto -x$ thì sao?
2. Tính $F_A$ với $A = I$ trên $H$. Đẳng thức $F_A(x, u) = \langle x, u \rangle$ đúng ở đâu?
3. Cho $A$ đơn điệu trên $\mathbb{R}$ với $\operatorname{dom} A = [0, 1]$ và $A x = \{ 0 \}$ trên tập đó. Tìm một điểm $y$ nằm ngoài $\operatorname{ran}(I + A)$, và một cặp mà bạn có thể thêm vào đồ thị.
:::
