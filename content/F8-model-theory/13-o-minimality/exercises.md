---
title: Exercises
---

If nothing else is said, $\mathfrak{M}$ is an o-minimal structure and "definable" means definable in $\mathfrak{M}$ with parameters.

::: exercise exr:omin-square {level=1}
Find a decomposition of $\mathbb{R}^2$ into cells that is compatible with the square $[0, 1]^2$ and has as few cells as you can. How many cells does it have, and how many of them lie in the square? Compute $E([0, 1]^2)$ from them.
:::

::: exercise exr:omin-which {level=1}
Which of the structures $(\mathbb{Q}, <)$, $(\mathbb{Z}, <)$ and $(\mathbb{R}, <, \mathbb{Q})$ are o-minimal in the sense of @def:omin-structure? The third one has a name for the subset $\mathbb{Q}$.
:::

::: exercise exr:omin-segment {level=1}
Let $S = \{(x, x) \in \mathbb{R}^2 : 0 \leq x < 1\}$. Compute $\dim S$ and $E(S)$. Is there a definable bijection from $S$ to $S \cup \{(1, 1)\}$ in the ordered field $\mathbb{R}$?
:::

::: exercise exr:omin-two-cuts {level=1}
Find a continuous function $f \colon \mathbb{R} \to \mathbb{R}$ that is definable in the pure order $(\mathbb{R}, <)$ and for which @thm:omin-monotonicity needs exactly two cuts.
:::

::: exercise exr:omin-subgroup {level=2}
Let $\mathfrak{M}$ be an o-minimal expansion of the ordered group $(\mathbb{R}, +, <)$.

1. Show without @thm:omin-groups-fields that a definable subgroup of $(\mathbb{R}, +)$ is $\{0\}$ or $\mathbb{R}$.
2. Let $f \colon \mathbb{R} \to \mathbb{R}$ be definable with $f(x + y) = f(x) + f(y)$ for all $x, y$. If multiplication is definable in $\mathfrak{M}$, show that $f(x) = f(1) x$ for all $x$.
:::

::: exercise exr:omin-circle-bijection {level=2}
Find a bijection from $[0, 1)$ to the unit circle that is definable in the ordered field $\mathbb{R}$. Can you find a continuous one? Is its inverse continuous?
:::

::: exercise exr:omin-inverse {level=2}
Let $f \colon (a, b) \to M$ be definable and strictly increasing.

1. Show that the inverse function $f^{-1}$ on $f((a, b))$ is definable and strictly increasing.
2. Show that $f((a, b))$ is an interval if and only if $f$ is continuous.
:::

::: exercise exr:omin-isolated {level=2}
Let $A \subseteq M$ be definable. A point $a \in A$ is *isolated* in $A$ if some interval $J$ satisfies $J \cap A = \{a\}$. Show that $A$ has only finitely many isolated points. Do not use a formula for $A$ as a union.
:::

::: exercise exr:omin-closure {level=2}
Show that the closure of a definable set $X \subseteq M^n$ is definable. Is the closure of a cell a cell?
:::

::: exercise exr:omin-boundary {level=2}
Let $X \subseteq M^2$ be definable. Its *boundary* is the set of the points of $M^2$ for which each box around the point meets both $X$ and $M^2 \setminus X$.

1. Show that the boundary of $X$ has dimension at most $1$.
2. Give an open set in $\mathbb{R}^2$ whose boundary has dimension $0$.
:::

::: exercise exr:omin-two-lines {level=2}
Let two different lines in $\mathbb{R}^2$ be given by equations with rational coefficients. How many cells does @alg:omin-plane-cells return? Consider all positions of the lines.
:::

::: exercise exr:omin-rational-plane {level=2}
Show that exactly $2^{13}$ subsets of $\mathbb{Q}^2$ are definable in $(\mathbb{Q}, <)$ with no parameter except $0$. Hint: divide the plane into $13$ pieces, and move the points of a piece by automorphisms.
:::

::: exercise exr:omin-sine-integers {level=2}
Let $\mathfrak{M}$ be an expansion of the ordered field $\mathbb{R}$, not necessarily o-minimal, in which the sine on all of $\mathbb{R}$ is definable. Show that $\mathbb{Z}$ and $\mathbb{Q}$ are definable in $\mathfrak{M}$.
:::

::: exercise exr:omin-same-numbers {level=3}
Let $\mathfrak{M}$ be an o-minimal expansion of a real closed field. Let $X \subseteq M^n$ and $Y \subseteq M^k$ be definable with $\dim X = \dim Y = 1$ and $E(X) = E(Y)$. Show that there is a definable bijection $X \to Y$. Hint: an interval is the union of two intervals and a point.
:::

::: exercise exr:omin-real-power {level=3}
Let $g(x) = x^{\sqrt{2}}$ for $x > 0$.

1. Show that $g$ is definable in $\mathbb{R}_{\mathrm{exp}}$. Is $\mathbb{R}$ with $+$, $\cdot$, $<$ and $g$ o-minimal?
2. Show that $g$ is not definable in the ordered field $\mathbb{R}$. Hint: a semialgebraic function satisfies $P(x, g(x)) = 0$ on some interval $(c, \infty)$ with a polynomial $P \neq 0$.
3. What does @thm:omin-miller say about the structure in 1? Does $g$ itself decide which of the two cases holds?
:::

::: exercise exr:omin-circle-group {level=3}
For $x, y \in G = [0, 1)$ let $x \oplus y$ be $x + y$ if $x + y < 1$, and $x + y - 1$ otherwise.

1. Show that $(G, \oplus)$ is a group, definable in $(\mathbb{R}, +, <)$.
2. Show that $\oplus$ is not continuous for the usual topology on $G$.
3. Show that no group operation on the set $G$ is continuous for this topology. Hint: remove a point from $G$.
4. Find a bijection from $G$ to the unit circle that turns $\oplus$ into a continuous operation.
:::

::: exercise exr:omin-patterns {level=4}
Let $Z \subseteq M^{m+1}$ be definable. The number of *patterns* of the family on a finite set $F \subseteq M$ is the number of the different sets $F \cap Z_x$ with $x \in M^m$. We show that it is at most a polynomial in $\lvert F \rvert$.

1. Let $p_1 < \dots < p_n$ be the elements of $F$. A block is a nonempty set $\{p_i, p_{i+1}, \dots, p_j\}$. Show that there is $k$, depending only on $Z$, such that each $F \cap Z_x$ is a union of at most $k$ blocks.
2. Show that exactly $\binom{n+1}{2j}$ subsets of $F$ are a union of $j$ blocks and not of fewer.
3. Conclude that there are at most $2 (n+1)^{2k}$ patterns on $F$.
4. Now let $S_a = \{x \in \mathbb{R} : \sin(ax) > 0\}$ for $a \in \mathbb{R}$. Show that this family has all $2^n$ patterns on the set of the points $10^{-1}, \dots, 10^{-n}$. Hint: $a = \pi (1 + \sum_i \varepsilon_i 10^i)$ with $\varepsilon_i \in \{0, 1\}$.
5. Which structures are therefore not o-minimal?
:::

::: exercise exr:omin-two-circles {level=2 compute=true}
Two circles have the radius $1$, and their centers have the distance $d > 0$. Use the package `cad` to count the cells for the centers $(0, 0)$ and $(d, 0)$ with $d = 1$, $2$ and $3$. Then find the number for each $d > 0$ by hand.
:::

## Talk about it

- Your friend says: "O-minimal means that there are few definable sets." In what sense is this true, and what does @thm:omin-wilkie say against it?
- *Teach it.* Take the circle and explain to a friend how the numbers $1, 3, 5, 3, 1$ arise, and why the closed disc has the Euler characteristic $1$ for every choice of the cuts.
- Project: Use the package `cad` for a curve of your choice with rational coefficients, for example $y^2 = x^3 + x^2$ or $x^4 + y^4 = 1$. Draw the cells, and check the Euler characteristic of the curve with a second decomposition.
