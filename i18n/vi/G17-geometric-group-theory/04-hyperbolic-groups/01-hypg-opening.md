---
title: "Hai loại tam giác"
source: content/G17-geometric-group-theory/04-hyperbolic-groups/01-hypg-opening.md
source_hash: "bcc6f0d2"
translator: agent
reviewed_by: ""
---

Trong mặt phẳng, hãy lấy tam giác với các đỉnh $(0, 0)$, $(n, 0)$ và $(0, n)$. Điểm giữa $(\frac n2, \frac n2)$ của cạnh dài cách hai cạnh kia một khoảng $\frac n2$. Khoảng cách này tăng theo $n$.

Trong một cây, hai điểm được nối với nhau bởi đúng một đường trắc địa. Ba cạnh của một tam giác tạo thành một kiềng ba chân, và mỗi cạnh nằm trong hợp của hai cạnh kia. Khoảng cách luôn bằng $0$. Trong mặt phẳng hyperbolic khoảng cách này khác $0$, nhưng có một cận chung cho mọi tam giác.

## Tam giác lý tưởng

Cho $\mathbb{H}^2$ là nửa mặt phẳng trên. Một đường thẳng của $\mathbb{H}^2$ là một nửa đường thẳng đứng hoặc một nửa đường tròn có tâm trên trục thực. Hai điểm khác nhau bất kỳ của $\mathbb{R} \cup \{\infty\}$ là hai đầu của đúng một đường thẳng. Một tam giác lý tưởng gồm ba điểm khác nhau của $\mathbb{R} \cup \{\infty\}$, là các đỉnh của nó, và ba đường thẳng giữa các điểm đó, là các cạnh của nó. Các đỉnh này không phải là điểm của $\mathbb{H}^2$.

::: lemma lem:hypg-vertical (Khoảng cách đến một đường thẳng đứng)
Khoảng cách $s$ từ điểm $x + iy$ đến đường thẳng $\operatorname{Re} z = x_0$ thỏa mãn $\sinh s = \frac{\lvert x - x_0 \rvert}{y}$.
:::

::: proof
Đặt $h = \lvert x - x_0 \rvert$. Theo @eq:qiso-half-plane, khoảng cách $d$ đến $x_0 + it$ thỏa mãn
$$ \cosh d = 1 + \frac{h^2 + (t - y)^2}{2ty} = \frac{h^2 + y^2}{2ty} + \frac{t}{2y} \geq \frac{\sqrt{h^2 + y^2}}{y} , $$
với dấu bằng khi $t = \sqrt{h^2 + y^2}$. Vậy $\cosh^2 s = 1 + \frac{h^2}{y^2}$.
:::

::: proposition prop:hypg-plane (Các tam giác trong mặt phẳng hyperbolic)
Cho một tam giác trong $\mathbb{H}^2$ có các đỉnh thuộc $\mathbb{H}^2$, hoặc là một tam giác lý tưởng. Mỗi điểm của một cạnh cách hợp của hai cạnh kia không quá $\log(1 + \sqrt2) = 0.8814$. Với các tam giác lý tưởng, không thể thay số này bằng một hằng số nhỏ hơn.
:::

::: proof
*Tam giác lý tưởng.* Các ánh xạ $z \mapsto -\frac{1}{z - a}$ và $z \mapsto \lambda z + t$ với $\lambda > 0$ là các phép đẳng cự. Ánh xạ thứ nhất đưa đỉnh $a$ đến $\infty$, và ánh xạ thứ hai đưa hai điểm thực đến $-1$ và $1$. Vậy ta có thể giả sử các đỉnh là $-1, 1, \infty$, và cho $p$ nằm trên cạnh giữa $-1$ và $1$. Cạnh này là nửa đường tròn $\lvert z \rvert = 1$, và $p = e^{i\theta}$ với $0 < \theta < \pi$. Theo @lem:hypg-vertical, các khoảng cách $s_1$ và $s_2$ từ điểm này đến hai cạnh thẳng đứng thỏa mãn
$$ \sinh s_1 \sinh s_2 = \frac{1 - \cos\theta}{\sin\theta} \cdot \frac{1 + \cos\theta}{\sin\theta} = 1 . $$
Vậy số nhỏ hơn trong hai số đó không vượt quá số $s$ có $\sinh s = 1$, tức là $\log(1 + \sqrt2)$. Với $p = i$, cả hai đều bằng số này.

*Các đỉnh thuộc $\mathbb{H}^2$.* Nếu ba đỉnh nằm trên một đường thẳng, thì mỗi cạnh nằm trong hợp của hai cạnh kia. Vậy giả sử $x, y, z$ không nằm trên một đường thẳng, và cho $p$ là một điểm trong của cạnh $[x, y]$. Dùng mô hình đĩa với $p$ tại tâm $0$. Các bán kính qua $x$, $y$ và $z$ kết thúc tại các điểm $x', y', z'$ của đường tròn đơn vị, và $x' = -y'$. Theo phần thứ nhất, có một điểm $q$ nào đó trên đường thẳng từ $x'$ đến $z'$ với $d(p, q) \leq \log(1 + \sqrt2)$, hoặc điều tương tự đúng với $y'$ thay cho $x'$. Hai trường hợp này tương tự nhau. Đường thẳng từ $x'$ đến $z'$ cắt đĩa thành hai phần, và $x$ và $z$ nằm trong phần chứa $0$. Đường thẳng qua $x$ và $z$ gặp nó tại không quá một điểm, nên $[x, z]$ nằm trong phần chứa $0$. Cạnh này chỉ gặp các đường kính qua $x$ và qua $z$ tại hai đầu của nó, nên nó nằm trong hình quạt giữa các bán kính đến $x'$ và $z'$. Vậy nó cắt bán kính qua $q$ tại một điểm $q'$ giữa $0$ và $q$, và $d(p, q') \leq d(p, q)$.
:::

::: example ex:hypg-ideal (Đường tròn nội tiếp của một tam giác lý tưởng)
Cho các đỉnh là $-1, 1, \infty$ (@fig:hypg-ideal). Đường tròn Euclid tâm $2i$ bán kính $1$ tiếp xúc với ba cạnh tại $i$ và tại $\pm 1 + 2i$. Nó gặp trục ảo tại $i$ và $3i$, nên tâm hyperbolic của nó là $i\sqrt3$ và bán kính hyperbolic của nó là $\frac12 \log 3 = 0.5493$. Ba tiếp điểm cách nhau từng đôi một khoảng $\operatorname{arcosh} \frac32 = 0.9624$. Điểm của cạnh $\operatorname{Re} z = 1$ gần $i$ nhất là một điểm khác, $1 + i\sqrt2$, ở khoảng cách $0.8814$.
:::

::: figure fig:hypg-ideal {fig=g17-hypg-ideal width=1.0}
Một tam giác lý tưởng với đường tròn nội tiếp của nó. (a) Trong nửa mặt phẳng, với các đỉnh $-1$, $1$ và $\infty$. Các đoạn tô màu nối $i$ với các điểm gần nhất $\pm 1 + i\sqrt2$ của hai cạnh kia, ở khoảng cách $0.8814$. (b) Cùng hình đó trong đĩa.
:::

::: check chk:hypg-opening
1. Điểm $e^{i\theta}$ với $\cos\theta = \frac35$ cách đường thẳng $\operatorname{Re} z = 1$ bao xa?
2. Một tam giác trong mặt phẳng có các đỉnh $(0, 0)$, $(0.1, 0)$, $(0, 0.1)$. Một cạnh cách hai cạnh kia nhiều nhất là bao xa? Vì sao điều này không nói gì về các tam giác lớn?
:::
