---
title: "Tìm tập giá trị"
source: content/S17-functions-and-graphs/01-function-machine/05-dom-range.md
source_hash: "42b148d4"
translator: agent
reviewed_by: ""
---

Tập xác định hỏi một hàm số chấp nhận những đầu vào nào. Tập giá trị hỏi nó cho ra những đầu ra nào. Tập xác định thường có ngay từ công thức. Tập giá trị đòi hỏi nhiều công sức hơn, vì ta phải quyết định với mỗi số $y$ xem có đầu vào nào cho ra nó hay không. Trong mục này ta tìm tập giá trị bằng đại số, và ta chứng minh rằng các câu trả lời của ta là đầy đủ.

## Tập giá trị là tập các phương trình giải được

Theo @def:dom-range, một số $y$ thuộc tập giá trị của $f$ khi $f(x) = y$ với ít nhất một $x$ thuộc tập xác định. Vậy tập giá trị là tập các số $y$ mà phương trình $f(x) = y$ có nghiệm thuộc tập xác định.

Điều này cho một phương pháp gồm hai phần.

1. Chứng minh rằng mọi giá trị $f(x)$ đều nằm trong một tập $R$. Đây là một khẳng định về mọi đầu vào.
2. Chứng minh rằng mọi $y$ thuộc $R$ đều là một giá trị: giải $f(x) = y$, và kiểm tra rằng nghiệm nằm trong tập xác định.

Khi đó tập giá trị đúng bằng $R$. Riêng Phần 1 chỉ cho “tập giá trị là một phần của $R$”. Riêng Phần 2 chỉ cho “$R$ là một phần của tập giá trị”. Một câu trả lời đầy đủ cần cả hai.

::: example ex:dom-range-interval
Tìm tập giá trị của $f(x) = 2x + 3$ với tập xác định $[0, 4]$.

Phần 1. Cho $0 \le x \le 4$. Khi đó $0 \le 2x \le 8$ và $3 \le 2x + 3 \le 11$. Vậy mọi giá trị đều nằm trong $[3, 11]$.

Phần 2. Cho $3 \le y \le 11$. Phương trình $2x + 3 = y$ có nghiệm $x = \frac{y - 3}{2}$. Từ $0 \le y - 3 \le 8$ ta được $0 \le x \le 4$, nên $x$ thuộc tập xác định.

Tập giá trị là $[3, 11]$.
:::

::: example ex:dom-range-square
Tìm tập giá trị của $f(x) = x^2$ trên $\mathbb{R}$.

Phần 1. Một bình phương không bao giờ âm, nên mọi giá trị đều nằm trong $[0, \infty)$. Phần 2. Cho $y \ge 0$. Khi đó $x = \sqrt{y}$ là một số thực, và $f(\sqrt{y}) = y$. Vậy tập giá trị là $[0, \infty)$.
:::

## Tập giá trị của hàm số bậc hai

Với một hàm số bậc hai, dạng đỉnh của S15, Chương 9 cho ta tập giá trị (@def:par-vertex-form).

::: proposition prop:dom-quadratic-range (Tập giá trị của một hàm số bậc hai)
Cho $f(x) = a(x - p)^2 + q$ với $a \ne 0$, trên tập xác định $\mathbb{R}$. Nếu $a > 0$, tập giá trị của $f$ là $[q, \infty)$. Nếu $a < 0$, tập giá trị là $(-\infty, q]$.
:::

::: proof
Cho $a > 0$. Phần 1: $(x - p)^2 \ge 0$, nên $a(x - p)^2 \ge 0$ và $f(x) \ge q$. Phần 2: cho $y \ge q$. Khi đó $\frac{y - q}{a} \ge 0$, và $x = p + \sqrt{\frac{y - q}{a}}$ là một số thực với
$$ f(x) = a \cdot \frac{y - q}{a} + q = y. $$
Vậy tập giá trị là $[q, \infty)$. Với $a < 0$, các bước tương tự vẫn đúng khi đổi chiều các bất đẳng thức: $a(x - p)^2 \le 0$, nên $f(x) \le q$, và với $y \le q$ thì số $\frac{y - q}{a}$ lại không nhỏ hơn 0.
:::

::: example ex:dom-range-vertex
Hàm số $f(x) = x^2 - 4x + 5$ trên $\mathbb{R}$ có dạng đỉnh $(x - 2)^2 + 1$. Theo @prop:dom-quadratic-range, tập giá trị của nó là $[1, \infty)$. Giá trị nhỏ nhất 1 đạt được tại $x = 2$.
:::

Trên một tập xác định nhỏ hơn, tập giá trị có thể nhỏ hơn, và đỉnh lại có vai trò quan trọng.

::: example ex:dom-range-on-interval
Tìm tập giá trị của $f(x) = (x - 2)^2 + 1$ với tập xác định $[0, 5]$ (@fig:dom-range, hình (a)).

Phần 1. Với $0 \le x \le 5$ ta có $-2 \le x - 2 \le 3$, nên $0 \le (x - 2)^2 \le 9$. Về cận trên: nếu $x - 2 \ge 0$ thì $(x - 2)^2 \le 3^2$, và nếu $x - 2 < 0$ thì $(x - 2)^2 = (2 - x)^2 \le 2^2$. Vậy $1 \le f(x) \le 10$.

Phần 2. Cho $1 \le y \le 10$. Khi đó $x = 2 + \sqrt{y - 1}$ thỏa mãn $f(x) = y$, và $2 \le x \le 2 + 3 = 5$. Vậy $x$ thuộc tập xác định. Tập giá trị là $[1, 10]$.
:::

::: figure fig:dom-range {fig=s17-dom-range width=1}
Tập giá trị là bóng của đồ thị trên trục $y$. (a) $f(x) = (x - 2)^2 + 1$ trên $[0, 5]$: các giá trị tại hai đầu mút là 5 và 10, nhưng tập giá trị là $[1, 10]$, do đỉnh $(2, 1)$. (b) $f(x) = \frac{x}{x^2 + 1}$ trên $\mathbb{R}$: đồ thị nằm giữa các đường nét đứt $y = -\frac12$ và $y = \frac12$, và chạm chúng tại $x = -1$ và $x = 1$.
:::

::: pitfall pit:dom-range-ends (Hai đầu mút là chưa đủ)
Với tập xác định $[a, b]$, tập giá trị không phải lúc nào cũng là khoảng từ $f(a)$ đến $f(b)$. Trong @ex:dom-range-on-interval, $f(0) = 5$ và $f(5) = 10$, nhưng tập giá trị $[1, 10]$ còn chứa các giá trị từ 1 đến 5. Hãy nhìn cả bên trong khoảng: với một parabol, hãy nhìn vào đỉnh.
:::

## Giải tìm đầu vào

Với nhiều quy tắc, Phần 2 là công việc chính. Ta giải $f(x) = y$ theo $x$ và xem với những $y$ nào thì có nghiệm.

::: example ex:dom-range-fraction
Tìm tập giá trị của $f(x) = \frac{x + 1}{x - 2}$ trên tập xác định tự nhiên của nó, gồm mọi số thực $x \ne 2$.

Cho $y$ là một số, và giải $\frac{x + 1}{x - 2} = y$ với $x \ne 2$. Nhân với $x - 2$:
$$ x + 1 = yx - 2y, \qquad x - yx = -2y - 1, \qquad x(1 - y) = -(2y + 1). $$
Nếu $y = 1$, phương trình cuối trở thành $0 = -3$. Nó vô nghiệm, nên 1 không thuộc tập giá trị. Nếu $y \ne 1$, thì $x = \frac{2y + 1}{y - 1}$. Giá trị $x$ này có thuộc tập xác định không? Giả sử $\frac{2y + 1}{y - 1} = 2$. Khi đó $2y + 1 = 2y - 2$, nên $1 = -2$, điều này sai. Vậy $x \ne 2$, và $f(x) = y$. Tập giá trị là tập tất cả các số thực trừ 1, tức là $(-\infty, 1) \cup (1, \infty)$.
:::

Giá trị 1 bị thiếu có một ý nghĩa trên đồ thị. Với $x$ lớn, phân thức $\frac{x + 1}{x - 2}$ tiến gần tới 1, nhưng không bao giờ bằng 1. Chương 11 gọi đường thẳng $y = 1$ là một tiệm cận ngang.

Ví dụ tiếp theo dùng biệt thức của S15, Chương 8 (@thm:qf-discriminant) để quyết định khi nào phương trình có nghiệm.

::: proposition prop:dom-range-discriminant (Tập giá trị từ biệt thức)
Tập giá trị của $f(x) = \frac{x}{x^2 + 1}$ trên $\mathbb{R}$ là $\left[-\frac12, \frac12\right]$. Giá trị $\frac12$ chỉ đạt được tại $x = 1$, và $-\frac12$ chỉ đạt được tại $x = -1$.
:::

::: proof
Mẫu số không bao giờ bằng 0, nên tập xác định là $\mathbb{R}$. Cho $y$ là một số. Phương trình $\frac{x}{x^2 + 1} = y$ tương đương với $x = y(x^2 + 1)$, tức là
$$ yx^2 - x + y = 0. $$
Nếu $y = 0$, phương trình cho $x = 0$, nên 0 thuộc tập giá trị. Nếu $y \ne 0$, đây là một phương trình bậc hai có biệt thức $D = 1 - 4y^2$. Nó có nghiệm thực khi và chỉ khi $D \ge 0$, tức là khi $4y^2 - 1 \le 0$. Ta có $4y^2 - 1 = 4\left(y + \frac12\right)\left(y - \frac12\right)$, và @prop:dom-two-factors cho thấy biểu thức này không lớn hơn 0 khi và chỉ khi $-\frac12 \le y \le \frac12$. Vậy tập giá trị là $\left[-\frac12, \frac12\right]$.

Với $y = \frac12$ ta có $D = 0$, và phương trình $\frac12 x^2 - x + \frac12 = 0$, hay $(x - 1)^2 = 0$, có một nghiệm duy nhất $x = 1$. Tương tự, $y = -\frac12$ chỉ cho $x = -1$.
:::

Vậy $\frac12$ là giá trị lớn nhất của $\frac{x}{x^2 + 1}$, và $-\frac12$ là giá trị nhỏ nhất. Hình (b) của @fig:dom-range cho thấy chúng. Phương pháp này chứng minh giá trị lớn nhất mà không cần đồ thị và không cần giải tích.

::: example ex:dom-range-root
Tìm tập giá trị của $g(x) = \sqrt{3 - x}$ trên tập xác định tự nhiên $(-\infty, 3]$ của nó.

Phần 1. Một căn bậc hai không bao giờ âm, nên $g(x) \ge 0$. Phần 2. Cho $y \ge 0$. Giải $\sqrt{3 - x} = y$: bình phương hai vế để được $3 - x = y^2$, nên $x = 3 - y^2$. Khi đó $x \le 3$, và $g(x) = \sqrt{y^2} = y$, vì $y \ge 0$. Tập giá trị là $[0, \infty)$.
:::

Ở Phần 2 ta đã bình phương một phương trình. Phép bình phương có thể thêm các nghiệm thừa (S15, Chương 6), nên ta đã kiểm tra $g(x) = y$ ở cuối. Phép kiểm tra đã dùng $y \ge 0$.

::: check chk:dom-range
1. Tìm tập giá trị của $f(x) = 5 - 3x$ với tập xác định $[-1, 2]$.
2. Tìm tập giá trị của $f(x) = -2(x + 1)^2 + 7$ trên $\mathbb{R}$, và của $f(x) = x^2 + 6x$ trên $\mathbb{R}$.
3. Tìm tập giá trị của $f(x) = x^2$ với tập xác định $[-1, 3]$.
4. Tìm tập giá trị của $f(x) = \frac{2x}{x + 3}$ trên tập xác định tự nhiên của nó.
:::
