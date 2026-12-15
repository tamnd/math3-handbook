---
title: Lời giải
source: content/N3-real-analysis/05-continuous-maps/solutions.md
source_hash: "f56af6f8"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mcont-continuity
1. Các ánh xạ $(x, y) \mapsto x$ và $(x, y) \mapsto y$ liên tục theo @ex:mcont-coordinates, nên các tích $x^2 y$ và $xy$ liên tục theo @prop:mcont-composition. Hàm sin liên tục trên $\mathbb{R}$, nên $\sin(xy)$ là hợp thành của các ánh xạ liên tục, và hiệu là liên tục.
2. Lấy $x_n = -1/n$. Khi đó $x_n \to 0$ và $f(x_n) = 0$, trong khi $f(0) = 1$. Mỗi điểm của $\mathbb{Z}$ là điểm cô lập trong $\mathbb{Z}$, nên mỗi ánh xạ trên $\mathbb{Z}$ là liên tục, và nói riêng thu hẹp của $f$ cũng vậy.
3. Với mỗi $t$ ta có $f(t) \le g(t) + d_\infty(f, g) \le \max g + d_\infty(f, g)$, nên $\max f \le \max g + d_\infty(f, g)$. Đổi vai trò của $f$ và $g$, ta được $|\max f - \max g| \le d_\infty(f, g)$, và $\delta = \varepsilon$ thỏa mãn.
:::

::: answer chk:mcont-open-preimage
1. Tập này là giao của nghịch ảnh của $\{ 1 \}$ qua $x + y + z$ với các nghịch ảnh của $[0, \infty)$ qua ba tọa độ. Bốn tập này đóng theo @thm:mcont-open-preimage, và giao của chúng cũng vậy.
2. Lấy $f = \sin$ và $F = \{ 0 \}$. Nghịch ảnh là tập các bội của $\pi$, tập này không bị chặn.
3. Có, với cả hai. Tích phân $I$ liên tục đối với $d_1$ và đối với $d_\infty$ theo @ex:mcont-integral, và tập này là nghịch ảnh của tập mở $(0, \infty)$.
:::

::: answer chk:mcont-homeomorphisms
1. Ánh xạ $x \mapsto 1/x$ là một song ánh liên tục từ $(0, 1)$ lên $(1, \infty)$, và ánh xạ ngược của nó là chính nó. Hàm mũ ánh xạ $\mathbb{R}$ lên $(0, \infty)$, với hàm ngược liên tục $\log$.
2. Ánh xạ $f(x) = x^3$ liên tục và tăng, và nó ánh xạ $\mathbb{R}$ lên $\mathbb{R}$. Hàm ngược của nó, hàm căn bậc ba, liên tục theo @thm:continuous-inverse. Hàm $d(x, y) = |f(x) - f(y)|$ là một mêtric, vì $f$ là đơn ánh, và $f$ là một phép đẳng cự từ $(\mathbb{R}, d)$ lên $(\mathbb{R}, |x - y|)$. Vậy các tập $d$-mở là các nghịch ảnh qua $f$ của các tập mở thông thường. Vì $f$ là một phép đồng phôi đối với mêtric thông thường, đây chính là các tập mở thông thường.
3. Một phép đồng phôi là một song ánh, nên một không gian đồng phôi với một không gian hữu hạn là hữu hạn, và một không gian đồng phôi với một không gian đếm được là đếm được. Tính chất mỗi hình cầu là hữu hạn không phải là tính chất tô pô. Các không gian $\mathbb{Z}$ và $\{ 1/n : n \ge 1 \}$ chỉ có các điểm cô lập, nên mỗi tập trong chúng là mở, và mỗi song ánh giữa chúng là một phép đồng phôi. Trong $\mathbb{Z}$ mỗi hình cầu là hữu hạn, trong khi hình cầu $B(1, 1)$ của không gian thứ hai chứa mọi điểm của nó.
:::

::: answer chk:mcont-compact
1. Theo bất đẳng thức Cauchy-Schwarz, $|x + y| \le \sqrt 2 \sqrt{x^2 + y^2} \le \sqrt 2$ trên hình tròn. Vậy giá trị lớn nhất là $\sqrt 2$, tại $(1/\sqrt 2, 1/\sqrt 2)$, và giá trị nhỏ nhất là $-\sqrt 2$, tại $(-1/\sqrt 2, -1/\sqrt 2)$.
2. Theo @thm:mcont-extreme-value, $f$ có một giá trị nhỏ nhất $c = f(p)$, và $c > 0$. Trên $(0, 1]$ điều này không còn đúng: $f(x) = x$ dương, với cận dưới đúng $0$.
3. Cho $(t_n)$ là một dãy của $[0, 2\pi)$. Một dãy con hội tụ về một $t \in [0, 2\pi]$ nào đó đối với mêtric thông thường. Nếu $t < 2\pi$, nó cũng hội tụ về $t$ đối với $d$, vì $d(s, t) \le |s - t|$. Nếu $t = 2\pi$, thì $d(t_n, 0) = 2\pi - t_n \to 0$ dọc theo dãy con đó. Vậy không gian này compact theo dãy. Ánh xạ $f$ là một song ánh lên $S$, và $|f(s) - f(t)| \le d(s, t)$, vì dây cung không dài hơn cung. Theo @thm:mcont-compact-bijection, nó là một phép đồng phôi.
:::

::: answer chk:mcont-uniform
1. Với $x, y \ge 1$, $|1/x - 1/y| = |x - y|/(xy) \le |x - y|$. Vậy $L = 1$ là một hằng số Lipschitz, và $f$ liên tục đều.
2. Với $|x|$, bất đẳng thức tam giác đảo cho $\big||x| - |y|\big| \le |x - y|$, với dấu bằng khi $x, y \ge 0$, nên $\omega(\delta) = \delta$. Với hàm sin, $\sin x - \sin y = 2 \cos\tfrac{x + y}{2} \sin\tfrac{x - y}{2}$. Với $|x - y| \le \delta \le \pi$, giá trị tuyệt đối của biểu thức này không quá $2 \sin(\delta/2)$, với dấu bằng tại $x = \delta/2$, $y = -\delta/2$. Vậy $\omega(\delta) = 2 \sin(\delta/2)$.
3. Chọn $\delta$ ứng với $\varepsilon = 1$. Có hữu hạn điểm $p_1, \dots, p_N$ của $(0, 1)$ sao cho mỗi điểm của $(0, 1)$ cách một trong số chúng không quá $\delta$. Khi đó $|f(x)| \le \max_k |f(p_k)| + 1$ với mọi $x$.
:::

::: answer chk:mcont-urysohn
1. Ở đây $d(x, A) = |x|$ và $d(x, B) = |x - 1|$. Vậy $g(x) = -x/(1 - 2x)$ trên $(-\infty, 0]$, $g(x) = x$ trên $[0, 1]$, và $g(x) = x/(2x - 1)$ trên $[1, \infty)$.
2. Hàm $|\sin(\pi x)|$ liên tục, và các không điểm của nó là các số nguyên.
3. Hàm $f(x, y) = \min(1, |xy|)$ liên tục, bằng $0$ trên trục $x$ và bằng $1$ trên đường hypebol. Không hàm $f$ nào như vậy là liên tục đều: các điểm $(n, 0)$ và $(n, 1/n)$ cách nhau $1/n$, và $f$ nhận các giá trị $0$ và $1$ tại chúng.
:::

## Bài tập

::: solution exr:mcont-epsilon-delta
1. Cho $d_\infty((x, y), (a, b)) < \delta$ với $\delta \le 1$. Khi đó $|y| \le |b| + 1$, và $|xy - ab| \le |x - a|\, |y| + |a|\, |y - b| < \delta (|a| + |b| + 1)$. Vậy $\delta = \min(1, \varepsilon / (|a| + |b| + 1))$ thỏa mãn.
2. Cho $|x - a| < \delta \le a/2$. Khi đó $x > a/2$, và $|1/x - 1/a| = |x - a|/(xa) < 2\delta/a^2 \le \varepsilon$ khi $\delta \le a^2\varepsilon/2$.
3. Ta có $x \le u + |x - u| \le \max(u, v) + d_\infty$, và tương tự $y \le \max(u, v) + d_\infty$, trong đó $d_\infty = d_\infty((x, y), (u, v))$. Vậy $\max(x, y) \le \max(u, v) + d_\infty$, và theo tính đối xứng $|\max(x, y) - \max(u, v)| \le d_\infty$.
:::

::: solution exr:mcont-evaluation-lipschitz
1. $|f(0) + f(1) - g(0) - g(1)| \le |f(0) - g(0)| + |f(1) - g(1)| \le 2 d_\infty(f, g)$. Với $f = 1$ và $g = 0$ cả hai vế đều bằng $2$, nên không hằng số nào nhỏ hơn thỏa mãn.
2. Đây là phần 3 của @chk:mcont-continuity.
3. $\big|\int f^2 - \int g^2\big| \le \int |f - g|\, |f + g| \le d_\infty(f, g) (d_\infty(f, 0) + d_\infty(g, 0))$. Với $f$ cố định và $d_\infty(f, g) < 1$, thừa số cuối không quá $2 d_\infty(f, 0) + 1$, điều này cho tính liên tục tại $f$. Với các hằng số $c$ và $c + h$, hiệu các giá trị là $2ch + h^2$, và tỉ số $(2ch + h^2)/h = 2c + h$ không bị chặn khi $c$ tăng.
:::

::: solution exr:mcont-half-line
1. Ánh xạ $x \mapsto x/(1 - x)$ liên tục và tăng trên $(0, 1)$, với các giới hạn $0$ và $+\infty$ tại hai đầu. Giải $y = x/(1 - x)$ ta được ánh xạ ngược $y \mapsto y/(1 + y)$, ánh xạ này liên tục trên $(0, \infty)$.
2. Ánh xạ $x \mapsto \log(x/(1 - x))$ là hợp thành của các phép đồng phôi $(0, 1) \to (0, \infty) \to \mathbb{R}$.
3. Ánh xạ $x \mapsto x/(1 - |x|)$, với $|x| = d_2(x, 0)$, liên tục trên hình tròn mở. Nó ánh xạ mỗi tia xuất phát từ $0$ vào chính tia đó và kéo giãn đoạn thẳng độ dài $1$ thành cả tia, như trong @ex:mcont-line-homeomorphism. Ánh xạ ngược $y \mapsto y/(1 + |y|)$ liên tục trên $\mathbb{R}^2$.
:::

::: solution exr:mcont-distance-continuous
1. Theo bất đẳng thức tam giác, $d(x, y) \le d(x, x') + d(x', y') + d(y', y)$, nên $d(x, y) - d(x', y') \le d(x, x') + d(y, y')$. Đổi vai trò các điểm có dấu phẩy và các điểm không có dấu phẩy để được dấu còn lại.
2. Nếu $x_n \to x$ và $y_n \to y$, thì $d_1((x_n, y_n), (x, y)) \to 0$, và phần 1 cho $|d(x_n, y_n) - d(x, y)| \to 0$.
3. Đường chéo là tập không điểm của hàm liên tục $d$ trên $X \times X$, nên nó đóng theo @thm:mcont-open-preimage.
:::

::: solution exr:mcont-lipschitz-uniform
1. $d(g(f(x)), g(f(y))) \le L_2\, d(f(x), f(y)) \le L_2 L_1\, d(x, y)$.
2. Cho $d(f(x), f(y)) \le C d(x, y)^\alpha$ với $C > 0$. Với $\varepsilon > 0$, đặt $\delta = (\varepsilon/C)^{1/\alpha}$. Khi đó $d(x, y) < \delta$ cho $d(f(x), f(y)) < C\delta^\alpha = \varepsilon$.
3. Với $h \ne 0$, $|f(x + h) - f(x)|/|h| \le C |h|^{\alpha - 1}$, đại lượng này tiến tới $0$. Vậy $f'(x) = 0$ tại mỗi điểm, và $f$ là hàm hằng theo định lý giá trị trung bình (@thm:mean-value).
4. Cho $D$ là một cận của các khoảng cách. Với $\beta < \alpha$, $d(x, y)^\alpha = d(x, y)^\beta d(x, y)^{\alpha - \beta} \le D^{\alpha - \beta} d(x, y)^\beta$. Vậy hằng số $C D^{\alpha - \beta}$ thỏa mãn với số mũ $\beta$.
:::

::: solution exr:mcont-square-not-uniform
1. Các điểm $n$ và $n + 1/n$ cách nhau $1/n$, và $(n + 1/n)^2 - n^2 = 2 + 1/n^2 > 2$. Vậy không $\delta$ nào đáp ứng được $\varepsilon = 2$.
2. Với $|x - y| = s$ trong $[-R, R]$, ta có $|x^2 - y^2| = s\, |x + y| \le s(2R - s)$, với dấu bằng tại $x = R$, $y = R - s$. Hàm $s(2R - s)$ tăng cho tới $s = R$. Vậy $\omega(\delta) = 2R\delta - \delta^2$ với $\delta \le R$ và $\omega(\delta) = R^2$ với $\delta \ge R$. Nó tiến tới $0$ khi $\delta \to 0$.
3. Các điểm $x_n = 1/(2\pi n + \pi/2)$ và $y_n = 1/(2\pi n)$ tiến lại gần nhau, trong khi $\sin(1/x_n) - \sin(1/y_n) = 1$. Hàm $x \sin(1/x)$ thác triển được thành một hàm liên tục trên $[0, 1]$ với giá trị $0$ tại $0$, vì $|x \sin(1/x)| \le x$. Trên tập compact $[0, 1]$, nó liên tục đều theo @thm:mcont-heine-cantor, và thu hẹp của nó cũng vậy.
4. Theo @ex:mcont-powers, $|\sqrt x - \sqrt y| \le |x - y|^{1/2}$ trên $[0, \infty)$, nên $\sqrt x$ liên tục Hölder với số mũ $\tfrac12$ và liên tục đều. Nó không phải là một hàm Lipschitz, theo @ex:mcont-sqrt-modulus.
:::

::: solution exr:mcont-closed-graph
1. Cho $(x_n, f(x_n)) \to (x, y)$ trong $X \times Y$. Khi đó $x_n \to x$, nên $f(x_n) \to f(x)$ theo tính liên tục, và đồng thời $f(x_n) \to y$. Giới hạn là duy nhất, nên $y = f(x)$, và $(x, y)$ nằm trên đồ thị. Theo @thm:mtop-closed-sequential, đồ thị là tập đóng.
2. Đồ thị là hợp của đường hypebol $xy = 1$ và điểm $(0, 0)$. Cả hai đều đóng, vì đường hypebol là một tập mức của $xy$. Hàm này không liên tục tại $0$, vì $f(1/n) = n$.
3. Cho $x_n \to x$. Một dãy con của $f(x_n)$, theo tính compact của $Y$, có một dãy con của nó hội tụ về một $y$ nào đó. Dọc theo dãy con này, $(x_n, f(x_n)) \to (x, y)$, nên $(x, y)$ nằm trên đồ thị đóng, và $y = f(x)$. Một dãy mà mỗi dãy con của nó có một dãy con với giới hạn $f(x)$ thì hội tụ về $f(x)$. Nếu không, sẽ có một $\varepsilon$ nào đó và một dãy con nào đó luôn có khoảng cách ít nhất $\varepsilon$ tới $f(x)$. Theo @prop:mcont-sequential, $f$ liên tục.
:::

::: solution exr:mcont-pasting
1. Cho $F$ đóng trong $Y$. Khi đó $f^{-1}(F) = (A \cap f^{-1}(F)) \cup (B \cap f^{-1}(F))$. Tập thứ nhất đóng trong $A$, nên nó bằng $A \cap C$ với một tập đóng $C$ của $X$, và nó đóng trong $X$ vì $A$ đóng. Điều tương tự đúng với tập thứ hai. Hợp của hai tập đóng là tập đóng.
2. Với $A$ và $B$ mở, cùng lập luận đó vẫn đúng với (2) của @thm:mcont-open-preimage và các tập mở.
3. Cho $A = (-\infty, 0]$ và $B = (0, \infty)$, và cho $f = 0$ trên $A$ và $f = 1$ trên $B$. Các thu hẹp là hàm hằng, nên chúng liên tục, và $f$ không liên tục tại $0$.
4. Hai công thức trùng nhau tại $1$, và $[0, 1]$ và $[1, 2]$ là các tập đóng. Phần 1 áp dụng được.
:::

::: solution exr:mcont-lean
Mệnh đề thứ nhất kết hợp tính liên tục của ánh xạ đồng nhất và của một hằng. Mệnh đề thứ hai và thứ ba là các bổ đề của Mathlib. Mệnh đề cuối cùng viết lại tính liên tục bằng `Metric.continuous_iff`:

```lean
example {X : Type*} [MetricSpace X] (p : X) : Continuous fun x : X => dist x p :=
  continuous_id.dist continuous_const

example {X : Type*} [MetricSpace X] : Continuous fun q : X × X => dist q.1 q.2 :=
  continuous_dist

example {X Y : Type*} [MetricSpace X] [MetricSpace Y] {f : X → Y} {K : NNReal}
    (hf : LipschitzWith K f) : Continuous f :=
  hf.continuous

example {X Y : Type*} [MetricSpace X] [MetricSpace Y] {f : X → Y} (hf : Continuous f) :
    ∀ b, ∀ ε > 0, ∃ δ > 0, ∀ a, dist a b < δ → dist (f a) (f b) < ε :=
  Metric.continuous_iff.mp hf
```
:::

::: solution exr:mcont-closed-map
1. Cho $F$ đóng trong không gian compact $K$. Khi đó $F$ compact (@prop:cpt-closed-subset), nên $f(F)$ compact (@thm:mcont-compact-image) và đóng (@prop:cpt-closed-bounded).
2. Với một song ánh $f$ có ánh xạ ngược $g$, nghịch ảnh $g^{-1}(F)$ là $f(F)$. Nếu $f$ đóng, các nghịch ảnh của các tập đóng qua $g$ là đóng, và $g$ liên tục. Cùng với phần 1, điều này cho @thm:mcont-compact-bijection.
3. Tập $[\pi, 2\pi)$ đóng trong $[0, 2\pi)$, vì nó là giao của $[0, 2\pi)$ với tập đóng $[\pi, 2\pi]$. Ảnh của nó là nửa dưới của đường tròn bỏ đi điểm $(1, 0)$. Điểm này là giới hạn của $f(2\pi - 1/n)$, nên ảnh không đóng.
4. Đường hypebol $xy = 1$ là tập đóng, và hình chiếu của nó là $\mathbb{R} \setminus \{ 0 \}$, tập này không đóng. Cho $K$ compact và $F$ đóng trong $\mathbb{R} \times K$, và cho $x_n \to x$ với $(x_n, k_n) \in F$. Một dãy con của $(k_n)$ hội tụ về một $k \in K$ nào đó. Dọc theo dãy con này $(x_n, k_n) \to (x, k)$, nên $(x, k) \in F$ và $x$ nằm trong hình chiếu của $F$.
:::

::: solution exr:mcont-heine-cantor-lebesgue
1. Mỗi $U_x$ mở theo @thm:mcont-open-preimage, và nó chứa $x$.
2. Cho $d(y, z) < \delta$. Hình cầu $B(y, \delta)$ chứa $z$, và nó nằm trong một $U_x$ nào đó. Vậy cả $f(y)$ và $f(z)$ đều nằm trong $B(f(x), \varepsilon/2)$, và $d(f(y), f(z)) < \varepsilon$.
3. Không gian $(0, 1]$ không compact, và phủ của phần 1 đối với $1/x$ không có số Lebesgue. Gần $0$, các tập $U_x$ trở nên ngắn hơn mọi $\delta$ cố định.
:::

::: solution exr:mcont-circle-interval
1. Vì $h$ là toàn ánh, có các điểm $a, b \in S$ với $h(a) = 0$ và $h(b) = 1$. Chúng khác $p$, và chúng chia đường tròn thành hai cung, một trong hai cung không chứa $p$. Cho $\gamma$ chạy dọc theo cung đó từ $a$ tới $b$, dưới dạng $t \mapsto (\cos(\theta_0 + t\theta), \sin(\theta_0 + t\theta))$ với các góc thích hợp.
2. Hàm $h \circ \gamma$ liên tục trên $[0, 1]$, với giá trị $0$ tại $0$ và $1$ tại $1$. Theo @thm:intermediate-value, nó nhận giá trị $\tfrac12$ tại một $t$ nào đó. Khi đó $h(\gamma(t)) = h(p)$, nên $\gamma(t) = p$ vì $h$ là đơn ánh. Điều này mâu thuẫn với cách chọn cung.
3. Cho $h \colon \mathbb{R}^2 \to \mathbb{R}$ là một phép đồng phôi, $p$ là một điểm và $c = h(p)$. Chọn $a$ và $b$ với $h(a) < c < h(b)$. Một đường đi từ $a$ tới $b$ gồm một hoặc hai đoạn thẳng tránh được $p$. Định lý giá trị trung gian cho $h$ dọc theo đường đi này cho một điểm của đường đi có giá trị $c$, và do đó là điểm $p$, mâu thuẫn.
4. Khoảng $[0, 1]$ compact và $[0, 1)$ thì không, nên @prop:mcont-topological áp dụng được. Cho $h \colon [0, 1) \to (0, 1)$ là một phép đồng phôi và $c = h(0)$. Có các điểm của $(0, 1)$ nằm ở mỗi phía của $c$, và chúng là $h(a)$ và $h(b)$ với $a, b > 0$. Đoạn thẳng giữa $a$ và $b$ tránh $0$, và định lý giá trị trung gian cho $h$ trên đoạn đó cho một mâu thuẫn như trong phần 2.
:::

::: solution exr:mcont-totally-bounded-image
1. Cho $\varepsilon > 0$, và chọn $\delta$ ứng với $\varepsilon$ theo tính liên tục đều. Cho $\{ a_1, \dots, a_n \}$ là một $\delta$-lưới của $A$ gồm các điểm của $A$ (@prop:cpt-net-inside). Với $x \in A$, có một $a_i$ với $d(x, a_i) < \delta$, nên $d(f(x), f(a_i)) < \varepsilon$. Vậy các điểm $f(a_i)$ tạo thành một $\varepsilon$-lưới hữu hạn của $f(A)$.
2. Hàm $1/x$ ánh xạ tập hoàn toàn bị chặn $(0, 1]$ lên $[1, \infty)$, tập này không bị chặn.
3. Một tập bị chặn của $\mathbb{R}^m$ là hoàn toàn bị chặn theo @prop:cpt-rm-totally-bounded. Ảnh của nó hoàn toàn bị chặn theo phần 1, và do đó bị chặn.
4. Tập $(0, 1)$ trù mật trong $[0, 1]$, và $\mathbb{R}$ đầy đủ. Theo @thm:cmpl-extension, $f$ thác triển được thành một hàm liên tục đều trên $[0, 1]$.
:::

::: solution exr:mcont-distance-compact-closed
1. Hàm $(a, b) \mapsto d(a, b)$ liên tục trên không gian compact $K \times L$, theo @exr:mcont-distance-continuous và @prop:cpt-product-two. Nó có một giá trị nhỏ nhất theo @thm:mcont-extreme-value.
2. Đặt $r = d(K, F)$ và cho $F'$ là tập các $b \in F$ với $d(b, K) \le r + 1$. Nó đóng, vì nó là giao của $F$ với một tập đóng, và khác rỗng. Nó bị chặn, vì $K$ bị chặn. Vậy $F'$ compact theo @thm:cpt-heine-borel, và $d(K, F') = r$. Phần 1 cho các điểm cần tìm.
3. Các điểm $x_n = (1 + 1/n) e^{(n)}$ thỏa mãn $d_2(x_m, x_n) > \sqrt 2$ với $m \ne n$. Vậy không dãy nào gồm các điểm khác nhau của $F = \{ x_n \}$ hội tụ, và $F$ đóng. Các khoảng cách $d_2(0, x_n) = 1 + 1/n$ có cận dưới đúng $1$, và không điểm nào của $F$ đạt giá trị này.
:::

::: solution exr:mcont-tietze
1. Đặt $A_- = \{ x \in A : u(x) \le -c/3 \}$ và $A_+ = \{ x \in A : u(x) \ge c/3 \}$. Chúng đóng trong $A$, và do đó đóng trong $X$ vì $A$ đóng, và chúng rời nhau. Nếu cả hai đều khác rỗng, cho $g$ là hàm của @prop:mcont-urysohn ứng với chúng và đặt $v = (c/3)(2g - 1)$. Trên $A_-$ ta có $v = -c/3$ và $u \in [-c, -c/3]$. Trên $A_+$ ta có $v = c/3$ và $u \in [c/3, c]$. Ở những điểm khác của $A$, cả hai đều nằm trong $[-c/3, c/3]$. Trong mỗi trường hợp $|u - v| \le 2c/3$. Nếu chỉ $A_+$ rỗng, lấy $v = -c/3$, nếu chỉ $A_-$ rỗng, lấy $v = c/3$, và nếu cả hai đều rỗng, lấy $v = 0$.
2. Áp dụng phần 1 cho $u_0 = f$ với $c = 1$, ta được $v_1$. Sai số $u_1 = f - v_1$ trên $A$ có giá trị trong $[-\tfrac23, \tfrac23]$. Áp dụng phần 1 cho $u_1$ với $c = \tfrac23$, và cứ thế tiếp tục. Ở bước $n$, sai số $u_{n-1}$ bị chặn bởi $(\tfrac23)^{n-1}$, và $v_n$ bị chặn bởi $\tfrac13 (\tfrac23)^{n-1}$.
3. Chuỗi hội tụ tại mỗi điểm, bằng cách so sánh với một chuỗi hình học, và $|F| \le \sum_n \tfrac13 (\tfrac23)^{n-1} = 1$. Trên $A$, cận sai số $(\tfrac23)^n$ tiến tới $0$, nên $F = f$. Đặt $S_N = v_1 + \dots + v_N$. Khi đó $|F - S_N| \le (\tfrac23)^N$ trên $X$. Cho $x$ và $\varepsilon > 0$, chọn $N$ với $(\tfrac23)^N < \varepsilon/3$, rồi chọn $\delta$ với $|S_N(y) - S_N(x)| < \varepsilon/3$ khi $d(x, y) < \delta$. Khi đó $|F(y) - F(x)| < \varepsilon$.
4. Đặt $\varphi(y) = y/(1 + |y|)$, một phép đồng phôi từ $\mathbb{R}$ lên $(-1, 1)$. Phần 3 thác triển $\varphi \circ f$ thành một hàm liên tục $F \colon X \to [-1, 1]$. Tập $D$ nơi $|F| = 1$ là tập đóng và rời với $A$. Nếu $D$ rỗng, đặt $G = F$. Nếu không, cho $g$ là hàm của @prop:mcont-urysohn với $g = 0$ trên $A$ và $g = 1$ trên $D$, và đặt $G = (1 - g) F$. Khi đó $G = F$ trên $A$, và $|G| < 1$ ở mọi nơi. Hàm $\varphi^{-1} \circ G$ liên tục trên $X$ và là một thác triển của $f$.
:::

::: solution exr:mcont-hilbert-curve
1. Cho $m \ge n$ và $t \in [0, 1]$. Chọn $k$ với $t \in I_{n,k}$. Khoảng $I_{n,k}$ là hợp của $4^{m-n}$ khoảng $I_{m,j}$, và $t$ nằm trong một khoảng trong số đó. Theo tính lồng nhau, $Q_{m,j} \subseteq Q_{n,k}$. Vậy $h_m(t)$ và $h_n(t)$ đều nằm trong $Q_{n,k}$, hình vuông có đường kính $\sqrt 2 \cdot 2^{-n}$.
2. Theo phần 1, các tọa độ của $h_n$ tạo thành các dãy Cauchy đối với $d_\infty$ trong $C[0, 1]$, không gian này đầy đủ (@cor:cmpl-continuous-functions). Vậy $h_n \to h$ đều, và $h$ liên tục. Với $t \in I_{n,k}$, các điểm $h_m(t)$ với $m \ge n$ nằm trong tập đóng $Q_{n,k}$, và giới hạn của chúng cũng vậy.
3. Ảnh $h([0, 1])$ compact theo @thm:mcont-compact-image, nên nó đóng. Nó cắt mỗi $Q_{n,k}$, theo phần 2. Mỗi điểm của $Q$ nằm trong một $Q_{n,k}$ nào đó với mỗi $n$, nên nó cách ảnh không quá $\sqrt 2 \cdot 2^{-n}$. Vậy ảnh trù mật và đóng, và nó là toàn bộ $Q$.
4. Nếu $|s - t| \le 4^{-n}$, thì $s$ và $t$ nằm trong cùng một khoảng $I_{n,k}$ hoặc trong hai khoảng liên tiếp. Ảnh của chúng nằm trong một hình vuông hoặc trong hai hình vuông có chung một cạnh, hai hình vuông này tạo thành một hình chữ nhật có đường kính $\sqrt 5 \cdot 2^{-n}$. Cho $s \ne t$, chọn $n$ với $4^{-n-1} < |s - t| \le 4^{-n}$. Khi đó $2^{-n} < 2|s - t|^{1/2}$, nên $d_2(h(s), h(t)) \le 2\sqrt 5\, |s - t|^{1/2}$.
5. Nếu $h$ là đơn ánh, thì nó sẽ là một phép đồng phôi từ $[0, 1]$ lên $Q$ theo @thm:mcont-compact-bijection. Đặt $p = h(\tfrac12)$. Một đường đi gồm một hoặc hai đoạn thẳng trong $Q$ từ $h(0)$ tới $h(1)$ tránh được $p$. Ảnh của nó qua $h^{-1}$ là một hàm thực liên tục đi từ $0$ tới $1$ mà không bao giờ nhận giá trị $\tfrac12$. Điều này mâu thuẫn với định lý giá trị trung gian.
:::

::: solution exr:mcont-modulus-compute
1. Gói `examples/N3/modulus` làm việc này. Các phép kiểm thử của nó tìm lại được $\omega(\delta) = \sqrt{\delta}$ tại các bước $k/1024$ với $k = 1, 2, 4, \dots, 1024$ với sai số không quá $10^{-15}$. Trên một bước đi ngẫu nhiên với $600$ điểm, cửa sổ trượt và phép kiểm tra mọi cặp điểm cho cùng một số với bảy bước từ $0$ tới $1000$.
2. Hàm $f$ lồi, nên $f(x + \delta) - f(x)$ tăng theo $x$. Giá trị âm nhất của nó là tại $x = 0$, nơi nó bằng $\delta \log \delta$. Giá trị lớn nhất của nó là tại $x = 1 - \delta$, nơi nó xấp xỉ $\delta$. Vậy $\omega(\delta) = \delta \log(1/\delta)$ với các bước này, và chương trình tìm được giá trị này tới năm chữ số: $0.34657, 0.25993, 0.17329, 0.10830, \dots, 0.00677$. Hệ số góc của đường khớp là $0.72$. Hàm này không Lipschitz, vì $\omega(\delta)/\delta = \log(1/\delta)$ không bị chặn. Nó liên tục Hölder với số mũ $\tfrac12$, vì $\delta^{1/2} \log(1/\delta)$ bị chặn trên $(0, 1]$. Thật ra nó liên tục Hölder với mỗi số mũ nhỏ hơn $1$, và hệ số góc của đường khớp tăng dần về phía $1$ khi các bước nhỏ lại.
3. Các giá trị tại cùng các bước là $3.04, 2.18, 1.62, 1.17, 0.82, 0.56, 0.38, 0.25, 0.17$, và hệ số góc của đường khớp là $0.52$. Mỗi lần chia đôi bước, môđun liên tục giảm đi khoảng $\sqrt 2$ lần. Với vô hạn số hạng, tổng là liên tục Hölder với số mũ $\tfrac12$ và không với số mũ nào lớn hơn, và nó không khả vi tại điểm nào.
:::
