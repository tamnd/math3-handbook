---
title: "Lời giải"
source: content/S17-functions-and-graphs/07-dividing-polynomials/solutions.md
source_hash: "1da933ab"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pdiv-long
1. Các bước cho $x$, với dư tạm thời $2x + 10$, rồi cho 2, với dư tạm thời 0. Thương là $x + 2$ và dư là 0.
2. Thương là $x^2 + 3x + 2$ và dư là 5. Kiểm tra: $(x - 1)\left(x^2 + 3x + 2\right) + 5 = x^3 + 2x^2 - x + 3$.
3. Mỗi lũy thừa cần một cột riêng. Nếu không có các số 0, số $-8$ sẽ bị đặt vào một cột sai.
4. Không. Phần $x^2$ có bậc 2, không nhỏ hơn bậc 1 của $x + 1$. Thêm một bước chia nữa cho $x^2 = (x + 1)(x - 1) + 1$, nên $x^3 + 2x^2 = (x + 1)\left(x^2 + x - 1\right) + 1$.
:::

::: answer chk:pdiv-theorem
1. Có: dư 0 là được phép. Thương là $x$ và dư là 0, nên $x^3 + x$ chia hết cho $x^2 + 1$.
2. $\left(x^2 - 1\right)\left(x^2 + 1\right) = x^4 - 1$, nên $x^4 + 3 = \left(x^2 - 1\right)\left(x^2 + 1\right) + 4$. Vậy thương là $x^2 + 1$ và dư là 4.
3. Theo @prop:pdiv-quotient-degree, bậc là $7 - 3 = 4$ và hệ số cao nhất là $\frac{6}{2} = 3$.
4. Có với $x^2 + 1$, vì bậc 1 nhỏ hơn 2. Không với $x - 1$, vì dư của một phép chia cho $x - 1$ bằng 0 hoặc có bậc 0.
:::

::: answer chk:pdiv-synthetic
1. Hàng trên là $1, 4, -3, -10$ và $a = 2$. Hàng dưới là $1$, $4 + 2 = 6$, $-3 + 12 = 9$, $-10 + 18 = 8$. Thương là $x^2 + 6x + 9$ và dư là 8.
2. Số $-5$, vì $x + 5 = x - (-5)$.
3. Hàng trên là $2, 0, -1, 3$ và $a = -1$. Hàng dưới là $2, -2, 1, 2$. Thương là $2x^2 - 2x + 1$ và dư là 2.
4. Chia cho $x - \frac{1}{3}$: hàng dưới là $3$, $5 + 1 = 6$, $-2 + 2 = 0$. Vậy $Q = 3x + 6$ và $r = 0$. Theo @prop:pdiv-linear-divisor, thương của phép chia cho $3x - 1$ là $\frac{1}{3}Q = x + 2$, và dư là 0: $3x^2 + 5x - 2 = (3x - 1)(x + 2)$.
:::

::: answer chk:pdiv-fractions
1. $\frac{3}{x + 1}$ và $\frac{x^2}{x^3 - 1}$ là phân thức thực sự. $\frac{x + 1}{x + 3}$ thì không, vì tử và mẫu có cùng bậc. $\frac{5}{1}$ cũng không phải là phân thức thực sự: cả hai bậc đều bằng 0.
2. $3x + 7 = 3(x + 2) + 1$, nên $\frac{3x + 7}{x + 2} = 3 + \frac{1}{x + 2}$ với $x \ne -2$.
3. $x^3 + x = x\left(x^2 + 1\right) + 0$, nên $\frac{x^3 + x}{x^2 + 1} = x$ với mọi $x$. Phần thực sự bằng 0.
4. $\frac{2n + 3}{n + 1} = 2 + \frac{1}{n + 1}$. Đây là một số nguyên khi và chỉ khi $n + 1$ bằng 1 hoặc $-1$, tức là $n = 0$ hoặc $n = -2$. Các giá trị là 3 và 1.
:::

::: answer chk:pdiv-gcd
1. $x^2 + x - 2 = 1 \cdot \left(x^2 - 1\right) + (x - 1)$, và $x^2 - 1 = (x + 1)(x - 1) + 0$. Vậy ước chung lớn nhất là $x - 1$.
2. Dùng cùng phương pháp: $x^2 - 5x + 6 = 1 \cdot \left(x^2 - 7x + 12\right) + (2x - 6)$, và $x^2 - 7x + 12 = (x - 3)(x - 4)$ chia hết cho $2x - 6 = 2(x - 3)$. Vậy ước chung lớn nhất là $x - 3$, và nghiệm chung duy nhất là 3.
3. Đúng, theo @prop:pdiv-common-roots: một nghiệm chung sẽ phải là nghiệm của ước chung lớn nhất 1, mà 1 không có nghiệm nào.
4. Không. Nó là một ước chung có bậc lớn nhất, nhưng nó không phải là đa thức monic. Ước chung lớn nhất là $x - 1$.
:::

## Bài tập

::: solution exr:pdiv-long-basic
(a) $x^2 + 8x + 15 = (x + 3)(x + 5)$: thương là $x + 5$ và dư là 0.

(b) Các bước cho $x^2$, rồi $-2x$, rồi 3: thương là $x^2 - 2x + 3$ và dư là 1.

(c) Viết $2x^3 + x^2 + 0x - 5$. Các dư tạm thời là $5x^2 + 0x - 5$, rồi $10x - 5$, rồi 15. Thương là $2x^2 + 5x + 10$ và dư là 15.

(d) Viết $x^3 + 0x^2 + 0x + 27$. Thương là $x^2 - 3x + 9$ và dư là 0, nên $x^3 + 27 = (x + 3)\left(x^2 - 3x + 9\right)$.
:::

::: solution exr:pdiv-synthetic-basic
(a) Hàng trên $1, -4, 1, 6$, $a = 2$: hàng dưới $1, -2, -3, 0$. Thương là $x^2 - 2x - 3$ và dư là 0.

(b) Hàng trên $2, 0, -1, 0, 3$, $a = -1$: hàng dưới $2, -2, 1, -1, 4$. Thương là $2x^3 - 2x^2 + x - 1$ và dư là 4.

(c) Hàng trên $1, 0, 0, 0, 0, -1$, $a = 1$: hàng dưới $1, 1, 1, 1, 1, 0$. Thương là $x^4 + x^3 + x^2 + x + 1$ và dư là 0.
:::

::: solution exr:pdiv-check
$(x - 1)\left(3x^2 + x + 2\right) = 3x^3 + x^2 + 2x - 3x^2 - x - 2 = 3x^3 - 2x^2 + x - 2$, và $-2 - 3 = -5$. Thương là $3x^2 + x + 2$ và dư là $-3$. Lý do là sự duy nhất trong @thm:pdiv-division, vì $-3$ có bậc 0, nhỏ hơn 1.
:::

::: solution exr:pdiv-which-remainder
Đa thức chia có bậc 2, nên một dư bằng 0 hoặc có bậc 0 hay 1. Vậy (a), (b) và (d) có thể là dư. (c) và (e) thì không.
:::

::: solution exr:pdiv-proper-form
(a) $x^2 + 3x + 5 = (x + 1)(x + 2) + 3$, nên phân thức bằng $x + 2 + \dfrac{3}{x + 1}$.

(b) Phép chia $2, -1, 0$ cho $x - 3$ theo sơ đồ Horner cho $2, 5, 15$. Vậy phân thức bằng $2x + 5 + \dfrac{15}{x - 3}$.

(c) $x^3 + 2 = \left(x^2 + 1\right)x + (2 - x)$, nên phân thức bằng $x + \dfrac{2 - x}{x^2 + 1}$.
:::

::: solution exr:pdiv-degrees
(a) Theo @prop:pdiv-quotient-degree, thương có bậc $9 - 4 = 5$ và hệ số cao nhất $\frac{6}{3} = 2$.

(b) Dư bằng 0 hoặc có bậc 0, 1, 2 hay 3.

(c) Bậc 9 của $p$ nhỏ hơn 10, nên thương là 0 và dư là $p$.
:::

::: solution exr:pdiv-quadratic-divisor
(a) Viết $x^4 + 2x^3 + 0x^2 - x + 1$. Trước hết là $x^2$: trừ đi $x^4 + x^3 - x^2$ và được $x^3 + x^2 - x + 1$. Sau đó là $x$: trừ đi $x^3 + x^2 - x$ và được 1. Thương là $x^2 + x$ và dư là 1. Kiểm tra: $\left(x^2 + x - 1\right)\left(x^2 + x\right) + 1 = x^4 + 2x^3 - x + 1$.

(b) Trước hết là $2x$: trừ đi $2x^3 + 2x^2 + 2x$ và được $-x^2 - 2x + 3$. Sau đó là $-1$: trừ đi $-x^2 - x - 1$ và được $-x + 4$. Thương là $2x - 1$ và dư là $4 - x$.
:::

::: solution exr:pdiv-linear-divisor
(a) Chia cho $x - \frac{1}{2}$: hàng trên $4, -2, 6, -1$, hàng dưới $4, 0, 6, 2$. Vậy $Q = 4x^2 + 6$ và $r = 2$. Thương của phép chia cho $2x - 1$ là $\frac{1}{2}Q = 2x^2 + 3$, và dư là 2.

(b) Chia cho $x + \frac{1}{2}$, với $a = -\frac{1}{2}$: hàng trên $2, -3, 4$, hàng dưới $2, -4, 6$. Vậy $Q = 2x - 4$ và $r = 6$. Thương của phép chia cho $2x + 1$ là $x - 2$, và dư là 6.
:::

::: solution exr:pdiv-two-ways
Chia theo cột: các dư tạm thời là $2x^2 + 3x + 5$, $x + 5$ và 4. Sơ đồ Horner với $a = -1$: hàng trên $1, 3, 3, 5$, hàng dưới $1, 2, 1, 4$. Khai triển: $(x + 1)^3 = x^3 + 3x^2 + 3x + 1$, nên $x^3 + 3x^2 + 3x + 5 = (x + 1)(x + 1)^2 + 4$. Cả ba cách đều cho thương $x^2 + 2x + 1$ và dư 4. Ở đây khai triển là nhanh nhất, vì đa thức gần với một lập phương.
:::

::: solution exr:pdiv-find-k
(a) Hàng trên $1, k, -4, 12$ và $a = 2$. Hàng dưới là $1$, $k + 2$, $-4 + 2(k + 2) = 2k$, và $12 + 4k$. Dư $12 + 4k$ bằng 0 khi $k = -3$.

(b) Với $k = -3$, hàng dưới là $1, -1, -6, 0$. Vậy $x^3 - 3x^2 - 4x + 12 = (x - 2)\left(x^2 - x - 6\right) = (x - 2)(x - 3)(x + 2)$.
:::

::: solution exr:pdiv-integer-values
$n^2 + 2n + 5 = (n + 1)^2 + 4$, nên với $n \ne -1$ phân thức bằng $n + 1 + \dfrac{4}{n + 1}$. Nó là một số nguyên khi và chỉ khi $n + 1$ là ước của 4, tức là $n + 1 \in \{1, -1, 2, -2, 4, -4\}$. Vậy $n \in \{0, -2, 1, -3, 3, -5\}$. Với $n = -1$, phân thức không có giá trị.
:::

::: solution exr:pdiv-gcd-compute
(a) $x^3 - 1 = x\left(x^2 - 1\right) + (x - 1)$, và $x^2 - 1 = (x + 1)(x - 1) + 0$. Ước chung lớn nhất là $x - 1$.

(b) $x^4 - 1 = (x - 2)\left(x^3 + 2x^2 + 2x + 1\right) + \left(2x^2 + 3x + 1\right)$. Tiếp theo, $x^3 + 2x^2 + 2x + 1 = \left(\frac{1}{2}x + \frac{1}{4}\right)\left(2x^2 + 3x + 1\right) + \frac{3}{4}(x + 1)$. Ta thay $\frac{3}{4}(x + 1)$ bằng $x + 1$. Khi đó $2x^2 + 3x + 1 = (x + 1)(2x + 1) + 0$. Ước chung lớn nhất là $x + 1$.
:::

::: solution exr:pdiv-common-root
Hiệu là $\left(x^3 - 3x + 2\right) - \left(x^3 - x^2 - x + 1\right) = x^2 - 2x + 1$, nên phép chia thứ nhất có thương 1 và dư $x^2 - 2x + 1$. Tiếp theo, $x^3 - x^2 - x + 1 = (x + 1)\left(x^2 - 2x + 1\right) + 0$. Vậy ước chung lớn nhất là $x^2 - 2x + 1 = (x - 1)^2$. Nghiệm duy nhất của nó là 1, nên theo @prop:pdiv-common-roots, nghiệm chung duy nhất là 1.
:::

::: solution exr:pdiv-close-line
(a) Khoảng cách là $\frac{2}{x - 1}$, dương với $x > 1$. Nó nhỏ hơn $0.01$ khi và chỉ khi $x - 1 > 200$, tức là $x > 201$.

(b) $\frac{2x + 3}{x + 1} - 2 = \frac{1}{x + 1}$, dương với $x > -1$. Nó nhỏ hơn $0.001$ khi và chỉ khi $x + 1 > 1000$, tức là $x > 999$.
:::

::: hint exr:pdiv-same-remainder
Viết $p = d\,q_1 + r_1$ và $s = d\,q_2 + r_2$. Khi đó $p - s = d\,(q_1 - q_2) + (r_1 - r_2)$, và $r_1 - r_2$ bằng 0 hoặc có bậc nhỏ hơn bậc của $d$. Theo sự duy nhất trong @thm:pdiv-division, $r_1 - r_2$ là dư của $p - s$. Vậy $p - s$ chia hết cho $d$ khi và chỉ khi $r_1 - r_2 = 0$.
:::

::: solution exr:pdiv-high-power
Với $y = x^2$, đa thức $x^{100} - 1 = y^{50} - 1$ chia hết cho $y - 1 = x^2 - 1$. Vậy $x^{100} = \left(x^2 - 1\right)Q(x) + 1$ với một đa thức $Q$ nào đó. Dư là 1. Khi đó $x^{101} = \left(x^2 - 1\right)x\,Q(x) + x$, nên dư của $x^{101}$ là $x$.
:::

::: solution exr:pdiv-find-ab
Phép chia theo cột $x^4 + 0x^3 + ax^2 + 0x + b$ cho $x^2 + x + 1$ cho các hạng tử $x^2$, $-x$ và $a$ của thương, và các dư tạm thời $-x^3 + (a - 1)x^2 + b$, rồi $ax^2 + x + b$, rồi $(1 - a)x + (b - a)$. Phép chia không còn dư khi và chỉ khi $1 - a = 0$ và $b - a = 0$. Vậy $a = 1$ và $b = 1$.
:::

::: solution exr:pdiv-combination
(a) $x^2 + 1 = (x + 1)(x - 1) + 2$. Vậy $2 = \left(x^2 + 1\right) - (x - 1)(x + 1)$, và
$$ 1 = \tfrac{1}{2}\left(x^2 + 1\right) - \tfrac{1}{2}(x - 1)(x + 1). $$
Vậy $u(x) = \frac{1}{2}$ và $v(x) = -\frac{1}{2}(x - 1)$ thỏa mãn.

(b) Tại một nghiệm chung $a$, vế trái của (a) sẽ bằng $u(a) \cdot 0 + v(a) \cdot 0 = 0$, chứ không phải 1.
:::

::: solution exr:pdiv-proper-bound
(a) $(|x| - 1)^2 \ge 0$ cho $x^2 - 2|x| + 1 \ge 0$, nên $x^2 + 1 \ge 2|x|$. Chia cho $2\left(x^2 + 1\right) > 0$: $\frac{|x|}{x^2 + 1} \le \frac{1}{2}$.

(b) Với $x \ne 0$, $x^2 + 1 > x^2$, nên $\frac{|x|}{x^2 + 1} < \frac{|x|}{x^2} = \frac{1}{|x|}$. Với $|x| > 100$, số này nhỏ hơn $\frac{1}{100}$.
:::

::: solution exr:pdiv-cube-trick
Vì $x^3 - 1 = (x - 1)\left(x^2 + x + 1\right)$ và $y^k - 1$ chia hết cho $y - 1$, mỗi đa thức $x^{3k} - 1$ chia hết cho $x^2 + x + 1$. Bây giờ hãy viết
$$ x^{100} = x\left(x^{99} - 1\right) + x, \quad x^{50} = x^2\left(x^{48} - 1\right) + x^2, \quad x^{10} = x\left(x^9 - 1\right) + x. $$
Vì 99, 48 và 9 là các bội của 3, các biểu thức trong ngoặc chia hết cho $x^2 + x + 1$. Vậy
$$ \begin{aligned} x^{100} + x^{50} + x^{10} + 1 &= (\text{một bội của } x^2 + x + 1) + x + x^2 + x + 1 \\ &= (\text{một bội của } x^2 + x + 1) + \left(x^2 + x + 1\right) + x. \end{aligned} $$
Dư là $x$, vì bậc 1 của nó nhỏ hơn 2.
:::
