---
title: Lời giải
source: content/N2-multivariable-calculus/02-open-sets-continuity/solutions.md
source_hash: "cb08aac6"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:top-open-sets
1. Tập là hình tròn mở bỏ đi đoạn thẳng $x = 0$. Nó là mở: nó là giao của hình tròn mở với tập mở $\{x \ne 0\}$. Nó không đóng, vì các điểm $(1/k, 0)$ nằm trong nó còn giới hạn $(0, 0)$ của chúng thì không.
2. Phần trong là rỗng, vì mỗi hình cầu quanh một điểm của đoạn thẳng chứa các điểm có $y \ne 0$. Bao đóng là $[0, 1] \times \{0\}$, và biên cũng là $[0, 1] \times \{0\}$.
:::

::: answer chk:top-sequences
1. Các tọa độ dần tới $1/2$ và $1$, nên giới hạn là $(1/2, 1)$ theo @prop:coordinatewise-convergence.
2. Các điểm $(1 - 1/k, 0)$ nằm trong hình tròn và dần tới $(1, 0)$, điểm không nằm trong hình tròn. Theo @prop:top-closed-sequences hình tròn không đóng.
:::

::: answer chk:top-compact
Hình vuông đóng và bị chặn, nên nó compact. Đường thẳng không bị chặn. Hình elip đặc $x^2 + 4y^2 \le 4$ đóng và nằm trong $\overline{B}(\mathbf{0}, 2)$, nên nó compact. Tập $\{1/k\}$ bị chặn nhưng không đóng, vì thiếu điểm giới hạn 0 của nó, nên nó không compact.
:::

::: answer chk:top-continuity
1. Trên tập $\{(x, y) : x \ne y\}$, vì là thương của các đa thức.
2. Không. Trên trục $x$ giá trị bằng 1, và trên trục $y$ giá trị bằng $-1$.
:::

::: answer chk:top-extreme
1. Trên $[0, 1]^2$ giá trị lớn nhất là $f(1, 1) = 2$. Trên hình vuông mở $f < 2$, nhưng $f$ nhận các giá trị gần 2 tùy ý, nên không có giá trị lớn nhất.
2. Có: $|\sin(x + y) - \sin(u + v)| \le |x - u| + |y - v| \le \sqrt 2 \, \lVert (x, y) - (u, v) \rVert$, nên $\delta = \varepsilon / \sqrt 2$ là đủ.
:::

::: answer chk:top-connected
1. Nó lồi: nếu $y_1 > x_1^2$ và $y_2 > x_2^2$, thì theo tính lồi của $t \mapsto t^2$ điểm $(1 - s)(x_1, y_1) + s(x_2, y_2)$ thỏa mãn $(1 - s)y_1 + s y_2 > (1 - s)x_1^2 + s x_2^2 \ge \big((1 - s)x_1 + s x_2\big)^2$. Vậy nó liên thông đường.
2. Không. Hàm $x^2 - y^2$ liên tục, nhận giá trị $1$ tại $(1, 0)$ và $-1$ tại $(0, 1)$, nhưng không bao giờ bằng 0 trên tập.
:::

## Bài tập

::: solution exr:top-open-closed-practice
1. Không mở cũng không đóng. Điểm $(1, 0)$ nằm trong tập, nhưng mỗi hình cầu quanh nó chứa các điểm có $y < 0$. Các điểm $(1/k, 1)$ nằm trong tập và dần tới $(0, 1)$, điểm không thuộc tập. Không compact, vì nó không bị chặn.
2. Đóng, vì là tập mức $\{x^2 + y^2 = 1\}$ của một hàm liên tục, và không mở. Nó bị chặn, nên nó compact.
3. Đóng và không mở. Mỗi điểm $\mathbf{p}$ ngoài $\mathbb{Z}^2$ có khoảng cách dương $r$ tới điểm gần nhất của $\mathbb{Z}^2$, và $B(\mathbf{p}, r)$ không gặp $\mathbb{Z}^2$. Không compact, vì nó không bị chặn.
4. Mở, vì là $\{0 < x\} \cap \{x < 1\}$. Không đóng và không compact.
5. Đóng, vì là giao của bốn tập đóng $\{x + y + z \le 1\}$, $\{x \ge 0\}$, $\{y \ge 0\}$ và $\{z \ge 0\}$. Mỗi tọa độ nằm trong $[0, 1]$, nên tập bị chặn và compact. Không mở.
:::

::: solution exr:top-interior-practice
1. Tập là mở, nên nó là phần trong của chính nó. Bao đóng của nó là hình tròn đơn vị đóng, và biên của nó là đường tròn đơn vị cùng với gốc tọa độ.
2. Phần trong là nửa mặt phẳng $\{y > 0\}$, vì mỗi hình cầu quanh gốc tọa độ chứa các điểm có $y < 0$. Bao đóng là $\{y \ge 0\}$, và biên là trục $x$.
3. Phần trong là rỗng. Bao đóng là tập cùng với gốc tọa độ, vì $(1/k, 0) \to (0, 0)$ và mỗi điểm khác ở ngoài tập có một hình cầu không gặp tập. Biên là bao đóng.
:::

::: solution exr:top-sequence-practice
1. $(0, e)$, vì $(1 + 1/k)^k \to e$ theo N1.
2. $(0, 0, 1)$, vì $|\sin k / k| \le 1/k$.
3. $\cos(\pi k) = (-1)^k$, nên tọa độ thứ nhất không có giới hạn và dãy không có giới hạn. Các số hạng chẵn dần tới $(1, 0)$ và các số hạng lẻ dần tới $(-1, 0)$.
:::

::: solution exr:top-continuity-practice
1. Trên tập các điểm có $x^2 + y^2 \ne 1$, mặt phẳng bỏ đi đường tròn đơn vị.
2. Hàm liên tục tại $(1, 2)$, nên giới hạn là $(2 - 2)/3 = 0$.
3. Với $x = r\cos\theta$ và $y = r\sin\theta$, thương bằng $r \cos^3\theta$, có giá trị tuyệt đối không vượt quá $r = \lVert (x, y) \rVert$. Vậy $\delta = \varepsilon$ là đủ.
:::

::: solution exr:top-connected-practice
1. Lồi, nên liên thông đường.
2. Không lồi: trung điểm $(1/2, 1/2)$ của $(1, 0)$ và $(0, 1)$ không nằm trong tập. Liên thông đường: mỗi điểm được nối với gốc tọa độ dọc trục của nó.
3. Không lồi và không liên thông đường. Hàm $f(x, y) = x$ nhận các giá trị $1$ và $-1$ trên hyperbol nhưng không nhận giá trị 0, vì $xy = 1$ buộc $x \ne 0$.
4. Không lồi: đoạn thẳng từ $(-2, 0)$ tới $(2, 0)$ đi qua gốc tọa độ. Liên thông đường: đi dọc các tia và dọc đường tròn bán kính 2, như với hình vành khăn trong @sec:top-connected.
:::

::: solution exr:top-closure-ball
Cho $\lVert \mathbf{x} - \mathbf{a} \rVert \le r$ và đặt $\mathbf{x}_t = \mathbf{a} + t(\mathbf{x} - \mathbf{a})$ với $0 \le t < 1$. Khi đó $\lVert \mathbf{x}_t - \mathbf{a} \rVert = t \lVert \mathbf{x} - \mathbf{a} \rVert < r$, nên $\mathbf{x}_t \in B(\mathbf{a}, r)$, và $\lVert \mathbf{x}_t - \mathbf{x} \rVert = (1 - t)\lVert \mathbf{x} - \mathbf{a} \rVert \to 0$ khi $t \to 1$. Vậy $\mathbf{x}$ là giới hạn của các điểm của hình cầu và nằm trong bao đóng của nó, theo @prop:top-closed-sequences. Do đó $\overline{B}(\mathbf{a}, r)$ nằm trong bao đóng. Ngược lại, $\overline{B}(\mathbf{a}, r)$ đóng và chứa $B(\mathbf{a}, r)$, nên nó chứa bao đóng theo @prop:top-interior-closure. Hình cầu mở là mở, nên nó là phần trong của chính nó, và biên là $\overline{B}(\mathbf{a}, r) \setminus B(\mathbf{a}, r)$, tức mặt cầu.
:::

::: solution exr:top-unions-fail
1. $F_k = [1/k, 1]$. Hợp là $(0, 1]$, không đóng.
2. $U_k = B(\mathbf{0}, 1/k)$. Giao là $\{\mathbf{0}\}$, không mở.
3. Hợp là hình cầu mở $B(\mathbf{0}, 1)$: mỗi điểm có $\lVert \mathbf{x} \rVert < 1$ có $\lVert \mathbf{x} \rVert \le 1 - 1/k$ với $k$ lớn, và không điểm nào có $\lVert \mathbf{x} \rVert \ge 1$ nằm trong hợp. Vậy nó mở và không đóng.
:::

::: solution exr:top-limits-two-var
1. Không có giới hạn. Trên đường thẳng $y = mx$ giá trị bằng $m / (1 + m^2)$, phụ thuộc vào $m$.
2. Giới hạn bằng 0, vì $x^2 \le x^2 + y^2$ cho $0 \le x^2 y^2 / (x^2 + y^2) \le y^2$.
3. Không có giới hạn. Trên các trục giá trị bằng 0, và trên parabol $y = x^2$ nó bằng $x^4 / (2x^4) = 1/2$.
4. Giới hạn bằng 1. Đặt $t = x^2 + y^2$; khi đó $t \to 0$ và $(\sin t)/t \to 1$ khi $t \to 0$.
:::

::: solution exr:top-extension
Với $r = \lVert (x, y) \rVert$ ta có $|x|^3 \le r x^2$ và $|y|^3 \le r y^2$, nên $|f(x, y)| \le r (x^2 + y^2) / r^2 = r$. Vậy giới hạn tại gốc tọa độ bằng 0. Với $f(0, 0) = 0$ hàm liên tục tại gốc tọa độ, và nó liên tục tại các điểm khác vì là thương của các đa thức. Hàm của @ex:top-limit-along-lines không có giới hạn tại gốc tọa độ, nên không có giá trị nào tại gốc tọa độ làm cho nó liên tục tại đó.
:::

::: solution exr:top-graph-closed
1. Hàm $h(x, y) = y - g(x)$ liên tục trên $\mathbb{R}^2$ theo @prop:top-continuity-rules, và đồ thị là $h^{-1}(\{0\})$, là tập đóng theo @prop:top-preimages.
2. Miền là $h^{-1}\big((0, \infty)\big)$, là tập mở.
3. Cho $g(x) = 1/x$ với $x \ne 0$ và $g(0) = 0$. Đồ thị là hyperbol $xy = 1$ cùng với gốc tọa độ, hợp của hai tập đóng, nên nó đóng.
:::

::: solution exr:top-uniform-practice
1. Theo bất đẳng thức tam giác đảo, $\big| \lVert \mathbf{x} \rVert - \lVert \mathbf{y} \rVert \big| \le \lVert \mathbf{x} - \mathbf{y} \rVert$, nên $\delta = \varepsilon$ là đủ.
2. Lấy $\mathbf{x}_k = (1/k, 0)$ và $\mathbf{y}_k = (1/(k + 1), 0)$ với $k \ge 2$. Khoảng cách giữa chúng dần tới 0, nhưng $f(\mathbf{y}_k) - f(\mathbf{x}_k) = (k + 1)^2 - k^2 = 2k + 1 \ge 1$. Vậy không có $\delta$ nào dùng được cho $\varepsilon = 1$.
3. Có. Hình vành khăn đóng và bị chặn, nên nó compact, và $f$ liên tục trên nó. Theo @thm:uniform-continuity-rn hàm liên tục đều trên đó.
:::

::: solution exr:top-compact-lean
Mathlib chứng minh cả hai khẳng định cho mỗi không gian mêtric riêng, và `EuclideanSpace ℝ (Fin 2)` là một không gian như vậy:

```lean
example (a : EuclideanSpace ℝ (Fin 2)) (r : ℝ) :
    IsCompact (Metric.closedBall a r) :=
  isCompact_closedBall a r

example (K : Set (EuclideanSpace ℝ (Fin 2)))
    (hc : IsClosed K) (hb : Bornology.IsBounded K) : IsCompact K :=
  Metric.isCompact_of_isClosed_isBounded hc hb
```

Một không gian mêtric là riêng khi mỗi hình cầu đóng là compact, nên khẳng định thứ nhất là định nghĩa, và khẳng định thứ hai suy ra vì một tập bị chặn nằm trong một hình cầu đóng. Mathlib chứng minh rằng mỗi không gian định chuẩn thực hữu hạn chiều là riêng, và chứng minh quy về tính compact của các khoảng đóng bị chặn, như trong @thm:bolzano-weierstrass-rn. Hai chiều của @thm:heine-borel gộp lại là `Metric.isCompact_iff_isClosed_bounded`.
:::

::: hint exr:top-image-compact
1. Cho $(\mathbf{y}_k)$ là một dãy trong $\mathbf{f}(K)$ và chọn $\mathbf{x}_k \in K$ với $\mathbf{f}(\mathbf{x}_k) = \mathbf{y}_k$. Một dãy con của $(\mathbf{x}_k)$ hội tụ trong $K$; áp dụng $\mathbf{f}$.
2. Tập $f(K) \subseteq \mathbb{R}$ là compact, nên nó bị chặn và đóng. Cận trên đúng của nó là giới hạn của các điểm của $f(K)$, nên nó nằm trong $f(K)$.
3. Chiếu hyperbol $xy = 1$ xuống trục $x$ bởi $(x, y) \mapsto x$. Ảnh là $\mathbb{R} \setminus \{0\}$.
:::

::: hint exr:top-distance-closed-set
1. Với mỗi $\mathbf{y} \in F$, $d_F(\mathbf{x}) \le \lVert \mathbf{x} - \mathbf{y} \rVert \le \lVert \mathbf{x} - \mathbf{z} \rVert + \lVert \mathbf{z} - \mathbf{y} \rVert$. Lấy cận dưới đúng theo $\mathbf{y}$, rồi đổi vai trò $\mathbf{x}$ và $\mathbf{z}$.
2. Cố định $\mathbf{y}_0 \in F$. Cận dưới đúng trên $F$ bằng cận dưới đúng trên tập compact $F \cap \overline{B}(\mathbf{x}, \lVert \mathbf{x} - \mathbf{y}_0 \rVert)$, và có thể áp dụng @thm:extreme-value-rn.
3. Dùng phần 2.
4. Hàm $d_F$ liên tục và dương trên $K$ theo phần 3, nên nó có một giá trị nhỏ nhất dương $\delta$ trên $K$. Với hai tập đóng, lấy trục $x$ và hyperbol $xy = 1$.
:::

::: hint exr:top-open-connected
Nếu $\mathbf{b} \in V$ và $B(\mathbf{b}, r) \subseteq U$, thì mỗi điểm của hình cầu được nối với $\mathbf{b}$ bởi một đoạn thẳng, và do đó với $\mathbf{a}$: nối hai đường đi nối tiếp nhau. Vậy $V$ là mở. Nếu $\mathbf{b} \in U \setminus V$ và $B(\mathbf{b}, r) \subseteq U$, thì không điểm nào của hình cầu nằm trong $V$, theo cùng lập luận. Tập $V$ chứa $\mathbf{a}$, nên $U \setminus V$ là rỗng.
:::

::: hint exr:top-sine-curve
1. Ánh xạ $x \mapsto (x, \sin(1/x))$ là một đường đi trên mỗi khoảng $[s, 1]$. Với bao đóng, các điểm $(1/(2\pi k + \theta), \sin\theta)$ dần tới $(0, \sin\theta)$.
2. Giả sử $\boldsymbol{\gamma} = (\gamma_1, \gamma_2)$ là một đường đi như vậy, và cho $t_0$ là $t$ lớn nhất với $\gamma_1(t) = 0$. Với $t > t_0$ điểm $\boldsymbol{\gamma}(t)$ nằm trong $G$. Trong mỗi khoảng $(t_0, t_0 + \delta)$ hàm $\gamma_1$ nhận mọi giá trị trong một khoảng $(0, \eta)$ nào đó, theo @thm:intermediate-value, nên $\gamma_2$ nhận cả hai giá trị $1$ và $-1$ ở đó. Điều này mâu thuẫn với tính liên tục của $\gamma_2$ tại $t_0$.
:::

::: hint exr:top-lebesgue-number
1. Nếu không, có các điểm $\mathbf{x}_k \in K$ sao cho không tập nào của $\mathcal{U}$ chứa $B(\mathbf{x}_k, 1/k)$. Một dãy con hội tụ tới một $\mathbf{x} \in K$ nào đó, và $B(\mathbf{x}, r) \subseteq U$ với một $U \in \mathcal{U}$ và một $r > 0$ nào đó. Với $k_j$ lớn, $B(\mathbf{x}_{k_j}, 1/k_j) \subseteq B(\mathbf{x}, r)$.
2. Chọn lần lượt các điểm $\mathbf{x}_1, \mathbf{x}_2, \dots$ của $K$, mỗi điểm cách các điểm trước nó ít nhất $\lambda$, chừng nào các hình cầu $B(\mathbf{x}_i, \lambda)$ chưa phủ $K$. Nếu quá trình này không bao giờ dừng, dãy không có dãy con hội tụ. Khi nó dừng, mỗi hình cầu $B(\mathbf{x}_i, \lambda)$ nằm trong một tập của $\mathcal{U}$, và hữu hạn tập này phủ $K$.
:::
