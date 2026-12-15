---
title: Solutions
---

## Check yourself

::: answer chk:dom-machine
1. $f(x) = 3(x - 4)$. Then $f(0) = -12$ and $f(-1) = -15$. From $3(x - 4) = 0$ we get $x = 4$.
2. Only (a) is a function. In (b) two arrows leave 1. In (c) no arrow leaves 2.
3. From $5 - 2x = 11$ we get $x = -3$. For any $y$, the input $x = \frac{5 - y}{2}$ gives $f(x) = y$. This is @prop:dom-linear-range with $m = -2$.
4. Yes. $(x - 1)(x + 1) + 1 = x^2 - 1 + 1 = x^2$ for every $x$, and the domains and the codomains are the same.
:::

::: answer chk:dom-notation
1. $g(2) = -1$, $g(-2) = -1$, $g(0.5) = 2.75$, and $g(a - 1) = 3 - (a^2 - 2a + 1) = -a^2 + 2a + 2$.
2. $f(1 + 4) = f(5) = 15$, but $f(1) + f(4) = 7 + 13 = 20$. The rule $2x + 5$ has $c = 5 \ne 0$, so by @prop:dom-additive the difference is $-c = -5$ for every pair.
3. $\frac{3(x + h)^2 - 3x^2}{h} = \frac{6xh + 3h^2}{h} = 6x + 3h$.
4. $3 - x^2 = -6$ gives $x^2 = 9$, so $x = 3$ or $x = -3$. The equation $3 - x^2 = 4$ gives $x^2 = -1$, which has no real solution, so no input gives 4.
:::

::: answer chk:dom-graph
1. $f(1) = -1$, $f(-2) = 5$, $f(0) = -3$ and $f(-1) = -1$. So $(1, -1)$, $(-2, 5)$ and $(-1, -1)$ lie on the graph, and $(0, 3)$ does not.
2. The line $x = 2$ is not a graph: the vertical line $x = 2$ meets it in infinitely many points. The line $y = 2$ is the graph of the function with the value 2 at every $x$.
3. No: the line $x = 3$ meets $y^2 = x + 1$ at $(3, 2)$ and $(3, -2)$. The lower half passes the test. It is the graph of $x \mapsto -\sqrt{x + 1}$ with the domain $[-1, \infty)$.
4. One solution. The horizontal line $y = 5$ meets the graph only once, between $x = 3$ and $x = 4$, because $f(3) = 0$ and $f(4) = 7.5$.
:::

::: answer chk:dom-domain
1. (a) $(-2, 5]$ (b) $[0, \infty)$ (c) $(-\infty, -1)$.
2. (a) $2x + 1 \ne 0$: $\left(-\infty, -\frac12\right) \cup \left(-\frac12, \infty\right)$. (b) $2x - 6 \ge 0$: $[3, \infty)$. (c) $4 - x > 0$: $(-\infty, 4)$.
3. $x^2 - 9 = (x + 3)(x - 3) \ge 0$. By @prop:dom-two-factors, the natural domain is $(-\infty, -3] \cup [3, \infty)$.
4. The length is $12 - w$, so $A(w) = w(12 - w)$. Both sides must be positive, so the domain is $(0, 12)$.
:::

::: answer chk:dom-range
1. For $-1 \le x \le 2$ we get $-6 \le -3x \le 3$, so $-1 \le 5 - 3x \le 8$. For $-1 \le y \le 8$ the input $x = \frac{5 - y}{3}$ lies in $[-1, 2]$. The range is $[-1, 8]$.
2. By @prop:dom-quadratic-range the range of $-2(x + 1)^2 + 7$ is $(-\infty, 7]$. Also $x^2 + 6x = (x + 3)^2 - 9$, with the range $[-9, \infty)$.
3. For $-1 \le x \le 3$ we get $0 \le x^2 \le 9$. For $0 \le y \le 9$ the input $\sqrt{y}$ lies in $[0, 3]$. The range is $[0, 9]$.
4. Solve $\frac{2x}{x + 3} = y$: $2x = yx + 3y$, so $x(2 - y) = 3y$. For $y = 2$ this reads $0 = 6$, with no solution. For $y \ne 2$, $x = \frac{3y}{2 - y}$, and $x = -3$ would give $3y = 3y - 6$, which is false. The range is $(-\infty, 2) \cup (2, \infty)$.
:::

## Exercises

::: solution exr:dom-which
(a) A function: $1 \to 2$, $2 \to 4$, $3 \to 6$. The range is $\{2, 4, 6\}$.

(b) Not a function: the input 4 goes to 2 and to $-2$, and 1 goes to 1 and to $-1$.

(c) A function: each day has exactly one highest temperature. The range is the set of the seven temperatures (fewer if two days have the same one).

(d) Not a function from $A$: the element 3 has no output.
:::

::: solution exr:dom-values
$f(0) = 1$, $f(-2) = 4 + 6 + 1 = 11$, $f\left(\frac12\right) = \frac14 - \frac32 + 1 = -\frac14$, $f(-a) = a^2 + 3a + 1$, and $f(a + 1) = a^2 + 2a + 1 - 3a - 3 + 1 = a^2 - a - 1$.
:::

::: solution exr:dom-on-graph
Put each $x$ into $x^3 - 2x$: $8 - 4 = 4$, $-1 + 2 = 1$, $0$, $-8 + 4 = -4$, $\frac18 - 1 = -\frac78$. So $(2, 4)$, $(-2, -4)$ and $\left(\frac12, -\frac78\right)$ lie on the graph, and $(-1, -1)$ and $(0, -2)$ do not.
:::

::: solution exr:dom-intervals
(a) $[-3, 2)$; $(-1, \infty)$; $(-\infty, 4]$; $(0, 1)$. (b) $-5 \le x \le 0$; $x > 2$; $x \le -1$; $-4 < x \le 4$.
:::

::: solution exr:dom-natural-basic
(a) $x \ne -3$: $(-\infty, -3) \cup (-3, \infty)$. (b) $4 - 2x \ge 0$, so $x \le 2$: $(-\infty, 2]$. (c) $x - 1 > 0$: $(1, \infty)$. (d) $x \ge 0$ and $x \ne 0$: $(0, \infty)$. (e) $x^2 + 4 \ge 4 > 0$, so there is no condition: $\mathbb{R}$.
:::

::: solution exr:dom-vlt
(a) A graph. (b) Not a graph: the line $x = -2$ itself meets it in infinitely many points. (c) Not a graph: $x = 0$ meets it at $(0, 1)$ and $(0, -1)$. (d) A graph. (e) Not a graph: $x = 0$ meets it at $(0, 1)$ and $(0, -1)$.
:::

::: solution exr:dom-substitute
$f(x + 1) = 2(x + 1)^2 - (x + 1) = 2x^2 + 3x + 1$. $f(2x) = 8x^2 - 2x$. $f(x - 1) = 2x^2 - 5x + 3$, so $f(x + 1) - f(x - 1) = 8x - 2$. Finally $2f(x) = 4x^2 - 2x$, and $8x^2 - 2x = 4x^2 - 2x$ holds only for $4x^2 = 0$, that is, for $x = 0$.
:::

::: solution exr:dom-sum-rule
(a) $f(a + b) = a^2 + 2ab + b^2 + 1$ and $f(a) + f(b) = a^2 + b^2 + 2$. They are equal exactly when $2ab + 1 = 2$, that is, $2ab = 1$.

(b) $a = 1$, $b = \frac12$: $f\left(\frac32\right) = \frac{13}{4}$ and $f(1) + f\left(\frac12\right) = 2 + \frac54 = \frac{13}{4}$. Without it: $a = b = 1$, with $f(2) = 5$ and $f(1) + f(1) = 4$.
:::

::: solution exr:dom-difference
(a) $\frac{2xh + h^2 - 3h}{h} = 2x + h - 3$. (b) $\frac{5h}{h} = 5$, the slope of the line. (c) $\frac{1}{h}\left(\frac{1}{x + h} - \frac{1}{x}\right) = \frac{1}{h} \cdot \frac{x - (x + h)}{x(x + h)} = -\frac{1}{x(x + h)}$.
:::

::: solution exr:dom-natural-quadratic
(a) $(x - 2)(x - 3) \ge 0$: $(-\infty, 2] \cup [3, \infty)$, by @prop:dom-two-factors. (b) $x^2 - x - 6 = (x - 3)(x + 2) \ne 0$: all real numbers except $-2$ and $3$, that is, $(-\infty, -2) \cup (-2, 3) \cup (3, \infty)$. (c) $x \ge -2$ and $x \ne 1$: $[-2, 1) \cup (1, \infty)$. (d) $9 - x^2 > 0$, that is, $(x + 3)(x - 3) < 0$: $(-3, 3)$.
:::

::: solution exr:dom-range-linear
(a) For $-1 \le x \le 2$: $-3 \le 3x \le 6$, so $-5 \le 3x - 2 \le 4$. For $-5 \le y \le 4$, the input $x = \frac{y + 2}{3}$ lies in $[-1, 2]$. The range is $[-5, 4]$.

(b) For $0 < x \le 5$: $-5 \le -x < 0$, so $-1 \le 4 - x < 4$. For $-1 \le y < 4$, the input $x = 4 - y$ lies in $(0, 5]$. The range is $[-1, 4)$. The value 4 is missing, because the input 0 is missing.

(c) Every value is 7, so the range is the set $\{7\}$ with one element.
:::

::: solution exr:dom-range-quadratic
(a) $(x - 3)^2 + 1$: $[1, \infty)$. (b) $-(x - 1)^2 + 4$: $(-\infty, 4]$. (c) On $[0, 4]$: $-3 \le x - 3 \le 1$, so $0 \le (x - 3)^2 \le 9$ and the values lie in $[1, 10]$; for $1 \le y \le 10$ the input $3 - \sqrt{y - 1}$ lies in $[0, 3]$. The range is $[1, 10]$. (d) On $[4, 6]$: $1 \le x - 3 \le 3$, so the values lie in $[2, 10]$; for $2 \le y \le 10$ the input $3 + \sqrt{y - 1}$ lies in $[4, 6]$. The range is $[2, 10]$.
:::

::: solution exr:dom-equal
(a) Not equal: $\frac{x^2}{x}$ is not defined at 0. (b) Not equal: $f(-1) = 1$ and $g(-1) = -1$. (c) Equal: $x^4 - 1 = (x^2 - 1)(x^2 + 1)$, and $x^2 + 1 \ne 0$, so both have the domain $\mathbb{R}$ and the same values. (d) Equal: $(-1)^{2n} = \left((-1)^2\right)^n = 1$.
:::

::: solution exr:dom-fence
(a) The side along the wall is $60 - 2x$ m, so $A(x) = x(60 - 2x)$. Both sides must be positive: $x > 0$ and $60 - 2x > 0$. The domain is $(0, 30)$.

(b) $A(x) = -2x^2 + 60x = -2(x - 15)^2 + 450$. So $A(x) \le 450$, and $A(x) > 0$ on the domain. For $0 < y \le 450$, the input $x = 15 - \sqrt{\frac{450 - y}{2}}$ satisfies $A(x) = y$. It lies in $(0, 15]$, because $\frac{450 - y}{2} < 225$. The range is $(0, 450]$. The largest area, 450 m$^2$, needs $x = 15$, with 30 m along the wall.
:::

::: hint exr:dom-range-fraction
(a) Solve $\frac{2x - 1}{x + 1} = y$: $x(2 - y) = y + 1$. The value 2 is missing, and $x = \frac{y + 1}{2 - y}$ is never $-1$. The range is $(-\infty, 2) \cup (2, \infty)$. (b) $x^2 + 1 \ge 1$ gives $0 < f(x) \le 1$. For $0 < y \le 1$, use $x = \sqrt{\frac1y - 1}$. The range is $(0, 1]$.
:::

::: hint exr:dom-range-disc
The equation $x + \frac1x = y$ becomes $x^2 - yx + 1 = 0$. Its root is never 0, because the constant term is 1. The discriminant $y^2 - 4 = (y + 2)(y - 2)$ must be at least 0. The value 2 occurs only at $x = 1$, and $-2$ only at $x = -1$.
:::

::: hint exr:dom-count
(a) There are $2 \cdot 2 \cdot 2 = 8$ triples, from $(0, 0, 0)$ to $(1, 1, 1)$. (b) All except $(0, 0, 0)$ and $(1, 1, 1)$: 6. (c) Each of the $m$ inputs has $n$ choices for its output, and the choices are free.
:::

::: hint exr:dom-equation
(a) $f(-x) + 2f(x) = -3x$. (b) Write $u = f(x)$ and $v = f(-x)$: $u + 2v = 3x$ and $2u + v = -3x$. Then $u = -3x$, so $f(x) = -3x$. Check: $-3x + 2 \cdot 3x = 3x$.
:::

::: hint exr:dom-count-solutions
The solutions of $x^2 = c$ are $\pm\sqrt{c}$ for $c \ge 0$, and only those in $[-1, 2]$ count. No solution for $c < 0$ and for $c > 4$. One solution for $c = 0$ and for $1 < c \le 4$. Two solutions for $0 < c \le 1$.
:::

::: hint exr:dom-dirichlet
(a) $0$, $1$, $0$, $1$. Every real number is either rational or irrational, and not both, so each input has exactly one output. The range is $\{0, 1\}$. (b) If $x$ is rational, so is $x + r$. If $x$ is irrational, so is $x + r$, by the given fact. (c) $D(x)$ is 0 or 1, and both are rational. (d) Each vertical line meets the graph exactly once. Over any interval, the graph has points at the height 0 and at the height 1 as close together as we like, so no line drawn with a pencil can show it.
:::
