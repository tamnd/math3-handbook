---
title: Lời giải
source: content/A1-linear-algebra/01-vectors/solutions.md
source_hash: "9a173021"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:arrows-and-lists
1. $(5 - 2, 3 - (-1)) = (3, 4)$.
2. Tại $(1 + 4, 1 - 2) = (5, -1)$.
3. Không. Vectơ thứ nhất thuộc $\mathbb{R}^2$, vectơ thứ hai thuộc $\mathbb{R}^3$, và hai vectơ có số thành phần khác nhau không bao giờ bằng nhau.
:::

::: answer chk:sums-and-multiples
1. $(3, -3, 6) - (0, 2, 2) = (3, -5, 4)$.
2. $2\mathbf{x} = (5, 0) - (1, 4) = (4, -4)$, nên $\mathbf{x} = (2, -2)$.
3. $(-3, -\tfrac32) = -\tfrac32 (2, 1)$, tức là bội với $c = -\tfrac32$.
:::

::: answer chk:linear-combinations
1. $a(2, 1) + b(1, 3) = (5, 5)$ cho $2a + b = 5$ và $a + 3b = 5$, nên $a = 2$ và $b = 1$: $(5, 5) = 2(2, 1) + (1, 3)$.
2. Không. $a(1, 0, 1) + b(0, 1, 1) = (a, b, a + b)$, và $a = 1$, $b = 1$ cho $(1, 1, 2) \neq (1, 1, 1)$.
3. $(-3, 3) = -3(1, -1)$, nên bao tuyến tính này là bao tuyến tính của $(1, -1)$: đường thẳng $y = -x$.
:::

::: answer chk:dot-product
1. $3 + 0 + 8 = 11$. Hai độ dài là $\sqrt{1 + 4 + 4} = 3$ và $\sqrt{9 + 0 + 16} = 5$.
2. $\tfrac13 (1, -2, 2) = (\tfrac13, -\tfrac23, \tfrac23)$.
3. $\cos\theta = -1 / (1 \cdot \sqrt2)$, nên $\theta = 135^\circ$, tức $3\pi/4$.
4. $3h - 12 = 0$, nên $h = 4$.
:::

::: answer chk:lines-and-planes
1. Vectơ chỉ hướng là $(3, 1, 0) - (1, 0, 2) = (2, 1, -2)$, nên $\mathbf{x} = (1, 0, 2) + t(2, 1, -2)$.
2. Có, $1 - 2 + 1 = 0$. Một vectơ pháp tuyến là $(1, -2, 1)$.
3. $|0 - 9| / \lVert (1, 2, 2) \rVert = 9 / 3 = 3$.
:::

::: answer chk:cross-product
1. $(0 \cdot 1 - 0 \cdot 0,\; 0 \cdot 0 - 1 \cdot 1,\; 1 \cdot 0 - 0 \cdot 0) = (0, -1, 0)$. Các ngón tay duỗi theo trục $x$, gập về phía trục $z$: ngón cái chỉ theo chiều âm của trục $y$.
2. $(1, 2, 0) \times (3, 1, 0) = (0, 0, -5)$. Hình bình hành có diện tích 5, nên tam giác có diện tích $\tfrac52$.
3. Có. $(0, 1, 1) \times (1, 0, -1) = (-1, 1, -1)$ và $(1, 1, 0) \cdot (-1, 1, -1) = 0$. Thật ra $(1, 1, 0) = (0, 1, 1) + (1, 0, -1)$.
:::

::: answer chk:r-n
1. $\sqrt{1 + 1 + 1 + 1 + 4} = \sqrt8 = 2\sqrt2$.
2. Có: $2 + 0 - 2 + 0 = 0$.
3. 18 quả táo hoặc 2 miếng pho mát cho 9.00; bánh mì và sữa thì không được, vì $9 / 2.00$ và $9 / 1.25$ không phải số tự nhiên. Ít mặt hàng nhất: $(0, 0, 2, 0)$.
:::

## Bài tập

::: solution exr:vector-arithmetic
$\mathbf{u} + \mathbf{v} = (4, 2, 1)$ và $2\mathbf{u} - 3\mathbf{v} = (2, 4, -2) - (9, 0, 6) = (-7, 4, -8)$. Tiếp theo, $\mathbf{u} \cdot \mathbf{v} = 3 + 0 - 2 = 1$, $\lVert \mathbf{u} \rVert = \sqrt{1 + 4 + 1} = \sqrt6$ và $\lVert \mathbf{v} \rVert = \sqrt{9 + 0 + 4} = \sqrt{13}$.
:::

::: solution exr:angles-given
1. Tích vô hướng bằng 1 và cả hai độ dài đều bằng $\sqrt2$, nên $\cos\theta = \tfrac12$ và $\theta = 60^\circ$.
2. Tích vô hướng bằng $-2 + 2 = 0$, nên $\theta = 90^\circ$.
3. $(-4, 2) = -2(2, -1)$. Tích vô hướng bằng $-10$ và hai độ dài là $\sqrt5$ và $2\sqrt5$, nên $\cos\theta = -1$ và $\theta = 180^\circ$: hai mũi tên ngược hướng nhau.
:::

::: solution exr:unit-vectors
1. $\lVert (3, 4, 12) \rVert = \sqrt{9 + 16 + 144} = 13$, nên vectơ đơn vị là $(\tfrac{3}{13}, \tfrac{4}{13}, \tfrac{12}{13})$.
2. $\lVert (1, -2, 2) \rVert = 3$. Vectơ đơn vị theo hướng ngược lại là $-\tfrac13 (1, -2, 2)$, và gấp đôi vectơ đó là $(-\tfrac23, \tfrac43, -\tfrac43)$.
:::

::: solution exr:combination-2d
$a(1, 2) + b(3, -1) = (5, 3)$ cho $a + 3b = 5$ và $2a - b = 3$. Từ phương trình thứ nhất, $a = 5 - 3b$; khi đó $10 - 7b = 3$, nên $b = 1$ và $a = 2$: $(5, 3) = 2(1, 2) + (3, -1)$. Tương tự, $a + 3b = 0$ và $2a - b = 7$ cho $b = -1$ và $a = 3$: $(0, 7) = 3(1, 2) - (3, -1)$. Lộ trình thứ hai đi lùi dọc theo $(3, -1)$.
:::

::: solution exr:line-plane-equations
1. Vectơ chỉ hướng là $(4, 0, 1) - (2, -1, 3) = (2, 1, -2)$, nên $\mathbf{x} = (2, -1, 3) + t(2, 1, -2)$.
2. $c = (3, -1, 4) \cdot (1, 0, 2) = 11$, nên mặt phẳng là $3x - y + 4z = 11$.
:::

::: solution exr:cross-compute
$(1, 2, 3) \times (4, 5, 6) = (12 - 15,\; 12 - 6,\; 5 - 8) = (-3, 6, -3)$. Khi đó $(-3, 6, -3) \cdot (1, 2, 3) = -3 + 12 - 9 = 0$ và $(-3, 6, -3) \cdot (4, 5, 6) = -12 + 30 - 18 = 0$. Diện tích là $\lVert (-3, 6, -3) \rVert = \sqrt{54} = 3\sqrt6$.
:::

::: solution exr:plane-through-points
Với $P = (1, 0, 0)$, các mũi tên đến hai điểm còn lại là $(-1, 1, 0)$ và $(0, 1, 1)$. Một vectơ pháp tuyến là $(-1, 1, 0) \times (0, 1, 1) = (1, 1, -1)$, và $c = (1, 1, -1) \cdot P = 1$. Mặt phẳng là $x + y - z = 1$. Kiểm tra: $(0, 1, 0)$ cho 1 và $(1, 1, 1)$ cho 1. Điểm $(2, 3, 4)$ cho $2 + 3 - 4 = 1$, nên nó nằm trên mặt phẳng.
:::

::: solution exr:distances
1. Theo @prop:point-plane-distance với $\mathbf{n} = (1, 1, -1)$, $c = 1$ và $\mathbf{q} = (2, 1, 3)$: $\mathbf{n} \cdot \mathbf{q} - c = 2 + 1 - 3 - 1 = -1$, nên khoảng cách là $1 / \sqrt3$.
2. Điểm $(3, 0, 0)$ nằm trên mặt phẳng thứ nhất. Khoảng cách từ nó đến mặt phẳng thứ hai là $|3 - 12| / \lVert (1, 2, 2) \rVert = 9 / 3 = 3$. Mọi điểm của mặt phẳng thứ nhất đều có khoảng cách này, vì mũi tên nối hai mặt phẳng dọc theo $\mathbf{n}$ là như nhau với mọi điểm.
:::

::: solution exr:span-a-plane
$(0, 1, 1) \times (2, h, 1) = (1 - h, 2, -2)$, và tích hỗn tạp là $(1, 2, 0) \cdot (1 - h, 2, -2) = 5 - h$. Nó bằng 0 khi và chỉ khi $h = 5$. Khi đó $a(1, 2, 0) + b(0, 1, 1) = (2, 5, 1)$ cho $a = 2$ từ thành phần thứ nhất và $b = 1$ từ thành phần thứ ba, và thành phần thứ hai khớp: $4 + 1 = 5$. Vậy $(2, 5, 1) = 2(1, 2, 0) + (0, 1, 1)$. Với $h \neq 5$, tích hỗn tạp khác 0, và ba vectơ là các cạnh của một hình hộp có thể tích $|5 - h|$.
:::

::: solution exr:point-line-distance
Điểm gần nhất là bóng của $\mathbf{q} = (4, 1)$ trên $\mathbf{d} = (1, 2)$, như ở @sec:dot-length-angle: $t = (\mathbf{q} \cdot \mathbf{d}) / (\mathbf{d} \cdot \mathbf{d}) = 6 / 5$, nên điểm đó là $(\tfrac65, \tfrac{12}{5})$. Hiệu $\mathbf{q} - t\mathbf{d} = (\tfrac{14}{5}, -\tfrac75)$ trực giao với $\mathbf{d}$, và độ dài của nó là $\tfrac75 \sqrt{4 + 1} = 7 / \sqrt5$. Đó là khoảng cách cần tìm. Mọi điểm $s\mathbf{d}$ khác của đường thẳng đều ở xa hơn, theo @prop:pythagoras, như trong chứng minh của @prop:point-plane-distance.
:::

::: solution exr:triangle-equality-case
Theo @eq:expand-square, $\lVert \mathbf{u} + \mathbf{v} \rVert^2 = \lVert \mathbf{u} \rVert^2 + 2\mathbf{u} \cdot \mathbf{v} + \lVert \mathbf{v} \rVert^2$, và $(\lVert \mathbf{u} \rVert + \lVert \mathbf{v} \rVert)^2 = \lVert \mathbf{u} \rVert^2 + 2\lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert + \lVert \mathbf{v} \rVert^2$. Cả hai độ dài đều $\geq 0$, nên chúng bằng nhau khi và chỉ khi bình phương của chúng bằng nhau, tức là khi $\mathbf{u} \cdot \mathbf{v} = \lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert$.

Giả sử $\mathbf{v} = c\mathbf{u}$ với $c \geq 0$. Khi đó $\mathbf{u} \cdot \mathbf{v} = c\lVert \mathbf{u} \rVert^2$ và $\lVert \mathbf{v} \rVert = c\lVert \mathbf{u} \rVert$ theo @prop:length-rules, nên hai vế bằng nhau. Trường hợp $\mathbf{u} = c\mathbf{v}$ được xử lý tương tự, chỉ cần đổi tên.

Ngược lại, giả sử $\mathbf{u} \cdot \mathbf{v} = \lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert$. Nếu $\mathbf{u} = \mathbf{0}$ thì $\mathbf{u} = 0\mathbf{v}$. Giả sử $\mathbf{u} \neq \mathbf{0}$. Đẳng thức xảy ra trong @thm:cauchy-schwarz, nên một vectơ là bội của vectơ kia, và vì $\mathbf{u} \neq \mathbf{0}$ ta có thể viết $\mathbf{v} = t\mathbf{u}$. Khi đó $t\lVert \mathbf{u} \rVert^2 = \mathbf{u} \cdot \mathbf{v} = \lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert = |t| \, \lVert \mathbf{u} \rVert^2$, nên $t = |t| \geq 0$.

Người chấm bài sẽ kiểm tra cả hai chiều, trường hợp $\mathbf{u} = \mathbf{0}$, và bước đi từ đẳng thức của các bình phương đến đẳng thức của các độ dài, bước này cần cả hai vế đều $\geq 0$.
:::

::: solution exr:rhombus-diagonals
Theo @prop:dot-product-rules, $(\mathbf{u} + \mathbf{v}) \cdot (\mathbf{u} - \mathbf{v}) = \mathbf{u} \cdot \mathbf{u} - \mathbf{u} \cdot \mathbf{v} + \mathbf{v} \cdot \mathbf{u} - \mathbf{v} \cdot \mathbf{v} = \lVert \mathbf{u} \rVert^2 - \lVert \mathbf{v} \rVert^2$. Vậy hai đường chéo trực giao khi và chỉ khi $\lVert \mathbf{u} \rVert^2 = \lVert \mathbf{v} \rVert^2$. Độ dài luôn $\geq 0$, nên điều này xảy ra khi và chỉ khi $\lVert \mathbf{u} \rVert = \lVert \mathbf{v} \rVert$.
:::

::: hint exr:cs-discriminant
$f(t) = \lVert \mathbf{v} \rVert^2 t^2 + 2(\mathbf{u} \cdot \mathbf{v}) t + \lVert \mathbf{u} \rVert^2$. Một tam thức bậc hai $at^2 + bt + c$ với $a > 0$ không bao giờ âm thì có $b^2 - 4ac \leq 0$: giá trị của nó tại $t = -b / (2a)$ là $c - b^2 / (4a)$. Với trường hợp đẳng thức, $b^2 = 4ac$ nghĩa là $f$ có một nghiệm $t_0$, và $f(t_0) = 0$ nghĩa là $\mathbf{u} + t_0 \mathbf{v} = \mathbf{0}$. Đừng quên trường hợp $\mathbf{v} = \mathbf{0}$. Phát biểu Lean nằm trong thư viện `Exercises` của math3-lean.
:::

::: hint exr:parallelogram-norms
1. Khai triển cả hai bình phương bằng @eq:expand-square rồi trừ cho nhau.
2. Thử $\mathbf{u} = (1, 0)$ và $\mathbf{v} = (0, 1)$. Với $N_1$, vế trái của đẳng thức là $4 + 4 = 8$ còn vế phải là $2 + 2 = 4$. Làm tương tự với $N_\infty$.
3. Đặt $\mathbf{u} = \mathbf{v} = \mathbf{0}$ để được $N(\mathbf{0}) = 0$. Đặt $\mathbf{u} = \mathbf{0}$ để được $N(-\mathbf{v}) = N(\mathbf{v})$, và $\mathbf{u} = \mathbf{v}$ để được $N(2\mathbf{u}) = 2N(\mathbf{u})$. Với quy tắc cuối, viết đẳng thức cho cặp $\mathbf{u} + \mathbf{v}$, $\mathbf{w}$ và cho cặp $\mathbf{u} - \mathbf{v}$, $\mathbf{w}$, rồi trừ cho nhau. Với thêm vài bước nữa, và với điều kiện $N$ liên tục, ta có thể chứng minh $\langle \cdot, \cdot \rangle$ có mọi quy tắc của @prop:dot-product-rules. Chương 10 sẽ trở lại vấn đề này.
:::

::: hint exr:lagrange-cs
Đồng nhất thức Lagrange cho $\lVert \mathbf{u} \rVert^2 \lVert \mathbf{v} \rVert^2 - (\mathbf{u} \cdot \mathbf{v})^2 = \lVert \mathbf{u} \times \mathbf{v} \rVert^2 \geq 0$. Đẳng thức xảy ra khi và chỉ khi $\mathbf{u} \times \mathbf{v} = \mathbf{0}$. Để kết thúc, hãy chứng tỏ rằng nếu $\mathbf{u} \times \mathbf{v} = \mathbf{0}$ và $\mathbf{u} \neq \mathbf{0}$ thì $\mathbf{v}$ là một bội của $\mathbf{u}$. Nếu $u_1 \neq 0$, thành phần thứ 3 và thứ 2 của $\mathbf{u} \times \mathbf{v}$ cho $v_2 = (v_1 / u_1) u_2$ và $v_3 = (v_1 / u_1) u_3$.
:::

::: hint exr:double-cross
1. So sánh thành phần thứ 1 của hai vế. Ở vế trái, nó là $u_2 (v_1 w_2 - v_2 w_1) - u_3 (v_3 w_1 - v_1 w_3)$. Cộng rồi trừ $u_1 v_1 w_1$ để thấy vế phải. Thành phần thứ 2 và thứ 3 được suy ra theo cùng cách, hoặc bằng cách đổi tên các vị trí theo vòng quanh.
2. Viết mỗi số hạng trong ba số hạng bằng phần 1. Sáu số hạng triệt tiêu nhau từng cặp.
3. $\mathbf{e}_1 \times (\mathbf{e}_1 \times \mathbf{e}_2) = (\mathbf{e}_1 \cdot \mathbf{e}_2)\mathbf{e}_1 - (\mathbf{e}_1 \cdot \mathbf{e}_1)\mathbf{e}_2 = -\mathbf{e}_2$.
:::

::: hint exr:cube-diagonals
Hai đường chéo chính có hướng $\mathbf{c}$ và $\mathbf{c}'$ với các thành phần $\pm 1$. Nếu chúng khác nhau ở $k$ vị trí thì $\mathbf{c} \cdot \mathbf{c}' = n - 2k$ và $\cos\theta = 1 - 2k/n$, với $1 \leq k \leq n - 1$. Góc vuông đòi hỏi $n = 2k$. Góc khác không nhỏ nhất ứng với $k = 1$, và $\arccos(1 - 2/n)$ dần tới 0. Góc với một cạnh là $\arccos(1/\sqrt{n})$ theo @sec:r-n, và nó dần tới $90^\circ$. [@hefferon2020, One.II] hỏi góc giữa một đường chéo và một trục.
:::

::: hint exr:heron
Diện tích tam giác bằng một nửa diện tích hình bình hành, nên $4A^2 = \lVert \mathbf{u} \times \mathbf{v} \rVert^2 = a^2 b^2 - (\mathbf{u} \cdot \mathbf{v})^2$. Khai triển $c^2 = \lVert \mathbf{u} - \mathbf{v} \rVert^2$ để được $2\mathbf{u} \cdot \mathbf{v} = a^2 + b^2 - c^2$. Khi đó $16A^2 = (2ab)^2 - (a^2 + b^2 - c^2)^2$, và dùng hai lần hằng đẳng thức $x^2 - y^2 = (x - y)(x + y)$ ta được công thức. Chứng minh của chính Heron có trong [@heath1921].
:::
