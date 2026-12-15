---
title: "Đồ thị của $y = x^2$ và $y = ax^2$"
source: content/S15-polynomials-and-quadratic-equations/09-parabolas/01-par-basic.md
source_hash: "28d242eb"
translator: agent
reviewed_by: ""
---

Một quy tắc cho một số $y$ ứng với mỗi số $x$ là một hàm số. Quy tắc $y = 2x + 1$ là một hàm số có đồ thị là một đường thẳng. Trong chương này, quy tắc có chứa một bình phương.

::: definition def:par-quadratic-function (Hàm số bậc hai)
Một **hàm số bậc hai** là một quy tắc $f(x) = ax^2 + bx + c$ với các số $a$, $b$, $c$ và $a \ne 0$. Đồ thị của nó là tập hợp mọi điểm $(x, y)$ với $y = ax^2 + bx + c$.
:::

Các hàm số $f(x) = x^2$, $f(x) = -3x^2 + 1$ và $f(x) = \frac{1}{2}x^2 - x + 4$ là hàm số bậc hai. Hàm số $f(x) = 5x - 2$ không phải là hàm số bậc hai, vì $a = 0$. Hàm số $f(x) = x^3$ cũng không phải là hàm số bậc hai. Ta viết $f(2)$ cho giá trị tại $x = 2$: với $f(x) = x^2 - x$, $f(2) = 4 - 2 = 2$.

## Đồ thị của $y = x^2$

Ta bắt đầu với trường hợp đơn giản nhất. Một bảng giá trị cho ta một số điểm.

| $x$ | $-3$ | $-2$ | $-1$ | $-\frac{1}{2}$ | $0$ | $\frac{1}{2}$ | $1$ | $2$ | $3$ |
|---|---|---|---|---|---|---|---|---|---|
| $y = x^2$ | 9 | 4 | 1 | $\frac{1}{4}$ | 0 | $\frac{1}{4}$ | 1 | 4 | 9 |

Ta biểu diễn các điểm và nối chúng bằng một đường cong trơn (@fig:par-table). Gần $x = 0$, các giá trị của $x^2$ nhỏ: $0.1^2 = 0.01$ và $0.01^2 = 0.0001$. Vậy đường cong bằng phẳng ở phía dưới. Nó không có góc nhọn như chữ V.

::: figure fig:par-table {fig=s15-par-table width=0.7}
Các điểm của bảng và đồ thị của $y = x^2$ đi qua chúng. Đồ thị đối xứng qua trục $y$, và điểm thấp nhất của nó là gốc tọa độ. Các đoạn nét đứt nối các điểm $(-2, 4)$ và $(2, 4)$, và $(-1, 1)$ và $(1, 1)$.
:::

Bảng cho thấy ba sự kiện. Ta chứng minh chúng với mọi $x$, không chỉ với các điểm của bảng.

::: proposition prop:par-square-graph (Đồ thị của $y = x^2$)
1. Với mọi $x$, $x^2 \ge 0$, và $x^2 = 0$ chỉ khi $x = 0$. Vậy $(0, 0)$ là điểm thấp nhất của đồ thị.
2. Nếu $(x, y)$ nằm trên đồ thị, thì $(-x, y)$ cũng nằm trên đồ thị. Vậy đồ thị là ảnh của chính nó qua phép đối xứng trục $y$.
3. Nếu $0 \le u < v$, thì $u^2 < v^2$. Vậy ở bên phải trục $y$, đồ thị đi lên, và ở bên trái, nó đi xuống.
:::

::: proof
1. Một bình phương không bao giờ âm, và tích của hai số khác 0 thì khác 0.

2. Nếu $y = x^2$, thì $(-x)^2 = x^2 = y$. Vậy điểm $(-x, y)$ thỏa mãn phương trình.

3. Ta có $v^2 - u^2 = (v - u)(v + u)$ theo hằng đẳng thức hiệu hai bình phương (Chương 4). Ở đây $v - u > 0$ và $v + u > 0$, vì $v > u \ge 0$. Vậy tích dương, và $v^2 > u^2$. Theo phần 2, các giá trị ở bên trái trục $y$ là ảnh đối xứng của các giá trị ở bên phải, nên ở đó đồ thị đi xuống khi $x$ tăng.
:::

Phần 3 cũng cho biết rằng đồ thị không bao giờ bằng phẳng trở lại. Các giá trị tăng ngày càng nhanh: từ $x = 1$ tới $x = 2$, giá trị tăng 3, từ $x = 2$ tới $x = 3$ tăng 5, và từ $x = 3$ tới $x = 4$ tăng 7.

## Parabol, đỉnh và trục

::: definition def:par-parabola (Parabol)
Đồ thị của một hàm số bậc hai là một **parabol**.
:::

::: definition def:par-vertex (Đỉnh và trục)
Điểm thấp nhất hoặc cao nhất của một parabol là **đỉnh** của nó. Đường thẳng đứng đi qua đỉnh là **trục đối xứng** của parabol.
:::

Với $y = x^2$, đỉnh là $(0, 0)$, và trục đối xứng là trục $y$, đường thẳng $x = 0$. Mục 3 cho thấy rằng mọi parabol đều có một đỉnh, và mọi parabol đều là ảnh của chính nó qua phép đối xứng qua trục đối xứng của nó.

Từ *parabol* có gốc Hy Lạp. Các nhà hình học Hy Lạp tìm ra đường cong này như một lát cắt của một hình nón, và Apollonius ở Perga, vào khoảng năm 200 trước Công nguyên, đã đặt cho nó cái tên mà ta dùng ngày nay [@heath1921].

## Đồ thị của $y = ax^2$

Bây giờ hãy nhân với một số $a \ne 0$. Mỗi giá trị của $x^2$ được nhân với $a$:

| $x$ | $-2$ | $-1$ | $0$ | $1$ | $2$ |
|---|---|---|---|---|---|
| $y = x^2$ | 4 | 1 | 0 | 1 | 4 |
| $y = 2x^2$ | 8 | 2 | 0 | 2 | 8 |
| $y = \frac{1}{2}x^2$ | 2 | $\frac{1}{2}$ | 0 | $\frac{1}{2}$ | 2 |
| $y = -x^2$ | $-4$ | $-1$ | 0 | $-1$ | $-4$ |

Đồ thị của $y = 2x^2$ cao gấp đôi $y = x^2$ ở trên mỗi $x$, nên nó trông hẹp hơn. Đồ thị của $y = \frac{1}{2}x^2$ cao bằng một nửa, nên nó trông rộng hơn. Đồ thị của $y = -x^2$ là ảnh của $y = x^2$ qua phép đối xứng trục $x$: nó quay xuống dưới (@fig:par-family).

::: figure fig:par-family {fig=s15-par-family width=0.8}
Các đồ thị của $y = \frac{1}{2}x^2$, $y = x^2$, $y = 2x^2$ và $y = -x^2$. Tất cả đều có đỉnh $(0, 0)$ và trục $x = 0$. Số $a$ càng lớn thì đồ thị càng hẹp. Đồ thị của $y = -x^2$ là ảnh của $y = x^2$ qua phép đối xứng trục $x$.
:::

::: proposition prop:par-ax2 (Đồ thị của $y = ax^2$)
Cho $a \ne 0$. Đồ thị của $y = ax^2$ có đỉnh $(0, 0)$ và trục đối xứng $x = 0$.

1. Nếu $a > 0$, parabol quay lên trên: $(0, 0)$ là điểm thấp nhất của nó.
2. Nếu $a < 0$, parabol quay xuống dưới: $(0, 0)$ là điểm cao nhất của nó.
3. Nếu $0 < a < a'$, thì $ax^2 < a'x^2$ với mọi $x \ne 0$: đồ thị của $y = a'x^2$ nằm ở phía trên đồ thị của $y = ax^2$, trừ tại đỉnh.
:::

::: proof
Với mọi $x$, $(-x)^2 = x^2$, nên $a(-x)^2 = ax^2$, và đồ thị đối xứng qua $x = 0$.

1. Nếu $a > 0$ và $x \ne 0$, thì $ax^2 > 0$, vì $x^2 > 0$. Tại $x = 0$, giá trị là 0. Vậy 0 là giá trị nhỏ nhất, chỉ đạt được tại $x = 0$.

2. Nếu $a < 0$ và $x \ne 0$, thì $ax^2 < 0$. Vậy 0 là giá trị lớn nhất, chỉ đạt được tại $x = 0$.

3. Với $x \ne 0$, $a'x^2 - ax^2 = (a' - a)x^2$. Cả hai thừa số đều dương, nên hiệu dương.
:::

Vậy dấu của $a$ cho biết hướng, và độ lớn của $a$ cho biết độ rộng. Với $a < 0$, điều tương tự đúng với $\lvert a \rvert$: đồ thị của $y = -2x^2$ là ảnh đối xứng của $y = 2x^2$, và nó hẹp hơn $y = -x^2$.

::: pitfall pit:par-minus-square
Đồ thị của $y = -x^2$ không phải là đồ thị của $y = (-x)^2$. Hàm số thứ nhất có nghĩa là $-(x^2)$: tại $x = 3$, giá trị của nó là $-9$. Hàm số thứ hai là $(-x)^2 = x^2$: tại $x = 3$, giá trị của nó là $9$. Đồ thị của $y = (-x)^2$ là đồ thị của $y = x^2$.
:::

::: pitfall pit:par-not-semicircle
Một parabol không phải là một nửa đường tròn. Một nửa đường tròn có hai đầu thẳng đứng, nhưng một parabol đi lên mãi mãi và không bao giờ trở thành thẳng đứng. Ở xa đỉnh, hai nhánh của $y = x^2$ dốc nhưng vẫn cong.
:::

::: check chk:par-basic
1. Hàm số nào là hàm số bậc hai? Hãy cho biết $a$, $b$ và $c$ của các hàm số đó. (a) $f(x) = 3 - x^2$ (b) $f(x) = (x + 1)^2 - x^2$ (c) $f(x) = x(2x - 5)$.
2. Lập bảng giá trị của $y = -\frac{1}{2}x^2$ với $x = -4, -2, 0, 2, 4$. Parabol quay lên trên hay xuống dưới?
3. Sắp xếp từ hẹp nhất tới rộng nhất: $y = 3x^2$, $y = \frac{1}{3}x^2$, $y = -x^2$.
4. Điểm $(-5, 50)$ có nằm trên đồ thị của $y = 2x^2$ không? Điểm nào khác có tung độ 50 nằm trên đồ thị đó?
:::
