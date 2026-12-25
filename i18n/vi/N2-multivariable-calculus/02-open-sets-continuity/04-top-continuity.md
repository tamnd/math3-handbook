---
title: Giới hạn và tính liên tục
source: content/N2-multivariable-calculus/02-open-sets-continuity/04-top-continuity.md
source_hash: "887834c5"
translator: agent
reviewed_by: ""
---

Cho $D \subseteq \mathbb{R}^n$ và $\mathbf{f} \colon D \to \mathbb{R}^m$. Các định nghĩa của N1 được chuyển sang với chuẩn thay cho giá trị tuyệt đối. Một điểm $\mathbf{a}$ là một [điểm tụ]{.idx} của $D$ nếu mỗi hình cầu $B(\mathbf{a}, r)$ chứa một điểm của $D$ khác $\mathbf{a}$. Điểm $\mathbf{a}$ không nhất thiết nằm trong $D$. Chẳng hạn, $\mathbf{0}$ là một điểm tụ của $\mathbb{R}^2 \setminus \{\mathbf{0}\}$.

::: definition def:top-function-limit (Giới hạn của hàm nhiều biến)
Cho $\mathbf{a}$ là một điểm tụ của $D$. Hàm $\mathbf{f}$ có giới hạn $\mathbf{L} \in \mathbb{R}^m$ tại $\mathbf{a}$, và ta viết $\lim_{\mathbf{x} \to \mathbf{a}} \mathbf{f}(\mathbf{x}) = \mathbf{L}$, nếu với mỗi $\varepsilon > 0$ có một $\delta > 0$ sao cho $\lVert \mathbf{f}(\mathbf{x}) - \mathbf{L} \rVert < \varepsilon$ với mọi $\mathbf{x} \in D$ có $0 < \lVert \mathbf{x} - \mathbf{a} \rVert < \delta$.
:::

::: lean def:top-function-limit
:::

::: definition def:continuous-rn (Tính liên tục trong $\mathbb{R}^n$)
Hàm $\mathbf{f}$ liên tục tại $\mathbf{a} \in D$ nếu với mỗi $\varepsilon > 0$ có một $\delta > 0$ sao cho $\lVert \mathbf{f}(\mathbf{x}) - \mathbf{f}(\mathbf{a}) \rVert < \varepsilon$ với mọi $\mathbf{x} \in D$ có $\lVert \mathbf{x} - \mathbf{a} \rVert < \delta$. Hàm liên tục trên $D$ nếu nó liên tục tại mỗi điểm của $D$.
:::

::: lean def:continuous-rn
:::

Tại một điểm tụ $\mathbf{a}$ của $D$ nằm trong $D$, tính liên tục có nghĩa là $\lim_{\mathbf{x} \to \mathbf{a}} \mathbf{f}(\mathbf{x}) = \mathbf{f}(\mathbf{a})$. Nói theo hình cầu, $\mathbf{f}$ ánh xạ các điểm của $D$ trong $B(\mathbf{a}, \delta)$ vào $B(\mathbf{f}(\mathbf{a}), \varepsilon)$. @fig:top-surface-continuous cho thấy điều này với một hàm hai biến, có đồ thị là một mặt.

::: figure fig:top-surface-continuous {fig=n2-surface-continuous width=0.7}
Đồ thị $z = f(x, y)$ của một hàm hai biến liên tục trên hình vuông $[-1, 1]^2$, vẽ như một lưới các đường cong. Các điểm $\mathbf{x}$ của một hình tròn nhỏ quanh $\mathbf{a}$ trong mặt phẳng có các giá trị $f(\mathbf{x})$ gần $f(\mathbf{a})$, nên phần đồ thị trên hình tròn ở gần điểm $(\mathbf{a}, f(\mathbf{a}))$.
:::

Chứng minh tiêu chuẩn dãy của N1 (@thm:sequential-criterion) vẫn đúng nguyên văn với chuẩn.

::: proposition prop:top-sequential-criterion (Tiêu chuẩn dãy trong $\mathbb{R}^n$)
Hàm $\mathbf{f} \colon D \to \mathbb{R}^m$ liên tục tại $\mathbf{a} \in D$ khi và chỉ khi $\mathbf{f}(\mathbf{x}_k) \to \mathbf{f}(\mathbf{a})$ với mỗi dãy $(\mathbf{x}_k)$ trong $D$ có $\mathbf{x}_k \to \mathbf{a}$. Tương tự, $\lim_{\mathbf{x} \to \mathbf{a}} \mathbf{f}(\mathbf{x}) = \mathbf{L}$ khi và chỉ khi $\mathbf{f}(\mathbf{x}_k) \to \mathbf{L}$ với mỗi dãy trong $D \setminus \{\mathbf{a}\}$ hội tụ tới $\mathbf{a}$.
:::

::: lean prop:top-sequential-criterion
:::

::: proposition prop:top-continuity-rules (Xây dựng các hàm liên tục)
1. Một ánh xạ $\mathbf{f} = (f_1, \dots, f_m) \colon D \to \mathbb{R}^m$ liên tục tại $\mathbf{a}$ khi và chỉ khi mỗi thành phần $f_i$ liên tục tại đó.
2. Tổng, tích và thương (khi mẫu khác 0) của các hàm liên tục $D \to \mathbb{R}$ là liên tục.
3. Nếu $\mathbf{f}$ liên tục tại $\mathbf{a}$ và $\mathbf{g}$ liên tục tại $\mathbf{f}(\mathbf{a})$, thì $\mathbf{g} \circ \mathbf{f}$ liên tục tại $\mathbf{a}$.
4. Các ánh xạ tuyến tính, các hàm tọa độ $\mathbf{x} \mapsto x_i$ và chuẩn $\mathbf{x} \mapsto \lVert \mathbf{x} \rVert$ liên tục trên $\mathbb{R}^n$.
:::

::: proof
Các phần 1 đến 3 suy ra từ tiêu chuẩn dãy cùng với @prop:coordinatewise-convergence và các quy tắc tính giới hạn của N1 (@thm:limit-algebra). Các ánh xạ tuyến tính liên tục theo @prop:linear-maps-continuous, và $\mathbf{x} \mapsto x_i$ là ánh xạ tuyến tính $\mathbf{x} \mapsto \mathbf{e}_i \cdot \mathbf{x}$. Với chuẩn, $\big| \lVert \mathbf{x} \rVert - \lVert \mathbf{a} \rVert \big| \le \lVert \mathbf{x} - \mathbf{a} \rVert$, nên $\delta = \varepsilon$ là đủ.
:::

::: lean prop:top-continuity-rules
:::

Vậy mỗi đa thức theo $x_1, \dots, x_n$ liên tục trên $\mathbb{R}^n$, và mỗi thương của các đa thức liên tục tại những nơi mẫu khác 0. Với các hàm sơ cấp của N1, như $\exp$ và $\sin$ (@def:exp, @def:sin), các hàm hợp như $f(x, y) = \exp(-x^2 - y^2) \sin(xy)$ liên tục trên $\mathbb{R}^2$.

## Giới hạn dọc các đường thẳng là chưa đủ

Với một biến, một điểm có thể được tiến tới từ hai phía. Trong mặt phẳng nó có thể được tiến tới dọc mỗi đường thẳng đi qua nó, và cả dọc các đường cong. Một giới hạn phải đúng cho tất cả các cách này cùng lúc.

::: example ex:top-limit-along-lines (Có giới hạn dọc mỗi đường thẳng, nhưng không có giới hạn)
Cho $f(x, y) = \dfrac{x y^2}{x^2 + y^4}$ với $(x, y) \ne (0, 0)$. Trên các trục $f = 0$. Trên đường thẳng $y = mx$ với $m \ne 0$,
$$ f(x, mx) = \frac{m^2 x^3}{x^2 + m^4 x^4} = \frac{m^2 x}{1 + m^4 x^2} \to 0 \quad (x \to 0) . $$
Vậy $f$ dần tới 0 dọc mỗi đường thẳng qua gốc tọa độ. Tuy nhiên, trên parabol $x = y^2$, $f(y^2, y) = y^4 / (2y^4) = 1/2$ với mỗi $y \ne 0$. Các điểm $(1/k^2, 1/k)$ dần tới $(0, 0)$ và giá trị của chúng là $1/2$, trong khi các điểm $(1/k, 0)$ dần tới $(0, 0)$ với giá trị 0. Theo @prop:top-sequential-criterion, $f$ không có giới hạn tại gốc tọa độ. @fig:top-limit-along-lines cho thấy các giá trị dọc ba đường thẳng và dọc parabol.
:::

::: figure fig:top-limit-along-lines {fig=n2-limit-along-lines width=0.75}
Các giá trị của $f(x, y) = x y^2 / (x^2 + y^4)$ tại các điểm $(t, mt)$ của ba đường thẳng, với $m = 1/2, 1, 2$, như các hàm của $t$. Mỗi đường cong dần tới 0 khi $t \to 0$, và mỗi đường có giá trị lớn nhất $1/2$. Tại các điểm $(t^2, t)$ của parabol $x = y^2$, giá trị bằng $1/2$ với mỗi $t \ne 0$.
:::

Để chứng minh một giới hạn tồn tại, hãy chặn hàm bởi một biểu thức dần tới 0. Với $g(x, y) = x^2 y / (x^2 + y^2)$ ta có $x^2 \le x^2 + y^2$, nên $|g(x, y)| \le |y| \le \lVert (x, y) \rVert$. Do đó $\lim_{(x, y) \to (0, 0)} g(x, y) = 0$, với $\delta = \varepsilon$. Tọa độ cực $x = r\cos\theta$, $y = r\sin\theta$ thường cho một cận như vậy: ở đây $g = r \cos^2\theta \sin\theta$, và $|g| \le r$.

## Tập mở và hàm liên tục

Các hàm liên tục cho một cách nhanh để chứng minh một tập là mở hoặc đóng.

::: proposition prop:top-preimages (Nghịch ảnh của tập mở và tập đóng)
Cho $\mathbf{f} \colon \mathbb{R}^n \to \mathbb{R}^m$ liên tục. Nếu $U \subseteq \mathbb{R}^m$ là mở, thì $\mathbf{f}^{-1}(U) = \{\mathbf{x} : \mathbf{f}(\mathbf{x}) \in U\}$ là mở. Nếu $F \subseteq \mathbb{R}^m$ là đóng, thì $\mathbf{f}^{-1}(F)$ là đóng.
:::

::: proof
Cho $\mathbf{a} \in \mathbf{f}^{-1}(U)$. Vì $U$ mở, có một $\varepsilon > 0$ sao cho $B(\mathbf{f}(\mathbf{a}), \varepsilon) \subseteq U$. Tính liên tục cho một $\delta > 0$ sao cho $\lVert \mathbf{x} - \mathbf{a} \rVert < \delta$ kéo theo $\mathbf{f}(\mathbf{x}) \in B(\mathbf{f}(\mathbf{a}), \varepsilon) \subseteq U$. Vậy $B(\mathbf{a}, \delta) \subseteq \mathbf{f}^{-1}(U)$. Với tập đóng, phần bù của $\mathbf{f}^{-1}(F)$ là $\mathbf{f}^{-1}$ của phần bù của $F$, là tập mở.
:::

::: lean prop:top-preimages
:::

Với một hàm liên tục $g \colon \mathbb{R}^n \to \mathbb{R}$ và một số $c$, tập $\{g < c\}$ là mở và các tập $\{g \le c\}$ và $\{g = c\}$ là đóng, vì $(-\infty, c)$ là mở còn $(-\infty, c]$ và $\{c\}$ là đóng trong $\mathbb{R}$. Với @prop:top-unions-intersections, tập $\{(x, y) : x^2 + y^2 < 4, \ y > x^2\}$ là mở, vì là giao của hai tập như vậy. Tập $\{g = c\}$ là một [tập mức]{.idx} của $g$. Với $n = 2$ nó là một đường mức, như trên một bản đồ độ cao. @fig:top-level-sets cho thấy các đường mức của $x^2 - y^2$. Chương 5 chứng minh rằng gradient của $g$ trực giao với các tập mức của nó.

::: figure fig:top-level-sets {fig=n2-level-sets width=0.55}
Các đường mức $x^2 - y^2 = c$ với $c = -2, -1, 0, 1, 2$. Với $c \ne 0$ chúng là các hypebol, và với $c = 0$ tập mức là cặp đường thẳng $y = \pm x$. Mỗi tập mức là đóng, theo @prop:top-preimages.
:::

::: check chk:top-continuity
1. Hàm $f(x, y) = (x + y)/(x - y)$ liên tục ở đâu?
2. Hàm $\dfrac{x^2 - y^2}{x^2 + y^2}$ có giới hạn tại $(0, 0)$ không? Hãy so sánh trên hai trục.
:::
