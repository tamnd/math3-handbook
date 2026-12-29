---
title: "Nhân tử Lagrange trong các không gian có thứ tự"
source: content/C17-convex-analysis/04-fenchel-rockafellar/05-frdl-lagrange.md
source_hash: "532fa00f"
translator: agent
reviewed_by: ""
---

Cực tiểu hóa $\lvert x \rvert^2$ trên các điểm $x \in \mathbb{R}^2$ với $x_1 + x_2 \ge 2$. Với một nhân tử $\lambda \ge 0$ cho ràng buộc $2 - x_1 - x_2 \le 0$, hàm Lagrange là $\lvert x \rvert^2 + \lambda (2 - x_1 - x_2)$. Theo $x$, nó đạt giá trị nhỏ nhất tại $x = (\frac{\lambda}{2}, \frac{\lambda}{2})$, với giá trị $2 \lambda - \frac12 \lambda^2$. Giá trị lớn nhất trên $\lambda \ge 0$ là $2$, tại $\lambda = 2$, bằng giá trị gốc tại $(1, 1)$. Đây là đối ngẫu Lagrange của C4 (@thm:kkt-convex-slater). Ở đây ràng buộc nằm trong một không gian định chuẩn được sắp thứ tự bởi một nón.

## Ràng buộc trong một không gian có thứ tự

Trong mục này $X$ là một không gian vectơ thực và $Z$ là một không gian định chuẩn. Cho $K \subseteq Z$ là một nón lồi: $K + K \subseteq K$ và $t K \subseteq K$ với $t \ge 0$. Viết $a \le_K b$ khi $b - a \in K$. Nón đối ngẫu là $K^* = \{ y \in Z^* : \langle k, y \rangle \ge 0 \text{ với mọi } k \in K \}$. Một ánh xạ $G \colon X \to Z$ là $K$-lồi nếu
$$ G((1 - \theta) x + \theta x') \le_K (1 - \theta) G(x) + \theta G(x') \qquad (x, x' \in X , \ 0 \le \theta \le 1) . $$
Khi đó $x \mapsto \langle G(x), y \rangle$ lồi với $y \in K^*$. Cho $f \colon X \to (-\infty, +\infty]$ lồi. Bài toán và hàm Lagrange của nó là
$$ p = \inf \{ f(x) : G(x) \le_K 0 \} , \qquad L(x, y) = f(x) + \langle G(x), y \rangle \quad (y \in K^*) . $$ {#eq:frdl-lagrange-problem}
Một điểm Slater là một $x_0 \in \operatorname{dom} f$ với $-G(x_0) \in \operatorname{int} K$.

::: theorem thm:frdl-lagrange (Nhân tử Lagrange trong một không gian có thứ tự) {lean="none: Mathlib không có liên hợp lồi trong phiên bản mà thư viện này dùng"}
Cho $f$, $G$ và $K$ như trên, với $\operatorname{int} K \ne \emptyset$. Giả sử có một điểm Slater, và $p > -\infty$. Khi đó có một $\bar y \in K^*$ với
$$ p = \inf_{x \in X} L(x, \bar y) = \max_{y \in K^*} \inf_{x \in X} L(x, y) . $$ {#eq:frdl-lagrange-duality}
Với một $\bar y$ như vậy, một điểm $\bar x$ với $G(\bar x) \le_K 0$ là một nghiệm khi và chỉ khi $L(\bar x, \bar y) = \min_x L(x, \bar y)$ và $\langle G(\bar x), \bar y \rangle = 0$.
:::

::: proof
Làm nhiễu ràng buộc: cho $F(x, u) = f(x) + \iota_K(u - G(x))$ trên $X \times Z$. Khi đó $F(x, 0) = f(x)$ với $x$ chấp nhận được, và $F(x, 0) = +\infty$ trong trường hợp khác.

$F$ lồi. Cho $u - G(x)$ và $u' - G(x')$ thuộc $K$, và cho $\bar x$ và $\bar u$ là các tổ hợp lồi với các trọng số $1 - \theta$ và $\theta$. Khi đó $\bar u - G(\bar x)$ là tổng của $(1 - \theta)(u - G(x)) + \theta (u' - G(x'))$ và $(1 - \theta) G(x) + \theta G(x') - G(\bar x)$, và cả hai đều thuộc $K$. Vậy ràng buộc xác định một tập lồi theo $(x, u)$.

Bài toán đối ngẫu. Đặt $u = G(x) + k$ với $k \in K$. Khi đó
$$ F^*(0, y) = \sup_{x \in \operatorname{dom} f} \Big( \langle G(x), y \rangle - f(x) + \sup_{k \in K} \langle k, y \rangle \Big) . $$
Vì $K$ là một nón, $\sup_{k \in K} \langle k, y \rangle$ bằng $0$ nếu $-y \in K^*$ và bằng $+\infty$ trong trường hợp khác. Vậy $F^*(0, -y) = -\inf_x L(x, y)$ với $y \in K^*$, và $F^*(0, -y) = +\infty$ với $y \notin K^*$. Bài toán đối ngẫu của @def:frdl-perturbation-function là cực đại hóa $\inf_x L(x, y)$ trên $y \in K^*$.

Không có khe. Cho $x_0$ là một điểm Slater, và lấy $r > 0$ với $B(-G(x_0), r) \subseteq K$. Với $\lVert u \rVert < r$ ta được $u - G(x_0) \in K$, nên $F(x_0, u) = f(x_0)$. Ngoài ra $p \le f(x_0) < +\infty$, nên $p$ hữu hạn. Phần 2 của @thm:frdl-stability cho một nghiệm đối ngẫu $-\bar y$ với giá trị $p$, và $\bar y \in K^*$. Đây là @eq:frdl-lagrange-duality.

Các điều kiện. Cho $\bar x$ chấp nhận được. Vì $-G(\bar x) \in K$ và $\bar y \in K^*$, ta có $\langle G(\bar x), \bar y \rangle \le 0$, nên
$$ p = \inf_x L(x, \bar y) \le L(\bar x, \bar y) = f(\bar x) + \langle G(\bar x), \bar y \rangle \le f(\bar x) . $$
Điểm $\bar x$ là một nghiệm khi và chỉ khi $f(\bar x) = p$, tức là khi cả hai bất đẳng thức đều là đẳng thức.
:::

Chiều đủ không cần điểm Slater: nếu $\bar x$ chấp nhận được, $y \in K^*$, $L(\bar x, y) = \min_x L(x, y)$ và $\langle G(\bar x), y \rangle = 0$, thì $f(x) \ge L(x, y) \ge L(\bar x, y) = f(\bar x)$ với mọi $x$ chấp nhận được.

Nón $K$ không nhất thiết đóng, vì $K^*$ không phân biệt được nón này với bao đóng của nó. Phần trong của $K$ chỉ dùng để làm cho $F(x_0, \cdot)$ bị chặn gần $0$. Với $K = [0, \infty)^m$ trong $\mathbb{R}^m$, định lý là @thm:kkt-convex-slater. Trong $C(T)$, với $T$ compact, nón dương có điểm trong, và một nhân tử là một độ đo dương (@exr:frdl-measure-multiplier).

## Một bài toán không có nhân tử

Trong $\ell^2$, nón lồi đóng $K = \{ z : z_n \ge 0 \text{ với mọi } n \}$ không có điểm trong. Khi không có điểm Slater, một nhân tử có thể không tồn tại, kể cả khi không có khe.

::: example ex:frdl-no-multiplier (Không có nhân tử trong $\ell^2$)
Cho $X = \mathbb{R}$, $Z = \ell^2$ và $K$ như trên, nên $K^* = K$ khi ta đồng nhất $(\ell^2)^*$ với $\ell^2$. Cho $f(x) = -x$ và $G(x) = \big( \frac{x}{n} - \frac{1}{n^2} \big)_{n \ge 1} \in \ell^2$. Ánh xạ $G$ afin, nên nó $K$-lồi. Ràng buộc $G(x) \le_K 0$ nói rằng $x \le 1/n$ với mọi $n$, tức là $x \le 0$ (@fig:frdl-no-multiplier). Vậy $p = 0$, đạt được tại $\bar x = 0$.

Với $y \in K$, hai chuỗi dưới đây hội tụ theo bất đẳng thức Cauchy-Schwarz, và $L(x, y) = x \big( \sum_n \frac{y_n}{n} - 1 \big) - \sum_n \frac{y_n}{n^2}$. Vậy $\inf_x L(x, y) = -\sum_n y_n / n^2$ nếu $\sum_n y_n / n = 1$, và bằng $-\infty$ trong trường hợp khác. Trong trường hợp đầu, có một $y_n > 0$, nên giá trị $< 0$, và $y = N e_N$ cho $-1/N$. Do đó $d = 0 = p$, nhưng không $y \in K^*$ nào đạt $d$: không có nhân tử Lagrange nào.
:::

::: figure fig:frdl-no-multiplier {fig=c17-frdl-no-multiplier width=0.95}
(a) Các ràng buộc $x \le 1/n$ của @ex:frdl-no-multiplier với $n = 1, \dots, 8$. Tất cả các ràng buộc cùng nhau chỉ để lại $x \le 0$. (b) Các giá trị đối ngẫu $-1/N$ của các vectơ $y = N e_N$. Chúng tiến tới giá trị gốc $0$, và không giá trị nào trong số đó đạt tới nó.
:::

::: check chk:frdl-lagrange
Cực tiểu hóa $x_1 + x_2$ trên $x \in \mathbb{R}^2$ với $\lvert x \rvert^2 \le 2$. (a) Viết ra $G$ và $K$, và tìm một điểm Slater. (b) Tính $\inf_x L(x, y)$ với $y > 0$, và tìm $\bar y$, $\bar x$ và $p$.
:::
