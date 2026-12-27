---
title: Functions of one variable
---

A polynomial function of one variable is constant, or it increases and decreases in turn on finitely many intervals. The function $x^2$ on $\mathbb{R}$ needs one cut, at $0$. This section proves that every definable function of one variable in an o-minimal structure behaves in this way. No group operation is needed. In this section and in all later ones $\mathfrak{M}$ is an o-minimal structure, if nothing else is said.

A function $f$ from an interval to $M$ is *strictly increasing* if $x < y$ implies $f(x) < f(y)$, *strictly decreasing* if $x < y$ implies $f(x) > f(y)$, and [[strictly-monotone|strictly monotone]] if it is one of the two.

::: theorem thm:omin-monotonicity (Monotonicity theorem)
Let $f \colon (a, b) \to M$ be definable, with $a < b$ in $M_\infty$. Then there are points $a = a_0 < a_1 < \dots < a_k = b$ such that on each interval $(a_{i-1}, a_i)$ the function $f$ is constant, or strictly monotone and continuous.
:::

This is the **monotonicity theorem**. @fig:omin-monotonicity shows a function with three cuts.

::: figure fig:omin-monotonicity {fig=f8-omin-monotonicity width=0.72}
The graph of a semialgebraic function on $(-3, 3)$ with cuts at $-1$, $1$ and $2$. On the four pieces it is increasing, decreasing, constant and increasing. At $-1$ and $2$ it has jumps. At $1$ it is continuous, but the cut is needed since the behavior changes. The picture leaves out how the cuts were found.
:::

The proof has four steps. The first three find a good interval inside each given interval $I \subseteq (a, b)$. The last one puts the good intervals together. We use twice that the reversed order $(M, >)$ gives an o-minimal structure with the same definable sets.

::: lemma lem:omin-injective (Constant or injective)
Each interval $I \subseteq (a, b)$ contains an interval on which $f$ is constant or injective.
:::

::: proof
If some set $\{x \in I : f(x) = y\}$ is infinite, it contains an interval, and there $f$ is constant. Suppose that all these sets are finite. Then $f(I)$ is infinite and contains an interval $J$. For $y \in J$ let $g(y)$ be the least $x \in I$ with $f(x) = y$. Then $f(g(y)) = y$, so $g$ is injective and $g(J)$ is infinite. It contains an interval, and on $g(J)$ the function $f$ is injective.
:::

::: lemma lem:omin-monotone (Injective functions)
Let $f$ be injective on the interval $I$. Then $f$ is strictly monotone on some interval contained in $I$.
:::

::: proof
Let $x \in I$. By @lem:omin-germs we have $f(y) > f(x)$ for all $y$ near $x$ on the right, or $f(y) < f(x)$ for all these $y$. The same holds on the left. So $I$ is the union of four definable sets, one for each pair of signs, and one of them contains an interval. We replace $I$ by this interval. Now all points of $I$ have the same behavior. We write $I = (a, b)$ again.

*Case 1: smaller on the left, larger on the right.* Let $x \in I$, and let $s$ be the supremum of all $q \in (x, b)$ with $f > f(x)$ on $(x, q)$. Suppose that $s < b$. For $y < s$ near $s$ we have $f(x) < f(y) < f(s)$. For $y > s$ near $s$ we have $f(y) > f(s) > f(x)$. So $f > f(x)$ on some $(x, q)$ with $q > s$, a contradiction. Thus $s = b$, and $f(y) > f(x)$ for all $y > x$ in $I$. So $f$ is strictly increasing on $I$.

*Case 2: larger on the left, smaller on the right.* Reverse the order of the values. By Case 1 the function $f$ is strictly decreasing on $I$.

*Case 3: larger on both sides.* So $f$ has a strict local minimum at each point of $I$. We show that this is impossible.

Let $B$ be the set of all $x \in I$ with $f(y) > f(x)$ for all $y \in (x, b)$. If $B$ contains an interval $(c, b)$, then $f$ is strictly increasing on it, and its points have smaller values on the left, a contradiction. So $B$ misses some $(c, b)$. We replace $I$ by it, and now $B = \emptyset$.

Let $x \in I$. We claim that $f(y) < f(x)$ for all $y$ near $b$. Otherwise $f(y) > f(x)$ for all $y$ near $b$. Let $d \geq x$ be the least element with $f > f(x)$ on $(d, b)$. If $d = x$, then $x \in B$. If $d > x$ and $f(d) < f(x)$, then $d \in B$. If $d > x$ and $f(d) > f(x)$, then $f > f(d) > f(x)$ near $d$ on the left, and $d$ is not the least such element. All cases are impossible, so the claim holds.

Now let $\beta(x) \geq x$ be the least element with $f < f(x)$ on $(\beta(x), b)$. Since $f > f(x)$ near $x$ on the right, $\beta(x) > x$. If $f(\beta(x)) > f(x)$, then also $f > f(x)$ near $\beta(x)$ on the right, which is false. So $f(\beta(x)) < f(x)$. By the choice of $\beta(x)$ it is false that $f < f(x)$ near $\beta(x)$ on the left, so $f > f(x)$ there. Hence $v = \beta(x)$ has this property:

$$ \text{there are } c < v < d \text{ in } I \text{ with } f(y) > f(z) \text{ for all } y \in (c, v) \text{ and all } z \in (v, d) . \qquad (1) $$

The set of all $v \in I$ with (1) is definable, and it has elements above each $x \in I$. So it contains an interval $(c, b)$. We replace $I$ by it. Then all points of $I$ have property (1) and are strict local minima.

The property of being a strict local minimum does not change if we reverse the order of $I$. So the argument up to here, for the reversed order, gives an interval $I' \subseteq I$ such that each $v \in I'$ has the mirror property: there are $c < v < d$ with $f(z) > f(y)$ for all $z \in (v, d)$ and $y \in (c, v)$. This contradicts (1).

*Case 4: smaller on both sides.* Reverse the order of the values and use Case 3.
:::

::: proof (Proof of @thm:omin-monotonicity)
By the two lemmas each interval $I \subseteq (a, b)$ contains an interval $I'$ on which $f$ is constant or strictly monotone. Suppose that it is strictly increasing on $I'$. The set $f(I')$ is infinite, so it contains an interval, and we take $u < v$ in $I'$ such that $(f(u), f(v)) \subseteq f(I')$. Then $f$ is an increasing bijection from $(u, v)$ to $(f(u), f(v))$. The topology comes from the order, so $f$ is continuous on $(u, v)$. The decreasing case is the same.

Call $x \in (a, b)$ *good* if there is an interval around $x$ on which $f$ is constant, or strictly increasing and continuous, or strictly decreasing and continuous. The set of the good points is definable, because these conditions can be written with quantifiers over $M$. We have seen that its complement contains no interval. So only finitely many points are not good. They are the cuts $a_1 < \dots < a_{k-1}$.

Let $J = (a_{i-1}, a_i)$. The three types of good points give three definable open subsets of $J$. They are disjoint, and $J$ is their union. Since $J$ is definably connected, all points of $J$ have the same type. If $f$ is locally constant on $J$, then for $x \in J$ the set $\{y \in J : f(y) = f(x)\}$ is open and closed in $J$, so it is $J$. If $f$ is strictly increasing near each point, Case 1 of @lem:omin-monotone shows that it is strictly increasing on $J$. The decreasing case is the same. A function that is continuous near each point is continuous.
:::

::: corollary cor:omin-limits (Limits at the ends)
Let $f \colon (a, b) \to M$ be definable. Then the limits of $f(x)$ for $x \to a$ and for $x \to b$ exist in $M_\infty$.
:::

::: proof
On some interval $(c, b)$ the function is constant or strictly monotone. Suppose that it is strictly increasing. If its values have an upper bound, let $s$ be their supremum (@prop:omin-supremum), and otherwise let $s = \infty$. For each $u < s$ some value $f(x)$ is above $u$, and then $u < f(y) \leq s$ for all $y \in (x, b)$. So $f(y) \to s$. The other cases are the same.
:::

::: remark rem:omin-continuous-curve (Curves become continuous)
Let $\gamma \colon (0, \infty) \to M^n$ be a definable map, for example the one of @cor:omin-curve-selection. Use the theorem for each of the $n$ coordinates. There is $\varepsilon > 0$ such that $\gamma$ is continuous on $(0, \varepsilon)$, and each coordinate is constant or strictly monotone there. So in an o-minimal expansion of an ordered group each point in the closure of a definable set $X$ is the limit of a continuous definable curve in $X$.
:::

::: example ex:omin-dirichlet (What the theorem forbids)
The function on $\mathbb{R}$ with the value $1$ at rational numbers and $0$ at irrational numbers is not definable in an o-minimal structure, since the set of its zeros contains no interval and is infinite. The same holds for a strictly increasing function with infinitely many jumps: at a jump it is not continuous.
:::

::: check chk:omin-monotonicity

1. Find the cuts for $f(x) = \lvert x^2 - 1 \rvert$ on $\mathbb{R}$.
2. Where does the proof of @lem:omin-monotone use that $f$ is injective?
3. Let $f \colon (0, 1) \to (0, 1)$ be definable. Show that the limit of $f(x)$ for $x \to 0$ exists in $M$.
:::
