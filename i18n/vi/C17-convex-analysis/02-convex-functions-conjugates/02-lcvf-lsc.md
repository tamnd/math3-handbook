---
title: "Hàm lồi nửa liên tục dưới"
source: content/C17-convex-analysis/02-convex-functions-conjugates/02-lcvf-lsc.md
source_hash: "2dfffe68"
translator: agent
reviewed_by: ""
---

Trên $\mathbb{R}$, cho $f(x) = 0$ với $\lvert x \rvert < 1$, $f(\pm 1) = 1$, và $f(x) = +\infty$ với $\lvert x \rvert > 1$. Hàm này lồi. Nó có phải là supremum của các đường thẳng nằm dưới nó không? Một đường thẳng $a$ với $a \le f$ có $a \le 0$ trên $(-1, 1)$, nên $a(\pm 1) \le 0$ do tính liên tục. Supremum của các đường thẳng này tại $\pm 1$ là $0$, không phải $1$. Không đường thẳng nào theo được bước nhảy tại hai đầu, và những bước nhảy như vậy là trở ngại duy nhất.

Trong chương này, $X$ là một không gian lồi địa phương thực (@def:lcvx-locally-convex) với đối ngẫu $X^*$, không gian các phiếm hàm tuyến tính liên tục, và $\langle x, y \rangle = y(x)$. Các hàm của ta nhận giá trị trong $\overline{\mathbb{R}} = [-\infty, +\infty]$.

## Hàm chính thường và hàm nửa liên tục dưới

Với $f \colon X \to \overline{\mathbb{R}}$, miền hữu hiệu là $\operatorname{dom} f = \{ x : f(x) < +\infty \}$, và [[epigraph|trên đồ thị]] là $\operatorname{epi} f = \{ (x, s) \in X \times \mathbb{R} : f(x) \le s \}$. Hàm $f$ lồi khi $\operatorname{epi} f$ lồi. Với $f > -\infty$, đây là bất đẳng thức $f((1 - t) x + t z) \le (1 - t) f(x) + t f(z)$ của C4 với $0 < t < 1$, trong đó $t \cdot (+\infty) = +\infty$. Ngoài ra $f(x) = \inf \{ s : (x, s) \in \operatorname{epi} f \}$.

::: definition def:lcvf-gamma-zero (Hàm chính thường và hàm nửa liên tục dưới) {lean="none: Mathlib có các hàm nửa liên tục dưới, nhưng không có tên cho lớp hàm này"}
Cho $f \colon X \to \overline{\mathbb{R}}$.

1. $f$ **nửa liên tục dưới** tại $x$ nếu với mỗi số thực $r < f(x)$ có một lân cận $U$ của $x$ với $f > r$ trên $U$. Nó nửa liên tục dưới nếu điều này đúng tại mọi điểm.
2. $f$ chính thường nếu $f(x) > -\infty$ với mọi $x$ và $\operatorname{dom} f \ne \emptyset$. Một **hàm lồi chính thường** là một hàm lồi và chính thường.
3. $\Gamma_0(X)$ là tập các hàm chính thường, lồi và nửa liên tục dưới trên $X$.
:::

Hàm chỉ $\iota_C$ của một tập $C$, bằng $0$ trên $C$ và bằng $+\infty$ ngoài $C$, nửa liên tục dưới khi và chỉ khi $C$ đóng. Vậy $\iota_C \in \Gamma_0(X)$ khi và chỉ khi $C$ khác rỗng, đóng và lồi. Supremum của một họ hàm nửa liên tục dưới là nửa liên tục dưới, vì $\{ \sup_i f_i \le r \} = \bigcap_i \{ f_i \le r \}$. Vậy hàm mở đầu thuộc $\Gamma_0(\ell^2)$.

::: proposition prop:lcvf-closure (Tính nửa liên tục dưới và bao đóng) {lean="none: phát biểu được để lại cho một lượt làm sau"}
Cho $f \colon X \to \overline{\mathbb{R}}$.

1. Các điều sau tương đương: $f$ nửa liên tục dưới; mỗi tập mức dưới $\{ f \le r \}$ với $r \in \mathbb{R}$ đóng; $\operatorname{epi} f$ đóng trong $X \times \mathbb{R}$.
2. Bao đóng của $\operatorname{epi} f$ là trên đồ thị của hàm
$$ \operatorname{cl} f(x) = \sup_{U} \inf_{z \in U} f(z) , $$ {#eq:lcvf-closure}
trong đó $U$ chạy qua các lân cận của $x$. Hàm $\operatorname{cl} f$ nửa liên tục dưới, $\operatorname{cl} f \le f$, và mỗi hàm nửa liên tục dưới $g \le f$ có $g \le \operatorname{cl} f$. Nếu $f$ lồi, thì $\operatorname{cl} f$ cũng lồi.
:::

::: proof
(1) Tính nửa liên tục dưới nói đúng rằng mỗi tập $\{ f > r \}$ mở, tức là mỗi tập $\{ f \le r \}$ đóng. Nếu các tập mức dưới đóng và $(x, s) \notin \operatorname{epi} f$, chọn $r$ với $s < r < f(x)$. Khi đó $\{ f > r \} \times (-\infty, r)$ là một lân cận của $(x, s)$ không gặp $\operatorname{epi} f$. Nếu $\operatorname{epi} f$ đóng, thì $\{ f \le r \}$ là nghịch ảnh của nó qua ánh xạ liên tục $x \mapsto (x, r)$.

(2) Cho $h$ là vế phải của @eq:lcvf-closure. Một điểm $(x, s)$ thuộc bao đóng của $\operatorname{epi} f$ khi mỗi tập $U \times (s - \varepsilon, s + \varepsilon)$ gặp $\operatorname{epi} f$. Điều này đúng khi và chỉ khi $\inf_U f < s + \varepsilon$ với mọi $U$ và $\varepsilon > 0$, tức là khi $h(x) \le s$. Vậy bao đóng của $\operatorname{epi} f$ là $\operatorname{epi} h$, và $h$ nửa liên tục dưới theo phần 1. Mỗi $U$ chứa $x$, nên $h \le f$. Một hàm nửa liên tục dưới $g \le f$ có trên đồ thị đóng chứa $\operatorname{epi} f$, và do đó chứa $\operatorname{epi} h$. Bao đóng của một tập lồi trong không gian vectơ tôpô $X \times \mathbb{R}$ là lồi, nên $h$ lồi khi $f$ lồi.
:::

Với hàm của câu hỏi mở đầu, $\operatorname{cl} f = \iota_{[-1, 1]}$: gần $\pm 1$ hàm nhận giá trị $0$, nên infimum trên mỗi lân cận là $0$.

## Tính nửa liên tục dưới yếu và mạnh

Tôpô yếu $\sigma(X, X^*)$ có ít tập đóng hơn, nên tính nửa liên tục dưới yếu kéo theo tính nửa liên tục dưới. Với các hàm lồi, chiều ngược lại cũng đúng.

::: proposition prop:lcvf-weak-lsc (Tính nửa liên tục dưới yếu và mạnh trùng nhau) {lean="none: phát biểu được để lại cho một lượt làm sau"}
Cho $f \colon X \to \overline{\mathbb{R}}$ lồi. Khi đó $f$ nửa liên tục dưới đối với tôpô của $X$ khi và chỉ khi nó nửa liên tục dưới đối với $\sigma(X, X^*)$. Trong trường hợp đó, $f(x) \le \liminf_k f(x_k)$ mỗi khi $x_k \to x$ yếu.
:::

::: proof
Các tập mức dưới của $f$ lồi. Tôpô của $X$ và $\sigma(X, X^*)$ là các tôpô lồi địa phương có cùng đối ngẫu $X^*$ (@thm:csep-dual-pair). Vậy chúng có cùng các tập lồi đóng (@cor:csep-mazur), và phần 1 của @prop:lcvf-closure cho sự tương đương. Nếu $x_k \to x$ yếu và $r < f(x)$, thì $\{ f > r \}$ là một tập mở yếu chứa $x$. Vậy $x_k$ thuộc tập này với mọi $k$ đủ lớn, và $\liminf_k f(x_k) \ge r$.
:::

Với một không gian định chuẩn, đây là định lý Mazur (@thm:wtop-mazur) cho các tập mức dưới. Tính lồi là cần thiết. Trên $\ell^2$, hàm $g(x) = -\lVert x \rVert$ liên tục, và $e_n \to 0$ yếu. Nhưng $g(e_n) = -1$ với mọi $n$, trong khi $g(0) = 0$. Vậy $g$ không nửa liên tục dưới yếu.

## Cận dưới afin

Một hàm afin liên tục trên $X$ là một hàm $a(x) = \langle x, y \rangle - c$ với $y \in X^*$ và $c \in \mathbb{R}$. Nó là một cận dưới của $f$ khi $a \le f$ khắp nơi.

::: theorem thm:lcvf-affine (Supremum của các cận dưới afin) {lean="none: phát biểu được để lại cho một lượt làm sau"}
Mỗi $f \in \Gamma_0(X)$ là supremum theo từng điểm của các cận dưới afin liên tục của nó. Nói riêng, mỗi $f \in \Gamma_0(X)$ có một cận dưới afin liên tục.
:::

Kế hoạch: tách một điểm nằm dưới đồ thị khỏi trên đồ thị. Một siêu phẳng không thẳng đứng là đồ thị của một cận dưới, còn một siêu phẳng thẳng đứng thì làm nghiêng một cận dưới đã biết.

::: proof
Mỗi phiếm hàm tuyến tính liên tục trên không gian lồi địa phương $X \times \mathbb{R}$ có dạng $\ell(x, s) = \ell(x, 0) + s \, \ell(0, 1) = \langle x, y \rangle + \alpha s$ với $y \in X^*$ và $\alpha \in \mathbb{R}$.

Cho $x_0 \in X$ và cho số thực $r < f(x_0)$. Ta tìm một hàm afin liên tục $a \le f$ với $a(x_0) > r$. Tập $\operatorname{epi} f$ khác rỗng, lồi và đóng, và tập compact $\{ (x_0, r) \}$ rời với nó. Theo phép tách ngặt của @thm:csep-separation, có $(y, \alpha) \in X^* \times \mathbb{R}$ và $\gamma \in \mathbb{R}$ với
$$ \langle x_0, y \rangle + \alpha r < \gamma < \langle x, y \rangle + \alpha s \qquad \text{với mọi } (x, s) \in \operatorname{epi} f . $$ {#eq:lcvf-affine-sep}
Khi $(x, s) \in \operatorname{epi} f$, ta cũng có $(x, s + t) \in \operatorname{epi} f$ với mỗi $t > 0$, nên vế phải chỉ có thể luôn lớn hơn $\gamma$ khi $\alpha \ge 0$.

Trường hợp $\alpha > 0$. Đặt $a(x) = (\gamma - \langle x, y \rangle)/\alpha$. Với $x \in \operatorname{dom} f$, giá trị $f(x)$ hữu hạn, vì $f$ chính thường, và @eq:lcvf-affine-sep với $s = f(x)$ cho $f(x) > a(x)$. Ngoài $\operatorname{dom} f$ ta có $f = +\infty$. Vậy $a \le f$, và bất đẳng thức bên trái của @eq:lcvf-affine-sep cho $a(x_0) > r$.

Trường hợp $\alpha = 0$, siêu phẳng thẳng đứng. Bây giờ @eq:lcvf-affine-sep nói rằng $\langle x_0, y \rangle < \gamma < \langle x, y \rangle$ với mọi $x \in \operatorname{dom} f$. Vậy $x_0 \notin \operatorname{dom} f$. Trước hết ta tìm một cận dưới afin liên tục $a_0$ nào đó. Vì $f$ chính thường, có một $x_1 \in \operatorname{dom} f$. Thực hiện phép tách cho $(x_1, f(x_1) - 1)$. Số $\alpha$ của phép tách này không thể là $0$, vì điều đó sẽ cho $x_1 \notin \operatorname{dom} f$. Vậy trường hợp thứ nhất cho $a_0$. Bây giờ cho
$$ a_k(x) = a_0(x) + k \big( \gamma - \langle x, y \rangle \big) , \qquad k = 1, 2, \dots $$
Trên $\operatorname{dom} f$, biểu thức trong ngoặc âm, nên ở đó $a_k \le a_0 \le f$, và ngoài $\operatorname{dom} f$ ta có $f = +\infty$. Tại $x_0$, biểu thức trong ngoặc dương, nên $a_k(x_0) \to \infty$, và $a_k(x_0) > r$ với $k$ đủ lớn.

Vậy supremum của các cận dưới tại $x_0$ là $f(x_0)$.
:::

::: example ex:lcvf-vertical (Trường hợp thẳng đứng)
Cho $f(x) = 1/x$ với $x > 0$ và $f(x) = +\infty$ với $x \le 0$. Khi đó $f \in \Gamma_0(\mathbb{R})$, và đường thẳng đứng $x = -\frac14$ tách cùng một lúc mọi điểm $(-\frac12, r)$ với $r \in \mathbb{R}$ khỏi $\operatorname{epi} f$. Không đường thẳng nào không thẳng đứng làm được điều này. Nhưng với từng $r$ riêng, một đường thẳng dốc làm được. Giá trị nhỏ nhất của $1/x + kx$ trên $x > 0$ là $2 \sqrt{k}$, tại $x = 1/\sqrt{k}$, nên $a_k(x) = 2 \sqrt{k} - kx$ là một cận dưới. Giá trị của nó tại $-\frac12$ là $2\sqrt{k} + \frac{k}{2}$, dần tới $\infty$, như định lý đòi hỏi (@fig:lcvf-minorants).
:::

::: figure fig:lcvf-minorants {fig=c17-lcvf-minorants width=0.95}
(a) Hàm $\frac12 x^2 + \frac12$ và ba trong số các cận dưới afin của nó, các tiếp tuyến tại $-1$, $\frac12$ và $2$. (b) Hàm $1/x$ trên $(0, \infty)$, với giá trị $+\infty$ ở các điểm khác, và điểm $(-\frac12, 0)$ nằm ngoài bao đóng của miền hữu hiệu của nó. Đường thẳng đứng nét đứt tách cả đường thẳng $x = -\frac12$ khỏi trên đồ thị. Mỗi cận dưới dốc chỉ tách các điểm nằm dưới nó. Các cận dưới $2\sqrt{k} - kx$ với $k = 1, 4, 16$ nhận các giá trị $2.5$, $6$ và $16$ tại $x = -\frac12$, và chúng tăng không bị chặn.
:::

## Hàm có giá trị âm vô cùng

::: proposition prop:lcvf-improper (Hàm lồi nửa liên tục dưới không chính thường) {lean="none: phát biểu được để lại cho một lượt làm sau"}
Cho $f \colon X \to \overline{\mathbb{R}}$ lồi và nửa liên tục dưới, và giả sử $f(x_0) = -\infty$ với một $x_0$ nào đó. Khi đó $f$ không nhận giá trị hữu hạn nào: $f = -\infty$ trên $\operatorname{dom} f$, và $f = +\infty$ ngoài tập đó.
:::

::: proof
Giả sử $f(x_1)$ hữu hạn với một $x_1$ nào đó. Với $0 < t \le 1$, cho $z_t = (1 - t) x_1 + t x_0$. Tập lồi $\operatorname{epi} f$ chứa $(x_1, f(x_1))$ và mọi điểm $(x_0, s)$, nên nó chứa $(z_t, (1 - t) f(x_1) + t s)$ với mọi $s \in \mathbb{R}$. Vậy $f(z_t) = -\infty$. Mà $z_t \to x_1$ khi $t \to 0$. Tính nửa liên tục dưới tại $x_1$ với $r = f(x_1) - 1$ cho một lân cận $U$ của $x_1$ với $f > r$ trên $U$, và $U$ chứa $z_t$ với $t$ nhỏ. Điều này mâu thuẫn với $f(z_t) = -\infty$.
:::

::: example ex:lcvf-improper (Các hàm không chính thường trên đường thẳng)
Hàm bằng $-\infty$ trên $[-1, 1]$ và bằng $+\infty$ ở các điểm khác là lồi và nửa liên tục dưới, và nó không có giá trị hữu hạn nào. Hàm $h$ với $h = -\infty$ trên $(0, \infty)$, $h(0) = 0$ và $h = +\infty$ trên $(-\infty, 0)$ lồi, và nó không nửa liên tục dưới tại $0$. Hàm bằng $-\infty$ tại $0$ và bằng $0$ ở các điểm khác nửa liên tục dưới và không lồi.
:::

Vậy một hàm lồi nửa liên tục dưới thuộc $\Gamma_0(X)$, hoặc $\equiv +\infty$, hoặc bằng $-\infty$ trên một tập lồi đóng khác rỗng và bằng $+\infty$ ngoài tập đó.

::: check chk:lcvf-lsc
(a) Tìm $\operatorname{cl} f$ với $f(x) = x$ trên $(0, 1)$ và $f(x) = +\infty$ ở các điểm khác. (b) Hàm $g(x) = -\log x$ với $x > 0$, và $g(x) = +\infty$ với $x \le 0$, có thuộc $\Gamma_0(\mathbb{R})$ không? (c) Hàm bằng $-\infty$ trên $(0, 1]$ và bằng $+\infty$ ở các điểm khác có nửa liên tục dưới không?
:::
