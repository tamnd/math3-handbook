---
title: "Bài tập"
source: content/S17-functions-and-graphs/04-absolute-value-functions/exercises.md
source_hash: "be934467"
translator: agent
reviewed_by: ""
---

::: exercise exr:abs-evaluate {level=1}
Tính.

(a) $|-7|$ (b) $|3 - 8|$ (c) $|-2| \cdot |5|$ (d) $|2 - \pi|$ (e) $|-3| - |-5|$ (f) $|(-3) - (-5)|$
:::

::: exercise exr:abs-without-bars {level=1}
Viết mỗi biểu thức không dùng dấu giá trị tuyệt đối, theo hai trường hợp: $|x + 3|$ và $|5 - 2x|$.
:::

::: exercise exr:abs-sentences {level=1}
Viết mỗi câu bằng một giá trị tuyệt đối.

(a) Số $x$ cách 7 đúng 4 đơn vị. (b) Số $x$ cách $-3$ chưa đến 1 đơn vị. (c) Số $x$ cách 0.5 ít nhất 2 đơn vị.
:::

::: exercise exr:abs-corners {level=1}
Với mỗi đồ thị, cho biết đỉnh, hướng quay và tập giá trị.

(a) $y = |x + 4|$ (b) $y = -|x - 1| + 3$ (c) $y = 2|x| - 5$ (d) $y = |3x - 6|$
:::

::: exercise exr:abs-basic-solve {level=1}
Giải.

(a) $|x - 5| = 2$ (b) $|x + 2| \le 3$ (c) $|2x| > 6$ (d) $|x - 1| = 0$ (e) $|x| = -1$
:::

::: exercise exr:abs-floor-values {level=1}
Tính $\lfloor 2.5 \rfloor$, $\lfloor -2.5 \rfloor$, $\lfloor -0.01 \rfloor$, $\lfloor \sqrt{10} \rfloor$, $\lceil -1.5 \rceil$ và $\lceil 4 \rceil$.
:::

::: exercise exr:abs-solve-cases {level=2}
Giải bằng cách xét các trường hợp, và kiểm tra từng đáp số.

(a) $|x - 3| = 2x$ (b) $|2x + 1| = x + 5$
:::

::: exercise exr:abs-closer {level=2}
Giải $|x - 2| < |x + 4|$ theo hai cách: bằng khoảng cách, và bằng cách bình phương cả hai vế.
:::

::: exercise exr:abs-sum-graph {level=2}
Cho $f(x) = |x| + |x - 4|$.

(a) Viết $f$ theo từng khúc và vẽ đồ thị của nó.

(b) Giải $f(x) = 6$, $f(x) = 4$ và $f(x) = 3$.
:::

::: exercise exr:abs-three-pieces {level=2}
Cho
$$f(x) = \begin{cases} x + 3 & \text{nếu } x < -1, \\ x^2 + 1 & \text{nếu } -1 \le x \le 1, \\ 4 - 2x & \text{nếu } x > 1. \end{cases}$$
(a) Tìm $f(-3)$, $f(-1)$, $f(0)$, $f(1)$ và $f(3)$.

(b) Vẽ đồ thị. Các khúc có nối với nhau không?

(c) Tìm tập giá trị của $f$.
:::

::: exercise exr:abs-find-v {level=2}
Một đồ thị có dạng $y = a|x - h| + k$ có đỉnh tại $(-1, 3)$ và đi qua $(1, -1)$. Tìm $a$, $h$ và $k$, và tìm các nghiệm.
:::

::: exercise exr:abs-fold-ex {level=2}
Vẽ đồ thị của $y = |x^2 - 2x - 3|$ và $y = x^2 - 2|x| - 3$. Cho biết các nghiệm, và các điểm thấp nhất hoặc cao nhất không nằm trên trục $x$.
:::

::: exercise exr:abs-floor-eq {level=2}
Giải.

(a) $\left\lfloor \frac x2 \right\rfloor = 3$ (b) $\left\lfloor x + \frac12 \right\rfloor = 4$ (c) $\lfloor x \rfloor^2 = 4$
:::

::: exercise exr:abs-parking {level=2}
Một bãi đỗ xe tính 3 cho mỗi giờ đã bắt đầu, nhưng không bao giờ quá 15 cho một ngày. Gọi $P(t)$ là số tiền phải trả cho $t$ giờ, với $0 < t \le 24$.

(a) Tìm $P(0.5)$, $P(2)$, $P(2.1)$, $P(4.5)$ và $P(10)$.

(b) Viết $P(t)$ bằng phần nguyên trên và $\min$. Từ thời điểm nào trở đi số tiền giữ nguyên ở 15?

(c) Vẽ đồ thị của $P$ với $0 < t \le 6$.
:::

::: exercise exr:abs-reverse {level=3}
Chứng minh rằng $\big||a| - |b|\big| \le |a - b|$ với mọi số thực $a$ và $b$. Dùng nó để chứng tỏ rằng tập giá trị của $|x| - |x - 2|$ nằm trong $[-2, 2]$.
:::

::: exercise exr:abs-ceiling {level=3}
Phần nguyên trên $\lceil x \rceil$ là số nguyên nhỏ nhất lớn hơn hoặc bằng $x$.

(a) Chứng minh rằng $\lceil x \rceil = -\lfloor -x \rfloor$ với mọi số thực $x$.

(b) Chứng minh rằng $\lceil x \rceil = \lfloor x \rfloor + 1$ khi $x$ không phải là một số nguyên.
:::

::: exercise exr:abs-min-sum {level=3}
Tìm giá trị nhỏ nhất của $S(x) = |x - 1| + |x - 2| + |x - 6|$, và giá trị $x$ tại đó nó đạt được. Chứng minh đáp số của bạn theo hai cách: theo từng khúc, và bằng bất đẳng thức tam giác.
:::

::: exercise exr:abs-hermite {level=3}
Chứng minh rằng $\lfloor x \rfloor + \left\lfloor x + \frac12 \right\rfloor = \lfloor 2x \rfloor$ với mọi số thực $x$.
:::

::: exercise exr:abs-write-abs {level=3}
(a) Cho $c(x) = 0$ với $x < 0$, $c(x) = x$ với $0 \le x \le 2$ và $c(x) = 2$ với $x > 2$. Chứng tỏ rằng $c(x) = \frac{|x| - |x - 2| + 2}{2}$.

(b) Hàm số hình lều là $T(x) = 1 - |x|$ với $|x| \le 1$ và $T(x) = 0$ với $|x| > 1$. Chứng tỏ rằng $T(x) = \frac{|x + 1| - 2|x| + |x - 1|}{2}$.
:::

::: exercise exr:abs-gauss {level=4 source=miller2026fn}
Hàm phần nguyên có một lịch sử lâu dài trong lý thuyết số. Gauss dùng dấu ngoặc $[x]$ cho nó vào năm 1808, và Iverson đưa ra ký hiệu $\lfloor x \rfloor$ cùng cái tên floor vào năm 1962. Bài tập này đếm các thừa số 2 và 5 trong $100! = 1 \cdot 2 \cdot 3 \cdots 100$.

(a) Giải thích vì sao số thừa số 2 trong $100!$ là $\left\lfloor \frac{100}{2} \right\rfloor + \left\lfloor \frac{100}{4} \right\rfloor + \left\lfloor \frac{100}{8} \right\rfloor + \dots$, và tính số đó.

(b) $100!$ có bao nhiêu chữ số 0 ở cuối?

(c) Chứng minh rằng $\left\lfloor \frac{\lfloor x \rfloor}{n} \right\rfloor = \left\lfloor \frac xn \right\rfloor$ với mọi số thực $x$ và mọi số nguyên dương $n$. Dùng nó để giải thích vì sao $\left\lfloor \frac{\lfloor 100/2 \rfloor}{2} \right\rfloor = \left\lfloor \frac{100}{4} \right\rfloor$.
:::

## Cùng trao đổi

1. Giá trị tuyệt đối là một khoảng cách đến 0, và $|a - b|$ là khoảng cách giữa hai số. Những quy tắc nào khác của chương này bạn có thể giải thích bằng khoảng cách trên trục số?
2. Vì sao đồ thị của $|x|$ có một đỉnh nhọn, trong khi đồ thị của $x^2$ có một đáy tròn? Hãy so sánh các giá trị của hai hàm số gần $x = 0$.
3. Trong một lời giải bằng cách xét các trường hợp, một trường hợp có thể cho một số không phải là nghiệm. Vì sao điều này xảy ra, và một đồ thị có thể cảnh báo bạn như thế nào?
4. Hãy tìm những quy tắc trong đời sống hằng ngày là hàm số cho bởi nhiều công thức hoặc hàm bậc thang: giá cả, thuế, điểm số hay cước bưu điện. Quy tắc nào trong số đó có bước nhảy, và nhảy ở đâu?
