---
title: "Lời giải"
source: content/S17-functions-and-graphs/01-function-machine/solutions.md
source_hash: "8231fd64"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dom-machine
1. $f(x) = 3(x - 4)$. Khi đó $f(0) = -12$ và $f(-1) = -15$. Từ $3(x - 4) = 0$ ta được $x = 4$.
2. Chỉ (a) là một hàm số. Trong (b), có hai mũi tên đi ra từ 1. Trong (c), không có mũi tên nào đi ra từ 2.
3. Từ $5 - 2x = 11$ ta được $x = -3$. Với mọi $y$, đầu vào $x = \frac{5 - y}{2}$ cho $f(x) = y$. Đây là @prop:dom-linear-range với $m = -2$.
4. Có. $(x - 1)(x + 1) + 1 = x^2 - 1 + 1 = x^2$ với mọi $x$, và các tập xác định cũng như các tập đích là như nhau.
:::

::: answer chk:dom-notation
1. $g(2) = -1$, $g(-2) = -1$, $g(0.5) = 2.75$, và $g(a - 1) = 3 - (a^2 - 2a + 1) = -a^2 + 2a + 2$.
2. $f(1 + 4) = f(5) = 15$, nhưng $f(1) + f(4) = 7 + 13 = 20$. Quy tắc $2x + 5$ có $c = 5 \ne 0$, nên theo @prop:dom-additive, hiệu bằng $-c = -5$ với mọi cặp.
3. $\frac{3(x + h)^2 - 3x^2}{h} = \frac{6xh + 3h^2}{h} = 6x + 3h$.
4. $3 - x^2 = -6$ cho $x^2 = 9$, nên $x = 3$ hoặc $x = -3$. Phương trình $3 - x^2 = 4$ cho $x^2 = -1$, phương trình này không có nghiệm thực, nên không có đầu vào nào cho 4.
:::

::: answer chk:dom-graph
1. $f(1) = -1$, $f(-2) = 5$, $f(0) = -3$ và $f(-1) = -1$. Vậy $(1, -1)$, $(-2, 5)$ và $(-1, -1)$ nằm trên đồ thị, còn $(0, 3)$ thì không.
2. Đường thẳng $x = 2$ không phải là một đồ thị: đường thẳng đứng $x = 2$ cắt nó tại vô số điểm. Đường thẳng $y = 2$ là đồ thị của hàm số có giá trị 2 tại mọi $x$.
3. Không: đường thẳng $x = 3$ cắt $y^2 = x + 1$ tại $(3, 2)$ và $(3, -2)$. Nửa dưới qua được phép thử. Nó là đồ thị của $x \mapsto -\sqrt{x + 1}$ với tập xác định $[-1, \infty)$.
4. Một nghiệm. Đường thẳng nằm ngang $y = 5$ chỉ cắt đồ thị một lần, giữa $x = 3$ và $x = 4$, vì $f(3) = 0$ và $f(4) = 7.5$.
:::

::: answer chk:dom-domain
1. (a) $(-2, 5]$ (b) $[0, \infty)$ (c) $(-\infty, -1)$.
2. (a) $2x + 1 \ne 0$: $\left(-\infty, -\frac12\right) \cup \left(-\frac12, \infty\right)$. (b) $2x - 6 \ge 0$: $[3, \infty)$. (c) $4 - x > 0$: $(-\infty, 4)$.
3. $x^2 - 9 = (x + 3)(x - 3) \ge 0$. Theo @prop:dom-two-factors, tập xác định tự nhiên là $(-\infty, -3] \cup [3, \infty)$.
4. Chiều dài là $12 - w$, nên $A(w) = w(12 - w)$. Cả hai cạnh phải dương, nên tập xác định là $(0, 12)$.
:::

::: answer chk:dom-range
1. Với $-1 \le x \le 2$ ta được $-6 \le -3x \le 3$, nên $-1 \le 5 - 3x \le 8$. Với $-1 \le y \le 8$, đầu vào $x = \frac{5 - y}{3}$ nằm trong $[-1, 2]$. Tập giá trị là $[-1, 8]$.
2. Theo @prop:dom-quadratic-range, tập giá trị của $-2(x + 1)^2 + 7$ là $(-\infty, 7]$. Ngoài ra $x^2 + 6x = (x + 3)^2 - 9$, có tập giá trị $[-9, \infty)$.
3. Với $-1 \le x \le 3$ ta được $0 \le x^2 \le 9$. Với $0 \le y \le 9$, đầu vào $\sqrt{y}$ nằm trong $[0, 3]$. Tập giá trị là $[0, 9]$.
4. Giải $\frac{2x}{x + 3} = y$: $2x = yx + 3y$, nên $x(2 - y) = 3y$. Với $y = 2$, phương trình trở thành $0 = 6$, vô nghiệm. Với $y \ne 2$, $x = \frac{3y}{2 - y}$, và $x = -3$ sẽ cho $3y = 3y - 6$, điều này sai. Tập giá trị là $(-\infty, 2) \cup (2, \infty)$.
:::

## Bài tập

::: solution exr:dom-which
(a) Là một hàm số: $1 \to 2$, $2 \to 4$, $3 \to 6$. Tập giá trị là $\{2, 4, 6\}$.

(b) Không phải là một hàm số: đầu vào 4 đi tới 2 và tới $-2$, và 1 đi tới 1 và tới $-1$.

(c) Là một hàm số: mỗi ngày có đúng một nhiệt độ cao nhất. Tập giá trị là tập bảy nhiệt độ (ít hơn nếu hai ngày có cùng một nhiệt độ).

(d) Không phải là một hàm số từ $A$: phần tử 3 không có đầu ra.
:::

::: solution exr:dom-values
$f(0) = 1$, $f(-2) = 4 + 6 + 1 = 11$, $f\left(\frac12\right) = \frac14 - \frac32 + 1 = -\frac14$, $f(-a) = a^2 + 3a + 1$, và $f(a + 1) = a^2 + 2a + 1 - 3a - 3 + 1 = a^2 - a - 1$.
:::

::: solution exr:dom-on-graph
Thay mỗi $x$ vào $x^3 - 2x$: $8 - 4 = 4$, $-1 + 2 = 1$, $0$, $-8 + 4 = -4$, $\frac18 - 1 = -\frac78$. Vậy $(2, 4)$, $(-2, -4)$ và $\left(\frac12, -\frac78\right)$ nằm trên đồ thị, còn $(-1, -1)$ và $(0, -2)$ thì không.
:::

::: solution exr:dom-intervals
(a) $[-3, 2)$; $(-1, \infty)$; $(-\infty, 4]$; $(0, 1)$. (b) $-5 \le x \le 0$; $x > 2$; $x \le -1$; $-4 < x \le 4$.
:::

::: solution exr:dom-natural-basic
(a) $x \ne -3$: $(-\infty, -3) \cup (-3, \infty)$. (b) $4 - 2x \ge 0$, nên $x \le 2$: $(-\infty, 2]$. (c) $x - 1 > 0$: $(1, \infty)$. (d) $x \ge 0$ và $x \ne 0$: $(0, \infty)$. (e) $x^2 + 4 \ge 4 > 0$, nên không có điều kiện nào: $\mathbb{R}$.
:::

::: solution exr:dom-vlt
(a) Là một đồ thị. (b) Không phải là một đồ thị: chính đường thẳng $x = -2$ cắt nó tại vô số điểm. (c) Không phải là một đồ thị: $x = 0$ cắt nó tại $(0, 1)$ và $(0, -1)$. (d) Là một đồ thị. (e) Không phải là một đồ thị: $x = 0$ cắt nó tại $(0, 1)$ và $(0, -1)$.
:::

::: solution exr:dom-substitute
$f(x + 1) = 2(x + 1)^2 - (x + 1) = 2x^2 + 3x + 1$. $f(2x) = 8x^2 - 2x$. $f(x - 1) = 2x^2 - 5x + 3$, nên $f(x + 1) - f(x - 1) = 8x - 2$. Cuối cùng $2f(x) = 4x^2 - 2x$, và $8x^2 - 2x = 4x^2 - 2x$ chỉ đúng khi $4x^2 = 0$, tức là khi $x = 0$.
:::

::: solution exr:dom-sum-rule
(a) $f(a + b) = a^2 + 2ab + b^2 + 1$ và $f(a) + f(b) = a^2 + b^2 + 2$. Chúng bằng nhau khi và chỉ khi $2ab + 1 = 2$, tức là $2ab = 1$.

(b) $a = 1$, $b = \frac12$: $f\left(\frac32\right) = \frac{13}{4}$ và $f(1) + f\left(\frac12\right) = 2 + \frac54 = \frac{13}{4}$. Một cặp không thỏa mãn: $a = b = 1$, với $f(2) = 5$ và $f(1) + f(1) = 4$.
:::

::: solution exr:dom-difference
(a) $\frac{2xh + h^2 - 3h}{h} = 2x + h - 3$. (b) $\frac{5h}{h} = 5$, hệ số góc của đường thẳng. (c) $\frac{1}{h}\left(\frac{1}{x + h} - \frac{1}{x}\right) = \frac{1}{h} \cdot \frac{x - (x + h)}{x(x + h)} = -\frac{1}{x(x + h)}$.
:::

::: solution exr:dom-natural-quadratic
(a) $(x - 2)(x - 3) \ge 0$: $(-\infty, 2] \cup [3, \infty)$, theo @prop:dom-two-factors. (b) $x^2 - x - 6 = (x - 3)(x + 2) \ne 0$: mọi số thực trừ $-2$ và $3$, tức là $(-\infty, -2) \cup (-2, 3) \cup (3, \infty)$. (c) $x \ge -2$ và $x \ne 1$: $[-2, 1) \cup (1, \infty)$. (d) $9 - x^2 > 0$, tức là $(x + 3)(x - 3) < 0$: $(-3, 3)$.
:::

::: solution exr:dom-range-linear
(a) Với $-1 \le x \le 2$: $-3 \le 3x \le 6$, nên $-5 \le 3x - 2 \le 4$. Với $-5 \le y \le 4$, đầu vào $x = \frac{y + 2}{3}$ nằm trong $[-1, 2]$. Tập giá trị là $[-5, 4]$.

(b) Với $0 < x \le 5$: $-5 \le -x < 0$, nên $-1 \le 4 - x < 4$. Với $-1 \le y < 4$, đầu vào $x = 4 - y$ nằm trong $(0, 5]$. Tập giá trị là $[-1, 4)$. Giá trị 4 bị thiếu, vì đầu vào 0 bị thiếu.

(c) Mọi giá trị đều bằng 7, nên tập giá trị là tập $\{7\}$ có một phần tử.
:::

::: solution exr:dom-range-quadratic
(a) $(x - 3)^2 + 1$: $[1, \infty)$. (b) $-(x - 1)^2 + 4$: $(-\infty, 4]$. (c) Trên $[0, 4]$: $-3 \le x - 3 \le 1$, nên $0 \le (x - 3)^2 \le 9$ và các giá trị nằm trong $[1, 10]$; với $1 \le y \le 10$, đầu vào $3 - \sqrt{y - 1}$ nằm trong $[0, 3]$. Tập giá trị là $[1, 10]$. (d) Trên $[4, 6]$: $1 \le x - 3 \le 3$, nên các giá trị nằm trong $[2, 10]$; với $2 \le y \le 10$, đầu vào $3 + \sqrt{y - 1}$ nằm trong $[4, 6]$. Tập giá trị là $[2, 10]$.
:::

::: solution exr:dom-equal
(a) Không bằng nhau: $\frac{x^2}{x}$ không xác định tại 0. (b) Không bằng nhau: $f(-1) = 1$ và $g(-1) = -1$. (c) Bằng nhau: $x^4 - 1 = (x^2 - 1)(x^2 + 1)$, và $x^2 + 1 \ne 0$, nên cả hai có tập xác định $\mathbb{R}$ và có cùng các giá trị. (d) Bằng nhau: $(-1)^{2n} = \left((-1)^2\right)^n = 1$.
:::

::: solution exr:dom-fence
(a) Cạnh dọc theo bức tường dài $60 - 2x$ m, nên $A(x) = x(60 - 2x)$. Cả hai cạnh phải dương: $x > 0$ và $60 - 2x > 0$. Tập xác định là $(0, 30)$.

(b) $A(x) = -2x^2 + 60x = -2(x - 15)^2 + 450$. Vậy $A(x) \le 450$, và $A(x) > 0$ trên tập xác định. Với $0 < y \le 450$, đầu vào $x = 15 - \sqrt{\frac{450 - y}{2}}$ thỏa mãn $A(x) = y$. Nó nằm trong $(0, 15]$, vì $\frac{450 - y}{2} < 225$. Tập giá trị là $(0, 450]$. Diện tích lớn nhất, 450 m$^2$, cần $x = 15$, với 30 m dọc theo bức tường.
:::

::: hint exr:dom-range-fraction
(a) Giải $\frac{2x - 1}{x + 1} = y$: $x(2 - y) = y + 1$. Giá trị 2 bị thiếu, và $x = \frac{y + 1}{2 - y}$ không bao giờ bằng $-1$. Tập giá trị là $(-\infty, 2) \cup (2, \infty)$. (b) $x^2 + 1 \ge 1$ cho $0 < f(x) \le 1$. Với $0 < y \le 1$, hãy dùng $x = \sqrt{\frac1y - 1}$. Tập giá trị là $(0, 1]$.
:::

::: hint exr:dom-range-disc
Phương trình $x + \frac1x = y$ trở thành $x^2 - yx + 1 = 0$. Nghiệm của nó không bao giờ bằng 0, vì hạng tử tự do bằng 1. Biệt thức $y^2 - 4 = (y + 2)(y - 2)$ phải không nhỏ hơn 0. Giá trị 2 chỉ đạt được tại $x = 1$, và $-2$ chỉ đạt được tại $x = -1$.
:::

::: hint exr:dom-count
(a) Có $2 \cdot 2 \cdot 2 = 8$ bộ ba, từ $(0, 0, 0)$ đến $(1, 1, 1)$. (b) Tất cả trừ $(0, 0, 0)$ và $(1, 1, 1)$: 6. (c) Mỗi đầu vào trong $m$ đầu vào có $n$ lựa chọn cho đầu ra của nó, và các lựa chọn là độc lập với nhau.
:::

::: hint exr:dom-equation
(a) $f(-x) + 2f(x) = -3x$. (b) Đặt $u = f(x)$ và $v = f(-x)$: $u + 2v = 3x$ và $2u + v = -3x$. Khi đó $u = -3x$, nên $f(x) = -3x$. Kiểm tra: $-3x + 2 \cdot 3x = 3x$.
:::

::: hint exr:dom-count-solutions
Các nghiệm của $x^2 = c$ là $\pm\sqrt{c}$ với $c \ge 0$, và chỉ những nghiệm nằm trong $[-1, 2]$ mới được tính. Vô nghiệm khi $c < 0$ và khi $c > 4$. Một nghiệm khi $c = 0$ và khi $1 < c \le 4$. Hai nghiệm khi $0 < c \le 1$.
:::

::: hint exr:dom-dirichlet
(a) $0$, $1$, $0$, $1$. Mỗi số thực hoặc là số hữu tỉ hoặc là số vô tỉ, và không thể là cả hai, nên mỗi đầu vào có đúng một đầu ra. Tập giá trị là $\{0, 1\}$. (b) Nếu $x$ là số hữu tỉ thì $x + r$ cũng vậy. Nếu $x$ là số vô tỉ thì $x + r$ cũng vậy, theo sự kiện đã cho. (c) $D(x)$ bằng 0 hoặc 1, và cả hai đều là số hữu tỉ. (d) Mỗi đường thẳng đứng cắt đồ thị đúng một lần. Trên bất kỳ khoảng nào, đồ thị đều có các điểm ở độ cao 0 và ở độ cao 1 gần nhau tùy ý, nên không đường nào vẽ bằng bút chì có thể biểu diễn nó.
:::
