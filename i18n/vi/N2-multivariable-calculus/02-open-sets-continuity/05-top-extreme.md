---
title: Giá trị lớn nhất, nhỏ nhất và tính liên tục đều
source: content/N2-multivariable-calculus/02-open-sets-continuity/05-top-extreme.md
source_hash: "2daabe43"
translator: agent
reviewed_by: ""
---

Định lý giá trị lớn nhất nhỏ nhất của N1 (@thm:extreme-value) nói rằng một hàm liên tục trên một khoảng đóng bị chặn có một giá trị lớn nhất và một giá trị nhỏ nhất. Trong $\mathbb{R}^n$ khoảng đóng bị chặn trở thành một tập compact, và chứng minh đi qua các dãy theo cùng cách.

::: theorem thm:extreme-value-rn (Định lý giá trị lớn nhất nhỏ nhất trong $\mathbb{R}^n$)
Cho $K \subseteq \mathbb{R}^n$ compact và khác rỗng, và cho $f \colon K \to \mathbb{R}$ liên tục. Khi đó có các điểm $\mathbf{p}, \mathbf{q} \in K$ với $f(\mathbf{p}) \le f(\mathbf{x}) \le f(\mathbf{q})$ với mọi $\mathbf{x} \in K$.
:::

::: proof
Trước hết, $f$ bị chặn trên trên $K$. Nếu không, có các điểm $\mathbf{x}_k \in K$ với $f(\mathbf{x}_k) > k$. Vì $K$ compact, một dãy con $\mathbf{x}_{k_j}$ hội tụ tới một $\mathbf{x} \in K$ nào đó. Theo tính liên tục $f(\mathbf{x}_{k_j}) \to f(\mathbf{x})$, nhưng $f(\mathbf{x}_{k_j}) > k_j \to \infty$, mâu thuẫn.

Đặt $M = \sup_{K} f$. Với mỗi $k$ có một $\mathbf{x}_k \in K$ với $f(\mathbf{x}_k) > M - 1/k$. Một dãy con hội tụ tới một $\mathbf{q} \in K$ nào đó, và khi đó $f(\mathbf{q}) = \lim f(\mathbf{x}_{k_j}) \ge M$. Vậy $f(\mathbf{q}) = M$. Áp dụng điều này cho $-f$ để được $\mathbf{p}$.
:::

::: lean thm:extreme-value-rn
:::

::: example ex:top-extreme-sphere (Giá trị lớn nhất và nhỏ nhất trên mặt cầu đơn vị)
Cho $S = \{\mathbf{x} \in \mathbb{R}^n : \lVert \mathbf{x} \rVert = 1\}$, mặt cầu đơn vị. Nó đóng theo @prop:top-preimages và bị chặn, nên nó compact theo @thm:heine-borel. Mỗi hàm liên tục $f \colon S \to \mathbb{R}$ có một giá trị lớn nhất và một giá trị nhỏ nhất trên $S$. Hình cầu đơn vị đóng $\overline{B}(\mathbf{0}, 1)$ cũng compact. Vậy với một ma trận $m \times n$ $A$, hàm $\mathbf{x} \mapsto \lVert A\mathbf{x} \rVert$ có một giá trị lớn nhất trên nó. Giá trị này là chuẩn toán tử $\lVert A \rVert$ của Chương 1, và định lý cho thấy cận trên đúng trong định nghĩa của nó đạt được.

@exr:rn-norms-compact của Chương 1 dùng mặt cầu theo cùng cách: một chuẩn $\nu$ là liên tục, nên nó có một giá trị nhỏ nhất trên $S$, và giá trị này là dương. Điều này cho một chứng minh thứ hai rằng mọi chuẩn trên $\mathbb{R}^n$ là tương đương (@thm:norms-equivalent).
:::

Cả hai điều kiện trong @thm:extreme-value-rn đều cần thiết. @fig:top-compact-not cho thấy điều gì sai khi thiếu một trong hai.

::: figure fig:top-compact-not {fig=n2-compact-not width=0.9}
Hai hàm liên tục không có giá trị lớn nhất. (a) Trên dải đóng $\{(x, y) : x \ge 0, \ 0 \le y \le 1\}$, không bị chặn, hàm $x / (1 + x)$ nhận các giá trị $1/2, 2/3, 3/4, 4/5$ tại các điểm được đánh dấu. Các giá trị của nó tiến gần tới 1 ở rất xa về bên phải, nhưng không bao giờ đạt 1. (b) Trên hình tròn đơn vị mở, không đóng, hàm $f(x, y) = x$ nhận các giá trị gần 1 ở gần điểm $(1, 0)$ của biên, nhưng điểm đó không nằm trong hình tròn.
:::

## Tính liên tục đều

Định nghĩa tính liên tục đều trong N1 (@def:uniformly-continuous) được chuyển sang với chuẩn. Một hàm $\mathbf{f} \colon D \to \mathbb{R}^m$ liên tục đều trên $D$ nếu với mỗi $\varepsilon > 0$ có một $\delta > 0$ chung sao cho $\lVert \mathbf{f}(\mathbf{x}) - \mathbf{f}(\mathbf{y}) \rVert < \varepsilon$ với mọi $\mathbf{x}, \mathbf{y} \in D$ có $\lVert \mathbf{x} - \mathbf{y} \rVert < \delta$. Điểm khác với tính liên tục là $\delta$ phụ thuộc vào $\varepsilon$ nhưng không phụ thuộc vào điểm. Các ánh xạ tuyến tính liên tục đều, vì $\lVert T\mathbf{x} - T\mathbf{y} \rVert \le \lVert T \rVert \, \lVert \mathbf{x} - \mathbf{y} \rVert$.

::: theorem thm:uniform-continuity-rn (Định lý Heine-Cantor trong $\mathbb{R}^n$)
Một hàm liên tục $\mathbf{f} \colon K \to \mathbb{R}^m$ trên một tập compact $K \subseteq \mathbb{R}^n$ liên tục đều trên $K$.
:::

::: proof
Giả sử không. Khi đó có một $\varepsilon > 0$ sao cho với mỗi $k$ có các điểm $\mathbf{x}_k, \mathbf{y}_k \in K$ với $\lVert \mathbf{x}_k - \mathbf{y}_k \rVert < 1/k$ và $\lVert \mathbf{f}(\mathbf{x}_k) - \mathbf{f}(\mathbf{y}_k) \rVert \ge \varepsilon$. Một dãy con $\mathbf{x}_{k_j}$ hội tụ tới một $\mathbf{a} \in K$ nào đó. Khi đó $\mathbf{y}_{k_j} \to \mathbf{a}$ cũng vậy, vì $\lVert \mathbf{y}_{k_j} - \mathbf{a} \rVert \le 1/k_j + \lVert \mathbf{x}_{k_j} - \mathbf{a} \rVert$. Theo tính liên tục tại $\mathbf{a}$, cả $\mathbf{f}(\mathbf{x}_{k_j})$ và $\mathbf{f}(\mathbf{y}_{k_j})$ đều dần tới $\mathbf{f}(\mathbf{a})$, nên khoảng cách giữa chúng dần tới 0. Điều này mâu thuẫn với cận $\ge \varepsilon$.
:::

::: lean thm:uniform-continuity-rn
:::

Đây là cùng chứng minh như cho @thm:heine-cantor trong N1. Định lý được dùng trong Chương 10 để chứng minh rằng các hàm liên tục trên một hình hộp đóng là khả tích.

::: example ex:top-xy-not-uniform (Một hàm liên tục nhưng không liên tục đều)
Cho $f(x, y) = xy$ trên $\mathbb{R}^2$. Nó liên tục, vì là một đa thức. Lấy $\mathbf{x}_k = (k, 0)$ và $\mathbf{y}_k = (k, 1/k)$. Khi đó $\lVert \mathbf{x}_k - \mathbf{y}_k \rVert = 1/k \to 0$, nhưng $f(\mathbf{y}_k) - f(\mathbf{x}_k) = 1$ với mỗi $k$. Vậy không có $\delta$ nào dùng được cho $\varepsilon = 1$, và $f$ không liên tục đều trên $\mathbb{R}^2$. Trên mỗi hình cầu đóng $\overline{B}(\mathbf{0}, R)$ nó liên tục đều, theo @thm:uniform-continuity-rn.
:::

::: check chk:top-extreme
1. Hàm $f(x, y) = x^2 + y^2$ có giá trị lớn nhất trên hình vuông đóng $[0, 1]^2$ không? Trên hình vuông mở $(0, 1)^2$ thì sao?
2. Hàm $f(x, y) = \sin(x + y)$ có liên tục đều trên $\mathbb{R}^2$ không? Hãy dùng $|\sin s - \sin t| \le |s - t|$.
:::
