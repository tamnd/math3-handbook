---
title: "Lời giải"
source: content/S17-functions-and-graphs/03-symmetry/solutions.md
source_hash: "7fdfae83"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:eo-even
1. $3x^2 - 5$ là chẵn. $x^2 - x$ thì không: $f(1) = 0$ và $f(-1) = 2$. $\frac{2}{x^4 + 1}$ là chẵn. $\sqrt x$ thì không, vì tập xác định $[0, \infty)$ của nó không đối xứng. $\sqrt{9 - x^2}$ có tập xác định đối xứng $[-3, 3]$ và là chẵn.
2. $f(-4) = f(4) = -7$ và $f(1) = f(-1) = 2$.
3. $(-3, 5)$ và $(2, 0)$.
4. Trên $\mathbb{R}$, có: $f(-x) = 6 = f(x)$. Trên $[0, 1]$, không: tập xác định không đối xứng.
:::

::: answer chk:eo-odd
1. $5x^3 - x$ là lẻ. $x^3 + x^2$ không chẵn cũng không lẻ: $f(1) = 2$ và $f(-1) = 0$. $\frac{x}{x^2 - 4}$ là lẻ trên tập xác định đối xứng $x \ne \pm2$. $x^3 - 2$ không lẻ, vì $f(0) = -2 \ne 0$. $\frac1x$ là lẻ.
2. $f(-3) = -4$. Nếu 0 thuộc tập xác định, $f(0) = 0$ theo @prop:eo-odd-zero.
3. $(2, -5)$.
4. $f(-x) = (-x)|-x| = -x|x| = -f(x)$, nên $f$ là lẻ.
:::

::: answer chk:eo-algebra
1. $x^7 - 3x$ là lẻ và $x^4 + x^2 - 1$ là chẵn (@prop:eo-polynomial). $x^5 + 1$ không chẵn cũng không lẻ: $f(0) = 1$, và $f(1) = 2 \ne f(-1) = 0$. $\frac{x^2}{x^4 + 1}$ là chẵn chia chẵn, nên chẵn. $\frac{x^3}{x^2 - 1}$ là lẻ chia chẵn, nên lẻ, trên tập xác định $x \ne \pm1$.
2. $f^2$ là lẻ nhân lẻ, nên chẵn. $g^2$ là chẵn, và $f g^2$ là lẻ nhân chẵn, nên lẻ.
3. Mọi số mũ đều chẵn, nên hàm số là chẵn theo @prop:eo-polynomial, và đồ thị của nó đối xứng qua trục $y$ theo @thm:eo-even-graph.
4. $f(-x) = -x^3 + ax^2 - x$ và $-f(x) = -x^3 - ax^2 - x$. Chúng bằng nhau với mọi $x$ khi và chỉ khi $2ax^2 = 0$ với mọi $x$. Với $x = 1$, điều này cho $a = 0$, và $a = 0$ thỏa mãn. Vậy $a = 0$.
:::

::: answer chk:eo-split
1. $E(x) = 2x^4 - 3$ và $O(x) = -x^3 + 5x$.
2. $(x - 2)^2 = x^2 - 4x + 4$, nên $E(x) = x^2 + 4$ và $O(x) = -4x$.
3. $E(3) = \frac{10 + 4}{2} = 7$, $O(3) = \frac{10 - 4}{2} = 3$, $E(-3) = E(3) = 7$ và $O(-3) = -O(3) = -3$.
4. $O(x) = \frac12\left(\frac{1}{x + 2} - \frac{1}{2 - x}\right) = \frac12 \cdot \frac{(2 - x) - (x + 2)}{4 - x^2} = \frac{-x}{4 - x^2}$.
:::

::: answer chk:eo-centres
1. $f(t - 3) = (t - 3)^2 + 6(t - 3) + 2 = t^2 - 7$, là một hàm số chẵn. Theo @thm:eo-line với $m = -3$, đồ thị đối xứng qua $x = -3$.
2. Ở đây $p = 3$, nên $m = -1$ và $f(-1) = -1 + 3 = 2$. Tâm đối xứng là $(-1, 2)$.
3. Với $m = 1$ và $t = 4$: $f(-3) = f(5) = 7$.
4. $f(1 - t) + f(1 + t) = 4$. Với $t = 3$: $f(-2) + f(4) = 4$, nên $f(-2) = 4$. Với $t = 0$: $2f(1) = 4$, nên $f(1) = 2$.
:::

## Bài tập

::: solution exr:eo-classify
(a) Chẵn: mọi số mũ đều chẵn. (b) Lẻ: mọi số mũ đều lẻ. (c) Không chẵn không lẻ: $f(1) = 2$ và $f(-1) = 0$, nên $f(-1) \ne f(1)$ và $f(-1) \ne -f(1)$. (d) Chẵn. (e) Lẻ, trên tập xác định $x \ne 0$. (f) Không chẵn không lẻ: $f(0) = 1 \ne 0$, nên nó không lẻ, và $f(1) = 2 \ne f(-1) = 0$, nên nó không chẵn.
:::

::: solution exr:eo-values
$f(-2) = 5$, $f(3) = -1$, $g(-2) = -5$, $g(3) = 1$ và $g(0) = 0$.
:::

::: solution exr:eo-complete
Trường hợp chẵn: các đỉnh với $x \le 0$ là $(0, 0)$, $(-1, 2)$ và $(-3, -1)$. Trường hợp lẻ: chúng là $(0, 0)$, $(-1, -2)$ và $(-3, 1)$.
:::

::: solution exr:eo-sets
(a) Đối xứng. (b) Không: nó chứa 2 nhưng không chứa $-2$. (c) Không: nó chứa $-1$ nhưng không chứa 1. (d) Đối xứng. (e) Đối xứng.
:::

::: solution exr:eo-points
(a) $(-1, 4)$, $(3, 2)$ và $(-5, -1)$. (b) $(-1, -4)$, $(3, -2)$ và $(-5, 1)$.
:::

::: solution exr:eo-pair
$f(1) = 1 - 1 - 1 + 2 = 1$ và $f(-1) = -1 - 1 + 1 + 2 = 1$. Nhưng $f(2) = 4$ và $f(-2) = -8 - 4 + 2 + 2 = -8$. Vậy $f$ không chẵn.
:::

::: solution exr:eo-fractions
(a) Tập xác định $x \ne \pm3$ là đối xứng, và $\frac{-x}{(-x)^2 - 9} = -\frac{x}{x^2 - 9}$. Lẻ.

(b) Tập xác định là $\mathbb{R}$, và chỉ có các lũy thừa bậc chẵn. Chẵn.

(c) Tập xác định là mọi $x \ne -1$. Nó chứa 1 nhưng không chứa $-1$, nên nó không đối xứng. Không chẵn không lẻ.

(d) Tập xác định là $\mathbb{R}$. $\frac{-x^3 + x}{x^2 + 4} = -\frac{x^3 - x}{x^2 + 4}$. Lẻ.
:::

::: solution exr:eo-roots
(a) Cả hai cần $4 - x^2 \ge 0$, tức là $-2 \le x \le 2$. Tập xác định $[-2, 2]$ là đối xứng.

(b) $f(-x) = \sqrt{4 - (-x)^2} = \sqrt{4 - x^2} = f(x)$, và $g(-x) = -x\sqrt{4 - x^2} = -g(x)$.

(c) Một điểm $(x, y)$ của đồ thị của $f$ có $y \ge 0$ và $y^2 = 4 - x^2$, nên $x^2 + y^2 = 4$. Khoảng cách từ nó tới gốc tọa độ là 2. Đồ thị là nửa trên của đường tròn có tâm $(0, 0)$ và bán kính 2. Nó đối xứng qua trục $y$, như @thm:eo-even-graph nói.
:::

::: solution exr:eo-split-ex
(a) $E(x) = x^4 - 5$ và $O(x) = -3x^3 + 2x$.

(b) $(x + 3)^2 = x^2 + 6x + 9$, nên $E(x) = x^2 + 9$ và $O(x) = 6x$.

(c) $E(x) = \frac12\left(\frac{1}{3 + x} + \frac{1}{3 - x}\right) = \frac{3}{9 - x^2}$ và $O(x) = \frac12\left(\frac{1}{3 + x} - \frac{1}{3 - x}\right) = \frac{-x}{9 - x^2}$.

(d) $f(-x) = \frac{-x}{-x - 1} = \frac{x}{x + 1}$. Vậy $E(x) = \frac12 \cdot \frac{x(x + 1) + x(x - 1)}{x^2 - 1} = \frac{x^2}{x^2 - 1}$ và $O(x) = \frac12 \cdot \frac{x(x + 1) - x(x - 1)}{x^2 - 1} = \frac{x}{x^2 - 1}$. Kiểm tra: $\frac{x^2 + x}{x^2 - 1} = \frac{x(x + 1)}{(x - 1)(x + 1)} = \frac{x}{x - 1}$.
:::

::: solution exr:eo-axis-find
(a) $f(t + 5) = t^2 - 22$ là chẵn, nên đường thẳng đó là $x = 5$.

(b) $f(t - 2) = 2(t - 2)^2 + 8(t - 2) - 1 = 2t^2 - 9$ là chẵn, nên đường thẳng đó là $x = -2$.

(c) Các nghiệm là 1 và 7, với trung điểm 4. $f(t + 4) = (t + 3)(t - 3) = t^2 - 9$ là chẵn, nên đường thẳng đó là $x = 4$.

(d) $x^4 - 8x^3 + 24x^2 - 32x + 20 = (x - 2)^4 + 4$. Vậy $f(t + 2) = t^4 + 4$ là chẵn, và đường thẳng đó là $x = 2$.
:::

::: solution exr:eo-centre-find
(a) $p = -3$, nên $m = 1$ và $f(1) = 0$. Tâm đối xứng là $(1, 0)$.

(b) $p = 6$, nên $m = -2$ và $f(-2) = -8 + 24 - 18 = -2$. Tâm đối xứng là $(-2, -2)$.

(c) Với $m = -1$ và $c = 2$, hàm số $g(t) = \frac5t$ là lẻ. Tâm đối xứng là $(-1, 2)$.

(d) $2x - 1 = 2(x - 3) + 5$, nên $y = 2 + \frac{5}{x - 3}$. Tâm đối xứng là $(3, 2)$.
:::

::: solution exr:eo-signs
(a) lẻ (b) lẻ (c) chẵn (d) chẵn (e) lẻ, vì $f^3 = f^2 \cdot f$ là chẵn nhân lẻ (f) chẵn (g) lẻ
:::

::: solution exr:eo-extremes
(a) Với $x$ thuộc $[-5, 0]$, $f(x) = f(-x)$ với $-x$ thuộc $[0, 5]$. Vậy trên $[-5, 5]$, $f$ nhận đúng các giá trị như trên $[0, 5]$. Giá trị lớn nhất là 8, đạt tại $x = 3$ và $x = -3$. Giá trị nhỏ nhất là 1, chỉ đạt tại $x = 0$.

(b) Trên $[0, 5]$, các giá trị nằm trong $[-2, 6]$. Với $x$ thuộc $[-5, 0]$, $g(x) = -g(-x)$, nên các giá trị ở đó nằm trong $[-6, 2]$. Giá trị lớn nhất trên $[-5, 5]$ là 6, đạt tại $x = 4$. Giá trị nhỏ nhất là $-6$, đạt tại $x = -4$.
:::

::: solution exr:eo-of-square
(a) Tập xác định $\mathbb{R}$ là đối xứng, và $f(-x) = h\big((-x)^2\big) = h(x^2) = f(x)$.

(b) Dùng $h(u) = \sqrt{u + 1}$ và $h(u) = (u - 3)^3$.

(c) Đặt $f(x) = x^2(x + 2)^2$. Khi đó $f(t - 1) = (t - 1)^2(t + 1)^2 = (t^2 - 1)^2$, là một hàm số chẵn. Theo @thm:eo-line với $m = -1$, đồ thị đối xứng qua $x = -1$.
:::

::: hint exr:eo-compose
(a) $f\big(g(-x)\big) = f\big(g(x)\big)$. (b) $f\big(g(-x)\big) = f\big(-g(x)\big) = -f\big(g(x)\big)$. (c) Chẵn: $f\big(g(-x)\big) = f\big(-g(x)\big) = f\big(g(x)\big)$.
:::

::: hint exr:eo-two-symmetries
(a) Tính đối xứng qua $x = 1$ cho $f(1 + s) = f(1 - s)$. Vậy $f(x + 2) = f\big(1 + (x + 1)\big) = f\big(1 - (x + 1)\big) = f(-x) = f(x)$. (b) Bây giờ $f(1 + s) = -f(1 - s)$, và $f$ là lẻ. Vậy $f(x + 2) = -f(-x) = f(x)$.
:::

::: hint exr:eo-general-cubic
Đặt $F(x) = x^3 + \frac ba x^2 + \frac ca x + \frac da$, để hàm số đã cho là $aF$. Theo @prop:eo-cubic-centre, $F(m - t) + F(m + t) = 2F(m)$ với $m = -\frac{b}{3a}$. Nhân với $a$, và dùng @thm:eo-centre.
:::

::: hint exr:eo-parabola-no-centre
Giả sử $(m, k)$ là một tâm đối xứng. Khi đó $g(t) = f(t + m) - k = at^2 + (2am + b)t + \big(f(m) - k\big)$ là lẻ, nên $g(t) + g(-t) = 2at^2 + 2\big(f(m) - k\big) = 0$ với mọi $t$. Trường hợp $t = 0$ cho $f(m) = k$. Khi đó $t = 1$ cho $2a = 0$, điều này sai.
:::

::: hint exr:eo-poly-converse
Cho $p$ là chẵn. Phần lẻ $\frac{p(x) - p(-x)}{2}$ của nó bằng 0 tại mọi $x$. Hãy tính nó: nó là đa thức gồm các hạng tử của $p$ có số mũ lẻ. Theo sự thật đó, mọi hệ số của chúng bằng 0.
:::

::: hint exr:eo-euler
(a) $f(x) + 2f(-x) = (E + O) + 2(E - O) = 3E - O$. Phần chẵn của $x^2 + x$ là $x^2$ và phần lẻ là $x$. Theo tính duy nhất trong @thm:eo-split, $3E = x^2$ và $-O = x$. Vậy $f(x) = \frac{x^2}{3} - x$. Kiểm tra: $\frac{x^2}{3} - x + 2\left(\frac{x^2}{3} + x\right) = x^2 + x$. (b) Phương trình trở thành $(1 + a)E + (1 - a)O = h_E + h_O$, trong đó $h_E$ và $h_O$ là các phần của $h$. Vậy $E = \frac{h_E}{1 + a}$ và $O = \frac{h_O}{1 - a}$, và cặp này thỏa mãn. (c) Vế trái $2E$ là chẵn. Nếu $h$ chẵn, thì $f = \frac h2 + O$ là một nghiệm với mọi hàm số lẻ $O$, chẳng hạn $x$, $x^3$ hay $5x$.
:::
