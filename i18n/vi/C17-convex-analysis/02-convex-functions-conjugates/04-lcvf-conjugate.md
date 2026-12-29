---
title: "Hàm liên hợp trên một cặp đối ngẫu"
source: content/C17-convex-analysis/02-convex-functions-conjugates/04-lcvf-conjugate.md
source_hash: "a234a189"
translator: agent
reviewed_by: ""
---

Trên một không gian Banach $X$, các độ dốc là các phần tử của $X^*$, nên hàm liên hợp xác định trên $X^*$, và liên hợp của nó xác định trên $X^{**}$. Làm sao để quay về $X$ khi $X$ không phản xạ? Ta chỉ dùng phép ghép cặp giữa $X$ và $X^*$, nên một cặp đối ngẫu (@def:csep-dual-pair) là khung thích hợp.

Trong mục này, $(X, Y)$ là một cặp đối ngẫu các không gian vectơ thực, với $\sigma(X, Y)$ trên $X$ và $\sigma(Y, X)$ trên $Y$. Theo @thm:csep-dual-pair, các phiếm hàm tuyến tính liên tục trên $X$ là các ánh xạ $x \mapsto \langle x, y \rangle$ với $y \in Y$. Vậy @sec:lcvf-lsc áp dụng được với $Y$ thay cho $X^*$. Một tôpô lồi địa phương trên $X$ với đối ngẫu $Y$ có cùng các tập lồi đóng như $\sigma(X, Y)$ (@cor:csep-mazur), nên nó có cùng tập $\Gamma_0(X)$. Với một không gian định chuẩn $X$ và $Y = X^*$, tôpô chuẩn là một trong các tôpô đó, và $\sigma(X^*, X)$ là [[weak-star-topology|tôpô yếu-sao]].

## Định nghĩa và các tính chất đầu tiên

::: definition def:lcvf-conjugate (Hàm liên hợp trên một cặp đối ngẫu) {lean="none: Mathlib không có liên hợp lồi trong phiên bản mà thư viện này dùng"}
Hàm liên hợp của $f \colon X \to \overline{\mathbb{R}}$ là hàm $f^* \colon Y \to \overline{\mathbb{R}}$ với
$$ f^*(y) = \sup_{x \in X} \big( \langle x, y \rangle - f(x) \big) . $$ {#eq:lcvf-conjugate}
Ở đây $t - (+\infty) = -\infty$ và $t - (-\infty) = +\infty$ với $t$ thực, và $\sup \emptyset = -\infty$. Hàm liên hợp của $g \colon Y \to \overline{\mathbb{R}}$ là $g^*(x) = \sup_{y \in Y} (\langle x, y \rangle - g(y))$, và song liên hợp của $f$ là $f^{**} = (f^*)^*$, một hàm trên $X$.
:::

Trên $\mathbb{R}^n$, đây là [[convex-conjugate|liên hợp lồi]] của C4. Năm tính chất sau có ngay từ định nghĩa.

1. $f^*$ lồi và nửa liên tục dưới đối với $\sigma(Y, X)$, vì là supremum của các hàm $y \mapsto \langle x, y \rangle - f(x)$, mỗi hàm là afin liên tục hoặc là hằng.
2. Nếu $f \equiv +\infty$, thì $f^* \equiv -\infty$. Nếu $f(x_0) = -\infty$ với một $x_0$, thì $f^* \equiv +\infty$. Nếu $f$ chính thường, thì $f^* > -\infty$ khắp nơi.
3. [[fenchel-young-inequality|Bất đẳng thức Fenchel-Young]]: với $f$ chính thường, $f(x) + f^*(y) \ge \langle x, y \rangle$ với mọi $x$ và $y$.
4. Nếu $f \le g$, thì $f^* \ge g^*$.
5. $f^{**} \le f$. Nếu $f(x) = -\infty$, thì $f^* \equiv +\infty$ và $f^{**} \equiv -\infty$. Nếu $f(x)$ hữu hạn, định nghĩa cho $\langle x, y \rangle - f^*(y) \le f(x)$ với mỗi $y$.

Một hàm afin liên tục $x \mapsto \langle x, y \rangle - c$ nằm dưới $f$ khi và chỉ khi $c \ge \langle x, y \rangle - f(x)$ với mọi $x$, tức là khi $c \ge f^*(y)$. Vậy $-f^*(y)$ là tung độ gốc lớn nhất của một cận dưới afin với độ dốc $y$, và
$$ f^{**}(x) = \sup \{ a(x) : a \text{ afin liên tục}, \ a \le f \} . $$ {#eq:lcvf-biconjugate-sup}

::: proposition prop:lcvf-conjugate-rules (Các quy tắc cho hàm liên hợp) {lean="none: Mathlib không có liên hợp lồi trong phiên bản mà thư viện này dùng"}
Cho $f \colon X \to \overline{\mathbb{R}}$, $a \in X$, $b \in Y$, $c \in \mathbb{R}$ và $\lambda > 0$.

1. Nếu $g(x) = f(x - a)$, thì $g^*(y) = f^*(y) + \langle a, y \rangle$.
2. Nếu $g(x) = f(x) + \langle x, b \rangle + c$, thì $g^*(y) = f^*(y - b) - c$.
3. Nếu $g(x) = \lambda f(x)$, thì $g^*(y) = \lambda f^*(y / \lambda)$.
4. Nếu $g(x) = f(\lambda x)$, thì $g^*(y) = f^*(y / \lambda)$.
5. Cho $A \colon X \to X$ và $A^\top \colon Y \to Y$ là các song ánh tuyến tính với $\langle A x, y \rangle = \langle x, A^\top y \rangle$ với mọi $x, y$. Nếu $g = f \circ A$, thì $g^* = f^* \circ (A^\top)^{-1}$.
:::

::: proof
Mỗi quy tắc là một phép đổi biến trong @eq:lcvf-conjugate: $u = x - a$ trong (1), $u = \lambda x$ trong (4), và $u = A x$ trong (5), ở đó $\langle x, y \rangle = \langle A^{-1} u, A^\top w \rangle = \langle u, w \rangle$ với $w = (A^\top)^{-1} y$. Trong (2), số hạng $\langle x, b \rangle$ được gộp vào $\langle x, y - b \rangle$, và trong (3), $\lambda$ được đưa ra ngoài supremum.
:::

## Định lý Fenchel-Moreau

**Định lý Fenchel-Moreau** cho biết những hàm nào bằng song liên hợp của chúng.

::: theorem thm:lcvf-fenchel-moreau (Định lý Fenchel-Moreau) {lean="none: Mathlib không có liên hợp lồi trong phiên bản mà thư viện này dùng"}
Cho $f \colon X \to \overline{\mathbb{R}}$. Khi đó $f = f^{**}$ khi và chỉ khi $f \in \Gamma_0(X)$, hoặc $f \equiv +\infty$, hoặc $f \equiv -\infty$. Nói riêng, $f \mapsto f^*$ là một song ánh từ $\Gamma_0(X)$ lên $\Gamma_0(Y)$, với ánh xạ ngược $g \mapsto g^*$.
:::

::: proof
Trước hết ta chứng minh rằng mỗi hàm liên hợp $h = g^*$ của một hàm $g \colon Y \to \overline{\mathbb{R}}$ thuộc $\Gamma_0(X)$ hoặc là hằng $\pm \infty$. Theo tính chất 1, $h$ lồi và nửa liên tục dưới. Nếu $g$ nhận giá trị $-\infty$, thì $h \equiv +\infty$. Nếu $g \equiv +\infty$, thì $h \equiv -\infty$. Trong trường hợp còn lại, $g$ chính thường, và $h > -\infty$ khắp nơi theo tính chất 2. Khi đó $h$ hoặc thuộc $\Gamma_0(X)$ hoặc là hằng $+\infty$. Áp dụng cho $g = f^*$, điều này chứng minh rằng $f = f^{**}$ buộc một trong ba trường hợp xảy ra.

Ngược lại, nếu $f \equiv +\infty$, thì $f^* \equiv -\infty$ và $f^{**} \equiv +\infty$. Nếu $f \equiv -\infty$, thì $f^* \equiv +\infty$ và $f^{**} \equiv -\infty$. Cho $f \in \Gamma_0(X)$. Theo @thm:lcvf-affine, $f$ là supremum của các cận dưới afin liên tục của nó, và theo @eq:lcvf-biconjugate-sup supremum này là $f^{**}$.

Với khẳng định cuối, $f \in \Gamma_0(X)$ có một cận dưới afin liên tục $\langle \cdot, y_0 \rangle - c$, nên $f^*(y_0) \le c$. Cùng với tính chất 2, $f^*$ chính thường, nên $f^* \in \Gamma_0(Y)$. Điều này cũng đúng khi đổi vai trò của $X$ và $Y$, và $f^{**} = f$ cho thấy hai ánh xạ là ngược của nhau.
:::

::: example ex:lcvf-fenchel-moreau-fails (Hai hàm có cùng hàm liên hợp)
Trên $\mathbb{R}$, cho $f = \iota_{(0, 1)}$ và $g = \iota_{[0, 1]}$. Cả hai có hàm liên hợp $\max(y, 0)$, nên $f^{**} = g^{**} = g$. Hàm $f$ lồi và chính thường nhưng không nửa liên tục dưới, và $f \ne f^{**}$. Hàm $h(x) = -x^2$ nửa liên tục dưới và không lồi: ở đây $h^* \equiv +\infty$, nên $h^{**} \equiv -\infty \ne h$.
:::

## Bao lồi đóng

$f^{**}$ là gì khi $f$ không thuộc $\Gamma_0(X)$? Bao lồi đóng $\overline{\operatorname{co}} f$ của $f \colon X \to \overline{\mathbb{R}}$ là supremum của mọi hàm lồi nửa liên tục dưới $g \le f$. Trên đồ thị của nó là giao của các tập $\operatorname{epi} g$, nên nó là hàm lồi nửa liên tục dưới lớn nhất nằm dưới $f$.

::: corollary cor:lcvf-closed-hull (Song liên hợp và bao lồi đóng) {lean="none: Mathlib không có liên hợp lồi trong phiên bản mà thư viện này dùng"}
Nếu $f \colon X \to \overline{\mathbb{R}}$ có một cận dưới afin liên tục, thì $f^{**} = \overline{\operatorname{co}} f$.
:::

::: proof
Cho $h = \overline{\operatorname{co}} f$. Nếu $f \equiv +\infty$, thì $h \equiv +\infty = f^{**}$. Nếu không, cho $a$ là một cận dưới afin liên tục của $f$. Hàm này nửa liên tục dưới và lồi, nên $a \le h \le f$, và $h$ chính thường. Vậy $h \in \Gamma_0(X)$, và $h = h^{**}$ theo @thm:lcvf-fenchel-moreau. Từ $h \le f$ ta được $h^* \ge f^*$ và $h^{**} \le f^{**}$. Mặt khác, $f^{**}$ nửa liên tục dưới và lồi, và $f^{**} \le f$, nên $f^{**} \le h$. Kết hợp lại, $h = h^{**} \le f^{**} \le h$.
:::

Không thể bỏ giả thiết này. Cho $f(0) = -\infty$ và $f(x) = +\infty$ với $x \ne 0$ trên $\mathbb{R}$. Khi đó $f$ nửa liên tục dưới và lồi, nên $\overline{\operatorname{co}} f = f$. Nhưng $f^* \equiv +\infty$ và $f^{**} \equiv -\infty$.

::: example ex:lcvf-two-wells (Hai giếng)
Cho $f(x) = \min(q_1(x), q_2(x))$ với $q_1(x) = (x + 1)^2$ và $q_2(x) = (x - 2)^2 + 1$. Liên hợp của một minimum là maximum của các hàm liên hợp, và các quy tắc 1 và 2 cho $q_1^*(y) = \frac14 y^2 - y$ và $q_2^*(y) = \frac14 y^2 + 2y - 1$. Vậy $f^*(y) = \frac14 y^2 + \max(-y, 2y - 1)$, với một điểm gãy tại nơi $-y = 2y - 1$, tức là tại $y = \frac13$. Đường thẳng có độ dốc $\frac13$ chạm $q_1$ tại $x = -1 + \frac16 = -\frac56$ và chạm $q_2$ tại $x = 2 + \frac16 = \frac{13}{6}$. Giữa hai điểm này $f^{**}$ là đường thẳng đó, và ở các điểm khác $f^{**} = f$ (@fig:lcvf-biconjugate).
:::

::: figure fig:lcvf-biconjugate {fig=c17-lcvf-biconjugate width=0.95}
(a) Hàm $f(x) = \min((x + 1)^2, (x - 2)^2 + 1)$ với hai giếng, và bao lồi đóng $f^{**}$ của nó. Giữa $x = -\frac56$ và $x = \frac{13}{6}$, bao này là tiếp tuyến chung có độ dốc $\frac13$. (b) Hàm liên hợp $f^*(y) = \frac14 y^2 + \max(-y, 2y - 1)$ là maximum của các hàm liên hợp của hai giếng. Nó có một điểm gãy tại $y = \frac13$, độ dốc của đoạn nối trong (a).
:::

## Một bảng các hàm liên hợp

Trong bảng, $X$ là một không gian định chuẩn thực với chuẩn đối ngẫu $\lVert y \rVert_* = \sup_{\lVert x \rVert \le 1} \langle x, y \rangle$ trên $X^*$, và $B_*$ là hình cầu đơn vị đóng của $X^*$. Các số mũ thỏa mãn $1 < p < \infty$ và $\frac1p + \frac1q = 1$. Trong hàng thứ tư, $H$ là một không gian Hilbert thực, và $A$ là một toán tử tự liên hợp bị chặn với $\langle A x, x \rangle \ge \alpha \lVert x \rVert^2$ với một $\alpha > 0$ nào đó.

| $f(x)$ | $f^*(y)$ | trong đó |
| --- | --- | --- |
| $\iota_C(x)$ | $\sigma_C(y) = \sup_{x \in C} \langle x, y \rangle$ | $C \subseteq X$ là một tập bất kỳ |
| $\lVert x \rVert$ | $\iota_{B_*}(y)$ | $X$ định chuẩn |
| $\frac1p \lVert x \rVert^p$ | $\frac1q \lVert y \rVert_*^q$ | $X$ định chuẩn |
| $\frac12 \langle A x, x \rangle$ | $\frac12 \langle A^{-1} y, y \rangle$ | $X = H$ |
| $x \log x$, với $0 \log 0 = 0$ và $+\infty$ khi $x < 0$ | $e^{y - 1}$ | $X = \mathbb{R}$ |

1. $\iota_C^* = \sigma_C$ theo định nghĩa. Với $C$ khác rỗng, đóng và lồi, $\sigma_C^* = \iota_C$ theo @thm:lcvf-fenchel-moreau.
2. Nếu $\lVert y \rVert_* \le 1$, thì $\langle x, y \rangle - \lVert x \rVert \le 0$, với dấu bằng tại $x = 0$. Nếu $\lVert y \rVert_* > 1$, có một $x$ với $\langle x, y \rangle > \lVert x \rVert$, và $tx$ cho $t(\langle x, y \rangle - \lVert x \rVert) \to \infty$.
3. Trên mặt cầu $\lVert x \rVert = t$, supremum của $\langle x, y \rangle$ là $t \lVert y \rVert_*$. Vậy $f^*(y) = \sup_{t \ge 0} (t \lVert y \rVert_* - \frac1p t^p)$, đạt được tại $t^{p - 1} = \lVert y \rVert_*$ và bằng $\frac1q \lVert y \rVert_*^q$.
4. Toán tử $A$ khả nghịch theo định lý Lax-Milgram (@thm:hilb-lax-milgram). Khai triển $\frac12 \langle A (x - A^{-1} y), x - A^{-1} y \rangle \ge 0$ cho $\langle x, y \rangle - \frac12 \langle A x, x \rangle \le \frac12 \langle A^{-1} y, y \rangle$, với dấu bằng tại $x = A^{-1} y$.
5. Hàm $xy - x \log x$ trên $x > 0$ lớn nhất tại nơi $y - \log x - 1 = 0$, tức là tại $x = e^{y - 1}$, với giá trị $e^{y - 1}$. Điểm $x = 0$ cho $0$.

Với hình cầu đơn vị đóng $B$ của $X$, ta được $\sigma_B = \lVert \cdot \rVert_*$. Trong hàng thứ ba với $p = 2$ trên một không gian Hilbert, $\frac12 \lVert x \rVert^2$ bằng liên hợp của chính nó. @exr:lcvf-self-conjugate chứng minh rằng đây là hàm duy nhất như vậy.

::: check chk:lcvf-conjugate
(a) Dùng các quy tắc để tìm hàm liên hợp của $f(x) = 3 (x - 1)^2 + 2x$ trên $\mathbb{R}$. (b) Với $C = [-1, 2] \subseteq \mathbb{R}$, tìm $\sigma_C$, và kiểm tra rằng $\sigma_C^* = \iota_C$ tại các điểm $x = 0$ và $x = 3$.
:::
