---
title: "Hệ dạng tuyến tính"
source: content/T8-diophantine-approximation/01-dirichlet/02-dgeo-systems.md
source_hash: "025f54d8"
translator: agent
reviewed_by: ""
---

Tìm một mẫu số cho nhiều số là một bài toán. Tìm một giá trị nhỏ của một dạng tuyến tính theo nhiều số nguyên là một bài toán khác. Cả hai là những trường hợp của cùng một định lý về ma trận.

## Định lý

::: theorem thm:dgeo-dirichlet (Định lý Dirichlet cho một hệ) {lean="none: Mathlib has Dirichlet's theorem only for one number"}
Cho $A$ là một ma trận thực có $n$ hàng và $m$ cột, và cho $Q \geq 1$ là một số thực. Có $q \in \mathbb{Z}^m$ với $q \neq 0$ và $p \in \mathbb{Z}^n$ sao cho
$$ |q|_\infty \leq Q, \qquad |Aq - p|_\infty < Q^{-m/n} . $$ {#eq:dgeo-dirichlet}
:::

::: proof
Lấy $m + n$ dạng tuyến tính $q_j$ và $(Aq)_i - p_i$ theo $m + n$ biến $q_j$ và $p_i$. Ma trận của chúng là ma trận tam giác với các phần tử đường chéo $\pm1$, nên định thức của nó là $\pm1$. Lấy cận $Q$ cho mỗi dạng trong $m$ dạng đầu và cận $Q^{-m/n}$ cho mỗi dạng trong $n$ dạng cuối. Tích của các cận là $1$. Theo [[linear-forms-theorem|định lý Minkowski về các dạng tuyến tính]] (T2, @prop:geon-linear-forms), có các số nguyên $q_j$ và $p_i$, không đồng thời bằng $0$, thỏa mãn mọi cận. Chỉ dạng thứ nhất có bất đẳng thức không ngặt. Nếu $q = 0$, thì $|p_i| < Q^{-m/n} \leq 1$ với mọi $i$. Vậy $p = 0$, mâu thuẫn.
:::

Chỉ bất đẳng thức thứ hai là ngặt. Không thể có cả hai đều ngặt: với $m = n = 1$, một số nguyên $Q \geq 2$ và $A = \frac1Q$, mỗi $q$ thỏa mãn $1 \leq q < Q$ có $\lVert \frac qQ \rVert \geq \frac1Q$. Số $Q$ không nhất thiết là số nguyên. Cận thứ nhất nói rằng $|q|_\infty \leq \lfloor Q \rfloor$, nhưng cận thứ hai chứa chính $Q$, và như thế tốt hơn. @fig:dgeo-box minh họa định lý với $\sqrt2$ và $Q = 6$.

::: figure fig:dgeo-box {fig=t8-dgeo-box width=0.95}
Các điểm $(q, q\sqrt2 - p)$ với các số nguyên $q$ và $p$ là một dàn có đối thể tích $1$. Hộp $|x| \leq 6$, $|y| \leq \frac16$ có diện tích $4 = 2^2$. Nó chứa các điểm dàn $\pm(5, 0.071\ldots)$.
:::

::: corollary cor:dgeo-infinitely-many (Vô hạn xấp xỉ) {lean="none: Mathlib has no such theorem for systems"}
Với mỗi ma trận thực $A$ cỡ $n \times m$, có vô hạn cặp $(q, p)$ trong $\mathbb{Z}^m \times \mathbb{Z}^n$ với $q \neq 0$ và
$$ |Aq - p|_\infty < |q|_\infty^{-m/n} . $$ {#eq:dgeo-infinitely-many}
:::

::: proof
Một cặp như trong @thm:dgeo-dirichlet thỏa mãn @eq:dgeo-infinitely-many, vì $Q^{-m/n} \leq |q|_\infty^{-m/n}$. Nếu $Aq = p$ với một cặp nào đó có $q \neq 0$, thì mọi cặp $(kq, kp)$ với $k \geq 1$ cũng thỏa mãn nó. Nếu không có cặp nào như vậy, thì hữu hạn cặp luôn có một sai số nhỏ nhất $\varepsilon > 0$. Định lý với một $Q$ sao cho $Q^{-m/n} < \varepsilon$ cho một cặp mới.
:::

## Hai trường hợp cực đoan

Cho $\alpha = (\alpha_1, \dots, \alpha_n) \in \mathbb{R}^n$.

- Cho $A$ là cột $\alpha$. Ta được một mẫu số $q \leq Q$ cho $n$ số, với mọi sai số $\lVert q\alpha_i \rVert$ nhỏ hơn $Q^{-1/n}$.
- Cho $A$ là hàng $\alpha$. Ta được $a \in \mathbb{Z}^n$, $a \neq 0$, với $|a|_\infty \leq Q$ và $\lVert a \cdot \alpha \rVert < Q^{-n}$.

::: example ex:dgeo-forms (Các giá trị nhỏ của một dạng)
Cho $\alpha = (\sqrt2, \sqrt3)$. Với $a = (5, 4)$ ta được $5\sqrt2 + 4\sqrt3 - 14 = -0.000728\ldots$, còn định lý với $Q = 5$ chỉ hứa một sai số nhỏ hơn $\frac1{25}$. Với $a = (58, 71)$ ta được $58\sqrt2 + 71\sqrt3 - 205 = -0.00000604\ldots$. Các số $58$ và $71$ là các tử số của @ex:dgeo-41, và $58^2 + 71^2 = 5 \cdot 41^2$. Vậy với các sai số $\varepsilon_1 = 58 - 41\sqrt2$ và $\varepsilon_2 = 71 - 41\sqrt3$, giá trị này là $-\frac1{82}(\varepsilon_1^2 + \varepsilon_2^2)$.
:::

## Các số mũ

::: definition def:dgeo-exponents (Các số mũ xấp xỉ) {lean="none: Mathlib has no exponents for a point of n-space"}
Cho $\alpha \in \mathbb{R}^n$.

1. Số $\omega(\alpha)$ là cận trên đúng của mọi $w > 0$ sao cho $\lVert a \cdot \alpha \rVert \leq |a|_\infty^{-w}$ với vô hạn $a \in \mathbb{Z}^n$ có $a \neq 0$.
2. Số $\lambda(\alpha)$ là cận trên đúng của mọi $l > 0$ sao cho $\max_i\lVert q\alpha_i \rVert \leq q^{-l}$ với vô hạn số nguyên $q \geq 1$.

Cả hai số nằm trong $(0, \infty]$.
:::

Một thừa số hằng không làm thay đổi các số mũ, vì $Cq^{-l} \leq q^{-l'}$ với $l' < l$ và mọi $q$ đủ lớn.

::: proposition prop:dgeo-exponents (Các tính chất đầu tiên của các số mũ) {lean="none: Mathlib has no exponents for a point of n-space"}
Cho $\alpha \in \mathbb{R}^n$.

1. Ta có $\omega(\alpha) \geq n$ và $\lambda(\alpha) \geq \frac1n$.
2. Nếu $1, \alpha_1, \dots, \alpha_n$ phụ thuộc tuyến tính trên $\mathbb{Q}$, thì $\omega(\alpha) = \infty$.
3. Nếu mọi $\alpha_i$ là hữu tỉ, thì cũng có $\lambda(\alpha) = \infty$.
4. Với $n = 1$, ta có $\omega(\alpha) = \lambda(\alpha)$.
:::

::: proof
1. Đây là @cor:dgeo-infinitely-many cho hàng và cho cột $\alpha$. Có vô hạn $q$ khác nhau xuất hiện, vì mỗi $q$ chỉ có hữu hạn $p$ với sai số không quá $1$.
2. Có các số nguyên $a_1, \dots, a_n, r$, không đồng thời bằng $0$, với $a \cdot \alpha = r$. Nếu $a = 0$, thì $r = 0$, và điều này bị loại. Vậy $\lVert ka \cdot \alpha \rVert = 0$ với mọi $k \geq 1$.
3. Cho $d \geq 1$ là một mẫu số chung. Khi đó $\lVert kd\alpha_i \rVert = 0$ với mọi $k \geq 1$ và mọi $i$.
4. Với $n = 1$, hai điều kiện là một, vì $\lVert -x \rVert = \lVert x \rVert$.
:::

Chẳng hạn $\lambda(\sqrt2) = 1$. Với một số nguyên $p \geq 1$ gần $q\sqrt2$, ta có $|q\sqrt2 - p| = \frac{|2q^2 - p^2|}{q\sqrt2 + p} \geq \frac1{4q}$, vì $2q^2 - p^2$ là một số nguyên khác $0$.

::: check chk:dgeo-systems
1. Viết @thm:dgeo-dirichlet cho một ma trận có $2$ hàng và $3$ cột và $Q = 8$.
2. Tìm $\omega(\alpha)$ với $\alpha = (\sqrt2, 3\sqrt2)$.
3. Tìm $q \geq 1$ nhỏ nhất với $\lVert q\sqrt2 \rVert < \frac1{20}$. Định lý cho cận nào của $q$?
:::
