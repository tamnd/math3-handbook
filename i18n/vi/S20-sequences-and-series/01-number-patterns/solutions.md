---
title: "Lời giải"
source: content/S20-sequences-and-series/01-number-patterns/solutions.md
source_hash: "5fc2f40c"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:npt-lists
1. $7, 14, 21, 28, 35$, và $a_4 = 28$.
2. Các số nguyên tố là $2, 3, 5, 7, 11, \dots$, nên $a_5 = 11$ và $n = 5$.
3. Không. Chúng có cùng các số, nhưng số hạng đầu của chúng khác nhau, nên chúng là hai dãy số khác nhau.
4. Với chỉ số bắt đầu từ 0, $a_n = 3^n$. Với chỉ số bắt đầu từ 1, $a_n = 3^{n-1}$.
:::

::: answer chk:npt-formulas
1. $2, 7, 12, 17$, và $-1, \frac14, -\frac19, \frac1{16}$.
2. $a_n = 5n + 1$, và $a_n = \frac{1}{2^n}$.
3. $4n - 3 = 200$ cho $n = \frac{203}{4}$, nên 200 không phải là một số hạng. $4n - 3 = 201$ cho $n = 51$, nên $201 = a_{51}$.
4. $a_{n+1} = (n + 1)^2 - (n + 1) = n^2 + n$, và $a_{2n} = 4n^2 - 2n$.
:::

::: answer chk:npt-differences
1. Các hiệu là $5, 7, 9, 11$, và các hiệu bậc hai là $2, 2, 2$.
2. Ở đây $s = 2$. Các số $a_n - n^2$ là $1, 3, 5, 7$, với quy tắc $2n - 1$. Vậy $a_n = n^2 + 2n - 1$.
3. Theo @prop:npt-linear, $a_n = 30 - 4(n - 1) = 34 - 4n$, và $a_{20} = -46$.
4. Theo @prop:npt-quadratic, chúng đều bằng $2 \cdot 5 = 10$.
:::

::: answer chk:npt-many-rules
1. Nhân đôi cho $2, 4, 8$, và cộng 2 cho $2, 4, 6$.
2. $g(n) = 5 + (n - 1)(n - 2)(n - 3)$. Ở đây $t \cdot 3! = 11 - 5$, nên $t = 1$.
3. Một miền với 1 điểm, và hai miền với 2 điểm.
4. Không. Số hạng 31 nằm giữa $2^4 = 16$ và $2^5 = 32$, nên nó không phải là một lũy thừa của 2.
:::

::: answer chk:npt-behaviour
1. $a_{n+1} - a_n = -3 < 0$, nên dãy số giảm.
2. $\frac{a_{n+1}}{a_n} = \frac{3^{n+1}}{n + 2} \cdot \frac{n + 1}{3^n} = \frac{3n + 3}{n + 2} > 1$, vì $3n + 3 > n + 2$.
3. Các số hạng là $-1, 2, -3, 4, \dots$, nên dãy số không tăng cũng không giảm.
4. Ta cần $\frac1n < 0.01$, tức là $n > 100$. Vậy kể từ $n = 101$.
:::

## Bài tập

::: solution exr:npt-first-terms
(a) $2, 5, 8, 11, 14$ (b) $2, 5, 10, 17, 26$ (c) $-1, 2, -3, 4, -5$ (d) $\frac12, \frac13, \frac14, \frac15, \frac16$
:::

::: solution exr:npt-find-formula
(a) $4n$ (b) $13 - 3n$ (c) $\frac{n}{n + 1}$ (d) $(-1)^n$ (e) $n^2 + 1$. Các quy tắc khác cũng có thể khớp với các số hạng này.
:::

::: solution exr:npt-step-formula
$7, 12, 17, 22, 27$. Các hiệu bằng 5, nên $a_n = 7 + 5(n - 1) = 5n + 2$, và $a_{50} = 252$.
:::

::: solution exr:npt-is-term
(a) $4n + 2 = 150$ cho $n = 37$, nên $150 = a_{37}$. Còn $4n + 2 = 152$ cho $n = \frac{150}{4} = 37.5$, không phải là một số nguyên dương, nên 152 không phải là một số hạng.

(b) $n^2 - n - 72 = (n - 9)(n + 8) = 0$ cho $n = 9$, nên $72 = b_9$. Vì $b_9 = 72$, $b_{10} = 90$ và các số hạng tăng dần, 80 không phải là một số hạng.
:::

::: solution exr:npt-table
Các hiệu $1, 3, 5, 7, 9$, các hiệu bậc hai $2, 2, 2, 2$. Các số $a_n - n^2$ là $2, 0, -2, -4, \dots$, với quy tắc $4 - 2n$. Vậy $a_n = n^2 - 2n + 4$.
:::

::: solution exr:npt-dots-line
Các chấm là $(1, 7)$, $(2, 4)$, $(3, 1)$, $(4, -2)$ và $(5, -5)$. Chúng nằm trên đường thẳng $y = 10 - 3x$, có hệ số góc $-3$, chính là hiệu không đổi.
:::

::: solution exr:npt-up-down
(a) Giảm: các hiệu bằng $-2$. (b) Giảm: $(n + 1)^2 > n^2$, nên $\frac{1}{(n+1)^2} < \frac{1}{n^2}$. (c) Không tăng không giảm: $-3, -4, -3, 0$. (d) Tăng: $\frac{n-1}{n} = 1 - \frac1n$, và $\frac1n$ giảm.
:::

::: solution exr:npt-sticks
Các hiệu $6, 9, 12$, các hiệu bậc hai bằng 3. Các số $a_n - \frac32 n^2$ là $\frac32, 3, \frac92, 6$, với quy tắc $\frac32 n$. Vậy $a_n = \frac{3n(n + 1)}{2}$, và tam giác cạnh 10 cần 165 que.
:::

::: solution exr:npt-three
Các hiệu là 5 và 9, và hiệu bậc hai bằng 4, nên $p = 2$. Các số $a_n - 2n^2$ là $0, -1, -2$, với quy tắc $1 - n$. Với hệ phương trình: $p + q + r = 2$, $4p + 2q + r = 7$, $9p + 3q + r = 16$ cho $3p + q = 5$ và $5p + q = 9$, nên $p = 2$, $q = -1$, $r = 1$. Theo cả hai cách, $a_n = 2n^2 - n + 1$ và $a_{10} = 191$.
:::

::: solution exr:npt-cubes
(a) $1, 8, 27, 64, 125, 216$; các hiệu $7, 19, 37, 61, 91$; các hiệu bậc hai $12, 18, 24, 30$; các hiệu bậc ba $6, 6, 6$.

(b) $(n + 1)^3 - n^3 = 3n^2 + 3n + 1$. Theo @prop:npt-quadratic với $p = q = 3$, các hiệu của nó là $6n + 6$. Theo @prop:npt-linear, các số này có hiệu bằng 6.
:::

::: solution exr:npt-pancake
Các hiệu $2, 3, 4$, các hiệu bậc hai bằng 1. Các số $a_n - \frac12 n^2$ là $\frac32, 2, \frac52, 3$, với quy tắc $\frac n2 + 1$. Vậy $a_n = \frac{n^2 + n + 2}{2}$, và 10 nhát cắt cho 56 miếng.
:::

::: solution exr:npt-hundred
Lấy $f(n) = n^2$ với $f(5) = 25$ trong @prop:npt-any-next. Ta cần $t \cdot 24 = 75$, nên $g(n) = n^2 + \frac{25}{8}(n - 1)(n - 2)(n - 3)(n - 4)$.
:::

::: solution exr:npt-big-term
Với 990, biệt thức của $n^2 - 3n - 990 = 0$ là $9 + 3960 = 3969 = 63^2$, nên $n = \frac{3 + 63}{2} = 33$ và $990 = a_{33}$. Với 1000, biệt thức là $4009$, nằm giữa $63^2$ và $64^2$. Vậy $n$ không phải là một số nguyên dương, và 1000 không phải là một số hạng.
:::

::: solution exr:npt-towards-two
(a) $a_{n+1} - a_n = \frac{2n + 3}{n + 4} - \frac{2n + 1}{n + 3} = \frac{(2n + 3)(n + 3) - (2n + 1)(n + 4)}{(n + 3)(n + 4)} = \frac{5}{(n + 3)(n + 4)} > 0$.

(b) $2 - a_n = \frac{2n + 6 - 2n - 1}{n + 3} = \frac{5}{n + 3} > 0$.

(c) Ta cần $\frac{5}{n + 3} < 0.01$, tức là $n + 3 > 500$. Vậy kể từ $n = 498$.
:::

::: solution exr:npt-ratios
(a) Tỉ số là $\frac{n + 1}{3n}$, và $n + 1 < 3n$ với mọi $n \ge 1$. Vậy dãy số giảm ngay từ số hạng đầu tiên.

(b) Tỉ số là $\frac{2}{n + 1}$. Nó bằng 1 khi $n = 1$, nên $a_1 = a_2 = 2$, và nó nhỏ hơn 1 khi $n \ge 2$. Dãy số giảm kể từ số hạng thứ hai.
:::

::: solution exr:npt-no-quadratic
Các hiệu của $2^n$ là $2^{n+1} - 2^n = 2^n$, và do đó các hiệu bậc hai lại là $2^n$: $2, 4, 8, \dots$ Chúng không phải là hằng số. Theo @prop:npt-quadratic, mọi công thức $pn^2 + qn + r$ đều có hiệu bậc hai không đổi $2p$. Vậy không có công thức nào như vậy cho $2^n$.
:::

::: hint exr:npt-third
Gợi ý. Bớt đi $\frac s6 n^3$. Theo @exr:npt-cubes, các hiệu bậc ba của nó bằng $s$, nên phần còn lại có các hiệu bậc ba bằng 0. Khi đó các hiệu bậc hai của phần còn lại không đổi. Dùng @thm:npt-second.
:::

::: hint exr:npt-hexagons
Gợi ý. Hiệu $a_{n+1} - a_n$ là vòng mới, gồm $6n$ chấm. Vậy các hiệu bậc hai đều bằng 6. Dùng @thm:npt-second và các số hạng $a_1 = 1$ và $a_2 = 7$.
:::

::: hint exr:npt-sums
Gợi ý. Các hiệu của $(S_n)$ là $S_{n+1} - S_n = a_{n+1}$. Với $a_n = n$, các tổng bắt đầu bằng $1, 3, 6$.
:::
