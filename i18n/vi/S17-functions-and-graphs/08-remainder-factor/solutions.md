---
title: "Lời giải"
source: content/S17-functions-and-graphs/08-remainder-factor/solutions.md
source_hash: "e8fd9ca2"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rft-remainder
1. Khi chia cho $x - 2$: $16 - 12 + 5 = 9$. Khi chia cho $x + 2$: giá trị tại $-2$ cũng là $16 - 12 + 5 = 9$, vì chỉ có các lũy thừa chẵn xuất hiện.
2. Giá trị tại $-1$: $1 + 1 + 1 = 3$.
3. Nghiệm của $3x - 2$ là $\frac{2}{3}$, và $3 \cdot \frac{4}{9} - \frac{2}{3} + 2 = \frac{4}{3} - \frac{2}{3} + 2 = \frac{8}{3}$.
4. Giá trị tại 2 là $4 + 2k - 3 = 1 + 2k$. Từ $1 + 2k = 7$ ta được $k = 3$.
:::

::: answer chk:rft-factor
1. Giá trị tại 2 là $8 - 12 + 4 = 0$, nên $x - 2$ là một nhân tử. Giá trị tại $-1$ là $-1 - 3 + 4 = 0$, nên $x + 1$ cũng là một nhân tử. Thật ra $x^3 - 3x^2 + 4 = (x + 1)(x - 2)^2$.
2. Giá trị tại 1 là $1 - 7 + 6 = 0$. Chia cho $x - 1$ bằng sơ đồ Horner cho hàng dưới cùng $1, 1, -6, 0$, nên $x^3 - 7x + 6 = (x - 1)\left(x^2 + x - 6\right) = (x - 1)(x - 2)(x + 3)$.
3. Giá trị tại 1 là $1 + k + k - 6 = 2k - 5$. Nó bằng 0 chỉ khi $k = \frac{5}{2}$.
4. Theo @cor:rft-distinct-roots, $(x - 3)(x + 1) = x^2 - 2x - 3$ là một nhân tử.
:::

::: answer chk:rft-at-most-n
1. Nhiều nhất sáu nghiệm. Chẳng hạn, $x^6 + 1$ không có nghiệm, vì $x^6 + 1 \ge 1$.
2. $x^3 - 4x = x(x - 2)(x + 2)$, với các nghiệm 0, 2 và $-2$. Bậc là 3, nên theo @thm:rft-at-most-n không có thêm nghiệm nào.
3. Nó có bốn nghiệm, nhiều hơn 3. Theo @cor:rft-zero, $p$ là đa thức không.
4. Không. Theo @cor:rft-horizontal, đường thẳng cắt đồ thị của một đa thức bậc ba nhiều nhất ba lần.
:::

::: answer chk:rft-identity
1. So sánh các hệ số của $x^2$: $a = 1$. Tại $x = 2$: $c = 4 - 2 + 1 = 3$. Các hệ số của $x$ cho $-4a + b = -1$, nên $b = 3$.
2. Có: chúng bằng 0 hoặc có bậc nhiều nhất là 4 và bằng nhau tại năm số, nên chúng bằng nhau theo @thm:rft-identity. Bốn số thì không đủ. Chẳng hạn, $x^4$ và $x^4 + x(x - 1)(x - 2)(x - 3)$ bằng nhau tại 0, 1, 2, 3 nhưng khác nhau.
3. Ta cần $3 = A(x + 3) + Bx$. Tại $x = 0$: $A = 1$. Tại $x = -3$: $3 = -3B$, nên $B = -1$.
:::

::: answer chk:rft-interpolate
1. Đường thẳng đi qua hai điểm có hệ số góc $\frac{10 - 4}{3 - 1} = 3$, nên nó là $y = 4 + 3(x - 1) = 3x + 1$.
2. Bắt đầu với 3. Rồi $3 + bx$ với $3 + b = 2$ cho $b = -1$. Rồi $3 - x + c\,x(x - 1)$ với $3 - 2 + 2c = 3$ cho $c = 1$. Đa thức cần tìm là $3 - x + x(x - 1) = x^2 - 2x + 3$.
3. Đa thức $2x - 1$. Nó có bậc 1, không quá 3, và nó nhận đúng các giá trị, nên theo tính duy nhất trong @thm:rft-interpolation nó là đa thức nội suy.
4. Hai điểm có cùng hoành độ và tung độ khác nhau. Một đa thức chỉ có một giá trị tại 2.
:::

## Bài tập

::: solution exr:rft-remainder-basic
(a) $8 - 4 + 5 = 9$. (b) $-1 + 2 + 5 = 6$. (c) $1 + 1 + 1 + 1 + 1 = 5$. (d) Theo @cor:rft-linear, đó là giá trị tại $\frac{1}{2}$: $2 \cdot \frac{1}{8} - \frac{1}{2} + 4 = \frac{1}{4} - \frac{1}{2} + 4 = \frac{15}{4}$.
:::

::: solution exr:rft-factor-check
(a) $p(1) = 1 - 3 + 2 = 0$, $p(-1) = -1 + 3 + 2 = 4$, $p(2) = 8 - 6 + 2 = 4$, $p(-2) = -8 + 6 + 2 = 0$.

(b) Theo định lí về nghiệm và nhân tử, $x - 1$ và $x + 2$ là nhân tử, còn $x + 1$ và $x - 2$ thì không.

(c) Theo @cor:rft-distinct-roots, $(x - 1)(x + 2) = x^2 + x - 2$ là một nhân tử. Phép chia dài cho $x^3 - 3x + 2 = \left(x^2 + x - 2\right)(x - 1)$, nên $p(x) = (x - 1)^2(x + 2)$.
:::

::: solution exr:rft-root-count
(a) Không. Theo @thm:rft-at-most-n, nó có nhiều nhất bốn nghiệm khác nhau.

(b) Chẳng hạn, $x^3 + x = x\left(x^2 + 1\right)$ chỉ có nghiệm 0, và $x^4 - 1 = (x - 1)(x + 1)\left(x^2 + 1\right)$ chỉ có các nghiệm 1 và $-1$.

(c) Nó có ba nghiệm, nhiều hơn 2. Theo @cor:rft-zero, $p$ là đa thức không.
:::

::: solution exr:rft-compare
Khai triển: $a(x - 1)^2 + b(x - 1) + c = a\,x^2 + (b - 2a)\,x + (a - b + c)$. Theo @thm:rft-identity, $a = 3$, $b - 2a = -5$ và $a - b + c = 3$. Vậy $a = 3$, $b = 1$ và $c = 1$. Kiểm tra tại $x = 2$: vế trái là $3 + 1 + 1 = 5$, và vế phải là $12 - 10 + 3 = 5$.
:::

::: solution exr:rft-factor-cubic
Đặt $p(x) = x^3 + 2x^2 - 5x - 6$. Khi đó $p(-1) = -1 + 2 + 5 - 6 = 0$. Chia cho $x + 1$ bằng sơ đồ Horner cho hàng dưới cùng $1, 1, -6, 0$, nên $p(x) = (x + 1)\left(x^2 + x - 6\right) = (x + 1)(x - 2)(x + 3)$.
:::

::: solution exr:rft-interpolate-line
(a) Thêm từng điểm một. Bắt đầu với 0. Rồi $bx$ với $b = 1$. Rồi $x + c\,x(x - 1)$ với $2 + 2c = 4$, nên $c = 1$. Đa thức cần tìm là $x + x(x - 1) = x^2$.

(b) Bắt đầu với 2. Rồi $2 + b(x - 1)$ với $2 + b = 5$, nên $b = 3$. Rồi $2 + 3(x - 1) + c(x - 1)(x - 2)$ với $2 + 6 + 2c = 10$, nên $c = 1$. Đa thức cần tìm là $2 + 3(x - 1) + (x - 1)(x - 2) = x^2 + 1$.
:::

::: solution exr:rft-find-k
(a) Dư là giá trị tại $-2$: $-8 + 4k + 2 + 2 = 4k - 4$. Từ $4k - 4 = 4$ ta được $k = 2$.

(b) Giá trị tại 1 phải bằng 0: $1 + k - 1 + 2 = k + 2 = 0$, nên $k = -2$.
:::

::: solution exr:rft-two-unknowns
Theo định lí về nghiệm và nhân tử, các giá trị tại 1 và $-2$ bằng 0:
$$ 1 + a + b - 6 = 0, \qquad -8 + 4a - 2b - 6 = 0. $$
Vậy $a + b = 5$ và $2a - b = 7$. Cộng lại ta được $3a = 12$, nên $a = 4$ và $b = 1$. Đa thức $x^3 + 4x^2 + x - 6$ có nhân tử $(x - 1)(x + 2) = x^2 + x - 2$, và phép chia dài cho thương $x + 3$. Vậy $x^3 + 4x^2 + x - 6 = (x - 1)(x + 2)(x + 3)$.
:::

::: solution exr:rft-two-remainders
Số chia có bậc 2, nên $p(x) = (x - 1)(x + 2)\,q(x) + cx + d$. Theo định lí Bézout, $p(1) = 2$ và $p(-2) = -1$. Tại 1 và $-2$ tích bằng 0, nên $c + d = 2$ và $-2c + d = -1$. Trừ hai phương trình ta được $3c = 3$, nên $c = 1$ và $d = 1$. Dư là $x + 1$.
:::

::: solution exr:rft-powers
(a) Giá trị tại $-1$ là $-1 + 1 = 0$, nên $x + 1$ là một nhân tử. Chia $1, 0, 0, 0, 0, 1$ cho $x + 1$ bằng sơ đồ Horner cho hàng dưới cùng $1, -1, 1, -1, 1, 0$. Thương là $x^4 - x^3 + x^2 - x + 1$.

(b) Không. Giá trị tại $-1$ là $1 + 1 = 2$, khác 0.

(c) Giá trị của $x^n - 1$ tại 1 bằng 0, nên $x^n - 1 = (x - 1)\,q(x)$. Số chia $x - 1$ là đa thức monic và mọi hệ số đều là số nguyên, nên theo @prop:pdiv-integer thương $q$ có các hệ số nguyên. Tại $x = 8$: $8^n - 1 = 7\,q(8)$, và $q(8)$ là một số nguyên.
:::

::: solution exr:rft-horizontal
(a) $x^3 - 3x = x\left(x^2 - 3\right)$ bằng 0 tại 0, $\sqrt{3}$ và $-\sqrt{3}$. Các điểm đó là $(0, 0)$, $(\sqrt{3}, 0)$ và $(-\sqrt{3}, 0)$.

(b) $(x + 1)^2(x - 2) = \left(x^2 + 2x + 1\right)(x - 2) = x^3 - 3x - 2$. Đường thẳng $y = 2$ cắt đồ thị tại những chỗ mà $x^3 - 3x - 2 = 0$, tức là tại $x = -1$ và $x = 2$. Vậy nó cắt đồ thị hai lần.

(c) Bậc là 3, nên theo @cor:rft-horizontal mỗi đường thẳng nằm ngang cắt đồ thị nhiều nhất ba lần.
:::

::: solution exr:rft-shift-form
Đặt $t = x - 1$, khi đó $x = t + 1$. Ta có
$$ (t + 1)^3 - 2(t + 1) + 1 = t^3 + 3t^2 + 3t + 1 - 2t - 2 + 1 = t^3 + 3t^2 + t. $$
Theo @thm:rft-identity, $a = 1$, $b = 3$, $c = 1$ và $d = 0$. Số $d$ là giá trị tại 1. Vì $d = 0$, định lí về nghiệm và nhân tử nói rằng $x - 1$ là một nhân tử: $x^3 - 2x + 1 = (x - 1)\left((x - 1)^2 + 3(x - 1) + 1\right)$.
:::

::: solution exr:rft-partial
(a) Ta cần $2 = A(x + 1) + B(x - 1)$. Theo @thm:rft-identity, đẳng thức này đúng tại mọi $x$. Tại $x = 1$: $2 = 2A$, nên $A = 1$. Tại $x = -1$: $2 = -2B$, nên $B = -1$.

(b) Theo (a), $\frac{2}{n^2 - 1} = \frac{1}{n - 1} - \frac{1}{n + 1}$. Trong tổng với $n = 2, \ldots, 10$, mỗi $\frac{1}{k}$ với $3 \le k \le 9$ xuất hiện một lần với dấu $+$ và một lần với dấu $-$. Phần còn lại là
$$ 1 + \frac{1}{2} - \frac{1}{10} - \frac{1}{11} = \frac{72}{55}. $$
:::

::: solution exr:rft-sequence
(a) Theo @exr:rft-interpolate-line (b), đa thức cần tìm là $x^2 + 1$.

(b) Có: $4^2 + 1 = 17$ và $5^2 + 1 = 26$.

(c) Chẳng hạn, $x^2 + 1 + (x - 1)(x - 2)(x - 3)(x - 4)(x - 5)$. Tích bằng 0 tại năm vị trí đầu tiên, nên năm số hạng không đổi. Tại 6, giá trị là $37 + 120 = 157$, không phải $37$.
:::

::: solution exr:rft-sum-coefficients
(a) Với $p(x) = a_nx^n + \cdots + a_1x + a_0$ ta được $p(1) = a_n + \cdots + a_1 + a_0$, vì mỗi lũy thừa của 1 đều bằng 1.

(b) Tổng mọi hệ số là $p(1) = 1^{10} = 1$. Tại $-1$, mỗi lũy thừa chẵn giữ nguyên dấu và mỗi lũy thừa lẻ đổi dấu. Vậy $p(1) + p(-1)$ bằng hai lần tổng $E$ các hệ số của các lũy thừa chẵn. Ở đây $p(-1) = 3^{10} = 59049$, nên $E = \frac{1 + 59049}{2} = 29525$.
:::

::: hint exr:rft-three-values
Xét $q(x) = p(x) - x$. Nó có bậc 3, hệ số cao nhất bằng 1 và các nghiệm 1, 2, 3. Theo @cor:rft-distinct-roots, $q(x) = (x - 1)(x - 2)(x - 3)$. Vậy $p(4) = 3 \cdot 2 \cdot 1 + 4 = 10$.
:::

::: solution exr:rft-periodic
Từ $p(x + 1) = p(x)$ ta được $p(1) = p(0)$, $p(2) = p(1) = p(0)$, và bằng quy nạp $p(k) = p(0)$ với mỗi số tự nhiên $k \ge 0$. Đặt $q(x) = p(x) - p(0)$. Khi đó $q$ có các nghiệm $0, 1, 2, \ldots$, vô số nghiệm. Nếu $q$ không phải là đa thức không, thì nó có một bậc $n$ và nhiều nhất $n$ nghiệm, theo @thm:rft-at-most-n. Vậy $q$ là đa thức không, và $p(x) = p(0)$ với mọi $x$.
:::

::: solution exr:rft-big-remainder
Vì $x^2 - 3x + 2 = (x - 1)(x - 2)$, ta viết $x^{100} = (x - 1)(x - 2)\,q(x) + cx + d$. Tại $x = 1$: $c + d = 1$. Tại $x = 2$: $2c + d = 2^{100}$. Vậy $c = 2^{100} - 1$ và $d = 2 - 2^{100}$. Dư là
$$ \left(2^{100} - 1\right)x + 2 - 2^{100}. $$
:::

::: hint exr:rft-no-quadratic
Theo @exr:rft-interpolate-line (a), đa thức duy nhất có bậc nhiều nhất là 2 đi qua ba điểm đầu tiên là $x^2$ (tính duy nhất trong @thm:rft-interpolation). Tại 3 nó cho 9, không phải 10. Để đi qua cả bốn điểm, hãy cộng thêm một bội của $x(x - 1)(x - 2)$: $x^2 + c\,x(x - 1)(x - 2)$ với $9 + 6c = 10$, nên $c = \frac{1}{6}$. Kết quả là $\frac{x^3 + 3x^2 + 2x}{6} = \frac{x(x + 1)(x + 2)}{6}$.
:::

::: solution exr:rft-girard
(a) Đặt $p(x) = x^4 - 4x^3 - 7x^2 + 34x - 24$. Khi đó $p(1) = 1 - 4 - 7 + 34 - 24 = 0$, $p(2) = 16 - 32 - 28 + 68 - 24 = 0$, $p(-3) = 81 + 108 - 63 - 102 - 24 = 0$ và $p(4) = 256 - 256 - 112 + 136 - 24 = 0$. Theo @cor:rft-distinct-roots, $p(x) = (x - 1)(x - 2)(x + 3)(x - 4)\,s(x)$. Cả hai vế đều có bậc 4 và hệ số cao nhất bằng 1, nên $s = 1$. Theo @thm:rft-at-most-n, không có nghiệm nào khác.

(b) Tổng là $1 + 2 - 3 + 4 = 4$. Các tích của hai nghiệm cho $2 - 3 + 4 - 6 + 8 - 12 = -7$. Các tích của ba nghiệm cho $-6 + 8 - 12 - 24 = -34$. Tích của cả bốn nghiệm là $-24$. Đó là 4, $-7$, $-34$ và $-24$. Các hệ số của $x^3$, $x^2$, $x$ và 1 là các số này với các dấu $-, +, -, +$ đứng trước.

(c) Khai triển $(x - a)(x - b)(x - c)(x - d)$. Mỗi hạng tử chọn $x$ hoặc số đối của một nghiệm từ mỗi nhân tử. Các hạng tử chứa $x^3$ chọn một nghiệm, nên hệ số của $x^3$ là $-(a + b + c + d)$. Tương tự, hệ số của $x^2$ là tổng các tích của hai nghiệm. Hệ số của $x$ là số đối của tổng các tích của ba nghiệm, và hạng tử tự do là $abcd$. Đây là quy luật ở (b), và @thm:vieta-formulas của S15 là trường hợp bậc 2 của nó.
:::
