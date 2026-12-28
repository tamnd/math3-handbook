---
title: "Dưới gradient xấp xỉ"
source: content/C17-convex-analysis/03-subdifferentials/04-cvsd-epsilon.md
source_hash: "86f84b34"
translator: agent
reviewed_by: ""
---

Trong @sec:cvsd-opening, hàm không có dưới gradient tại $x$, nhưng các vectơ $y^{(N)}$ chỉ thiếu $\varepsilon_N$ là thỏa mãn bất đẳng thức của dưới gradient. Nếu ta cho phép một sai số như vậy, thì một hàm của $\Gamma_0(X)$ có dưới gradient xấp xỉ tại mỗi điểm của miền hữu hiệu, và quy tắc tổng đúng mà không cần giả thiết nào về tính liên tục.

## $\varepsilon$-dưới vi phân

::: definition def:cvsd-epsilon-subdifferential ($\varepsilon$-dưới vi phân) {lean="none: Mathlib không có dưới vi phân của một hàm nhận giá trị thực mở rộng trên một không gian lồi địa phương"}
Cho $X$ là một không gian lồi địa phương, cho $f \colon X \to (-\infty, +\infty]$, cho $x \in \operatorname{dom} f$, và cho $\varepsilon \ge 0$. **$\varepsilon$-dưới vi phân** của $f$ tại $x$ là
$$ \partial_\varepsilon f(x) = \{ y \in X^* : f(u) \ge f(x) + \langle u - x, y \rangle - \varepsilon \text{ với mọi } u \in X \} . $$
Các phần tử của nó là các $\varepsilon$-dưới gradient của $f$ tại $x$.
:::

Cũng như $\partial f(x)$, tập $\partial_\varepsilon f(x)$ lồi và đóng yếu-sao. Nó lớn dần theo $\varepsilon$, $\partial_0 f(x) = \partial f(x)$, và $\bigcap_{\varepsilon > 0} \partial_\varepsilon f(x) = \partial f(x)$. Chứng minh phần 1 của @prop:cvsd-inverse không dùng chuẩn. Với một hàm chính thường $f$ trên một không gian lồi địa phương, nó cho
$$ y \in \partial_\varepsilon f(x) \iff f(x) + f^*(y) - \langle x, y \rangle \le \varepsilon . $$ {#eq:cvsd-eps-gap}
Vậy các $\varepsilon$-dưới gradient là các $y$ có khe Fenchel-Young không vượt quá $\varepsilon$. Trong @sec:cvsd-opening, @eq:cvsd-opening-gap cho $y^{(N)} \in \partial_{\varepsilon_N} f(x)$.

Nếu $f \in \Gamma_0(X)$ và $\varepsilon > 0$, thì $\partial_\varepsilon f(x) \ne \emptyset$. Thật vậy, $f(x) = f^{**}(x) = \sup_y (\langle x, y \rangle - f^*(y))$ theo @thm:lcvf-fenchel-moreau, nên có một $y$ với $\langle x, y \rangle - f^*(y) > f(x) - \varepsilon$.

## Hai phép tính

Với $f(t) = \lvert t \rvert$ trên $\mathbb{R}$, hàm liên hợp là $f^* = \iota_{[-1, 1]}$. Tại $x = 1$, khe của $y \in [-1, 1]$ là $1 - y$, nên
$$ \partial_\varepsilon \lvert \cdot \rvert (1) = [\max(1 - \varepsilon, -1), 1] . $$
Với $f(t) = t^2 / 2$, hàm liên hợp là $f^*(y) = y^2 / 2$, và khe là $(x - y)^2 / 2$. Vậy
$$ \partial_\varepsilon f(x) = [x - \sqrt{2 \varepsilon}, x + \sqrt{2 \varepsilon}] . $$
@fig:cvsd-epsilon cho thấy hai đường thẳng ứng với hai đầu mút. Mỗi đường đi qua $(x, f(x) - \varepsilon)$ và chạm parabol.

::: figure fig:cvsd-epsilon {fig=c17-cvsd-epsilon width=0.95}
(a) Parabol $f(t) = t^2/2$ với $x = 1$ và $\varepsilon = \frac12$. Các đường thẳng qua $(1, 0)$ với độ dốc $0$ và $2$ chạm parabol tại $t = 0$ và $t = 2$, và $\partial_\varepsilon f(1) = [0, 2]$. (b) Tập $\partial_\varepsilon \iota_A(0)$ với tập $A$ của @ex:cvsd-sum-fails và $\varepsilon = \frac12$: miền gồm parabol $b = -a^2/(4\varepsilon)$ và phần phía dưới nó, cùng với tia $\partial_\varepsilon \iota_B(0)$ hướng lên trên trục đứng (mũi tên).
:::

## Hàm tựa

Định lý sau cho $\partial_\varepsilon f(x)$ qua hàm tựa của nó đối với cặp $(X^*, X)$. Hàm này xác định tập, vì tập đóng yếu-sao và lồi.

::: theorem thm:cvsd-epsilon-support (Hàm tựa của $\partial_\varepsilon f$) {lean="none: Mathlib không có liên hợp lồi trong phiên bản mà thư viện này dùng"}
Cho $X$ là một không gian lồi địa phương, cho $f \in \Gamma_0(X)$, cho $x \in \operatorname{dom} f$, và cho $\varepsilon > 0$. Khi đó với mỗi $d \in X$
$$ \sigma_{\partial_\varepsilon f(x)}(d) = \sup_{y \in \partial_\varepsilon f(x)} \langle d, y \rangle = \inf_{t > 0} \frac{f(x + t d) - f(x) + \varepsilon}{t} . $$ {#eq:cvsd-eps-support}
Tập $\partial_\varepsilon f(x)$ là tập các $y \in X^*$ sao cho $\langle d, y \rangle \le \sigma_{\partial_\varepsilon f(x)}(d)$ với mọi $d \in X$.
:::

::: proof
Cho $F(u) = f(x + u) - f(x) + \varepsilon$. Khi đó $F \in \Gamma_0(X)$, $F(0) = \varepsilon$, và $F^*(y) = f^*(y) - \langle x, y \rangle + f(x) - \varepsilon$. Theo @eq:cvsd-eps-gap, $y \in \partial_\varepsilon f(x)$ khi và chỉ khi $F^*(y) \le 0$. Ngoài ra $F^*(y) \ge \langle 0, y \rangle - F(0) = -\varepsilon$ với mọi $y$, và $\inf F^* = -F^{**}(0) = -\varepsilon < 0$ theo @thm:lcvf-fenchel-moreau. Vậy có một $y_0$ với $F^*(y_0) < 0$. Cho $s$ là vế trái của @eq:cvsd-eps-support, và $r$ là vế phải.

"$s \le r$". Với $F^*(y) \le 0$ và $t > 0$, ta có $F(t d) \ge \langle t d, y \rangle - F^*(y) \ge t \langle d, y \rangle$, nên $\langle d, y \rangle \le F(t d) / t$.

"$r \le s$". Ta có thể giả sử $s < \infty$, và $s > -\infty$ vì tập không rỗng. Trong $\mathbb{R}^2$, cho
$$ M = \{ (a, b) : a \ge F^*(y) , \ b \le \langle d, y \rangle \text{ với ít nhất một } y \in \operatorname{dom} F^* \} , \qquad N = (-\infty, 0) \times (s, \infty) . $$
Cả hai đều lồi, $N$ mở, và chúng rời nhau theo định nghĩa của $s$. Phần 1 của @thm:csep-separation cho $(\mu, \nu) \ne (0, 0)$ với $\mu a - \nu b \ge \mu a' - \nu b'$ với $(a, b) \in M$ và $(a', b') \in N$. Vì $M$ không bị chặn trên theo $a$ và không bị chặn dưới theo $b$, ta được $\mu, \nu \ge 0$, và supremum trên $N$ là $-\nu s$. Vậy $\mu F^*(y) - \nu \langle d, y \rangle \ge -\nu s$ với mọi $y$. Nếu $\nu = 0$, thì $\mu > 0$ và $F^* \ge 0$, điều này mâu thuẫn với cách chọn $y_0$. Vậy ta có thể lấy $\nu = 1$, và với $\kappa = \mu \ge 0$,
$$ \langle d, y \rangle - \kappa F^*(y) \le s \qquad \text{với mọi } y \in \operatorname{dom} F^* . $$
Cho $\kappa' > \kappa$. Theo @thm:lcvf-fenchel-moreau, với supremum lấy trên $\operatorname{dom} F^*$, và theo $F^* \ge -\varepsilon$,
$$ \kappa' F(d / \kappa') = \sup_y \bigl( \langle d, y \rangle - \kappa F^*(y) - (\kappa' - \kappa) F^*(y) \bigr) \le s + (\kappa' - \kappa) \varepsilon . $$
Với $t = 1/\kappa'$, vế trái là $F(t d)/t \ge r$. Cho $\kappa' \downarrow \kappa$, ta được $r \le s$.

Khẳng định cuối cùng là phần 3 của @prop:csep-support-function áp dụng cho cặp $(X^*, X)$, vì $\partial_\varepsilon f(x)$ lồi và đóng yếu-sao.
:::

Ta kiểm tra định lý với $\lvert t \rvert$ tại $x = 1$, với $d = -1$ và $\varepsilon \le 2$. Với $t \le 1$, tỉ sai phân là $(\varepsilon - t)/t$, và với $t \ge 1$ nó là $1 - (2 - \varepsilon)/t$. Cả hai nhỏ nhất tại $t = 1$, với giá trị $\varepsilon - 1$. Giá trị này bằng $-\min \partial_\varepsilon \lvert \cdot \rvert (1) = -(1 - \varepsilon)$, đúng như phải có.

## Quy tắc tổng với dưới gradient xấp xỉ

::: theorem thm:cvsd-hiriart-urruty-phelps (Hiriart-Urruty và Phelps) {lean="none: Mathlib không có liên hợp lồi trong phiên bản mà thư viện này dùng"}
Cho $X$ là một không gian lồi địa phương, cho $f, g \in \Gamma_0(X)$, và cho $x \in \operatorname{dom} f \cap \operatorname{dom} g$. Khi đó
$$ \partial (f + g)(x) = \bigcap_{\varepsilon > 0} \overline{\partial_\varepsilon f(x) + \partial_\varepsilon g(x)}^{\, w^*} , $$
trong đó dấu gạch trên là bao đóng yếu-sao.
:::

::: proof
"$\supseteq$". Cộng hai bất đẳng thức, ta được $\partial_\varepsilon f(x) + \partial_\varepsilon g(x) \subseteq \partial_{2 \varepsilon}(f + g)(x)$. Vế phải đóng yếu-sao, nên nó chứa bao đóng của vế trái. Giao theo $\varepsilon$ của các tập $\partial_{2 \varepsilon}(f + g)(x)$ là $\partial (f + g)(x)$.

"$\subseteq$". Cho $y \in \partial (f + g)(x)$, cho $\varepsilon > 0$, và cho $W$ là một lân cận yếu-sao của $y$. Đặt $\eta = \varepsilon / 2$ và $W' = W \cap \{ v : \lvert \langle x, v - y \rangle \rvert < \eta \}$. Theo @cor:lcvf-sum-conjugate, $(f + g)^* = \operatorname{cl} (f^* \mathbin{\square} g^*)$ với bao đóng trong $\sigma(X^*, X)$, nên @eq:lcvf-closure cho $\inf_{W'} (f^* \mathbin{\square} g^*) \le (f + g)^*(y)$. Theo @eq:cvsd-eps-gap với $\varepsilon = 0$, $(f + g)^*(y) = \langle x, y \rangle - f(x) - g(x)$ hữu hạn. Vậy tồn tại $y_1, y_2$ với $v = y_1 + y_2 \in W'$ và $f^*(y_1) + g^*(y_2) < (f + g)^*(y) + \eta$. Tổng của hai khe Fenchel-Young là
$$ f(x) + f^*(y_1) - \langle x, y_1 \rangle + g(x) + g^*(y_2) - \langle x, y_2 \rangle < \langle x, y - v \rangle + \eta < 2 \eta = \varepsilon . $$
Mỗi khe không nhỏ hơn $0$, nên mỗi khe nhỏ hơn $\varepsilon$. Theo @eq:cvsd-eps-gap, $y_1 \in \partial_\varepsilon f(x)$ và $y_2 \in \partial_\varepsilon g(x)$, và $y_1 + y_2 \in W$.
:::

Định lý này không cần điểm liên tục nào. Cái giá phải trả là bao đóng và giới hạn $\varepsilon \to 0$, cùng với các tập $\partial_\varepsilon f(x)$ thay cho $\partial f(x)$.

## Trở lại hai tập

Ta trở lại @ex:cvsd-sum-fails. Một cặp $(a, -c)$ thuộc $\partial_\varepsilon \iota_A(0)$ khi $a s - c t \le \varepsilon$ với mọi $t \ge s^2$. Điều này cần $c \ge 0$, và khi đó $t$ xấu nhất là $s^2$, nên điều kiện là $\sup_s (a s - c s^2) \le \varepsilon$. Với $c > 0$, supremum là $a^2 / (4 c)$, và với $c = 0$ nó chỉ hữu hạn khi $a = 0$. Vậy
$$ \partial_\varepsilon \iota_A(0) = \{ (a, -c) : c \ge 0 , \ a^2 \le 4 c \varepsilon \} , \qquad \partial_\varepsilon \iota_B(0) = \{ 0 \} \times [0, \infty) . $$
Cho trước $(a, b) \in \mathbb{R}^2$, lấy $c \ge \max(a^2 / (4 \varepsilon), -b)$. Khi đó $(a, b) = (a, -c) + (0, b + c)$ thuộc tổng. Vậy $\partial_\varepsilon \iota_A(0) + \partial_\varepsilon \iota_B(0) = \mathbb{R}^2$ với mỗi $\varepsilon > 0$, và @thm:cvsd-hiriart-urruty-phelps cho câu trả lời đúng là $\mathbb{R}^2$. Để tới được $(1, 0)$, vectơ $(1, -c)$ cần $c \ge 1/(4 \varepsilon)$, nên hai số hạng tăng không bị chặn khi $\varepsilon \to 0$.

::: check chk:cvsd-epsilon
1. Tìm $\partial_\varepsilon f(0)$ với hàm tuyến tính $f(t) = 3 t$ trên $\mathbb{R}$.
2. Tìm $\partial_\varepsilon f(1)$ với $f(t) = t^2$, và kiểm tra @eq:cvsd-eps-support tại $d = 1$.
3. Chứng tỏ rằng $\partial_\varepsilon (\lambda f)(x) = \lambda \, \partial_{\varepsilon / \lambda} f(x)$ với $\lambda > 0$.
:::
