---
title: Solutions
---

## Check yourself

::: answer chk:rationals-not-enough
1. $p = (82/29 + 2)/(41/29 + 2) = 140/99 \approx 1.41414$. Since $140^2 = 19600 < 19602 = 2 \cdot 99^2$, the square of $140/99$ is less than 2, so $140/99 \in A$.
2. Yes: $1.415^2 = 2.002225 > 2$, so each $q \in A$ has $q^2 < 2 < 1.415^2$ and $q < 1.415$. The map gives $966/683 \approx 1.41435$, a smaller upper bound. A simpler one is $1.4143$, since $1.4143^2 = 2.00024449$.
3. Yes. The set is $\{ q \in \mathbb{Q} : -2 < q < 2 \}$, and its least upper bound is the rational number 2.
:::

::: answer chk:ordered-field
1. O3: add $x$ to both sides of $0 < 1$.
2. $-1 \le x + 2 \le 1$, that is $-3 \le x \le -1$.
3. For example $x = 5$ and $y = -4$.
:::

::: answer chk:completeness-axiom
1. The set is $\{-1, \tfrac12, -\tfrac13, \tfrac14, \dots\}$. Its supremum is $\tfrac12$ and its infimum is $-1$; both are in the set.
2. It is bounded below, by 0. It is not bounded above, by @thm:reals-archimedean.
3. $\sup A = 1$, so any $a$ with $0.99 < a < 1$ works, as $a = 0.995$.
:::

::: answer chk:archimedean
1. We need $n > 1/0.0007 \approx 1428.6$, so $n = 1429$.
2. $\lfloor -0.5 \rfloor = -1$, $\lfloor 7 \rfloor = 7$, $\lfloor 10/3 \rfloor = 3$.
3. The gap is $0.05$, so the least $n$ with $1/n < 0.05$ is $n = 21$. Then $nx = 4.2$, $m = 5$, and $q = 5/21 \approx 0.238$.
:::

::: answer chk:real-roots
1. The number $t = x/(1+x)$ satisfies $0 < t < 1$, so $t^n \le t$, and $t < x$ because $1 + x > 1$. So $t^n < x$.
2. $m = 1.5$ and $2.25 < 3$, so the interval becomes $[1.5, 2]$. Then $m = 1.75$ and $3.0625 \ge 3$, so it becomes $[1.5, 1.75]$.
3. We need $2^{-k} < 10^{-6}$. Since $2^{20} = 1048576$, $k = 20$ steps suffice.
:::

::: answer chk:nested-intervals
1. $[2.5, 3.5]$ and $(-2, 2)$.
2. The set $\{0\}$: 0 lies in each interval, and the lengths $2/n$ become smaller than any $\varepsilon > 0$.
3. $[0.6, 0.7]$, $[0.66, 0.67]$ and $[0.666, 0.667]$.
:::

::: answer chk:reals-uncountable
1. The thirds of $I_4 = [\tfrac{90}{243}, \tfrac{93}{243}]$ have length $\tfrac{1}{243}$, and $0.38$ lies in the last one, $[\tfrac{92}{243}, \tfrac{93}{243}] \approx [0.3786, 0.3827]$. So $I_5$ is the first third, $[\tfrac{90}{243}, \tfrac{91}{243}]$.
2. The thirds are closed, and two neighbours share an end point, so $x_n$ may be that end point. The first and the last third do not meet, so $x_n$ is not in all three.
3. Yes. List the rationals $q \ge 0$ as $q_1, q_2, \dots$; then $\sqrt{q_1}, -\sqrt{q_1}, \sqrt{q_2}, -\sqrt{q_2}, \dots$ lists all the roots.
:::

::: answer chk:constructions-of-r
1. No. Rule 3 fails: 1 is the largest element of the set.
2. The cut $(r + s)^*$.
3. In the step that $x$ is the supremum of the rationals below it: some rational lies between $x - \varepsilon$ and $x$ for each $\varepsilon > 0$.
:::

## Exercises

::: solution exr:reals-abs-inequalities
1. $-3 < x + 1 < 3$, so $x \in (-4, 2)$.
2. $3x - 2 \ge 4$ or $3x - 2 \le -4$, so $x \ge 2$ or $x \le -\tfrac23$: the set $(-\infty, -\tfrac23] \cup [2, \infty)$.
3. Both sides are at least 0, so square: $x^2 < x^2 - 8x + 16$, that is $x < 2$. The set is $(-\infty, 2)$: the points closer to 0 than to 4.
4. For $x \ge 1$ the sum is $2x + 1 \le 5$, so $x \le 2$. For $-2 \le x < 1$ it is $(1 - x) + (x + 2) = 3 \le 5$, always true. For $x < -2$ it is $-2x - 1 \le 5$, so $x \ge -3$. The set is $[-3, 2]$.
:::

::: solution exr:reals-sup-inf-sets
1. $\sup = 1 = \max$. $\inf = 0$ by @cor:reals-one-over-n, and 0 is not in the set, so there is no minimum.
2. The terms are $1 - 2/(n + 1)$. $\inf = 0 = \min$, at $n = 1$. $\sup = 1$: each term is below 1, and for $b < 1$ some $n$ has $2/(n+1) < 1 - b$. There is no maximum.
3. $x^2 < 3x$ means $x(x - 3) < 0$, that is $0 < x < 3$. So $\sup = 3$ and $\inf = 0$, and neither is in the set.
4. The terms with even $n$ are $1 - 1/n$, with supremum 1, and those with odd $n$ are $-(1 - 1/n)$, with infimum $-1$. So $\sup = 1$ and $\inf = -1$, and neither is attained.
5. $x^3 < 8$ means $x < 2$, since $t \mapsto t^3$ is increasing. So $\sup = 2$, not attained, and the set is not bounded below: it has no infimum.
:::

::: solution exr:reals-order-axioms
1. O4 with $z = x > 0$ applied to $x < 1$ gives $x \cdot x < 1 \cdot x$, so $x^2 < x$. Part 3 of @prop:reals-order-rules gives $x^2 > 0$, since $x \neq 0$.
2. O3 applied to $x < y$ gives $x + x < x + y$ (add $x$) and $x + y < y + y$ (add $y$). Here $2 = 1 + 1 > 0$, so $\tfrac12 > 0$ by part 5. O4 with $z = \tfrac12$ gives $x < (x + y)/2 < y$.
3. Suppose $x \ge y$. If $y = 0$, then $y^2 = 0 \le x^2$. If $y > 0$, then $x > 0$, and O4 gives $x \cdot x \ge y \cdot x$ and $x \cdot y \ge y \cdot y$, so $x^2 \ge y^2$ by O2. Both cases contradict $x^2 < y^2$, so $x < y$ by O1.
:::

::: solution exr:reals-floor
1. $3$, $-4$, $14$ (since $100/7 \approx 14.29$) and $-15$.
2. Let $k = \lfloor x \rfloor$. Then $k \le x < k + 1$, so $k + n \le x + n < k + n + 1$. The integer $k + n$ has the property that defines $\lfloor x + n \rfloor$, so it is $\lfloor x + n \rfloor$.
3. $x = y = 0.5$: $\lfloor x + y \rfloor = 1$ and $\lfloor x \rfloor + \lfloor y \rfloor = 0$.
:::

::: solution exr:reals-sup-sum
Let $s = \sup A$ and $t = \sup B$. Each $a + b$ with $a \in A$, $b \in B$ satisfies $a + b \le s + t$, so $s + t$ is an upper bound of $A + B$. Let $\varepsilon > 0$. By @prop:reals-sup-approx there are $a \in A$ with $a > s - \varepsilon/2$ and $b \in B$ with $b > t - \varepsilon/2$. Then $a + b > s + t - \varepsilon$. By @prop:reals-sup-approx again, $s + t = \sup (A + B)$.
:::

::: solution exr:reals-irrationals-dense
Since $\sqrt{2} > 0$, $x/\sqrt{2} < y/\sqrt{2}$. If $0$ does not lie in $(x/\sqrt{2}, y/\sqrt{2})$, let $q$ be a rational in this interval; otherwise let $q$ be a rational in $(0, y/\sqrt{2})$. In both cases $q \neq 0$ and $x < q\sqrt{2} < y$. The number $z = q\sqrt{2}$ is irrational: if $z = r$ were rational, then $\sqrt{2} = r/q$ would be rational.
:::

::: solution exr:reals-reverse-triangle
By @thm:reals-triangle, $\lvert x \rvert = \lvert (x - y) + y \rvert \le \lvert x - y \rvert + \lvert y \rvert$, so $\lvert x \rvert - \lvert y \rvert \le \lvert x - y \rvert$. Swap $x$ and $y$: $\lvert y \rvert - \lvert x \rvert \le \lvert x - y \rvert$. Part 4 of @prop:reals-abs-rules joins the two inequalities. For $x = 1$, $y = -1$ the left side is 0 and the right side is 2. Equality holds exactly when $x$ and $y$ lie on the same side of 0, that is $xy \ge 0$.
:::

::: solution exr:reals-sup-scaled
Let $c > 0$ and $s = \sup A$. From $a \le s$ follows $ca \le cs$, so $cs$ is an upper bound of $cA$. If $b$ is an upper bound of $cA$, then $b/c$ is an upper bound of $A$, so $s \le b/c$ and $cs \le b$. So $\sup(cA) = cs$.

Let $c < 0$ and $t = \inf A$. From $a \ge t$ follows $ca \le ct$ by part 4 of @prop:reals-order-rules, so $ct$ is an upper bound of $cA$. If $b$ is an upper bound of $cA$, then $ca \le b$ gives $a \ge b/c$ for each $a$, so $b/c$ is a lower bound of $A$ and $b/c \le t$. Multiply by $c < 0$: $b \ge ct$. So $\sup(cA) = ct$.
:::

::: solution exr:reals-epsilon-room
1. Suppose $x > y$ and take $\varepsilon = (x - y)/2 > 0$. Then $x \le y + (x - y)/2$ gives $(x - y)/2 \le 0$, a contradiction. So $x \le y$.
2. From $x - y < \varepsilon$ for all $\varepsilon$, part 1 gives $x \le y$; from $y - x < \varepsilon$ it gives $y \le x$. So $x = y$.
3. Yes. The proof uses only $\varepsilon = (x - y)/2$, which is rational when $x$ and $y$ are.
:::

::: solution exr:reals-complex-not-ordered
Suppose that $\mathbb{C}$ has such an order. Since $i \neq 0$, part 3 of @prop:reals-order-rules gives $i^2 > 0$, that is $-1 > 0$. Part 3 also gives $1 > 0$, and part 2 turns it into $-1 < 0$. O1 does not allow both $-1 > 0$ and $-1 < 0$.
:::

::: solution exr:reals-interval-uncountable
The map $f(t) = a + (b - a)t$ is a bijection from $[0, 1]$ onto $[a, b]$, with inverse $x \mapsto (x - a)/(b - a)$. If $x_1, x_2, \dots$ listed $[a, b]$, then $f^{-1}(x_1), f^{-1}(x_2), \dots$ would list $[0, 1]$, which @thm:reals-uncountable forbids. If $y_1, y_2, \dots$ listed $(a, b)$, then $a, b, y_1, y_2, \dots$ would list $[a, b]$. So both intervals are uncountable.
:::

::: solution exr:reals-sqrt-digits
1. To be sure of 30 places we want an interval shorter than $10^{-32}$. Since $2^{-107} \approx 6.2 \cdot 10^{-33}$, 107 steps suffice. The result is $\sqrt{2} = 1.414213562373095048801688724210$, rounded at the 30th place. The test `TestSqrtDigits` of the examples checks this value.
2. The cube root of 2 is $1.25992104989487316477$, rounded at the 20th place. The interval $[1, 2]$ works as a start, since $1 < 2 \le 8$.
3. After 10, 50 and 100 steps the left end has a denominator of 3, 16 and 30 digits: $2^7$, $2^{50}$ and $2^{99}$. The number of digits grows in proportion to the steps, by about $\log_{10} 2 \approx 0.3$ for each step.
:::

::: hint exr:reals-bisection-proof
The steps keep $a_k^2 < x \le b_k^2$, and $a_k \le y \le b_k$ gives $a_k^2 \le y^2 \le b_k^2$. So both $x$ and $y^2$ lie in $[a_k^2, b_k^2]$, and $\lvert y^2 - x \rvert \le b_k^2 - a_k^2 = (b_k - a_k)(b_k + a_k) \le 2(1 + x)^2 / 2^k$. Finish with @exr:reals-epsilon-room.
:::

::: hint exr:reals-nested-implies-complete
Keep the rule "$a_k$ is no upper bound of $A$, and $b_k$ is one" while you bisect. The Archimedean property makes $(b - a)/2^k$ smaller than any $\varepsilon > 0$, so the intervals meet in one point $s$. If some $a \in A$ had $a > s$, a short interval $[a_k, b_k]$ around $s$ would give $b_k < a$. If an upper bound $b$ were smaller than $s$, then $a_k > b$ for large $k$, and $a_k$ would be an upper bound.
:::

::: hint exr:reals-rational-functions
For part 1, the leading coefficient of $rp$ is the product of those of $r$ and $p$. For part 2, the positive elements are closed under sums and products, and for each $f \neq 0$ exactly one of $f$, $-f$ is positive; O1 to O4 follow from these two facts. For part 3, $t - n$ has the leading coefficient 1. If $g$ were a least upper bound of $\mathbb{N}$, then $g - 1$ would be an upper bound as well.
:::

::: hint exr:reals-diagonal
The digits of $y$ are 4 and 5, so the cut-off rule of @sec:nested-intervals gives exactly these digits for $y$. The cut-off rule gives one expansion for each number. If $y = x_n$, the two expansions would be equal, but they differ at place $n$. Without the condition, $y = 0.1999\dots$ and $x_n = 0.2000\dots$ could be one number with two different lists of digits.
:::

::: hint exr:reals-unique-outline
For part 1, use $\phi(0) = \phi(0 + 0)$ and $\phi(x) + \phi(-x) = \phi(0)$. For part 2, first $\phi(n) = n$ for $n \in \mathbb{N}$ by induction, then $n \phi(m/n) = \phi(m)$. For part 3, if $x \ge 0$ then $x = (\sqrt{x})^2$ and $\phi(x) = \phi(\sqrt{x})^2 \ge 0$. If $\phi(x) < x$ for some $x$, pick a rational $q$ with $\phi(x) < q < x$ and apply $\phi$ to $q < x$.
:::

::: hint exr:reals-dedekind
Define $\alpha < \beta$ as $\alpha \subsetneq \beta$, and check O1 first: of two cuts, one contains the other. The negative of $\alpha$ is the set of $p$ such that some rational $r > 0$ has $-p - r \notin \alpha$. Define the product of positive cuts first, as in @sec:constructions-of-r, and extend it by signs. The completeness proof is the union of cuts.
:::
