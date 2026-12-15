---
title: Exercises
---

::: exercise exr:sgn-product-sign {level=1}
Find the sign of each number without a computation.

(a) $(-3)(-4)(-5) \cdot 2$ (b) $\frac{(-1.5)^4 \cdot (-2)}{-7}$ (c) $\frac{(7 - 9)(3 - 8)}{1 - 4}$
:::

::: exercise exr:sgn-chart-basic {level=1}
Make a sign chart, and solve the inequality.

(a) $(x - 1)(x + 4) > 0$ (b) $x(x - 2)(x + 3) \le 0$ (c) $(2 - x)(x + 5) \ge 0$
:::

::: exercise exr:sgn-poly-factored {level=1}
Solve each inequality. Take care with the even powers.

(a) $(x + 2)^2(x - 1) > 0$ (b) $(x - 3)^2(x + 1) \le 0$ (c) $x^2(x - 4)^3 \ge 0$
:::

::: exercise exr:sgn-quotient-basic {level=1}
Solve each inequality.

(a) $\frac{x - 3}{x + 1} < 0$ (b) $\frac{2x + 1}{x - 2} \ge 0$
:::

::: exercise exr:sgn-abs-basic {level=1}
Solve each inequality with @prop:abs-basic.

(a) $\lvert x - 3 \rvert < 5$ (b) $\lvert 2x + 1 \rvert \ge 3$
:::

::: exercise exr:sgn-domain-basic {level=1}
Find the natural domain of each formula.

(a) $\sqrt{x^2 - 9}$ (b) $\frac{1}{\sqrt{x - x^2}}$
:::

::: exercise exr:sgn-poly-cubic {level=2}
Factor the left side, and solve the inequality.

(a) $x^3 - 7x + 6 < 0$ (b) $2x^3 + 3x^2 - 8x + 3 \ge 0$
:::

::: exercise exr:sgn-poly-quartic {level=2}
Solve $x^4 - 5x^2 + 4 \le 0$. Hint: first factor $x^4 - 5x^2 + 4$ as a polynomial in $x^2$.
:::

::: exercise exr:sgn-no-root-factor {level=2}
Solve each inequality. Each left side has a quadratic factor with no root.

(a) $x^3 > 8$ (b) $x^4 + x^2 - 2 \le 0$
:::

::: exercise exr:sgn-rational-move {level=2}
Solve each inequality. Do not multiply by an expression of unknown sign.

(a) $\frac{x + 1}{x - 2} \le 3$ (b) $\frac{1}{x - 1} < \frac{2}{x + 2}$
:::

::: exercise exr:sgn-rational-repeated {level=2}
Solve $\frac{(x - 1)^2}{x(x - 3)} \ge 0$. Which solution is easy to lose?
:::

::: exercise exr:sgn-abs-two {level=2}
Solve $\lvert x - 1 \rvert + \lvert x + 2 \rvert < 5$. Split the line at $-2$ and 1, as in @prop:abs-sum-pieces.
:::

::: exercise exr:sgn-sqrt-ineq {level=2}
Solve each inequality with @prop:sgn-sqrt.

(a) $\sqrt{x + 3} < x - 3$ (b) $\sqrt{4 - x} > x - 2$
:::

::: exercise exr:sgn-graphs-above {level=2}
Where is the graph of $y = x^3$ above the graph of $y = x^2 + 2x$? Where do the two graphs meet?
:::

::: exercise exr:sgn-box-design {level=3}
From a sheet of card 24 cm by 9 cm, we cut a square of side $x$ cm at each corner, and fold up the sides to get an open box.

(a) Show that the volume is $V(x) = x(24 - 2x)(9 - 2x)$ cm³, for $0 < x < 4.5$.

(b) Show that $V(x) - 200 = 2(x - 2)^2(2x - 25)$.

(c) Find the largest volume of the box, and the $x$ that gives it.
:::

::: exercise exr:sgn-parameter {level=3}
(a) For which numbers $k$ is $x^2 + kx + 4 > 0$ for every $x$?

(b) For which numbers $k$ is $kx^2 + 4x + k < 0$ for every $x$?
:::

::: exercise exr:sgn-means-apply {level=3}
(a) Prove that $\frac{a}{b} + \frac{b}{a} \ge 2$ for all positive numbers $a$ and $b$. When is there equality?

(b) Check that $x^3 - 12x + 16 = (x - 2)^2(x + 4)$. Then prove that $x^2 + \frac{16}{x} \ge 12$ for every $x > 0$.
:::

::: exercise exr:sgn-abs-quadratic {level=3}
Solve $\lvert x^2 - 4 \rvert < 3x$. Hint: first explain why every solution is positive.
:::

::: exercise exr:sgn-sum-fractions {level=3}
Solve $\frac{1}{x} + \frac{1}{x - 1} + \frac{1}{x - 2} > 0$.
:::

::: exercise exr:sgn-three-means {level=4 source=rusczyk2008}
This exercise proves an inequality of three means, and uses it for a box.

(a) Check that for all numbers $a$, $b$ and $c$,
$$ a^3 + b^3 + c^3 - 3abc = \frac{1}{2}(a + b + c)\left[(a - b)^2 + (b - c)^2 + (c - a)^2\right]. $$

(b) Deduce that $a^3 + b^3 + c^3 \ge 3abc$ for all $a, b, c \ge 0$. Then put $a = \sqrt[3]{u}$, $b = \sqrt[3]{v}$, $c = \sqrt[3]{w}$, and prove that $\frac{u + v + w}{3} \ge \sqrt[3]{uvw}$ for all $u, v, w \ge 0$.

(c) From a square sheet of card with side 12 cm, we cut a square of side $x$ cm at each corner, and fold an open box. Its volume is $x(12 - 2x)^2$. Write $x(12 - 2x)^2 = \frac{1}{4} \cdot 4x \cdot (12 - 2x) \cdot (12 - 2x)$, and use (b) to prove that the volume is at most 128 cm³. For which $x$ is it equal to 128 cm³?
:::

## Talk about it

1. Your friend says: "To solve $f(x) > 0$, I test one point in each interval." When does this work, and why do we not need the test points when $f$ is a product of linear factors?
2. Why does a sign chart of a quotient never put a zero of the denominator into the solution set, even for $\ge$?
3. Compare the two tools of Section 4, cases and squaring. Which one do you choose for $\lvert x - 1 \rvert < \lvert 2x + 4 \rvert$, and which one for $\lvert x - 1 \rvert < 2x + 4$?
4. In @ex:sgn-box we found the largest volume without a graph. What did the factor $(x - 2)^2$ tell us, and why was its power even?
