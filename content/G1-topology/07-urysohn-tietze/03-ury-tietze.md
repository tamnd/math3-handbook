---
title: The Tietze extension theorem
---

The Urysohn lemma extends one special function: the function that is $0$ on $A$ and $1$ on $B$, given on the closed set $A \cup B$. The Tietze theorem extends every bounded continuous function on a closed set. For metric spaces this is @exr:mcont-tietze, and the same proof works in a normal space once the Urysohn lemma takes the place of the distance formula.

The set must be closed. The function $\sin(1/x)$ on $(0, 1]$ is continuous and bounded, but it has no continuous extension to $[0, 1]$, since its values near $0$ have no limit.

::: example ex:ury-line (Closed sets of the line)
Let $A$ be a closed set of $\mathbb{R}$ and let $f \colon A \to [-1, 1]$ be continuous. The complement of $A$ is open, so it is a union of disjoint open intervals, the gaps of $A$. Put $F = f$ on $A$. On a bounded gap $(a, b)$ the two ends are in $A$, and $F$ is the linear function from $f(a)$ to $f(b)$. On a gap that is not bounded, $F$ is constant, equal to the value at its one end. Then $F$ takes values in $[-1, 1]$. It is continuous at each point of a gap. At a point of $A$ it is continuous too, because the values of $F$ on a gap near the point lie between values of $f$ near the point. @fig:ury-tietze-1d shows a case with infinitely many gaps.
:::

::: figure fig:ury-tietze-1d {fig=g1-ury-tietze-1d width=0.8}
The closed set $A = \{ 0 \} \cup \{ 1/n : n \ge 1 \} \cup [\tfrac32, \tfrac52]$, a function $f$ on $A$ with $f(1/n) = (-1)^n/n$, and its extension $F$, linear on each gap. The gaps pile up at $0$, but the values of $F$ on $[0, 1/n]$ stay within $1/n$ of $0$, so $F$ is continuous at $0$.
:::

In a general normal space there are no gaps and no linear functions. The proof builds $F$ as a sum of Urysohn functions, each one a third of the size of the previous error.

::: theorem thm:ury-tietze (The Tietze extension theorem)
Let $A$ be a closed set of a normal space $X$ and let $f \colon A \to [-1, 1]$ be continuous. Then there is a continuous $F \colon X \to [-1, 1]$ with $F = f$ on $A$.
:::

::: proof
First a step. Let $u \colon A \to [-c, c]$ be continuous, with $c > 0$. The sets $A_- = \{ x \in A : u(x) \le -c/3 \}$ and $A_+ = \{ x \in A : u(x) \ge c/3 \}$ are closed in $A$, so they are closed in $X$, because $A$ is closed. They are disjoint. When both are nonempty, @thm:ury-urysohn gives a continuous $g \colon X \to [0, 1]$ with $g = 0$ on $A_-$ and $g = 1$ on $A_+$, and we put $v = \tfrac{c}{3} (2g - 1)$. When $A_-$ is empty we put $v = c/3$, when $A_+$ is empty $v = -c/3$, and when both are empty $v = 0$. In each case $v \colon X \to [-c/3, c/3]$ is continuous and
$$ |u(x) - v(x)| \le \tfrac{2c}{3} \qquad \text{for } x \in A . $$
For $x \in A_-$, both $u(x)$ and $v(x)$ lie in $[-c, -c/3]$; for $x \in A_+$ both lie in $[c/3, c]$; for the other points of $A$, $|u(x)| < c/3$ and $|v(x)| \le c/3$.

Now apply the step to $u = f$ with $c = 1$, then to the error $f - v_1$ with $c = \tfrac23$, and so on. We get continuous $v_n \colon X \to \mathbb{R}$ with
$$ |v_n| \le \tfrac13 \big( \tfrac23 \big)^{n-1} \quad \text{on } X, \qquad |f - S_n| \le \big( \tfrac23 \big)^n \quad \text{on } A, $$
where $S_n = v_1 + \dots + v_n$. The series $\sum_n v_n$ converges at each point, since its terms are dominated by a geometric series. Let $F$ be its sum. Then $|F| \le \tfrac13 \sum_n (\tfrac23)^{n-1} = 1$, and $F = f$ on $A$, since $|f - S_n| \to 0$ there. The tail after $N$ terms gives $|F - S_N| \le (\tfrac23)^N$ at each point of $X$.

It remains to show that $F$ is continuous at a point $x$. Let $\varepsilon > 0$, and choose $N$ with $(\tfrac23)^N < \varepsilon/3$. The function $S_N$ is continuous, so there is an open $W \ni x$ with $|S_N(y) - S_N(x)| < \varepsilon/3$ for $y \in W$. For such $y$,
$$ |F(y) - F(x)| \le |F(y) - S_N(y)| + |S_N(y) - S_N(x)| + |S_N(x) - F(x)| < \varepsilon . $$
:::

::: lean thm:ury-tietze
:::

@fig:ury-tietze-steps shows the first three partial sums for a function on two intervals. Each step uses the Urysohn lemma once, for two closed sets where the error is large.

::: figure fig:ury-tietze-steps {fig=g1-ury-tietze-steps width=0.95}
The partial sums $S_1$, $S_2$ and $S_3$ of the proof of @thm:ury-tietze, for $f(x) = \sin 2x$ on the closed set $A = [0, \tfrac32] \cup [\tfrac52, 4]$, drawn thick. Here each $v_n$ comes from the metric Urysohn function. On $A$ the error of $S_n$ is at most $(\tfrac23)^n$, and off $A$ each $S_n$ is a continuous function on the whole line.
:::

The bound can go. For a function into $\mathbb{R}$ we use a homeomorphism of $\mathbb{R}$ onto $(-1, 1)$, and then push the extension off the values $\pm 1$.

::: theorem thm:ury-tietze-unbounded (Extension of real functions)
Let $A$ be a closed set of a normal space $X$ and let $f \colon A \to \mathbb{R}$ be continuous. Then there is a continuous $F \colon X \to \mathbb{R}$ with $F = f$ on $A$. If $f$ takes values in $(-1, 1)$, we can choose $F$ with values in $(-1, 1)$.
:::

::: proof
We prove the second claim first. By @thm:ury-tietze, $f$ has a continuous extension $G \colon X \to [-1, 1]$. The set $D = G^{-1}(\{ -1, 1 \})$ is closed and does not meet $A$, since $|G| = |f| < 1$ on $A$. If $D$ is empty, take $F = G$. Otherwise @thm:ury-urysohn gives a continuous $\varphi \colon X \to [0, 1]$ with $\varphi = 1$ on $A$ and $\varphi = 0$ on $D$. Put $F = \varphi G$. Then $F = G = f$ on $A$. At a point of $D$, $F = 0$; at any other point $|F| \le |G| < 1$.

For the first claim, let $h \colon \mathbb{R} \to (-1, 1)$ be the homeomorphism $h(t) = t/(1 + |t|)$. Extend $h \circ f$ to $F' \colon X \to (-1, 1)$ by the second claim, and put $F = h^{-1} \circ F'$.
:::

::: lean thm:ury-tietze-unbounded
:::

A map into $\mathbb{R}^n$, or into a cube $[0, 1]^J$, extends one coordinate at a time, by @thm:spq-product-universal. Not every target works. The identity map of the circle $S^1$, a closed set of the plane, has no continuous extension to a map from the closed disc onto $S^1$. The proof of this fact uses the tools of algebraic topology.

::: check chk:ury-tietze
1. Let $A = \{ 0, 1 \} \subseteq \mathbb{R}$ with $f(0) = 1$ and $f(1) = -1$. Give one extension of $f$ to $\mathbb{R} \to [-1, 1]$.
2. Where does the proof of @thm:ury-tietze use that $A$ is closed?
3. In the proof, the partial sum $S_N$ need not equal $f$ on $A$. Why does $F$ equal $f$ there?
:::
