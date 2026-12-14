---
title: Exercises
---

::: exercise exr:reals-abs-inequalities {level=1}
Write the set of real $x$ that satisfy each inequality as an interval or a union of intervals.

1. $\lvert x + 1 \rvert < 3$.
2. $\lvert 3x - 2 \rvert \ge 4$.
3. $\lvert x \rvert < \lvert x - 4 \rvert$.
4. $\lvert x - 1 \rvert + \lvert x + 2 \rvert \le 5$.
:::

::: exercise exr:reals-sup-inf-sets {level=1}
Find the supremum and the infimum of each set, if they exist, and say whether they are a maximum or a minimum.

1. $\{ 1/n : n = 1, 2, 3, \dots \}$.
2. $\{ (n - 1)/(n + 1) : n = 1, 2, 3, \dots \}$.
3. $\{ x \in \mathbb{R} : x^2 < 3x \}$.
4. $\{ (-1)^n (1 - 1/n) : n = 1, 2, 3, \dots \}$.
5. $\{ x \in \mathbb{Q} : x^3 < 8 \}$.
:::

::: exercise exr:reals-order-axioms {level=1}
Prove each statement from the axioms of @def:reals-ordered-field and the rules of @prop:reals-order-rules. Name the rule you use at each step.

1. If $0 < x < 1$, then $0 < x^2 < x$.
2. If $x < y$, then $x < (x + y)/2 < y$.
3. If $x \ge 0$, $y \ge 0$ and $x^2 < y^2$, then $x < y$.
:::

::: exercise exr:reals-floor {level=1}
1. Compute $\lfloor 3.99 \rfloor$, $\lfloor -3.01 \rfloor$, $\lfloor 100/7 \rfloor$ and $\lfloor -100/7 \rfloor$.
2. Show that $\lfloor x + n \rfloor = \lfloor x \rfloor + n$ for each real $x$ and each integer $n$.
3. Find real $x$ and $y$ with $\lfloor x + y \rfloor \neq \lfloor x \rfloor + \lfloor y \rfloor$.
:::

::: exercise exr:reals-sup-sum {level=2}
For nonempty sets $A$ and $B$ of real numbers, let $A + B = \{ a + b : a \in A, b \in B \}$. Prove that if $A$ and $B$ are bounded above, then $\sup (A + B) = \sup A + \sup B$.
:::

::: exercise exr:reals-irrationals-dense {level=2}
Prove that the irrational numbers are dense in $\mathbb{R}$: for all real $x < y$ there is an irrational $z$ with $x < z < y$. Use @thm:reals-rationals-dense for the numbers $x/\sqrt{2}$ and $y/\sqrt{2}$.
:::

::: exercise exr:reals-reverse-triangle {level=2}
Prove that $\bigl\lvert \lvert x \rvert - \lvert y \rvert \bigr\rvert \le \lvert x - y \rvert$ for all real $x$ and $y$. Give an example where the inequality is strict, and say in words when it is an equality.
:::

::: exercise exr:reals-sup-scaled {level=2}
Let $A$ be a nonempty bounded set of real numbers and $c$ a real number. Let $cA = \{ ca : a \in A \}$. Prove that $\sup (cA) = c \sup A$ when $c > 0$, and $\sup (cA) = c \inf A$ when $c < 0$.
:::

::: exercise exr:reals-epsilon-room {level=2}
1. Let $x$ and $y$ be real, and suppose that $x \le y + \varepsilon$ for every $\varepsilon > 0$. Prove that $x \le y$.
2. Deduce that if $\lvert x - y \rvert < \varepsilon$ for every $\varepsilon > 0$, then $x = y$.
3. Is the first statement true in $\mathbb{Q}$, with rational $x$, $y$ and $\varepsilon$?
:::

::: exercise exr:reals-complex-not-ordered {level=2}
Prove that the field $\mathbb{C}$ of complex numbers has no order that satisfies the rules O1 to O4. Use part 3 of @prop:reals-order-rules for the number $i$.
:::

::: exercise exr:reals-interval-uncountable {level=2}
Let $a < b$. Prove that the intervals $[a, b]$ and $(a, b)$ are uncountable. Use the map $t \mapsto a + (b - a)t$ and @thm:reals-uncountable.
:::

::: exercise exr:reals-sqrt-digits {level=2 compute=true}
1. Use the Go function `SqrtBisect` of @sec:real-roots, or a program of your own with exact rationals, to compute $\sqrt{2}$ to 30 decimal places. How many steps from $[1, 2]$ do you need, by the bound $(b - a)/2^k$?
2. Change the test $m^2 < x$ to $m^3 < x$ and compute the cube root of 2 to 20 places.
3. Print the number of digits of the denominator of the left end after 10, 50 and 100 steps. How does it grow?
:::

::: exercise exr:reals-bisection-proof {level=3}
Let $x > 0$, and let $[a_k, b_k]$ be the intervals of @alg:reals-bisection-sqrt, started from $a_0 = 0$ and $b_0 = 1 + x$. Let $y$ be the common point that @prop:reals-nested-intervals gives. Prove that $y^2 = x$, without using @thm:reals-nth-root. Bound $b_k^2 - a_k^2$ first.
:::

::: exercise exr:reals-nested-implies-complete {level=3}
Let $F$ be an ordered field with the Archimedean property: for each $x \in F$ some natural number $n$ has $n > x$. Suppose that in $F$ every chain of nested closed bounded intervals has a common point. Prove that $F$ is complete. Start from a nonempty set $A$ bounded above, and bisect an interval $[a, b]$ where $a$ is no upper bound of $A$ and $b$ is one.
:::

::: exercise exr:reals-rational-functions {level=3}
Let $F$ be the field of the fractions $p(t)/q(t)$ of real polynomials, with $q \neq 0$. Call $p/q$ positive when the leading coefficients of $p$ and $q$ have the same sign, and set $f < g$ when $g - f$ is positive.

1. Show that this is well defined: the sign does not change when you replace $p/q$ by $(rp)/(rq)$.
2. Show that the order satisfies O1 to O4.
3. Show that $t > n$ for every natural number $n$, and that $\{1, 2, 3, \dots\}$ has no least upper bound in $F$.
:::

::: exercise exr:reals-diagonal {level=3}
Give a second proof of @thm:reals-uncountable by decimals. From a list $x_1, x_2, \dots$ of numbers in $[0, 1)$, define $y = 0.d_1 d_2 d_3 \dots$ with $d_n = 5$ if the $n$-th decimal of $x_n$ is not 5, and $d_n = 4$ if it is 5. Prove that $y$ is not in the list. Where does the proof use that $y$ has no digit 0 or 9?
:::

::: exercise exr:reals-unique-outline {level=3}
Let $F$ and $G$ be ordered fields and $\phi : F \to G$ a map with $\phi(x + y) = \phi(x) + \phi(y)$, $\phi(xy) = \phi(x)\phi(y)$ and $\phi(1) = 1$.

1. Prove that $\phi(0) = 0$, $\phi(-x) = -\phi(x)$, and $\phi(x^{-1}) = \phi(x)^{-1}$ for $x \neq 0$.
2. Prove that $\phi(m/n) = m/n$ for all integers $m$ and $n \ge 1$, where the left $m/n$ is the element of $F$ and the right one the element of $G$.
3. Suppose that $F = G = \mathbb{R}$. Prove that $\phi$ preserves order, using that $x \ge 0$ exactly when $x$ is a square, and then that $\phi(x) = x$ for all $x$.
:::

::: exercise exr:reals-dedekind {level=4 source=rudin1976}
Carry out the construction of $\mathbb{R}$ by Dedekind cuts of @sec:constructions-of-r. Define the order, the sum and the product of cuts. Prove that the cuts form an ordered field that satisfies the completeness axiom, and that the map $r \mapsto r^*$ respects sums, products and order. Rudin's appendix to his first chapter is a guide [@rudin1976, Chapter 1, appendix].
:::

## Talk about it

- Discuss with a partner why the completeness axiom speaks about sets and not about numbers. Which statement about a single number could replace it, if any?
- Explain to a friend why $0.999\dots = 1$, with nested intervals and no arithmetic of infinite decimals.
- Discuss whether a computer can store a real number. What does `SqrtBisect` store, and what does it give you about $\sqrt{2}$?
- Teach someone the proof that a rational lies between any two reals. Let them draw the grid of step $1/n$ for $x = 0.3$ and $y = 0.35$.
- A small project: read Dedekind's essay on continuity [@dedekind1872]. Near its end he says that before cuts nobody had proved $\sqrt{2} \cdot \sqrt{3} = \sqrt{6}$. Write half a page on what he found missing, and prove the equation with @thm:reals-nth-root.
