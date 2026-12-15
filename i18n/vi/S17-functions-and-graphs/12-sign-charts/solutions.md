---
title: "Lời giải"
source: content/S17-functions-and-graphs/12-sign-charts/solutions.md
source_hash: "d4731dac"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:sgn-chart
1. Các thừa số $(-2)^3 = -8$, $-4$ và $-7$ là số âm, còn 5 là số dương. Ba thừa số âm cho một số âm.
2. Các nghiệm là $-3$, 2 và 5, đôi một khác nhau, với hằng số 1. Từ phải sang trái các dấu là $+$, $-$, $+$, $-$. Vậy tập nghiệm của $(x + 3)(x - 2)(x - 5) < 0$ là $(-\infty, -3) \cup (2, 5)$.
3. Ta có $x(5 - x) = -x(x - 5)$, nên bất phương trình là $x(x - 5) \le 0$. Theo @prop:dom-two-factors tập nghiệm là $[0, 5]$.
:::

::: answer chk:sgn-polynomial
1. $x^3 - 4x = x(x - 2)(x + 2)$, với các nghiệm $-2$, 0 và 2. Các dấu từ phải sang trái là $+$, $-$, $+$, $-$. Tập nghiệm là $(-\infty, -2] \cup [0, 2]$.
2. Các nghiệm là $-1$ với số mũ 3, 2 với số mũ 2, và 5 với số mũ 1. Trên $(5, \infty)$ dấu là $+$. Dấu đổi tại 5, nên nó là $-$ trên $(2, 5)$. Dấu không đổi tại 2, nên nó là $-$ trên $(-1, 2)$. Dấu đổi tại $-1$, nên nó là $+$ trên $(-\infty, -1)$. Tập nghiệm là $(-\infty, -1) \cup (5, \infty)$.
3. Nhân tử $x^2 + 2x + 5$ có biệt thức $4 - 20 = -16 < 0$ và hệ số cao nhất 1. Theo @prop:sgn-no-root bất phương trình có cùng tập nghiệm với $x - 3 \ge 0$. Tập nghiệm là $[3, \infty)$.
:::

::: answer chk:sgn-rational
1. Các nghiệm của tử và mẫu là $-2$ và 4. Thương âm trên $(-2, 4)$ và bằng 0 tại 4, còn $-2$ không thuộc tập xác định. Tập nghiệm là $(-2, 4]$.
2. Tập xác định là $x \ne 0$. Ta được $\frac{1}{x} - 1 = \frac{1 - x}{x} < 0$, tức là $\frac{x - 1}{x} > 0$. Tập nghiệm là $(-\infty, 0) \cup (1, \infty)$.
3. Tập xác định là $x \ne 3$. Ta được $\frac{x + 1}{x - 3} - 2 = \frac{x + 1 - 2x + 6}{x - 3} = \frac{7 - x}{x - 3} \ge 0$, tức là $\frac{x - 7}{x - 3} \le 0$. Tập nghiệm là $(3, 7]$.
:::

::: answer chk:sgn-abs-roots
1. Cả hai vế đều không âm, nên ta bình phương: $x^2 - 4x + 4 \le x^2 + 8x + 16$, tức là $-12 \le 12x$. Tập nghiệm là $[-1, \infty)$.
2. Trường hợp $x \ge -1$: $x + 1 > 2x$ cho $x < 1$, nên $-1 \le x < 1$. Trường hợp $x < -1$: $-x - 1 > 2x$ cho $x < -\frac{1}{3}$, nên mọi $x < -1$ đều là nghiệm. Tập nghiệm là $(-\infty, 1)$.
3. Theo phần 1 của @prop:sgn-sqrt ta cần $2x + 3 \ge 0$, $x > 0$ và $2x + 3 < x^2$. Điều kiện cuối là $(x - 3)(x + 1) > 0$, nên $x < -1$ hoặc $x > 3$. Gộp lại, tập nghiệm là $(3, \infty)$.
:::

::: answer chk:sgn-uses
1. Ta cần $x^2 - 5x + 4 = (x - 1)(x - 4) \ge 0$. Tập xác định tự nhiên là $(-\infty, 1] \cup [4, \infty)$.
2. Ta giải $x^2 - x - 2 = (x - 2)(x + 1) > 0$. Parabol nằm trên đường thẳng trên $(-\infty, -1) \cup (2, \infty)$.
3. Cạnh dọc theo tường dài $30 - 2x$ mét, nên $0 < x < 15$. Ta cần $x(30 - 2x) \ge 100$, tức là $x^2 - 15x + 50 \le 0$, hay $(x - 5)(x - 10) \le 0$. Vậy $x$ từ 5 m đến 10 m.
:::

## Bài tập

::: solution exr:sgn-product-sign
(a) Có ba thừa số âm, nên số đó âm. (b) Lũy thừa $(-1.5)^4$ dương, còn $-2$ và $-7$ âm. Hai thừa số âm cho một số dương. (c) Các thừa số là $-2$, $-5$ và $-3$. Ba thừa số âm cho một số âm.
:::

::: solution exr:sgn-chart-basic
(a) Các nghiệm là $-4$ và 1. Tập nghiệm là $(-\infty, -4) \cup (1, \infty)$.

(b) Các nghiệm là $-3$, 0 và 2, và các dấu từ phải sang trái là $+$, $-$, $+$, $-$. Tập nghiệm là $(-\infty, -3] \cup [0, 2]$.

(c) $(2 - x)(x + 5) = -(x - 2)(x + 5)$, nên bất phương trình là $(x - 2)(x + 5) \le 0$. Tập nghiệm là $[-5, 2]$.
:::

::: solution exr:sgn-poly-factored
(a) $(x + 2)^2 > 0$ với $x \ne -2$, nên ta cần $x - 1 > 0$. Tập nghiệm là $(1, \infty)$. Số $-2$ không phải là nghiệm, vì giá trị tại đó bằng 0.

(b) Với $x \ne 3$ ta cần $x + 1 \le 0$, và tại $x = 3$ giá trị bằng 0. Tập nghiệm là $(-\infty, -1] \cup \{3\}$.

(c) Nghiệm 0 có số mũ 2 và nghiệm 4 có số mũ 3. Dấu là $+$ trên $(4, \infty)$, $-$ trên $(0, 4)$, và $-$ trên $(-\infty, 0)$. Tập nghiệm là $\{0\} \cup [4, \infty)$.
:::

::: solution exr:sgn-quotient-basic
(a) Các nghiệm của tử và mẫu là $-1$ và 3, và thương âm giữa hai số này. Tập nghiệm là $(-1, 3)$.

(b) Các nghiệm của tử và mẫu là $-\frac{1}{2}$ và 2. Thương dương trên $\left(-\infty, -\frac{1}{2}\right)$ và trên $(2, \infty)$, và bằng 0 tại $-\frac{1}{2}$. Tập nghiệm là $\left(-\infty, -\frac{1}{2}\right] \cup (2, \infty)$.
:::

::: solution exr:sgn-abs-basic
(a) $-5 < x - 3 < 5$, nên $-2 < x < 8$. Tập nghiệm là $(-2, 8)$.

(b) $2x + 1 \le -3$ hoặc $2x + 1 \ge 3$, nên $x \le -2$ hoặc $x \ge 1$. Tập nghiệm là $(-\infty, -2] \cup [1, \infty)$.
:::

::: solution exr:sgn-domain-basic
(a) $x^2 - 9 = (x - 3)(x + 3) \ge 0$. Tập xác định tự nhiên là $(-\infty, -3] \cup [3, \infty)$.

(b) Ta cần $x - x^2 > 0$, tức là $x(1 - x) > 0$, hay $x(x - 1) < 0$. Tập xác định tự nhiên là $(0, 1)$.
:::

::: solution exr:sgn-poly-cubic
(a) Giá trị tại 1 bằng 0, và $x^3 - 7x + 6 = (x - 1)(x^2 + x - 6) = (x - 1)(x - 2)(x + 3)$. Các dấu từ phải sang trái là $+$, $-$, $+$, $-$. Tập nghiệm là $(-\infty, -3) \cup (1, 2)$.

(b) Theo Chương 9, $2x^3 + 3x^2 - 8x + 3 = (x + 3)(2x - 1)(x - 1)$, với các nghiệm $-3$, $\frac{1}{2}$, 1 và hệ số cao nhất 2. Tập nghiệm là $\left[-3, \frac{1}{2}\right] \cup [1, \infty)$.
:::

::: solution exr:sgn-poly-quartic
$x^4 - 5x^2 + 4 = (x^2 - 1)(x^2 - 4) = (x + 2)(x + 1)(x - 1)(x - 2)$. Các dấu từ phải sang trái là $+$, $-$, $+$, $-$, $+$. Tập nghiệm là $[-2, -1] \cup [1, 2]$.
:::

::: solution exr:sgn-no-root-factor
(a) $x^3 - 8 = (x - 2)(x^2 + 2x + 4)$, và $x^2 + 2x + 4$ có biệt thức $4 - 16 < 0$. Theo @prop:sgn-no-root ta cần $x - 2 > 0$. Tập nghiệm là $(2, \infty)$.

(b) $x^4 + x^2 - 2 = (x^2 + 2)(x^2 - 1)$, và $x^2 + 2 > 0$. Ta cần $(x - 1)(x + 1) \le 0$. Tập nghiệm là $[-1, 1]$.
:::

::: solution exr:sgn-rational-move
(a) Tập xác định là $x \ne 2$. Ta được $\frac{x + 1}{x - 2} - 3 = \frac{7 - 2x}{x - 2} \le 0$, tức là $\frac{2x - 7}{x - 2} \ge 0$. Tập nghiệm là $(-\infty, 2) \cup \left[\frac{7}{2}, \infty\right)$.

(b) Tập xác định là $x \ne 1$ và $x \ne -2$. Ta được
$$ \frac{1}{x - 1} - \frac{2}{x + 2} = \frac{x + 2 - 2(x - 1)}{(x - 1)(x + 2)} = \frac{4 - x}{(x - 1)(x + 2)} < 0, $$
tức là $\frac{x - 4}{(x - 1)(x + 2)} > 0$. Các nghiệm $-2$, 1 và 4 đôi một khác nhau, và các dấu từ phải sang trái là $+$, $-$, $+$, $-$. Tập nghiệm là $(-2, 1) \cup (4, \infty)$.
:::

::: solution exr:sgn-rational-repeated
Tập xác định là $x \ne 0$ và $x \ne 3$. Với $x \ne 1$ tử số dương, nên thương cùng dấu với $x(x - 3)$. Biểu thức này dương trên $(-\infty, 0)$ và trên $(3, \infty)$. Tại $x = 1$ giá trị bằng 0, nên 1 cũng là một nghiệm. Tập nghiệm là $(-\infty, 0) \cup \{1\} \cup (3, \infty)$. Nghiệm $x = 1$ là nghiệm dễ bị bỏ sót.
:::

::: solution exr:sgn-abs-two
Với $x \ge 1$ tổng bằng $2x + 1$, và $2x + 1 < 5$ cho $x < 2$. Với $-2 \le x < 1$ tổng bằng $(1 - x) + (x + 2) = 3 < 5$, nên mọi $x$ như vậy đều là nghiệm. Với $x < -2$ tổng bằng $-2x - 1$, và $-2x - 1 < 5$ cho $x > -3$. Tập nghiệm là $(-3, 2)$.
:::

::: solution exr:sgn-sqrt-ineq
(a) Ta cần $x + 3 \ge 0$, $x - 3 > 0$ và $x + 3 < (x - 3)^2$. Điều kiện cuối là $x^2 - 7x + 6 > 0$, hay $(x - 1)(x - 6) > 0$. Kết hợp với $x > 3$ ta được $x > 6$. Tập nghiệm là $(6, \infty)$.

(b) Trường hợp $x < 2$: ta cần $4 - x \ge 0$, điều này luôn đúng. Trường hợp $x \ge 2$: ta cần $4 - x > (x - 2)^2$, tức là $x^2 - 3x < 0$, nên $0 < x < 3$. Trường hợp này cho $2 \le x < 3$. Tập nghiệm là $(-\infty, 3)$.
:::

::: solution exr:sgn-graphs-above
Ta giải $x^3 - x^2 - 2x = x(x - 2)(x + 1) > 0$. Các dấu từ phải sang trái là $+$, $-$, $+$, $-$. Đồ thị bậc ba nằm trên trên $(-1, 0) \cup (2, \infty)$, và hai đồ thị gặp nhau tại $x = -1$, 0 và 2.
:::

::: solution exr:sgn-box-design
(a) Đáy hộp có kích thước $24 - 2x$ nhân $9 - 2x$ và chiều cao là $x$. Các cạnh phải dương, nên $0 < x < 4.5$.

(b) $V(x) = 4x^3 - 66x^2 + 216x$, và $2(x - 2)^2(2x - 25) = 2(2x^3 - 33x^2 + 108x - 100) = 4x^3 - 66x^2 + 216x - 200$.

(c) Với $0 < x < 4.5$, nhân tử $2x - 25$ âm và $(x - 2)^2 \ge 0$. Vậy $V(x) \le 200$, và dấu bằng chỉ xảy ra khi $x = 2$. Thể tích lớn nhất là 200 cm³, khi $x = 2$ cm.
:::

::: solution exr:sgn-parameter
(a) Nếu $k^2 - 16 < 0$, thì theo @prop:par-sign giá trị dương với mọi $x$. Nếu $k^2 - 16 \ge 0$, tam thức bậc hai có một nghiệm, và giá trị tại đó bằng 0. Vậy đáp số là $-4 < k < 4$.

(b) Với $k = 0$ giá trị tại $x = 1$ là $4 > 0$. Với $k > 0$ giá trị tại $x = 0$ là $k > 0$. Với $k < 0$ ta cần vô nghiệm, tức là $16 - 4k^2 < 0$, hay $k^2 > 4$. Khi đó theo @prop:par-sign giá trị cùng dấu với $k$, tức là âm. Nếu $-2 \le k < 0$, thì có một nghiệm, với giá trị 0. Vậy đáp số là $k < -2$.
:::

::: solution exr:sgn-means-apply
(a) Đặt $x = \frac{a}{b} > 0$. Khi đó $\frac{a}{b} + \frac{b}{a} = x + \frac{1}{x} \ge 2$ theo @prop:sgn-reciprocal, và dấu bằng chỉ xảy ra khi $x = 1$, tức là $a = b$.

(b) $(x - 2)^2(x + 4) = (x^2 - 4x + 4)(x + 4) = x^3 - 12x + 16$. Với $x > 0$,
$$ x^2 + \frac{16}{x} - 12 = \frac{x^3 - 12x + 16}{x} = \frac{(x - 2)^2(x + 4)}{x} \ge 0, $$
vì cả ba nhân tử $(x - 2)^2$, $x + 4$ và $x$ đều không âm, và $x > 0$. Dấu bằng chỉ xảy ra khi $x = 2$.
:::

::: solution exr:sgn-abs-quadratic
Gợi ý. Nếu $x \le 0$, thì $3x \le 0 \le \lvert x^2 - 4 \rvert$, nên không có nghiệm. Với $x > 0$, @prop:abs-basic cho $-3x < x^2 - 4 < 3x$. Bất đẳng thức bên phải là $(x - 4)(x + 1) < 0$, và bất đẳng thức bên trái là $(x + 4)(x - 1) > 0$. Kết hợp với $x > 0$, tập nghiệm là $(1, 4)$.
:::

::: solution exr:sgn-sum-fractions
Gợi ý. Với mẫu số chung $x(x - 1)(x - 2)$, tổng bằng
$$ \frac{(x - 1)(x - 2) + x(x - 2) + x(x - 1)}{x(x - 1)(x - 2)} = \frac{3x^2 - 6x + 2}{x(x - 1)(x - 2)}. $$
Tử số có các nghiệm $1 \pm \frac{\sqrt{3}}{3}$, xấp xỉ 0.42 và 1.58. Năm nghiệm $0 < 1 - \frac{\sqrt{3}}{3} < 1 < 1 + \frac{\sqrt{3}}{3} < 2$ đôi một khác nhau, và hằng số là 3. Theo @prop:sgn-rational và @cor:sgn-alternate, tập nghiệm là
$$ \left(0, 1 - \tfrac{\sqrt{3}}{3}\right) \cup \left(1, 1 + \tfrac{\sqrt{3}}{3}\right) \cup (2, \infty). $$
:::

::: solution exr:sgn-three-means
Gợi ý. (a) Khai triển cả hai vế; mỗi vế đều bằng $a^3 + b^3 + c^3 - 3abc$.

(b) Với $a, b, c \ge 0$, cả hai nhân tử ở vế phải của (a) đều không âm. Với $a^3 = u$, $b^3 = v$ và $c^3 = w$ ta được $u + v + w \ge 3\sqrt[3]{uvw}$. Dấu bằng chỉ xảy ra khi $u = v = w$.

(c) Với $0 < x < 6$, ba số $4x$, $12 - 2x$ và $12 - 2x$ đều dương và có tổng bằng 24. Theo (b), tích của chúng không vượt quá $8^3 = 512$. Vậy $x(12 - 2x)^2 \le \frac{512}{4} = 128$. Dấu bằng xảy ra khi $4x = 12 - 2x$, tức là $x = 2$.
:::
