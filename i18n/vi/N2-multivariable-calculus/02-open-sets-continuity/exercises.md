---
title: Bài tập
source: content/N2-multivariable-calculus/02-open-sets-continuity/exercises.md
source_hash: "78405610"
translator: agent
reviewed_by: ""
---

::: exercise exr:top-open-closed-practice {level=1}
Với mỗi tập, hãy xác định nó là mở, đóng, vừa mở vừa đóng hay không mở cũng không đóng, và nó có compact hay không. Nêu lý do trong mỗi trường hợp.

1. $\{(x, y) : x > 0, \ y \ge 0\}$ trong $\mathbb{R}^2$.
2. Đường tròn $\{(x, y) : x^2 + y^2 = 1\}$.
3. Tập $\mathbb{Z}^2$ các điểm có tọa độ nguyên.
4. Dải $\{(x, y) : 0 < x < 1\}$.
5. Tập $\{(x, y, z) : x + y + z \le 1, \ x, y, z \ge 0\}$.
:::

::: exercise exr:top-interior-practice {level=1}
Tìm phần trong, bao đóng và biên của mỗi tập trong $\mathbb{R}^2$.

1. Hình tròn thủng $\{(x, y) : 0 < x^2 + y^2 < 1\}$.
2. Tập $\{(x, y) : y > 0\} \cup \{(0, 0)\}$.
3. Tập $\{(1/k, 0) : k = 1, 2, 3, \dots\}$.
:::

::: exercise exr:top-sequence-practice {level=1}
Tìm giới hạn của mỗi dãy trong $\mathbb{R}^2$ hoặc $\mathbb{R}^3$, hoặc chứng minh rằng nó không có giới hạn.

1. $\mathbf{x}_k = \big( 1/k, \ (1 + 1/k)^k \big)$.
2. $\mathbf{x}_k = \big( (\sin k)/k, \ 2^{-k}, \ k/(k + 1) \big)$.
3. $\mathbf{x}_k = \big( \cos(\pi k), \ 1/k \big)$. Tìm hai dãy con có giới hạn khác nhau.
:::

::: exercise exr:top-continuity-practice {level=1}
1. Hàm $f(x, y) = \dfrac{x^2 + y}{x^2 + y^2 - 1}$ liên tục ở đâu?
2. Tìm $\lim_{(x, y) \to (1, 2)} \dfrac{xy - 2}{x + y}$.
3. Chứng minh rằng $\lim_{(x, y) \to (0, 0)} \dfrac{x^3}{x^2 + y^2} = 0$. Hãy dùng tọa độ cực.
:::

::: exercise exr:top-connected-practice {level=1}
Xác định tập nào trong các tập sau của $\mathbb{R}^2$ là lồi và tập nào là liên thông đường.

1. Hình vuông đóng $[0, 1]^2$.
2. Hợp của hai trục $\{(x, y) : xy = 0\}$.
3. Hypebol $\{(x, y) : xy = 1\}$.
4. Mặt phẳng bỏ đi hình tròn đơn vị đóng.
:::

::: exercise exr:top-closure-ball {level=2}
Cho $\mathbf{a} \in \mathbb{R}^n$ và $r > 0$. Chứng minh rằng bao đóng của hình cầu mở $B(\mathbf{a}, r)$ là hình cầu đóng $\overline{B}(\mathbf{a}, r)$, và biên của nó là mặt cầu $\{\mathbf{x} : \lVert \mathbf{x} - \mathbf{a} \rVert = r\}$. Hãy dùng các điểm $\mathbf{a} + t(\mathbf{x} - \mathbf{a})$ với $t < 1$ gần 1.
:::

::: exercise exr:top-unions-fail {level=2}
1. Cho các tập đóng $F_1, F_2, \dots$ của $\mathbb{R}$ có hợp không đóng.
2. Cho các tập mở $U_1, U_2, \dots$ của $\mathbb{R}^2$ có giao không mở.
3. Hợp của các hình cầu đóng $\overline{B}(\mathbf{0}, 1 - 1/k)$, với $k \ge 1$, là mở, đóng hay không mở cũng không đóng?
:::

::: exercise exr:top-limits-two-var {level=2}
Tìm mỗi giới hạn tại $(0, 0)$ hoặc chứng minh rằng nó không tồn tại.

1. $\dfrac{xy}{x^2 + y^2}$.
2. $\dfrac{x^2 y^2}{x^2 + y^2}$.
3. $\dfrac{x^2 y}{x^4 + y^2}$.
4. $\dfrac{\sin(x^2 + y^2)}{x^2 + y^2}$.
:::

::: exercise exr:top-extension {level=2}
Cho $f(x, y) = \dfrac{x^3 - y^3}{x^2 + y^2}$ với $(x, y) \ne (0, 0)$. Chứng minh rằng $f$ có giới hạn tại gốc tọa độ, và $f$ với $f(0, 0)$ bằng giới hạn này là liên tục trên $\mathbb{R}^2$. Rồi chứng minh rằng hàm của @ex:top-limit-along-lines không có mở rộng liên tục như vậy.
:::

::: exercise exr:top-graph-closed {level=2}
Cho $g \colon \mathbb{R} \to \mathbb{R}$ liên tục.

1. Chứng minh rằng đồ thị $\{(x, g(x)) : x \in \mathbb{R}\}$ là đóng trong $\mathbb{R}^2$. Hãy dùng @prop:top-preimages với hàm $(x, y) \mapsto y - g(x)$.
2. Chứng minh rằng miền $\{(x, y) : y > g(x)\}$ phía trên đồ thị là mở.
3. Cho một hàm $g$ không liên tục mà đồ thị của nó là đóng.
:::

::: exercise exr:top-uniform-practice {level=2}
1. Chứng minh rằng $\mathbf{x} \mapsto \lVert \mathbf{x} \rVert$ liên tục đều trên $\mathbb{R}^n$.
2. Chứng minh rằng $f(x, y) = 1/(x^2 + y^2)$ không liên tục đều trên hình tròn thủng $\{0 < x^2 + y^2 < 1\}$.
3. Hàm $f$ của phần 2 có liên tục đều trên hình vành khăn $\{1/4 \le x^2 + y^2 \le 1\}$ không?
:::

::: exercise exr:top-compact-lean {level=2 lean=true}
Trong Mathlib, hình cầu đóng $\overline{B}(\mathbf{a}, r)$ là `Metric.closedBall a r`, và một tập `K` là compact khi `IsCompact K` đúng. Hãy chứng minh trong Lean rằng mỗi hình cầu đóng của `EuclideanSpace ℝ (Fin 2)` là compact. Rồi chứng minh rằng mỗi tập đóng và bị chặn của không gian này là compact, như trong @thm:heine-borel.
:::

::: lean exr:top-compact-lean
:::

::: exercise exr:top-image-compact {level=3}
Cho $K \subseteq \mathbb{R}^n$ compact và cho $\mathbf{f} \colon K \to \mathbb{R}^m$ liên tục.

1. Chứng minh rằng ảnh $\mathbf{f}(K)$ là compact.
2. Suy ra @thm:extreme-value-rn từ phần 1 và sự kiện rằng một tập compact khác rỗng của $\mathbb{R}$ chứa cận trên đúng của nó.
3. Chỉ ra bằng một ví dụ rằng ảnh của một tập đóng qua một ánh xạ liên tục không nhất thiết đóng.
:::

::: exercise exr:top-distance-closed-set {level=3}
Cho $F \subseteq \mathbb{R}^n$ đóng và khác rỗng, và đặt $d_F(\mathbf{x}) = \inf \{ \lVert \mathbf{x} - \mathbf{y} \rVert : \mathbf{y} \in F \}$.

1. Chứng minh rằng $|d_F(\mathbf{x}) - d_F(\mathbf{z})| \le \lVert \mathbf{x} - \mathbf{z} \rVert$, nên $d_F$ liên tục đều.
2. Chứng minh rằng cận dưới đúng đạt được: có một $\mathbf{y} \in F$ với $\lVert \mathbf{x} - \mathbf{y} \rVert = d_F(\mathbf{x})$.
3. Chứng minh rằng $d_F(\mathbf{x}) = 0$ khi và chỉ khi $\mathbf{x} \in F$.
4. Cho $K$ compact, $F$ đóng, và $K \cap F$ rỗng. Chứng minh rằng có một $\delta > 0$ với $\lVert \mathbf{x} - \mathbf{y} \rVert \ge \delta$ với mọi $\mathbf{x} \in K$ và $\mathbf{y} \in F$. Chỉ ra rằng điều này sai với hai tập đóng rời nhau.
:::

::: exercise exr:top-open-connected {level=3}
Cho $U \subseteq \mathbb{R}^n$ mở và khác rỗng, và giả sử $U$ không phải là hợp của hai tập mở khác rỗng rời nhau. Chứng minh rằng $U$ liên thông đường. Cố định $\mathbf{a} \in U$ và cho $V$ là tập các điểm của $U$ được nối với $\mathbf{a}$ bởi một đường đi trong $U$. Chứng minh rằng $V$ và $U \setminus V$ đều mở.
:::

::: exercise exr:top-sine-curve {level=3}
Cho $G = \{(x, \sin(1/x)) : 0 < x \le 1\}$ và cho $A = G \cup \{(0, y) : -1 \le y \le 1\}$.

1. Chứng minh rằng $G$ liên thông đường, và $A$ là bao đóng của $G$, nên $A$ là compact.
2. Chứng minh rằng không có đường đi nào trong $A$ nối $(0, 0)$ với $(1, \sin 1)$.
:::

::: exercise exr:top-lebesgue-number {level=4 source=lebesgue1904}
Cho $K \subseteq \mathbb{R}^n$ compact, và cho $\mathcal{U}$ là một họ các tập mở có hợp chứa $K$.

1. Chứng minh rằng có một số $\lambda > 0$ sao cho với mỗi $\mathbf{x} \in K$ hình cầu $B(\mathbf{x}, \lambda)$ nằm trong một tập của $\mathcal{U}$. Một số $\lambda$ như vậy là một số Lebesgue của phủ.
2. Suy ra rằng hữu hạn tập của $\mathcal{U}$ phủ $K$.
:::
