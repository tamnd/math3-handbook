---
title: Bất đẳng thức giá trị trung bình
source: content/N2-multivariable-calculus/05-chain-rule/04-chain-mvt.md
source_hash: "d4d8816c"
translator: agent
reviewed_by: ""
---

Định lý giá trị trung bình của N1 (@thm:mean-value) nói rằng $f(b) - f(a) = f'(c)(b - a)$ với một $c$ nào đó nằm giữa $a$ và $b$. Với nhiều biến, đường đi từ $\mathbf{a}$ tới $\mathbf{b}$ là đoạn thẳng
$$ [\mathbf{a}, \mathbf{b}] = \{ \mathbf{a} + t(\mathbf{b} - \mathbf{a}) : 0 \le t \le 1 \} . $$
Dọc theo đoạn thẳng, một hàm nhiều biến trở thành một hàm của một biến $t$, và có thể áp dụng N1 cho nó.

::: proposition prop:chain-mvt-scalar (Định lý giá trị trung bình cho hàm nhiều biến)
Cho $f \colon U \to \mathbb{R}$ khả vi trên một tập mở $U \subseteq \mathbb{R}^n$, và cho $\mathbf{a}, \mathbf{b} \in U$ với $[\mathbf{a}, \mathbf{b}] \subseteq U$. Khi đó có một điểm $\mathbf{c} \in [\mathbf{a}, \mathbf{b}]$ với
$$ f(\mathbf{b}) - f(\mathbf{a}) = \nabla f(\mathbf{c}) \cdot (\mathbf{b} - \mathbf{a}) . $$
:::

::: proof
Đặt $\varphi(t) = f(\mathbf{a} + t(\mathbf{b} - \mathbf{a}))$ với $t \in [0, 1]$. Ánh xạ $t \mapsto \mathbf{a} + t(\mathbf{b} - \mathbf{a})$ là ánh xạ afin với vận tốc $\mathbf{b} - \mathbf{a}$, nên theo @eq:chain-along-curve $\varphi$ khả vi với $\varphi'(t) = \nabla f(\mathbf{a} + t(\mathbf{b} - \mathbf{a})) \cdot (\mathbf{b} - \mathbf{a})$. Theo @thm:mean-value có một $\tau \in (0, 1)$ với $\varphi(1) - \varphi(0) = \varphi'(\tau)$. Lấy $\mathbf{c} = \mathbf{a} + \tau(\mathbf{b} - \mathbf{a})$.
:::

::: lean prop:chain-mvt-scalar
:::

@fig:chain-mvt-segment cho thấy đoạn thẳng trong một tập lồi. Với một ánh xạ $\mathbf{f}$ nhận giá trị trong $\mathbb{R}^m$, ta có thể áp dụng mệnh đề cho từng thành phần, nhưng mỗi thành phần sẽ có điểm $\mathbf{c}_i$ riêng của nó. Nói chung không tồn tại một điểm chung cho mọi thành phần.

::: figure fig:chain-mvt-segment {fig=n2-mvt-segment width=0.55}
Một tập mở lồi $U$, hai điểm $\mathbf{a}$ và $\mathbf{b}$ của nó, và đoạn thẳng $[\mathbf{a}, \mathbf{b}]$ nằm trong $U$. Điểm $\mathbf{c} = \mathbf{a} + \tau(\mathbf{b} - \mathbf{a})$ nằm trên đoạn thẳng, và hàm $\varphi(t) = f(\mathbf{a} + t(\mathbf{b} - \mathbf{a}))$ chuyển bài toán về khoảng $[0, 1]$.
:::

::: example ex:chain-circle-no-mvt (Không có đẳng thức giá trị trung bình cho đường cong)
Cho $\mathbf{f}(t) = (\cos t, \sin t)$ trên $[0, 2\pi]$. Khi đó $\mathbf{f}(2\pi) - \mathbf{f}(0) = \mathbf{0}$, nhưng $\mathbf{f}'(c)(2\pi - 0) = 2\pi(-\sin c, \cos c)$ có độ dài $2\pi$ với mọi $c$. Vậy không có $c$ nào cho $\mathbf{f}(2\pi) - \mathbf{f}(0) = \mathbf{f}'(c)(2\pi - 0)$.
:::

Bất đẳng thức thì vẫn còn đúng. Với các ánh xạ vào $\mathbb{R}^m$, dạng hữu ích của định lý giá trị trung bình là **bất đẳng thức giá trị trung bình**.

::: theorem thm:mean-value-inequality (Bất đẳng thức giá trị trung bình)
Cho $\mathbf{f} \colon U \to \mathbb{R}^m$ khả vi trên một tập mở $U \subseteq \mathbb{R}^n$, cho $[\mathbf{a}, \mathbf{b}] \subseteq U$, và giả sử $\lVert D\mathbf{f}(\mathbf{x}) \rVert \le M$ với mọi $\mathbf{x} \in [\mathbf{a}, \mathbf{b}]$. Khi đó
$$ \lVert \mathbf{f}(\mathbf{b}) - \mathbf{f}(\mathbf{a}) \rVert \le M \lVert \mathbf{b} - \mathbf{a} \rVert . $$
:::

::: proof
Đặt $\mathbf{v} = \mathbf{f}(\mathbf{b}) - \mathbf{f}(\mathbf{a})$. Nếu $\mathbf{v} = \mathbf{0}$ thì không có gì phải chứng minh. Ngược lại, đặt
$$ \varphi(t) = \mathbf{v} \cdot \mathbf{f}(\mathbf{a} + t(\mathbf{b} - \mathbf{a})), \qquad 0 \le t \le 1 . $$
Đây là hợp của đường đi afin, ánh xạ $\mathbf{f}$ và hàm tuyến tính $\mathbf{y} \mapsto \mathbf{v} \cdot \mathbf{y}$. Theo @thm:chain-rule-rn nó khả vi, với $\varphi'(t) = \mathbf{v} \cdot D\mathbf{f}(\mathbf{x}_t)(\mathbf{b} - \mathbf{a})$, trong đó $\mathbf{x}_t = \mathbf{a} + t(\mathbf{b} - \mathbf{a})$. Theo @thm:mean-value có một $\tau \in (0, 1)$ với $\varphi(1) - \varphi(0) = \varphi'(\tau)$. Vế trái là $\mathbf{v} \cdot \mathbf{v} = \lVert \mathbf{v} \rVert^2$. Ở vế phải, bất đẳng thức Cauchy-Schwarz và @eq:rn-operator-inequality cho
$$ \lVert \mathbf{v} \rVert^2 = \mathbf{v} \cdot D\mathbf{f}(\mathbf{x}_\tau)(\mathbf{b} - \mathbf{a}) \le \lVert \mathbf{v} \rVert \, \lVert D\mathbf{f}(\mathbf{x}_\tau) \rVert \, \lVert \mathbf{b} - \mathbf{a} \rVert \le \lVert \mathbf{v} \rVert \, M \, \lVert \mathbf{b} - \mathbf{a} \rVert . $$
Chia cho $\lVert \mathbf{v} \rVert > 0$.
:::

::: lean thm:mean-value-inequality
:::

Cách chọn $\mathbf{v}$ là ý tưởng của chứng minh. Trong mọi thành phần của $\mathbf{f}$ theo các hướng khác nhau, thành phần theo hướng $\mathbf{f}(\mathbf{b}) - \mathbf{f}(\mathbf{a})$ mang toàn bộ thay đổi, và có thể áp dụng N1 cho hàm thực duy nhất này. Với đường tròn của @ex:chain-circle-no-mvt, $\lVert \mathbf{f}'(t) \rVert = 1$, và định lý cho $\lVert \mathbf{f}(t) - \mathbf{f}(s) \rVert \le |t - s|$: một dây cung không dài hơn cung của nó.

Nếu $U$ lồi thì mỗi đoạn thẳng nối hai điểm của $U$ nằm trong $U$, và định lý đúng cho mọi cặp điểm.

::: corollary cor:chain-convex-lipschitz (Một cận của đạo hàm trên một tập lồi)
Cho $U \subseteq \mathbb{R}^n$ mở và lồi, và cho $\mathbf{f} \colon U \to \mathbb{R}^m$ khả vi với $\lVert D\mathbf{f}(\mathbf{x}) \rVert \le M$ với mọi $\mathbf{x} \in U$. Khi đó $\lVert \mathbf{f}(\mathbf{x}) - \mathbf{f}(\mathbf{y}) \rVert \le M \lVert \mathbf{x} - \mathbf{y} \rVert$ với mọi $\mathbf{x}, \mathbf{y} \in U$.
:::

::: lean cor:chain-convex-lipschitz
:::

Tính lồi là quan trọng. @fig:chain-mvt-failure cho thấy một tập mở không lồi và một hàm trên đó có đạo hàm nhỏ nhưng có bước nhảy lớn.

::: example ex:chain-angle-jump (Góc trên một hình vành khăn có khe cắt)
Cho $U$ là hình vành khăn $1 < x^2 + y^2 < 4$ bỏ đi các điểm nằm trên nửa trục $x$ dương, và cho $\theta(x, y) \in (0, 2\pi)$ là góc cực của $(x, y)$. Ngoài khe cắt, $\theta$ là một hàm khả vi. Gradient của nó là $\nabla \theta = (-y, x) / (x^2 + y^2)$, với $\lVert \nabla \theta \rVert = 1/r < 1$ trên $U$. Cho $\mathbf{a} = (1.5, 0.05)$ và $\mathbf{b} = (1.5, -0.05)$. Khi đó $\lVert \mathbf{b} - \mathbf{a} \rVert = 0.1$, nhưng $\theta(\mathbf{a}) \approx 0.033$ và $\theta(\mathbf{b}) \approx 2\pi - 0.033$, nên bước nhảy vào khoảng $6.22$. Đoạn thẳng $[\mathbf{a}, \mathbf{b}]$ cắt qua khe, nên không áp dụng được @thm:mean-value-inequality. Trong $U$, mỗi đường đi từ $\mathbf{a}$ tới $\mathbf{b}$ phải đi vòng quanh lỗ, và độ dài của nó lớn hơn $2\pi$.
:::

::: figure fig:chain-mvt-failure {fig=n2-mvt-failure width=0.55}
Hình vành khăn $1 < r < 2$, bị cắt dọc theo nửa trục $x$ dương, với góc cực $\theta \in (0, 2\pi)$ trên nó. Các điểm $\mathbf{a}$ và $\mathbf{b}$ cách nhau $0.1$, ở hai bên khe cắt, nơi $|\nabla \theta| < 1$, nhưng $\theta(\mathbf{b}) - \theta(\mathbf{a}) \approx 6.22$. Đoạn thẳng nối chúng đi ra khỏi tập; một đường đi trong tập phải đi vòng quanh lỗ.
:::

## Đạo hàm bằng không

Trong N1, một hàm có đạo hàm bằng không trên một khoảng là hàm hằng (@prop:zero-derivative-constant). Trong $\mathbb{R}^n$, khoảng được thay bằng một tập mở liên thông đường (@def:path-connected).

::: proposition prop:zero-derivative-constant-rn (Đạo hàm bằng không trên một tập mở liên thông đường)
Cho $U \subseteq \mathbb{R}^n$ mở và liên thông đường, và cho $\mathbf{f} \colon U \to \mathbb{R}^m$ khả vi với $D\mathbf{f}(\mathbf{x}) = 0$ với mọi $\mathbf{x} \in U$. Khi đó $\mathbf{f}$ không đổi trên $U$.
:::

::: proof
Trước hết, $\mathbf{f}$ không đổi trên mỗi hình cầu $B \subseteq U$: một hình cầu là tập lồi, và @cor:chain-convex-lipschitz với $M = 0$ cho $\mathbf{f}(\mathbf{x}) = \mathbf{f}(\mathbf{y})$ với $\mathbf{x}, \mathbf{y} \in B$.

Bây giờ cho $\mathbf{a}, \mathbf{b} \in U$, và cho $\boldsymbol{\gamma} \colon [0, 1] \to U$ là một đường đi liên tục với $\boldsymbol{\gamma}(0) = \mathbf{a}$ và $\boldsymbol{\gamma}(1) = \mathbf{b}$. Gọi $T$ là tập các $t \in [0, 1]$ sao cho $\mathbf{f}(\boldsymbol{\gamma}(u)) = \mathbf{f}(\mathbf{a})$ với mọi $u \in [0, t]$, và đặt $s = \sup T$; tập $T$ chứa 0. Chọn một hình cầu $B = B(\boldsymbol{\gamma}(s), r) \subseteq U$. Vì $\boldsymbol{\gamma}$ liên tục tại $s$, có $\delta > 0$ sao cho $\boldsymbol{\gamma}(u) \in B$ với mọi $u \in [0, 1]$ thỏa $|u - s| < \delta$. Theo định nghĩa của $s$, có một $t \in T$ với $t > s - \delta$, và $\boldsymbol{\gamma}(t) \in B$. Trên $B$ ánh xạ $\mathbf{f}$ chỉ có một giá trị, và tại $\boldsymbol{\gamma}(t)$ giá trị này là $\mathbf{f}(\mathbf{a})$. Vậy $\mathbf{f}(\boldsymbol{\gamma}(u)) = \mathbf{f}(\mathbf{a})$ với mọi $u \in [0, 1]$ thỏa $u < s + \delta$. Do đó $\min(s + \delta/2, 1) \in T$. Mỗi số trong $T$ không lớn hơn $s$, nên giá trị nhỏ nhất này không phải là $s + \delta/2$. Vậy nó bằng 1, và $1 \in T$, điều này cho $\mathbf{f}(\mathbf{b}) = \mathbf{f}(\mathbf{a})$.
:::

::: lean prop:zero-derivative-constant-rn
:::

Tập phải liên thông đường. Trên hợp của hai hình tròn mở rời nhau, hàm bằng 0 trên hình tròn này và bằng 1 trên hình tròn kia có đạo hàm bằng không ở mọi nơi nhưng không phải hàm hằng.

::: check chk:chain-mvt
1. Cho $\mathbf{f}(x, y) = (\sin x, \ \tfrac12 \cos y)$. Chứng minh rằng $\lVert D\mathbf{f}(x, y) \rVert \le 1$, và suy ra một cận cho $\lVert \mathbf{f}(\mathbf{x}) - \mathbf{f}(\mathbf{y}) \rVert$.
2. Trong @ex:chain-angle-jump, hãy chỉ ra một đường đi trong $U$ từ $\mathbf{a}$ tới $\mathbf{b}$ và ước lượng độ dài của nó.
:::
