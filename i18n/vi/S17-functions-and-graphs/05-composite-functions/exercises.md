---
title: "Bài tập"
source: content/S17-functions-and-graphs/05-composite-functions/exercises.md
source_hash: "724ccdcc"
translator: agent
reviewed_by: ""
---

::: exercise exr:fcomp-values {level=1}
Cho $f(x) = 2x - 1$ và $g(x) = x^2 + 1$. Tính.

(a) $(g \circ f)(3)$ (b) $(f \circ g)(3)$ (c) $(f \circ f)(3)$ (d) $(g \circ g)(1)$ (e) $(f \circ g)(-2)$ (f) $(g \circ f)(0)$
:::

::: exercise exr:fcomp-formulas {level=1}
Cho $f(x) = 3x + 2$ và $g(x) = x^2 - 1$. Tìm công thức cho $g \circ f$, $f \circ g$, $f \circ f$ và $g \circ g$. Khai triển mỗi công thức.
:::

::: exercise exr:fcomp-table {level=1}
Các hàm số $f$ và $g$ trên $\{1, 2, 3, 4\}$ có các giá trị sau.

| $x$ | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| $f(x)$ | 3 | 1 | 4 | 2 |
| $g(x)$ | 2 | 4 | 3 | 1 |

(a) Lập bảng của $g \circ f$, $f \circ g$ và $f \circ f$.

(b) Tìm $f^4(x)$ với mỗi $x$.
:::

::: exercise exr:fcomp-graph-read {level=1}
Dùng các đồ thị của @fig:fcomp-read. Tìm $(f \circ g)(0)$, $(f \circ g)(4)$, $(g \circ f)(2)$, $(f \circ f)(0)$ và $(g \circ g)(1)$.
:::

::: exercise exr:fcomp-fixed {level=1}
Tìm mọi điểm bất động.

(a) $f(x) = x^2 - 2x$ (b) $f(x) = 3x - 4$ (c) $f(x) = \frac1x$ (d) $f(x) = x^3$
:::

::: exercise exr:fcomp-iterate-values {level=1}
Cho $f(x) = 3x - 2$.

(a) Tính $f(2)$, $f^2(2)$ và $f^3(2)$.

(b) Tìm công thức cho $f^2(x)$ và $f^3(x)$. So sánh $f^2(x)$ với $\big(f(x)\big)^2$.
:::

::: exercise exr:fcomp-domain {level=2}
Tìm $g \circ f$ và $f \circ g$ cùng với tập xác định của chúng.

(a) $f(x) = \sqrt x$ và $g(x) = \frac{1}{x - 4}$

(b) $f(x) = \sqrt{x - 1}$ và $g(x) = x^2$
:::

::: exercise exr:fcomp-decompose {level=2}
Viết mỗi hàm số dưới dạng $g \circ f$, trong đó cả $f$ và $g$ đều không phải là hàm số đồng nhất. Trong (e), hãy dùng ba cỗ máy.

(a) $(x^2 - 3x)^4$ (b) $\sqrt{5 - 2x}$ (c) $\frac{1}{(x^2 + 1)^3}$ (d) $(x + 1)^2 + 3(x + 1) - 2$ (e) $\sqrt{1 + (x - 2)^2}$
:::

::: exercise exr:fcomp-commute {level=2}
(a) Tìm mọi hàm số bậc nhất $g(x) = cx + d$ giao hoán với $f(x) = 2x + 1$.

(b) Chứng minh rằng mỗi hàm số đó có điểm bất động $-1$. Giải thích điều này bằng @thm:fcomp-linear-iterate.
:::

::: exercise exr:fcomp-range {level=2}
Tìm tập giá trị.

(a) $\sqrt{x^2 + 9}$ (b) $\frac{1}{x^2 + 4}$ (c) $x^4 - 4x^2 + 1$ (d) $x^4 + 4x^2 + 1$
:::

::: exercise exr:fcomp-solve {level=2}
Giải.

(a) $(x^2 + x)^2 - 8(x^2 + x) + 12 = 0$ (b) $x^4 - 7x^2 - 18 = 0$ (c) $x - 5\sqrt x + 6 = 0$
:::

::: exercise exr:fcomp-parity {level=2}
(a) Cho $f$ là hàm số lẻ và $g$ là hàm số chẵn, cả hai có tập xác định $\mathbb{R}$. Chứng minh rằng $g \circ f$ là hàm số chẵn.

(b) Kiểm tra (a) với $f(x) = x^3$ và $g(x) = |x| - 1$.

(c) Cho $f(x) = x^3$ và $g(x) = x + 1$. Hàm số $g \circ f$ là chẵn, lẻ hay không chẵn không lẻ?
:::

::: exercise exr:fcomp-linear-iterate {level=2}
Cho $f(x) = \frac x3 + 4$.

(a) Tìm điểm bất động của $f$.

(b) Tìm một công thức cho $f^n(0)$.

(c) Tìm số $n$ nhỏ nhất sao cho $|f^n(0) - 6| < 0.01$.
:::

::: exercise exr:fcomp-tank {level=2}
Một ao trong vườn chứa 300 lít nước. Mỗi tuần 10% lượng nước bay hơi, rồi 50 lít nước mưa chảy vào.

(a) Viết cỗ máy $f$ biến lượng nước đầu một tuần thành lượng nước đầu tuần tiếp theo. Tìm điểm bất động của nó.

(b) Tìm một công thức cho lượng nước sau $n$ tuần, và tính nó với $n = 4$.

(c) Sau bao nhiêu tuần thì lần đầu tiên ao chứa nhiều hơn 450 lít?
:::

::: exercise exr:fcomp-inner {level=3}
Cho $g(x) = 2x + 3$.

(a) Tìm $f$ sao cho $g(f(x)) = 4x^2 + 1$ với mọi $x$.

(b) Tìm $f$ sao cho $f(g(x)) = 4x^2 + 12x + 10$ với mọi $x$.

(c) Có hay không một hàm số $f$ với tập xác định $[0, \infty)$ sao cho $f(x^2) = x$ với mọi số thực $x$?
:::

::: exercise exr:fcomp-involution {level=3}
(a) Cho $f(x) = \frac{x + 1}{x - 1}$ với $x \ne 1$. Chứng minh rằng $f(f(x)) = x$ với mọi $x \ne 1$.

(b) Tìm mọi hàm số bậc nhất $f(x) = ax + b$ sao cho $f \circ f = \mathrm{id}$.
:::

::: exercise exr:fcomp-cycle {level=3}
Cho $f(x) = x^2 - 2$.

(a) Tìm các điểm bất động của $f$.

(b) Chứng minh rằng $f(f(x)) - x = (x^2 - x - 2)(x^2 + x - 1)$.

(c) Tìm hai số $x$ sao cho $f(f(x)) = x$ và $f(x) \ne x$. Chứng minh rằng $f$ biến mỗi số thành số kia.
:::

::: exercise exr:fcomp-heron {level=3}
Cho $f(x) = \frac12\left(x + \frac2x\right)$ với $x > 0$.

(a) Chứng minh rằng $f(x) - \sqrt 2 = \frac{(x - \sqrt 2)^2}{2x}$.

(b) Chứng minh rằng $f(x) \ge \sqrt 2$ với mọi $x > 0$.

(c) Cho $x_1 = 1.5$ và $x_{n + 1} = f(x_n)$. Chứng minh rằng $0 \le x_3 - \sqrt 2 < 0.00001$.
:::

::: exercise exr:fcomp-nested-abs {level=3}
(a) Vẽ lần lượt các đồ thị của $y = |x| - 1$, $y = \big||x| - 1\big|$, $y = \big||x| - 1\big| - 1$ và $y = \Big|\big||x| - 1\big| - 1\Big|$.

(b) Giải $\Big|\big||x| - 1\big| - 1\Big| = \frac12$.
:::

::: exercise exr:fcomp-dedekind {level=4 source=miller2026fn}
Năm 1888, Richard Dedekind mô tả một hàm số như một ánh xạ từ một tập hợp vào một tập hợp, và ông đưa ra phép lấy hợp của các ánh xạ và các đơn ánh. Một ánh xạ là đơn ánh khi các đầu vào khác nhau cho các đầu ra khác nhau. Cho $S$ là một tập hợp hữu hạn có $N$ phần tử, và cho $f$ là một hàm số từ $S$ tới $S$.

(a) Cho $x$ thuộc $S$. Chứng minh rằng danh sách $x, f(x), f^2(x), \dots, f^N(x)$ có một sự lặp lại: $f^i(x) = f^j(x)$ với $0 \le i < j \le N$ nào đó.

(b) Cho $f$ là đơn ánh. Chứng minh rằng $f^k(x) = x$ với một $k \ge 1$ nào đó.

(c) Cho $f$ là đơn ánh. Chứng minh rằng có một $m \ge 1$ sao cho $f^m = \mathrm{id}$ trên $S$.

(d) Cho một ví dụ về một hàm số từ $\{1, 2, 3\}$ vào chính nó mà không có phép lặp $f^k$ nào với $k \ge 1$ là hàm số đồng nhất.
:::

## Cùng trao đổi

1. Hãy tìm những dãy cỗ máy trong đời sống hằng ngày: một công thức nấu ăn, một lộ trình đi hai chuyến xe buýt, hay các phím của máy tính bỏ túi. Thứ tự các bước có quan trọng trong các ví dụ của bạn không?
2. Vì sao tập xác định của $g \circ f$ phụ thuộc vào cả $f$ và $g$, trong khi tập xác định của $f$ không phụ thuộc vào $g$?
3. Cùng một hàm số có thể được tách thành các cỗ máy theo nhiều cách. Bạn chọn một cách tách có ích như thế nào?
4. Trong ví dụ về bể nước, lượng nước tiến gần tới 20 lít. Bạn còn thấy ở đâu một đại lượng ổn định ở một giá trị cố định? Điều gì quyết định nó ổn định nhanh đến mức nào?
