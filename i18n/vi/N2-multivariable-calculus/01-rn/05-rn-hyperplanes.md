---
title: Đường thẳng, mặt phẳng và siêu phẳng
source: content/N2-multivariable-calculus/01-rn/05-rn-hyperplanes.md
source_hash: "9ee3012f"
translator: agent
reviewed_by: ""
---

Trong N1, tiếp tuyến của đồ thị $f(x) = x^2$ tại $(1, 1)$ là $y = 1 + 2(x - 1)$. Đọc trong mặt phẳng, đường thẳng này có hai cách mô tả. Nó là tập các điểm $(1, 1) + t(1, 2)$ với $t$ thực: một điểm và một hướng. Nó cũng là tập nghiệm của $2x - y = 1$: một phương trình tuyến tính. Vectơ $(2, -1)$ gồm các hệ số của nó trực giao với hướng $(1, 2)$. Các chương sau gặp tiếp tuyến của đường cong, tiếp diện của mặt và tập mức của hàm nhiều biến, và mỗi đối tượng đó là một đối tượng phẳng loại này. Mục này tập hợp chúng lại.

## Đường thẳng và mặt phẳng cho bởi hướng

A1 định nghĩa đường thẳng qua $\mathbf{p}$ theo hướng $\mathbf{d} \ne \mathbf{0}$ là tập các điểm $\mathbf{p} + t\mathbf{d}$ (@def:line). Ánh xạ $t \mapsto \mathbf{p} + t\mathbf{d}$ là ví dụ đầu tiên về một đường cong theo nghĩa của Chương 3: nó chuyển động dọc theo đường thẳng với vận tốc không đổi $\mathbf{d}$. Tương tự, với hai vectơ $\mathbf{u}$ và $\mathbf{v}$ không là bội của nhau, các điểm
$$ \mathbf{p} + s\mathbf{u} + t\mathbf{v} , \qquad s, t \in \mathbb{R} , $$
tạo thành một mặt phẳng qua $\mathbf{p}$ trong mỗi $\mathbb{R}^n$ với $n \ge 2$. Chương 14 viết một mặt theo cách này, với $s$ và $t$ là các tham số. Một tập $\mathbf{p} + V$ với một không gian con $V$ có số chiều $k$ là một [không gian con afin]{.idx} có số chiều $k$: một điểm khi $k = 0$, một đường thẳng khi $k = 1$, một mặt phẳng khi $k = 2$.

## Siêu phẳng

Trong $\mathbb{R}^3$, một phương trình tuyến tính $ax + by + cz = d$ cho một mặt phẳng (@def:plane). Trong $\mathbb{R}^n$, một phương trình cho một tập có số chiều $n - 1$.

::: definition def:hyperplane (Siêu phẳng)
Cho $\mathbf{a}$ là một vectơ khác không của $\mathbb{R}^n$ và cho $b$ là một số. Tập
$$ H = \{ \mathbf{x} \in \mathbb{R}^n : \mathbf{a} \cdot \mathbf{x} = b \} $$
là một **siêu phẳng** của $\mathbb{R}^n$, với vectơ pháp tuyến $\mathbf{a}$.
:::

::: lean def:hyperplane
:::

Một siêu phẳng của $\mathbb{R}^2$ là một đường thẳng, và một siêu phẳng của $\mathbb{R}^3$ là một mặt phẳng. Nếu $\mathbf{p}$ là một điểm của $H$ thì $\mathbf{a} \cdot \mathbf{p} = b$, và phương trình của $H$ trở thành
$$ \mathbf{a} \cdot (\mathbf{x} - \mathbf{p}) = 0 . $$ {#eq:rn-hyperplane-point}
Vậy $H$ là tập các điểm $\mathbf{x}$ mà vectơ $\mathbf{x} - \mathbf{p}$ trực giao với $\mathbf{a}$, như trong @fig:rn-hyperplane-normal. Các vectơ này tạo thành không gian null của ma trận $\mathbf{a}^{\mathsf T}$ cỡ $1 \times n$, một không gian con có số chiều $n - 1$ theo định lý hạng và số khuyết của A1 (@thm:rank-nullity-maps). A1 cũng gọi một không gian con như vậy là siêu phẳng (@exr:hyperplanes); trong tập này một siêu phẳng không nhất thiết đi qua gốc tọa độ. Nó đi qua gốc tọa độ khi $b = 0$.

::: figure fig:rn-hyperplane-normal {fig=n2-hyperplane-normal width=0.65}
Mặt phẳng $x + 2y + 2z = 6$ trong $\mathbb{R}^3$, một siêu phẳng với vectơ pháp tuyến $\mathbf{a} = (1, 2, 2)$, được vẽ tại điểm $\mathbf{p} = (2, 1, 1)$ của nó. Với mỗi điểm $\mathbf{x}$ của mặt phẳng, vectơ $\mathbf{x} - \mathbf{p}$ nằm trong mặt phẳng và trực giao với $\mathbf{a}$.
:::

Hai tập $\{\mathbf{a} \cdot \mathbf{x} < b\}$ và $\{\mathbf{a} \cdot \mathbf{x} > b\}$ là các [nửa không gian]{.idx} mở ở hai phía của $H$. Vectơ pháp tuyến chỉ vào tập thứ hai: với $\mathbf{x} = \mathbf{p} + t\mathbf{a}$ ta được $\mathbf{a} \cdot \mathbf{x} = b + t \lVert \mathbf{a} \rVert^2$, lớn hơn $b$ khi $t > 0$. Dấu của $\mathbf{a} \cdot \mathbf{q} - b$ cho biết điểm $\mathbf{q}$ nằm ở phía nào của $H$.

::: example ex:rn-graph-hyperplane (Đồ thị của một hàm afin)
Cho $\ell(\mathbf{x}) = c + \mathbf{m} \cdot \mathbf{x}$ là một [hàm afin]{.idx} trên $\mathbb{R}^n$, với một vectơ $\mathbf{m}$ và một số $c$. Đồ thị của nó là tập các điểm $(\mathbf{x}, z)$ của $\mathbb{R}^{n + 1}$ với $z = c + \mathbf{m} \cdot \mathbf{x}$, tức là
$$ m_1 x_1 + \dots + m_n x_n - z = -c . $$
Đây là một siêu phẳng của $\mathbb{R}^{n + 1}$ với vectơ pháp tuyến $(m_1, \dots, m_n, -1)$. Với $n = 1$ nó là một đường thẳng có hệ số góc $m_1$ trong mặt phẳng, với vectơ pháp tuyến $(m_1, -1)$, như với tiếp tuyến ở trên. Với $n = 2$ nó là một mặt phẳng trong không gian. Chương 4 định nghĩa tiếp diện của đồ thị $f(x, y)$ là đồ thị của hàm afin xấp xỉ $f$ tốt nhất gần một điểm.
:::

## Khoảng cách từ một điểm tới một siêu phẳng

A1 đã tìm khoảng cách từ một điểm tới một mặt phẳng trong $\mathbb{R}^3$ bằng một phép chiếu (@prop:point-plane-distance). Trong $\mathbb{R}^n$, bất đẳng thức Cauchy-Schwarz cho cùng công thức đó chỉ trong một dòng.

::: proposition prop:rn-distance-hyperplane (Khoảng cách từ một điểm tới một siêu phẳng)
Cho $H$ là siêu phẳng $\mathbf{a} \cdot \mathbf{x} = b$ của $\mathbb{R}^n$ và cho $\mathbf{q}$ là một điểm của $\mathbb{R}^n$. Đặt
$$ \mathbf{f} = \mathbf{q} - \frac{\mathbf{a} \cdot \mathbf{q} - b}{\lVert \mathbf{a} \rVert^2} \, \mathbf{a} . $$
Khi đó $\mathbf{f}$ nằm trong $H$, và với mỗi điểm $\mathbf{x}$ của $H$
$$ \lVert \mathbf{q} - \mathbf{x} \rVert \ge \frac{|\mathbf{a} \cdot \mathbf{q} - b|}{\lVert \mathbf{a} \rVert} = \lVert \mathbf{q} - \mathbf{f} \rVert . $$ {#eq:rn-distance-hyperplane}
Dấu bằng chỉ xảy ra khi $\mathbf{x} = \mathbf{f}$.
:::

::: proof
Đặt $s = (\mathbf{a} \cdot \mathbf{q} - b) / \lVert \mathbf{a} \rVert^2$. Khi đó $\mathbf{a} \cdot \mathbf{f} = \mathbf{a} \cdot \mathbf{q} - s \lVert \mathbf{a} \rVert^2 = b$, nên $\mathbf{f}$ nằm trong $H$, và $\lVert \mathbf{q} - \mathbf{f} \rVert = |s| \, \lVert \mathbf{a} \rVert$, đó là số hạng ở giữa của @eq:rn-distance-hyperplane. Cho $\mathbf{x}$ thuộc $H$. Khi đó $\mathbf{a} \cdot \mathbf{q} - b = \mathbf{a} \cdot (\mathbf{q} - \mathbf{x})$, và bất đẳng thức Cauchy-Schwarz cho
$$ |\mathbf{a} \cdot \mathbf{q} - b| = |\mathbf{a} \cdot (\mathbf{q} - \mathbf{x})| \le \lVert \mathbf{a} \rVert \, \lVert \mathbf{q} - \mathbf{x} \rVert . $$
Chia cho $\lVert \mathbf{a} \rVert$ ta được bất đẳng thức. Nếu nó là một đẳng thức và $\mathbf{q} \notin H$ thì $\mathbf{q} - \mathbf{x}$ là một bội $t\mathbf{a}$ theo trường hợp dấu bằng, và $\mathbf{a} \cdot (\mathbf{q} - t\mathbf{a}) = b$ buộc $t = s$, nên $\mathbf{x} = \mathbf{f}$. Nếu $\mathbf{q} \in H$ thì cả hai vế bằng 0 chỉ khi $\mathbf{x} = \mathbf{q} = \mathbf{f}$.
:::

::: lean prop:rn-distance-hyperplane
:::

Điểm $\mathbf{f}$ là [chân]{.idx} đường vuông góc hạ từ $\mathbf{q}$ xuống $H$, và số $|\mathbf{a} \cdot \mathbf{q} - b| / \lVert \mathbf{a} \rVert$ là khoảng cách từ $\mathbf{q}$ tới $H$. @fig:rn-distance-point-plane cho thấy hình vẽ trong mặt phẳng. Nếu $\mathbf{a}$ là một vectơ đơn vị thì khoảng cách chính là $|\mathbf{a} \cdot \mathbf{q} - b|$.

::: figure fig:rn-distance-point-plane {fig=n2-distance-point-plane width=0.7}
Đường thẳng $H \colon 3x + 4y = 12$ với vectơ pháp tuyến $\mathbf{a} = (3, 4)$, và điểm $\mathbf{q} = (4, 3)$. Chân đường vuông góc là $\mathbf{f} = (2.56, 1.08)$, và khoảng cách là $|12 + 12 - 12| / 5 = 2.4$. Mọi điểm $\mathbf{x}$ khác của $H$ đều xa $\mathbf{q}$ hơn.
:::

::: example ex:rn-distance-r4 (Một khoảng cách trong $\mathbb{R}^4$)
Cho $H$ là siêu phẳng $x_1 + x_2 + x_3 + x_4 = 2$ của $\mathbb{R}^4$, với $\mathbf{a} = (1, 1, 1, 1)$ và $\lVert \mathbf{a} \rVert = 2$. Với gốc tọa độ, khoảng cách tới $H$ là $|0 - 2| / 2 = 1$, và chân đường vuông góc là $\mathbf{0} + \tfrac24 \mathbf{a} = (\tfrac12, \tfrac12, \tfrac12, \tfrac12)$. Với $\mathbf{q} = (1, 2, 3, 4)$, $\mathbf{a} \cdot \mathbf{q} - 2 = 8$, nên khoảng cách là $8/2 = 4$ và chân đường vuông góc là $\mathbf{q} - 2\mathbf{a} = (-1, 0, 1, 2)$. Hai điểm nằm ở hai phía đối nhau của $H$, vì $-2 < 0 < 8$.
:::

::: check chk:rn-hyperplanes
1. Cho một vectơ pháp tuyến và một điểm của siêu phẳng $2x_1 - x_3 + x_4 = 4$ của $\mathbb{R}^4$.
2. Viết mặt phẳng qua $(1, 0, 0)$, $(0, 1, 0)$ và $(0, 0, 1)$ bằng một phương trình pháp tuyến và bằng hai hướng.
3. Tìm khoảng cách từ $(1, 1, 1)$ tới mặt phẳng $x + 2y + 2z = 6$, và chân đường vuông góc.
:::
