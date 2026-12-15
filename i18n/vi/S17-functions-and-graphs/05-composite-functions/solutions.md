---
title: "Lời giải"
source: content/S17-functions-and-graphs/05-composite-functions/solutions.md
source_hash: "1bce0ee2"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fcomp-row
1. $f(3) = 1$, nên $(g \circ f)(3) = g(1) = 2$. $g(3) = 12$, nên $(f \circ g)(3) = f(12) = 19$. $(g \circ f)(x) = (2x - 5)^2 + (2x - 5) = 4x^2 - 18x + 20$.
2. $f \circ f$: $1 \mapsto 3$, $2 \mapsto 3$, $3 \mapsto 3$, $4 \mapsto 2$. $g \circ g$: $1 \mapsto 4$, $2 \mapsto 4$, $3 \mapsto 1$, $4 \mapsto 4$.
3. $(g \circ f)(2) = g(3) = 1$ và $(f \circ g)(4) = f(2) = 3$.
4. $f(3x) - 1 = \big(s_{-1} \circ (f \circ m_3)\big)(x)$.
:::

::: answer chk:fcomp-order
1. $(f \circ g)(x) = 2(x - 3) = 2x - 6$ và $(g \circ f)(x) = 2x - 3$. Chúng không bằng nhau với bất kì $x$ nào, vì $-6 \ne -3$.
2. Có. $b(c - 1) = 3 \cdot (-3) = -9$ và $d(a - 1) = (-3) \cdot 3 = -9$. Cả hai hàm hợp đều là $-8x - 9$.
3. $(h \circ g \circ f)(x) = \frac{1}{(x + 1)^2}$ với $x \ne -1$, và $(f \circ g \circ h)(x) = \frac{1}{x^2} + 1$ với $x \ne 0$.
:::

::: answer chk:fcomp-domain
1. $9 - x^2 \ge 0$ cho $[-3, 3]$. $x^2 - 9 \ne 0$ cho mọi $x$ trừ $\pm 3$.
2. Tập xác định là $[1, \infty)$, và trên đó $(g \circ f)(x) = (x - 1) + 1 = x$. Đồ thị là nửa đường thẳng của $y = x$ đi từ điểm $(1, 1)$ sang phải.
3. Hàm số bên trong $x^2 + 16$ có tập giá trị $[16, \infty)$, nên tập giá trị là $[4, \infty)$. Với $x^4 - 2x^2$, đặt $u = x^2 \ge 0$ và $g(u) = (u - 1)^2 - 1$. Đỉnh $u = 1$ đạt được tại $x = \pm 1$, nên tập giá trị là $[-1, \infty)$.
:::

::: answer chk:fcomp-split
1. $f(x) = 3x - 2$ và $g(u) = \sqrt u$; $f(x) = x^2 + 1$ và $g(u) = u^3$; $f(x) = x + 5$ và $g(u) = \frac2u$.
2. $B(x) = x + 1$ và $A(u) = -2u + 3$.
3. $(u - 1)(u - 9) = 0$ cho $x = \pm 1$ và $x = \pm 3$. $(u + 2)(u - 1) = 0$ chỉ cho $u = 1$, vì $u = x^2 \ge 0$, nên $x = \pm 1$.
:::

::: answer chk:fcomp-iterate
1. $f^2(x) = 3 - (3 - x) = x$. Vậy mọi phép lặp bậc chẵn đều là hàm số đồng nhất, và $f^{100}(5) = 5$.
2. $x^2 - 6 = x$ cho $(x - 3)(x + 2) = 0$, nên các điểm bất động là 3 và $-2$. $\frac x4 + 3 = x$ cho $x = 4$.
3. $p = \frac{2}{1 - 1/3} = 3$, và $f^n(0) = 3 + \frac{0 - 3}{3^n} = 3 - \frac{3}{3^n}$.
:::

## Bài tập

::: solution exr:fcomp-values
(a) $g(5) = 26$ (b) $f(10) = 19$ (c) $f(5) = 9$ (d) $g(2) = 5$ (e) $f(5) = 9$ (f) $g(-1) = 2$
:::

::: solution exr:fcomp-formulas
$(g \circ f)(x) = (3x + 2)^2 - 1 = 9x^2 + 12x + 3$. $(f \circ g)(x) = 3(x^2 - 1) + 2 = 3x^2 - 1$. $(f \circ f)(x) = 3(3x + 2) + 2 = 9x + 8$. $(g \circ g)(x) = (x^2 - 1)^2 - 1 = x^4 - 2x^2$.
:::

::: solution exr:fcomp-table
(a) $g \circ f$: $1 \mapsto 3$, $2 \mapsto 2$, $3 \mapsto 1$, $4 \mapsto 4$. $f \circ g$: $1 \mapsto 1$, $2 \mapsto 2$, $3 \mapsto 4$, $4 \mapsto 3$. $f \circ f$: $1 \mapsto 4$, $2 \mapsto 3$, $3 \mapsto 2$, $4 \mapsto 1$.

(b) $f \circ f$ đổi chỗ 1 với 4 và 2 với 3. Vậy $f^4 = (f \circ f) \circ (f \circ f)$ đưa mỗi $x$ trở về chính nó: $f^4(x) = x$ với $x = 1, 2, 3, 4$.
:::

::: solution exr:fcomp-graph-read
$(f \circ g)(0) = f(4) = 2$, $(f \circ g)(4) = f(2) = 3$, $(g \circ f)(2) = g(3) = 1$, $(f \circ f)(0) = f(1) = 2$ và $(g \circ g)(1) = g(2) = 0$.
:::

::: solution exr:fcomp-fixed
(a) $x^2 - 2x = x$ cho $x(x - 3) = 0$: 0 và 3. (b) $3x - 4 = x$ cho 2. (c) $\frac1x = x$ cho $x^2 = 1$: $-1$ và 1. (d) $x^3 = x$ cho $x(x - 1)(x + 1) = 0$: $-1$, 0 và 1.
:::

::: solution exr:fcomp-iterate-values
(a) $f(2) = 4$, $f^2(2) = f(4) = 10$ và $f^3(2) = f(10) = 28$.

(b) $f^2(x) = 3(3x - 2) - 2 = 9x - 8$ và $f^3(x) = 3(9x - 8) - 2 = 27x - 26$. Nhưng $\big(f(x)\big)^2 = 9x^2 - 12x + 4$, một hàm số khác: tại $x = 0$, giá trị thứ nhất là $-8$ và giá trị thứ hai là 4.
:::

::: solution exr:fcomp-domain
(a) $(g \circ f)(x) = \frac{1}{\sqrt x - 4}$. Ta cần $x \ge 0$ và $\sqrt x \ne 4$, nên tập xác định là $[0, 16) \cup (16, \infty)$. $(f \circ g)(x) = \sqrt{\frac{1}{x - 4}}$. Ta cần $x \ne 4$ và $\frac{1}{x - 4} \ge 0$, nên tập xác định là $(4, \infty)$.

(b) $(g \circ f)(x) = (\sqrt{x - 1})^2 = x - 1$ với tập xác định $[1, \infty)$. $(f \circ g)(x) = \sqrt{x^2 - 1}$ với tập xác định $|x| \ge 1$, tức là $(-\infty, -1] \cup [1, \infty)$.
:::

::: solution exr:fcomp-decompose
(a) $f(x) = x^2 - 3x$ và $g(u) = u^4$. (b) $f(x) = 5 - 2x$ và $g(u) = \sqrt u$. (c) $f(x) = x^2 + 1$ và $g(u) = \frac{1}{u^3}$. (d) $f(x) = x + 1$ và $g(u) = u^2 + 3u - 2$. (e) $f(x) = x - 2$, $g(u) = 1 + u^2$ và $h(v) = \sqrt v$, nên hàm số là $h \circ g \circ f$. Có thể có những câu trả lời khác.
:::

::: solution exr:fcomp-commute
(a) Theo @prop:fcomp-linear-commute với $a = 2$ và $b = 1$, điều kiện là $1 \cdot (c - 1) = d \cdot 1$, nên $d = c - 1$. Các hàm số là $g(x) = cx + c - 1$ với $c$ bất kì, chẳng hạn $3x + 2$ và $-x - 2$.

(b) $g(-1) = -c + c - 1 = -1$. Lí do: cho $g$ giao hoán với $f$. Khi đó $f(g(-1)) = g(f(-1)) = g(-1)$, vì $f(-1) = -1$. Vậy $g(-1)$ là một điểm bất động của $f$. Theo @thm:fcomp-linear-iterate, điểm bất động duy nhất của $f$ là $-1$, nên $g(-1) = -1$.
:::

::: solution exr:fcomp-range
(a) Hàm số bên trong $x^2 + 9$ có tập giá trị $[9, \infty)$, nên tập giá trị là $[3, \infty)$.

(b) Hàm số bên trong $x^2 + 4$ có tập giá trị $[4, \infty)$. Với $u \ge 4$, $0 < \frac1u \le \frac14$, và mỗi $y$ thuộc $\left(0, \frac14\right]$ bằng $\frac1u$ với $u = \frac1y \ge 4$. Tập giá trị là $\left(0, \frac14\right]$.

(c) Với $u = x^2 \ge 0$, hàm số bên ngoài là $u^2 - 4u + 1 = (u - 2)^2 - 3$. Đỉnh $u = 2$ đạt được tại $x = \pm\sqrt 2$, và mọi $u \ge 0$ đều xuất hiện. Vậy tập giá trị là $[-3, \infty)$.

(d) Với $u = x^2 \ge 0$, hàm số bên ngoài là $(u + 2)^2 - 3$. Với $u \ge 0$, nó không nhỏ hơn $4 - 3 = 1$, và mỗi $y \ge 1$ đạt được tại $u = \sqrt{y + 3} - 2 \ge 0$. Tập giá trị là $[1, \infty)$.
:::

::: solution exr:fcomp-solve
(a) Đặt $u = x^2 + x$. Khi đó $u^2 - 8u + 12 = (u - 2)(u - 6) = 0$. Phương trình $x^2 + x = 2$ cho $(x - 1)(x + 2) = 0$, và $x^2 + x = 6$ cho $(x - 2)(x + 3) = 0$. Các nghiệm là $-3$, $-2$, 1 và 2.

(b) $(u - 9)(u + 2) = 0$ với $u = x^2$. Nghiệm $u = -2$ nằm ngoài tầm với, và $x^2 = 9$ cho $x = \pm 3$.

(c) Tập xác định là $x \ge 0$. Đặt $u = \sqrt x$, khi đó $x = u^2$ và $u^2 - 5u + 6 = (u - 2)(u - 3) = 0$. Vậy $\sqrt x = 2$ hoặc $\sqrt x = 3$, nên $x = 4$ hoặc $x = 9$. Kiểm tra: $4 - 10 + 6 = 0$ và $9 - 15 + 6 = 0$.
:::

::: solution exr:fcomp-parity
(a) Với mọi $x$, $(g \circ f)(-x) = g(f(-x)) = g(-f(x)) = g(f(x)) = (g \circ f)(x)$. Bước thứ hai dùng việc $f$ là hàm số lẻ, và bước thứ ba dùng việc $g$ là hàm số chẵn.

(b) $(g \circ f)(x) = |x^3| - 1 = |x|^3 - 1$, và $|-x|^3 - 1 = |x|^3 - 1$. Vậy nó là hàm số chẵn.

(c) $(g \circ f)(x) = x^3 + 1$. Giá trị của nó tại $-1$ là 0. Giá trị này khác giá trị 2 của nó tại 1, và khác $-2$. Vậy nó không chẵn cũng không lẻ.
:::

::: solution exr:fcomp-linear-iterate
(a) $p = \frac{4}{1 - 1/3} = 6$.

(b) Theo @thm:fcomp-linear-iterate, $f^n(0) - 6 = \frac{0 - 6}{3^n}$, nên $f^n(0) = 6 - \frac{6}{3^n}$.

(c) Ta cần $\frac{6}{3^n} < 0.01$, tức là $3^n > 600$. Vì $3^5 = 243$ và $3^6 = 729$, số $n$ nhỏ nhất là 6.
:::

::: solution exr:fcomp-tank
(a) $f(w) = 0.9w + 50$. Điểm bất động là $p = \frac{50}{1 - 0.9} = 500$.

(b) $f^n(300) - 500 = 0.9^n (300 - 500)$, nên sau $n$ tuần ao chứa $500 - 200 \cdot 0.9^n$ lít. Với $n = 4$: $500 - 200 \cdot 0.6561 = 368.78$ lít.

(c) Ta cần $200 \cdot 0.9^n < 50$, tức là $0.9^n < 0.25$. Ta có $0.9^{13} = 0.254\dots$ và $0.9^{14} = 0.228\dots$, nên câu trả lời là 14 tuần.
:::

::: hint exr:fcomp-inner
(a) $2f(x) + 3 = 4x^2 + 1$ cho $f(x) = 2x^2 - 1$. (b) Viết vế phải theo $u = 2x + 3$: $4x^2 + 12x + 10 = (2x + 3)^2 + 1$, nên $f(u) = u^2 + 1$. (c) Không. So sánh $x = 2$ và $x = -2$: cả hai đều cho $f(4)$.
:::

::: hint exr:fcomp-involution
(a) Nhân cả tử số và mẫu số của $f(f(x))$ với $x - 1$. Cũng kiểm tra rằng $f(x) \ne 1$ với mọi $x$, để $f(f(x))$ xác định. (b) $f(f(x)) = a^2 x + ab + b$. Bạn cần $a^2 = 1$ và $b(a + 1) = 0$. Các câu trả lời là $f(x) = x$ và $f(x) = -x + b$ với $b$ bất kì.
:::

::: hint exr:fcomp-cycle
(a) 2 và $-1$. (b) Khai triển cả hai vế: mỗi vế đều là $x^4 - 4x^2 - x + 2$. (c) Các nghiệm của $x^2 + x - 1$ là $\frac{-1 \pm \sqrt 5}{2}$. Dùng $x^2 = 1 - x$ với các nghiệm này để tính $f(x) = -1 - x$.
:::

::: hint exr:fcomp-heron
(a) Viết $f(x) - \sqrt 2 = \frac{x^2 + 2 - 2\sqrt 2\, x}{2x}$. (b) Vế phải của (a) không nhỏ hơn 0. (c) Mọi $x_n$ đều lớn hơn 1, nên $x_{n + 1} - \sqrt 2 < \frac{(x_n - \sqrt 2)^2}{2}$. Bắt đầu với $x_1 - \sqrt 2 < 0.09$.
:::

::: hint exr:fcomp-nested-abs
(a) Mỗi bước là một phép biến đổi hoặc một phép gấp của Chương 2 và Chương 4. Đồ thị cuối cùng có các không điểm $\pm 2$ và 0 và các đỉnh $(\pm 1, 1)$. (b) Giải từ ngoài vào trong: $\big||x| - 1\big| - 1 = \pm\frac12$, rồi $|x| - 1 = \pm\frac32$ hoặc $\pm\frac12$. Có sáu nghiệm: $\pm\frac12$, $\pm\frac32$ và $\pm\frac52$.
:::

::: hint exr:fcomp-dedekind
(a) Có $N + 1$ số hạng trong danh sách nhưng chỉ có $N$ phần tử. (b) Lấy $i < j$ từ (a). Nếu $i \ge 1$, tính đơn ánh áp dụng cho $f\big(f^{i - 1}(x)\big) = f\big(f^{j - 1}(x)\big)$ làm giảm cả hai chỉ số đi 1. Lặp lại cho tới khi $i = 0$, và đặt $k = j - i$. (c) Với mỗi $x$, chọn $k_x$ từ (b), và gọi $m$ là tích của tất cả các $k_x$. (d) Hàm số với $f(1) = f(2) = f(3) = 1$.
:::
