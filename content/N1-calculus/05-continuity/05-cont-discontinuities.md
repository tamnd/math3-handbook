---
title: Kinds of discontinuity
---

A parking garage charges 2 euros for each started hour. A stay of $t$ hours costs $f(t) = 2\lceil t \rceil$ euros for $t > 0$: 2 euros for $t = 1$, but 4 euros for $t = 1.01$. The graph is a staircase, and at each whole hour the price jumps by 2. The function has one-sided limits at $t = 1$, namely 2 from the left and 4 from the right, and they differ. This is the most common way to fail continuity, and it is the first of the three cases of @fig:cont-failures at the start of the chapter.

::: definition def:jump-discontinuity (Jump discontinuity)
Let $f$ be defined on an interval around $a$. If both one-sided limits $f(a^-) = \lim_{x \to a^-} f(x)$ and $f(a^+) = \lim_{x \to a^+} f(x)$ exist and differ, then $f$ has a **jump discontinuity** at $a$, and the number $f(a^+) - f(a^-)$ is the jump of $f$ at $a$.
:::

::: lean def:jump-discontinuity
:::

::: definition def:cont-removable (Removable discontinuity)
If $\lim_{x \to a} f(x) = L$ exists but $f(a) \ne L$, then $f$ has a **removable discontinuity** at $a$.
:::

::: lean def:cont-removable
:::

The name says what we can do: change the one value $f(a)$ to $L$, and the new function is continuous at $a$. In the same way a function that is not defined at $a$, but has a limit there, can be extended to a function continuous at $a$. The function $(x^2 - 1)/(x - 1)$ becomes $x + 1$ with the value 2 at 1. A jump cannot be removed in this way: no value at $a$ is close to both $f(a^-)$ and $f(a^+)$.

Every other discontinuity has at least one one-sided limit that does not exist. Such a discontinuity is sometimes called essential. It happens when the function grows without bound, as $1/x$ near 0 with any value at 0, or when it oscillates, as $\sin(1/x)$ in @fig:cont-failures (c).

::: example ex:cont-classify (Classifying discontinuities)
1. The floor function $\lfloor x \rfloor$, the largest integer $\le x$ (@def:reals-integer-part), is continuous at each $a$ that is not an integer: on the interval $(\lfloor a \rfloor, \lfloor a \rfloor + 1)$ it is constant. At an integer $n$ it has $f(n^-) = n - 1$ and $f(n^+) = n = f(n)$, a jump of 1.
2. Let $f(x) = x^2$ for $x \ne 1$ and $f(1) = 2$. The limit at 1 is 1, and the discontinuity is removable, as in @fig:cont-failures (b).
3. The sign function, $-1$ for $x < 0$, $0$ at 0 and $1$ for $x > 0$, has a jump of 2 at 0. No choice of the value at 0 makes it continuous.
4. Let $f(x) = 1/x$ for $x \ne 0$ and $f(0) = 0$. Then $f(x) \to \infty$ as $x \to 0^+$, so the limit from the right does not exist, and the discontinuity is essential.
:::

For an increasing function only the first kind can happen. An increasing function cannot oscillate, and near $a$ it is bounded by its values at points on each side of $a$. So it has one-sided limits, as a monotone bounded sequence has a limit (@thm:monotone-convergence).

::: proposition prop:cont-monotone-one-sided (One-sided limits of monotone functions)
Let $f$ be increasing on an open interval $I$, which means $f(x) \le f(y)$ whenever $x < y$ in $I$, and let $a \in I$. Then both one-sided limits exist, and
$$ f(a^-) = \sup\{f(x) : x \in I,\ x < a\} \le f(a) \le \inf\{f(x) : x \in I,\ x > a\} = f(a^+) . $$
So $f$ is either continuous at $a$, or has a jump discontinuity at $a$ with the jump $f(a^+) - f(a^-) > 0$.
:::

::: proof
The set $\{f(x) : x < a\}$ is not empty and is bounded above by $f(a)$, so it has a supremum $s \le f(a)$ (@def:reals-supremum). Let $\varepsilon > 0$. Since $s - \varepsilon$ is not an upper bound, there is a $c < a$ in $I$ with $f(c) > s - \varepsilon$. For each $x$ with $c < x < a$, the function is increasing, so $s - \varepsilon < f(c) \le f(x) \le s$. With $\delta = a - c$ this proves $\lim_{x \to a^-} f(x) = s$. The limit from the right is the infimum, by the same argument with the order reversed. If the two one-sided limits are equal, then both equal $f(a)$, which lies between them, and @prop:cont-two-sides gives continuity at $a$. Otherwise there is a jump.
:::

::: lean prop:cont-monotone-one-sided
:::

A decreasing function has the same property, since $-f$ is increasing. An increasing function can still have many jumps: $\lfloor x \rfloor$ has one at each integer, and @exr:cont-jumps-at-rationals builds one with a jump at each rational number. But it cannot have more than countably many.

::: proposition prop:monotone-discontinuities-countable (Monotone functions have countably many discontinuities)
A monotone function on an open interval $I$ has at most countably many points of discontinuity.
:::

::: proof
Let $f$ be increasing; for a decreasing $f$ use $-f$. By @prop:cont-monotone-one-sided each discontinuity $a$ is a jump, so the open interval $J_a = (f(a^-), f(a^+))$ is not empty. By @thm:reals-rationals-dense we can choose a rational number $r(a)$ in $J_a$. For two discontinuities $a < b$, take a point $c$ with $a < c < b$; then
$$ f(a^+) \le f(c) \le f(b^-) , $$
so every point of $J_a$ is less than every point of $J_b$. The intervals are disjoint, and so $r(a) \ne r(b)$. The map $a \mapsto r(a)$ is an injection from the set of discontinuities into $\mathbb{Q}$. The rationals are countable (F1, Chapter 10), and so the set of discontinuities is countable.
:::

::: lean prop:monotone-discontinuities-countable
:::

The proof gives no list of the discontinuities, only an injection into $\mathbb{Q}$. @exr:cont-monotone-jumps gives a second proof that counts the large jumps.

::: pitfall pit:cont-jump-needs-both-limits
A function that is discontinuous at $a$ does not always have a jump there. The word "jump" needs both one-sided limits to exist. The function $\sin(1/x)$, with any value at 0, has no jump at 0, and neither has $1/x$. The proposition on monotone functions is useful exactly because it rules out these cases.
:::

::: check chk:cont-discontinuities
1. Classify the discontinuity at 0 of $f(x) = x/|x|$ with $f(0) = 0$, and of $g(x) = x^2/|x|$ with $g(0) = 1$.
2. For $f(x) = \lfloor 2x \rfloor$, list the discontinuities in $[0, 2]$ and their jumps.
3. Can an increasing function on $(0, 1)$ have a removable discontinuity? Use @prop:cont-monotone-one-sided.
:::
