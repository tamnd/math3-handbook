---
title: "Lời giải"
source: content/S17-functions-and-graphs/04-absolute-value-functions/solutions.md
source_hash: "78ed000b"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:abs-distance
1. $|2x + 5| = 2x + 5$ nếu $x \ge -\frac52$, và $|2x + 5| = -2x - 5$ nếu $x < -\frac52$.
2. $|-3.5 - 2| = 5.5$ và $|-7 - (-12)| = 5$.
3. $|t - (-2)| \le 4$, tức là $|t + 2| \le 4$.
4. $a = 3$ và $b = -1$ cho $|a + b| = 2 < 4$. $a = 2$ và $b = 5$ cho $|a + b| = 7 = |a| + |b|$.
:::

::: answer chk:abs-graphs
1. $3|x + 2| - 6 = 3|x - (-2)| - 6$: đỉnh là $(-2, -6)$, chữ V quay lên trên, và các hệ số góc là 3 và $-3$. Các nghiệm là nghiệm của $|x + 2| = 2$, nên $x = 0$ hoặc $x = -4$.
2. $|4 - 2x| = |-2(x - 2)| = 2|x - 2|$, nên $y = 2|x - 2| + 1$.
3. $y = |x^2 - 1|$ gấp cung của $x^2 - 1$ giữa $-1$ và 1 lên trên; các nghiệm là $\pm 1$ và điểm cao cục bộ là $(0, 1)$. Hàm số $x^2 - 2|x|$ là hàm số chẵn; với $x \ge 0$ nó là $x^2 - 2x = x(x - 2)$. Các nghiệm là 0 và $\pm 2$, và các điểm thấp nhất là $(\pm 1, -1)$.
4. $y = a|x - 2| + 5$ với $a \cdot 2 + 5 = 1$, nên $a = -2$ và $y = -2|x - 2| + 5$.
:::

::: answer chk:abs-equations
1. $3x + 1 = 8$ hoặc $3x + 1 = -8$, nên $x = \frac73$ hoặc $x = -3$. Phương trình $|3x + 1| = -8$ vô nghiệm.
2. $-7 \le 2x - 3 \le 7$ cho $[-2, 5]$. $x + 4 < -1$ hoặc $x + 4 > 1$ cho $(-\infty, -5) \cup (-3, \infty)$.
3. $2x - 1 = x + 5$ cho $x = 6$; $2x - 1 = -(x + 5)$ cho $x = -\frac43$. Cả hai đều thỏa mãn.
4. Với $x \ge -1$: $x + 1 = 3x - 5$, nên $x = 3$, nằm trong phạm vi. Với $x < -1$: $-x - 1 = 3x - 5$, nên $x = 1$, không nằm trong phạm vi. Nghiệm là $x = 3$. Kiểm tra: $|4| = 4 = 9 - 5$.
:::

::: answer chk:abs-pieces
1. $f(-1) = 4$, $f(1) = 2$ và $f(2) = 5$. Khúc bên trái cho 2 tại $x = 1$, và khúc bên phải tiến sát tới $1 + 1 = 2$. Vậy các khúc nối với nhau tại $(1, 2)$.
2. $10 + 0.2(m - 100) = 25$ cho $m - 100 = 75$, nên $m = 175$ phút.
3. Với $x < -1$: $(-x - 1) - 2(1 - x) = x - 3$. Với $-1 \le x \le 1$: $(x + 1) - 2(1 - x) = 3x - 1$. Với $x > 1$: $(x + 1) - 2(x - 1) = -x + 3$.
4. $\min(x, 4) = \frac{x + 4 - |x - 4|}{2}$.
:::

::: answer chk:abs-steps
1. 7, $-1$, $-6$, 8 và 0.
2. $\lfloor x \rfloor = -2$ khi và chỉ khi $-2 \le x < -1$. $\lfloor 3x \rfloor = 4$ khi và chỉ khi $4 \le 3x < 5$, tức là $\frac43 \le x < \frac53$.
3. $\left\lfloor \frac{250}{6} \right\rfloor = 41$, vì $6 \cdot 41 = 246$ và $6 \cdot 42 = 252$.
4. $5.25 - 5 = 0.25$, $-5.25 - (-6) = 0.75$, và $\frac{17}{3} - 5 = \frac23$.
:::

## Bài tập

::: solution exr:abs-evaluate
(a) 7 (b) 5 (c) 10 (d) $\pi - 2$, vì $2 - \pi < 0$ (e) $3 - 5 = -2$ (f) $|2| = 2$
:::

::: solution exr:abs-without-bars
$|x + 3| = x + 3$ nếu $x \ge -3$, và bằng $-x - 3$ nếu $x < -3$. $|5 - 2x| = 5 - 2x$ nếu $x \le \frac52$, và bằng $2x - 5$ nếu $x > \frac52$.
:::

::: solution exr:abs-sentences
(a) $|x - 7| = 4$ (b) $|x + 3| < 1$ (c) $|x - 0.5| \ge 2$
:::

::: solution exr:abs-corners
(a) Đỉnh $(-4, 0)$, quay lên trên, tập giá trị $[0, \infty)$. (b) Đỉnh $(1, 3)$, quay xuống dưới, tập giá trị $(-\infty, 3]$. (c) Đỉnh $(0, -5)$, quay lên trên, tập giá trị $[-5, \infty)$. (d) $|3x - 6| = 3|x - 2|$: đỉnh $(2, 0)$, quay lên trên với các hệ số góc $\pm 3$, tập giá trị $[0, \infty)$.
:::

::: solution exr:abs-basic-solve
(a) $x = 3$ hoặc $x = 7$. (b) $-3 \le x + 2 \le 3$, nên $-5 \le x \le 1$. (c) $2x < -6$ hoặc $2x > 6$, nên $x < -3$ hoặc $x > 3$. (d) $x = 1$. (e) Vô nghiệm, vì $|x| \ge 0$.
:::

::: solution exr:abs-floor-values
$\lfloor 2.5 \rfloor = 2$, $\lfloor -2.5 \rfloor = -3$, $\lfloor -0.01 \rfloor = -1$, $\lfloor \sqrt{10} \rfloor = 3$ vì $9 \le 10 < 16$, $\lceil -1.5 \rceil = -1$ và $\lceil 4 \rceil = 4$.
:::

::: solution exr:abs-solve-cases
(a) Với $x \ge 3$: $x - 3 = 2x$ cho $x = -3$, không nằm trong phạm vi. Với $x < 3$: $3 - x = 2x$ cho $x = 1$, nằm trong phạm vi. Kiểm tra: $|1 - 3| = 2 = 2 \cdot 1$. Nghiệm là $x = 1$.

(b) Với $x \ge -\frac12$: $2x + 1 = x + 5$ cho $x = 4$, nằm trong phạm vi. Với $x < -\frac12$: $-2x - 1 = x + 5$ cho $x = -2$, nằm trong phạm vi. Kiểm tra: $|9| = 9 = 4 + 5$ và $|-3| = 3 = -2 + 5$. Các nghiệm là 4 và $-2$.
:::

::: solution exr:abs-closer
Bằng khoảng cách: $x$ gần 2 hơn gần $-4$. Trung điểm của 2 và $-4$ là $-1$, nên các nghiệm là các $x > -1$.

Bằng bình phương: cả hai vế đều dương hoặc bằng 0, nên bất phương trình đúng khi và chỉ khi $(x - 2)^2 < (x + 4)^2$. Điều này là $x^2 - 4x + 4 < x^2 + 8x + 16$, tức là $-12 < 12x$, hay $x > -1$.
:::

::: solution exr:abs-sum-graph
(a) Với $x < 0$: $f(x) = -2x + 4$. Với $0 \le x \le 4$: $f(x) = 4$. Với $x > 4$: $f(x) = 2x - 4$. Đồ thị đi xuống với hệ số góc $-2$, nằm ngang ở độ cao 4 trên $[0, 4]$, và đi lên với hệ số góc 2.

(b) $f(x) = 6$: $-2x + 4 = 6$ cho $x = -1$, và $2x - 4 = 6$ cho $x = 5$. $f(x) = 4$ đúng với mọi $x$ thuộc $[0, 4]$. $f(x) = 3$ vô nghiệm, vì giá trị nhỏ nhất của $f$ là 4.
:::

::: solution exr:abs-three-pieces
(a) $f(-3) = 0$, $f(-1) = 2$, $f(0) = 1$, $f(1) = 2$ và $f(3) = -2$.

(b) Khúc bên trái là một nửa đường thẳng tiến sát tới $(-1, 2)$. Khúc ở giữa là một cung parabol đi từ $(-1, 2)$ xuống $(0, 1)$ rồi lên $(1, 2)$. Khúc bên phải là một nửa đường thẳng đi xuống từ $(1, 2)$. Tại $x = -1$, khúc bên trái tiến sát tới $-1 + 3 = 2 = f(-1)$, và tại $x = 1$, khúc bên phải tiến sát tới $4 - 2 = 2 = f(1)$. Vậy các khúc nối với nhau.

(c) Khúc bên trái cho mọi giá trị nhỏ hơn 2, khúc ở giữa cho các giá trị thuộc $[1, 2]$, và khúc bên phải cho mọi giá trị nhỏ hơn 2. Tập giá trị là $(-\infty, 2]$.
:::

::: solution exr:abs-find-v
Đỉnh cho $h = -1$ và $k = 3$. Khi đó $a|1 + 1| + 3 = -1$ cho $2a = -4$, nên $a = -2$ và $y = -2|x + 1| + 3$. Các nghiệm là nghiệm của $|x + 1| = \frac32$, nên $x = \frac12$ hoặc $x = -\frac52$.
:::

::: solution exr:abs-fold-ex
$x^2 - 2x - 3 = (x - 3)(x + 1)$ âm giữa $-1$ và 3, với giá trị nhỏ nhất $-4$ tại $x = 1$. Đồ thị của $|x^2 - 2x - 3|$ có các nghiệm $-1$ và 3, có đỉnh nhọn tại đó, và có điểm cao cục bộ $(1, 4)$.

Hàm số $x^2 - 2|x| - 3$ là hàm số chẵn. Với $x \ge 0$ nó là $(x - 3)(x + 1)$ với nghiệm 3 và điểm thấp nhất $(1, -4)$. Vậy các nghiệm là $\pm 3$, các điểm thấp nhất là $(\pm 1, -4)$, và đồ thị cắt trục $y$ tại $-3$ với một đỉnh nhọn ở đó.
:::

::: solution exr:abs-floor-eq
(a) $3 \le \frac x2 < 4$, nên $6 \le x < 8$. (b) $4 \le x + \frac12 < 5$, nên $3.5 \le x < 4.5$. (c) $\lfloor x \rfloor = 2$ hoặc $\lfloor x \rfloor = -2$, nên $2 \le x < 3$ hoặc $-2 \le x < -1$.
:::

::: solution exr:abs-parking
(a) $P(0.5) = 3$, $P(2) = 6$, $P(2.1) = 9$, $P(4.5) = \min(15, 15) = 15$ và $P(10) = \min(30, 15) = 15$.

(b) $P(t) = \min(3\lceil t \rceil, 15)$. Số tiền bằng 15 khi và chỉ khi $3\lceil t \rceil \ge 15$, tức là $\lceil t \rceil \ge 5$, nghĩa là $t > 4$.

(c) Đồ thị có các bậc ở độ cao 3, 6, 9 và 12 trên $(0, 1]$, $(1, 2]$, $(2, 3]$ và $(3, 4]$, và độ cao 15 trên $(4, 6]$. Mỗi bậc có một chấm rỗng ở đầu bên trái và một chấm đặc ở đầu bên phải.
:::

::: hint exr:abs-reverse
Viết $a = (a - b) + b$ và dùng @thm:abs-triangle để được $|a| - |b| \le |a - b|$. Đổi chỗ $a$ và $b$, và dùng @prop:abs-basic với $\le$. Với tập giá trị, lấy $a = x$ và $b = x - 2$.
:::

::: hint exr:abs-ceiling
(a) Đặt $n = -\lfloor -x \rfloor$. Từ $\lfloor -x \rfloor \le -x < \lfloor -x \rfloor + 1$, hãy suy ra $n - 1 < x \le n$. Vậy $n$ là một số nguyên không nhỏ hơn $x$, và mọi số nguyên nhỏ hơn đều nhỏ hơn $x$. (b) Ở đây $\lfloor x \rfloor < x < \lfloor x \rfloor + 1$.
:::

::: hint exr:abs-min-sum
Theo từng khúc: $9 - 3x$ với $x < 1$, $7 - x$ trên $[1, 2]$, $x + 3$ trên $[2, 6]$, và $3x - 9$ với $x > 6$. Bằng bất đẳng thức tam giác: $|x - 1| + |x - 6| \ge |(x - 1) - (x - 6)| = 5$, và $|x - 2| \ge 0$. Giá trị nhỏ nhất là 5, chỉ đạt được tại $x = 2$.
:::

::: hint exr:abs-hermite
Đặt $n = \lfloor x \rfloor$ và $x = n + r$ với $0 \le r < 1$. Xét các trường hợp $r < \frac12$ và $r \ge \frac12$. Trong trường hợp thứ nhất cả hai vế đều bằng $2n$, trong trường hợp thứ hai cả hai đều bằng $2n + 1$.
:::

::: hint exr:abs-write-abs
Bỏ dấu giá trị tuyệt đối trên các phần được tạo bởi các điểm chia: $0$ và 2 trong (a), và $-1$, 0 và 1 trong (b). Trong (b) bạn cũng có thể dùng việc cả hai vế đều là hàm số chẵn, và chỉ kiểm tra $x \ge 0$.
:::

::: hint exr:abs-gauss
(a) $\left\lfloor \frac{100}{2^k} \right\rfloor$ đếm các số không vượt quá 100 là bội của $2^k$ (@ex:abs-floor-count). Một số có đúng $j$ thừa số 2 được đếm với $k = 1, \dots, j$, tức là $j$ lần. Tổng là $50 + 25 + 12 + 6 + 3 + 1 = 97$. (b) Một chữ số 0 ở cuối cần một thừa số 2 và một thừa số 5. Số thừa số 5 là $20 + 4 = 24$, ít hơn 97, nên có 24 chữ số 0. (c) Đặt $m = \lfloor x \rfloor$ và $q = \left\lfloor \frac mn \right\rfloor$. Khi đó $qn \le m \le (q + 1)n - 1$, vì $m$ là một số nguyên. Vậy $qn \le x < m + 1 \le (q + 1)n$.
:::
