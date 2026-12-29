---
title: "Phép nhiễu và hàm giá trị"
source: content/C17-convex-analysis/04-fenchel-rockafellar/02-frdl-perturbation.md
source_hash: "d44756ef"
translator: agent
reviewed_by: ""
---

Cực tiểu hóa $x^2$ trên các số thực $x \ge 1$. Đáp số là $1$. Bây giờ ta dịch chuyển ràng buộc: với một số thực $u$, cực tiểu hóa $x^2$ trên $x \ge 1 - u$. Giá trị nhỏ nhất là $v(u) = \max(1 - u, 0)^2$. Độ dốc $v'(0) = -2$ cho biết đáp số thay đổi nhanh đến mức nào theo ràng buộc; sai khác một dấu, nó là nhân tử. Trong trường hợp tổng quát, ta nhúng một bài toán vào một họ, và bài toán đối ngẫu là liên hợp của giá trị của họ đó.

Trong mục này $X$ là một không gian vectơ thực, và $(U, Y)$ là một cặp đối ngẫu (@def:csep-dual-pair). Trên $U$ ta dùng một tôpô lồi địa phương bất kỳ có không gian đối ngẫu là $Y$, chẳng hạn $\sigma(U, Y)$. Mọi tôpô như vậy có cùng các tập lồi đóng (@cor:csep-mazur).

## Bài toán đối ngẫu của một bài toán bị nhiễu

::: definition def:frdl-perturbation-function (Hàm nhiễu, hàm giá trị và bài toán đối ngẫu) {lean="none: Mathlib không có liên hợp lồi trong phiên bản mà thư viện này dùng"}
Một **hàm nhiễu** của bài toán cực tiểu hóa $\varphi \colon X \to \overline{\mathbb{R}}$ là một hàm $F \colon X \times U \to \overline{\mathbb{R}}$ với $F(x, 0) = \varphi(x)$ với mọi $x$. Giá trị gốc và hàm giá trị là $p = \inf_{x \in X} F(x, 0)$ và $v(u) = \inf_{x \in X} F(x, u)$. Với $y \in Y$ đặt
$$ F^*(0, y) = \sup_{x \in X, \, u \in U} \big( \langle u, y \rangle - F(x, u) \big) . $$ {#eq:frdl-partial-conjugate}
Bài toán đối ngẫu là cực đại hóa $-F^*(0, y)$ trên $y \in Y$, và giá trị của nó là $d = \sup_{y \in Y} \big( -F^*(0, y) \big)$. Một $y$ với $-F^*(0, y) = d$ là một nghiệm đối ngẫu.
:::

Vậy $p = v(0)$. Các quy ước của @def:lcvf-conjugate được áp dụng: $t - (\pm\infty) = \mp\infty$ và $\sup \emptyset = -\infty$. Nếu $X$ thuộc một cặp đối ngẫu $(X, X')$, thì $F^*(0, y)$ là giá trị của hàm liên hợp của $F$ tại $(0, y) \in X' \times Y$. Ta không cần tôpô nào trên $X$.

Trong trường hợp nhỏ ở trên, $X = U = Y = \mathbb{R}$ và $F(x, u) = x^2 + \iota_{[1 - u, \infty)}(x)$. Với $y > 0$, cho $u \to \infty$: khi đó $F^*(0, y) = +\infty$. Với $y \le 0$, giá trị $u$ tốt nhất là $1 - x$, nên $F^*(0, y) = \sup_{x} \big( (1 - x) y - x^2 \big) = y + \frac{y^2}{4}$. Giá trị đối ngẫu $-y - y^2/4$ có giá trị lớn nhất $1$ tại $y = -2$. Vậy $d = p = 1$, và nghiệm đối ngẫu là $v'(0) = -2$.

::: proposition prop:frdl-value-biconjugate (Đối ngẫu là song liên hợp của hàm giá trị) {lean="none: Mathlib không có liên hợp lồi trong phiên bản mà thư viện này dùng"}
Với mọi hàm nhiễu $F$, $v^*(y) = F^*(0, y)$ với mọi $y \in Y$. Do đó $d = v^{**}(0) \le v(0) = p$.
:::

::: proof
Với $t$ thực, $s \mapsto t - s$ là một song ánh giảm của $\overline{\mathbb{R}}$, nên $t - \inf_x F(x, u) = \sup_x (t - F(x, u))$. Với $t = \langle u, y \rangle$, điều này cho
$$ v^*(y) = \sup_{u} \big( \langle u, y \rangle - v(u) \big) = \sup_{u} \sup_{x} \big( \langle u, y \rangle - F(x, u) \big) = F^*(0, y) . $$
Khi đó $d = \sup_y \big( \langle 0, y \rangle - v^*(y) \big) = v^{**}(0)$, và $v^{**} \le v$ theo tính chất 5 sau @def:lcvf-conjugate.
:::

Bất đẳng thức $d \le p$ là đối ngẫu yếu. Ta cũng thấy nó trực tiếp: $-F^*(0, y) \le F(x, 0) - \langle 0, y \rangle = F(x, 0)$ với mọi $x$ và $y$.

Tính lồi truyền từ $F$ sang $v$. Vì $v(u) < t$ khi và chỉ khi $F(x, u) < t$ với một $x$ nào đó, trên đồ thị ngặt $\{ (u, t) : v(u) < t \}$ của $v$ là ảnh của trên đồ thị ngặt của $F$ qua $(x, u, t) \mapsto (u, t)$. Một trên đồ thị ngặt lồi khi và chỉ khi trên đồ thị lồi: ta dịch tọa độ thứ hai một $\varepsilon$ nhỏ. Do đó $v$ lồi nếu $F$ lồi, kể cả khi $v$ nhận giá trị $-\infty$.

## Khi hai giá trị bằng nhau

Theo @prop:frdl-value-biconjugate, khe $p - d$ là khe giữa $v(0)$ và $v^{**}(0)$, và Chương 2 cho biết khi nào hai số này trùng nhau. Vậy ta xét $v$ gần $0$.

::: proposition prop:frdl-no-gap (Không có khe và hàm giá trị) {lean="none: Mathlib không có liên hợp lồi trong phiên bản mà thư viện này dùng"}
Cho $F$ lồi. Nếu $v(u_1) = -\infty$ với một $u_1$ nào đó, thì $d = -\infty$. Hơn nữa:

1. Nếu $p = -\infty$, thì $d = p$.
2. Nếu $p$ hữu hạn, thì $d = p$ khi và chỉ khi $v$ nửa liên tục dưới tại $0$.
3. Nếu $p = +\infty$, thì $d = p$ khi và chỉ khi $v$ nửa liên tục dưới tại $0$ và có một cận dưới afin liên tục.
:::

::: proof
Nếu $v(u_1) = -\infty$, thì $v^* \equiv +\infty$ theo tính chất 2 sau @def:lcvf-conjugate, nên $d = -\infty$. Phần 1 suy ra từ $d \le p$.

Theo @eq:lcvf-closure, $v$ nửa liên tục dưới tại $0$ khi và chỉ khi $\operatorname{cl} v(0) = v(0)$. Vì $\operatorname{epi} v$ lồi, $\operatorname{cl} v$ là như nhau với mọi tôpô mà ta xét trên $U$. Mỗi cận dưới afin liên tục của $v$ nửa liên tục dưới, nên nó nằm dưới $\operatorname{cl} v$ (@prop:lcvf-closure). Do đó $v^* = (\operatorname{cl} v)^*$, và
$$ v^{**} \le \operatorname{cl} v \le v , $$ {#eq:frdl-closure-chain}
vì $v^{**}$ là một supremum của các cận dưới afin liên tục của $v$.

Phần 2. Giả sử $v$ nửa liên tục dưới tại $0$. Khi đó $\operatorname{cl} v(0) = p$ hữu hạn, nên hàm lồi đóng $\operatorname{cl} v$ không bao giờ nhận giá trị $-\infty$ (@prop:lcvf-improper). Vậy $\operatorname{cl} v \in \Gamma_0(U)$, và định lý Fenchel-Moreau (@thm:lcvf-fenchel-moreau) cho $v^{**} = (\operatorname{cl} v)^{**} = \operatorname{cl} v$. Tại $0$, đẳng thức này trở thành $d = p$. Ngược lại, nếu $d = p$, thì @eq:frdl-closure-chain tại $0$ cho $\operatorname{cl} v(0) = v(0)$.

Phần 3. Giả sử $d = +\infty$. Khi đó $\operatorname{cl} v(0) = +\infty = v(0)$ theo @eq:frdl-closure-chain. Ngoài ra $v^*(y) < +\infty$ với một $y$ nào đó, và $u \mapsto \langle u, y \rangle - v^*(y)$ là một cận dưới afin liên tục của $v$ (nếu $v^*(y) = -\infty$, lấy một hàm afin liên tục bất kỳ, vì khi đó $v \equiv +\infty$). Ngược lại, giả sử $v$ nửa liên tục dưới tại $0$ và có một cận dưới afin liên tục. Theo @cor:lcvf-closed-hull, $v^{**}$ là hàm lồi nửa liên tục dưới lớn nhất nằm dưới $v$. Hàm đó chính là $\operatorname{cl} v$, vì hàm này lồi. Vậy $d = \operatorname{cl} v(0) = v(0) = +\infty$.
:::

Phần 3 cần cận dưới afin. Cho $F(x, u) = x$ với $x \in \mathbb{R}$ và $u \ge 1$, và $F(x, u) = +\infty$ với $u < 1$. Khi đó $v = -\infty$ trên $[1, \infty)$ và $v = +\infty$ ở các điểm khác. Vậy $v$ nửa liên tục dưới tại $0$, nhưng $p = +\infty$ và $d = -\infty$.

Mệnh đề đòi hỏi $F$ lồi, chứ không đòi hỏi $F \in \Gamma_0$. Chương này không bao giờ dùng $F^{**} = F$, điều cần có để thấy bài toán gốc là đối ngẫu của bài toán đối ngẫu [@ekelandtemam1999, Chapter III]. @fig:frdl-value cho thấy một khe xuất phát từ một $F$ lồi đóng, nên tính đóng của $F$ không khép được khe.

::: figure fig:frdl-value {fig=c17-frdl-value width=0.95}
(a) Hàm giá trị của @ex:frdl-gap: $v = +\infty$ với $u < 0$, $v(0) = 1$ và $v = 0$ với $u > 0$. Song liên hợp của nó bằng $0$ trên $[0, \infty)$, nên $d = 0 < 1 = p$. (b) Giá trị $v(u) = \max(1 - u, 0)^2$ của trường hợp nhỏ, và đường thẳng $1 - 2u$ chạm nó tại $0$.
:::

::: example ex:frdl-gap (Một bài toán lồi đóng có khe)
Cho $Q = [0, \infty)^2$, và cho $f(x) = e^{-\sqrt{x_1 x_2}}$ trên $Q$ và $f = +\infty$ ngoài $Q$. Ta khẳng định $f \in \Gamma_0(\mathbb{R}^2)$.

Hàm $\psi(x) = \sqrt{x_1 x_2}$ lõm trên $Q$. Thật vậy, với $x, x' \in Q$ và $\theta \in [0, 1]$, bình phương của $\psi(\theta x + (1 - \theta) x')$ là
$$ \theta^2 x_1 x_2 + (1 - \theta)^2 x_1' x_2' + \theta (1 - \theta) (x_1 x_2' + x_1' x_2) , $$
và $x_1 x_2' + x_1' x_2 \ge 2 \sqrt{x_1 x_2 x_1' x_2'}$. Vậy bình phương này không nhỏ hơn $\big( \theta \psi(x) + (1 - \theta) \psi(x') \big)^2$. Hàm $s \mapsto e^{-s}$ lồi và giảm, nên
$$ f(\theta x + (1 - \theta) x') \le e^{-(\theta \psi(x) + (1 - \theta) \psi(x'))} \le \theta f(x) + (1 - \theta) f(x') . $$
Vậy $f$ lồi, và nó nửa liên tục dưới, vì nó liên tục trên tập đóng $Q$.

Làm nhiễu ràng buộc $x_1 = 0$: cho $F(x, u) = f(x) + \iota_{\{0\}}(x_1 - u)$ trên $\mathbb{R}^2 \times \mathbb{R}$. Khi đó $F$ lồi và nửa liên tục dưới. Với $u < 0$, không điểm nào của $Q$ có $x_1 = u$, nên $v(u) = +\infty$. Tại $u = 0$, mỗi $x$ chấp nhận được có $f(x) = e^0 = 1$, nên $v(0) = 1$. Với $u > 0$, cho $x_2 \to \infty$: khi đó $v(u) = 0$, và không $x$ nào đạt giá trị này. Vậy
$$ v^*(y) = \max \Big( {-1}, \sup_{u > 0} u y \Big) = \begin{cases} 0 , & y \le 0 , \\ +\infty , & y > 0 . \end{cases} $$
Do đó $d = 0 < 1 = p$, và mỗi $y \le 0$ là một nghiệm đối ngẫu. Đúng như phần 2 của @prop:frdl-no-gap dự báo, $v$ không nửa liên tục dưới tại $0$.
:::

## Nghiệm đối ngẫu và tính ổn định

Một nghiệm đối ngẫu đo xem giá trị thay đổi ra sao khi bài toán dịch chuyển. Định lý sau phát biểu chính xác điều này, và nó cho cách thông dụng để loại trừ một khe.

::: theorem thm:frdl-stability (Nghiệm đối ngẫu và tính ổn định) {lean="none: Mathlib không có liên hợp lồi trong phiên bản mà thư viện này dùng"}
Cho $F$ là một hàm nhiễu với $p$ hữu hạn.

1. Một vectơ $y \in Y$ có $-F^*(0, y) = p$ khi và chỉ khi $y \in \partial v(0)$, tức là khi $v(u) \ge v(0) + \langle u, y \rangle$ với mọi $u \in U$. Vậy $\partial v(0) \ne \emptyset$ khi và chỉ khi $d = p$ và bài toán đối ngẫu có nghiệm, và khi đó $\partial v(0)$ là tập các nghiệm đối ngẫu.
2. Cho $U$ là một không gian định chuẩn và $Y = U^*$. Giả sử $F$ lồi, và $v$ bị chặn trên trên một hình cầu quanh $0$. Điều này đúng chẳng hạn khi $u \mapsto F(x_0, u)$ bị chặn trên gần $0$ với một $x_0$ nào đó. Khi đó $\partial v(0) \ne \emptyset$. Vậy $d = p$, và bài toán đối ngẫu có nghiệm.
:::

::: proof
Phần 1. Theo @prop:frdl-value-biconjugate, $-F^*(0, y) \ge p$ nghĩa là $\langle u, y \rangle - v(u) \le -v(0)$ với mọi $u$. Đây là bất đẳng thức dưới gradient. Theo đối ngẫu yếu, $-F^*(0, y) \le p$, nên $\ge$ cũng chính là $=$.

Phần 2. Giả sử $v \le M$ trên $B(0, r)$. Trước hết, $v > -\infty$: nếu $v(u_1) = -\infty$, lấy $s > 0$ với $w = -s u_1 \in B(0, r)$. Khi đó $0 = \frac{1}{1 + s} w + \frac{s}{1 + s} u_1$. Các điểm $(w, M + 1)$ và $(u_1, -N)$ thuộc trên đồ thị ngặt của $v$ với mọi số thực $N$, và tập này lồi. Vậy $v(0) < (M + 1 - s N)/(1 + s)$ với mọi $N$, trái với $v(0) = p \in \mathbb{R}$.

Vậy $v \colon U \to (-\infty, +\infty]$ lồi và bị chặn trên gần $0$. Theo @thm:lcvf-lipschitz, $0 \in \operatorname{int} \operatorname{dom} v$ và $v$ liên tục tại $0$. Công thức max (@thm:cvsd-max-formula) cho $\partial v(0) \ne \emptyset$, và phần 1 kết thúc chứng minh.
:::

Phần 2 chỉ đòi hỏi ở bài toán gốc rằng có một điểm $x_0$ vẫn chấp nhận được, với chi phí bị chặn, dưới mọi phép nhiễu nhỏ. Điều kiện Slater của C4 (@thm:kkt-convex-slater) là một trường hợp của nó (@sec:frdl-lagrange).

::: check chk:frdl-perturbation
Cho $F(x, u) = x^2 + \iota_{\{0\}}(x - 1 - u)$ trên $\mathbb{R} \times \mathbb{R}$. (a) Tính $p$, $v$ và $-F^*(0, y)$. (b) Tìm nghiệm đối ngẫu và kiểm tra rằng nó là $v'(0)$.
:::
