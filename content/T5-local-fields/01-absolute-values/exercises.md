---
title: Exercises
---

::: exercise exr:labs-orders {level=1}
Find all orders of $\frac{t^3 + 1}{t^2 + t}$ over $\mathbb{Q}$, over $\mathbb{F}_2$ and over $\mathbb{F}_3$. Check the product formula in each case.
:::

::: exercise exr:labs-sizes {level=1}
Write down the sizes of $\frac{12}{35}$ at all places of $\mathbb{Q}$. Then find all rational numbers that have the same sizes as $\frac{12}{35}$ at $\infty$ and at all primes except $5$.
:::

::: exercise exr:labs-triples {level=1}
Which of the following triples are the three sides of a triangle in $\mathbb{Q}_5$? Give three points if there are any.

1. $1$, $\frac15$, $\frac15$;
2. $5$, $5$, $\frac{1}{25}$;
3. $\frac12$, $\frac12$, $\frac12$.
:::

::: exercise exr:labs-gauss-three {level=1}
Compute the Gauss norm of $9x^2 + 3x + 1$ over $\mathbb{Q}_3$ for $r = 1$, $3$ and $9$. What do you see at $r = 3$? Which size can a zero have?
:::

::: exercise exr:labs-restriction {level=2}
Let $\lvert x \rvert$ be a nonarchimedean absolute value on $\mathbb{C}$. Show that its restriction to $\mathbb{Q}$ is trivial or a power of $\lvert x \rvert_p$ for one prime $p$. What is the characteristic of the residue field of $\mathbb{C}$ in each case?
:::

::: exercise exr:labs-no-boundary {level=2}
Take $\mathbb{Q}$ with the $5$-adic absolute value. Show that every disc has an empty boundary. Is the circle $\{x \in \mathbb{Q} : \lvert x \rvert_5 = 1\}$ open? Is it closed? Is it a disc?
:::

::: exercise exr:labs-algebraic-trivial {level=2}
Let $k$ be a field. Show that an absolute value on $k(t)$ that is trivial on $k(t^2)$ is trivial. Then show the general statement: if $L/K$ is an algebraic extension, an absolute value on $L$ that is trivial on $K$ is trivial.
:::

::: exercise exr:labs-switch {level=2}
Let $K$ be a valued field and $x \in K$.

1. Find the limit of $\frac{1}{1 + x^n}$ for $n \to \infty$ if $\lvert x \rvert < 1$ and if $\lvert x \rvert > 1$.
2. Let $K$ be nonarchimedean and $0 < \lvert x \rvert < 1$. Find the exact distance of $\frac{1}{1 + x^n}$ to its limit.
3. Let $K = \mathbb{Q}$ with $\lvert x \rvert_5$, and $x = 2$. Show that $\frac{1}{1 + 2^n}$ has no limit.
:::

::: exercise exr:labs-by-hand {level=2}
Find by hand a rational number $x$ with $x \equiv 3 \pmod 4$ and $x \equiv 1 \pmod 5$ in the sense of $\lvert x - 3 \rvert_2 \leq \frac14$ and $\lvert x - 1 \rvert_5 \leq \frac15$, and with $\lvert x - \sqrt 2 \rvert_\infty < 0.05$.
:::

::: exercise exr:labs-no-pole {level=2}
Let $f \in k(t)$ have no pole, that is, $\operatorname{ord}_P(f) \geq 0$ for all monic irreducible $P$ and $\operatorname{ord}_\infty(f) \geq 0$, or $f = 0$. Show that $f \in k$. Which rational numbers have $\lvert x \rvert_v \leq 1$ at all places $v$ of $\mathbb{Q}$?
:::

::: exercise exr:labs-all-values {level=3}
Construct a field with a nonarchimedean absolute value whose value group consists of all positive real numbers. Hint: use sums of powers $t^\gamma$ with real exponents $\gamma \geq 0$.
:::

::: exercise exr:labs-free-radius {level=3}
Let $K$ be a nonarchimedean valued field with the residue field $k$, and let $r > 0$. Suppose that no power $r^n$ with $n \geq 1$ is the size of an element of $K^\times$. Show that $K(x)$ with the Gauss norm for $r$ has the residue field $k$. Compare with part 3 of @thm:labs-gauss-norm.
:::

::: exercise exr:labs-exponents {level=3}
1. We use $\lvert p \rvert_p = \frac1p$ and the usual absolute value at $\infty$. For each place $v$ of $\mathbb{Q}$ let $s_v$ be a real number, such that $\prod_v \lvert x \rvert_v^{s_v} = 1$ for all $x \in \mathbb{Q}^\times$. Show that all $s_v$ are equal.
2. Let $K$ be any field, $S$ a finite nonempty set of places of $K$, and $s_v \neq 0$ a real number for each $v \in S$. Show that there is an $x \in K^\times$ with $\prod_{v \in S} \lvert x \rvert_v^{s_v} \neq 1$.
:::

::: exercise exr:labs-sqrt-two {level=3}
Find all archimedean absolute values on $\mathbb{Q}(\sqrt 2)$. How many archimedean places are there? Then find $a, b \in \mathbb{Q}$ such that $a + b\sqrt 2$ is within $0.01$ of $1$ at one of these places and within $0.01$ of $0$ at the other.
:::

::: exercise exr:labs-s-units {level=3}
Let $S$ be a finite set of places of $k(t)$ that are trivial on $k$. Let $U_S$ be the group of all $f \in k(t)^\times$ with $\lvert f \rvert_v = 1$ for every such place $v \notin S$. Show that $U_S/k^\times$ is a finitely generated free abelian group, and find its rank for $S \neq \emptyset$.
:::

::: exercise exr:labs-rank-two {level=4 source=krull1932}
For $f \in \mathbb{Q}(x, y)^\times$ let $a = \operatorname{ord}_x(f)$ be the order at the polynomial $x$ of $\mathbb{Q}(y)[x]$. Then $x^{-a}f$ has a value $f_0 \in \mathbb{Q}(y)^\times$ at $x = 0$. Let $b = \operatorname{ord}_y(f_0)$ and $w(f) = (a, b) \in \mathbb{Z}^2$. We order $\mathbb{Z}^2$ like the words in a dictionary: $(a, b) > (0, 0)$ when $a > 0$, or $a = 0$ and $b > 0$.

1. Show that $w$ is a valuation. Let $V$ be its valuation ring.
2. Show that $V$ has exactly two nonzero prime ideals. One says that $V$ has rank $2$.
3. Show that $V$ is not the valuation ring of an absolute value on $\mathbb{Q}(x, y)$.

Krull introduced valuations with values in ordered groups [@krull1932].
:::

::: exercise exr:labs-five-places {level=2 compute=true}
Compute a rational number $x$ with $\lvert x - 1 \rvert_2 \leq 2^{-10}$, $\lvert x - \frac13 \rvert_3 \leq 3^{-5}$, $\lvert x - 2 \rvert_5 \leq 5^{-4}$, $\lvert x \rvert_7 \leq 7^{-3}$ and $\lvert x - 1.41421356 \rvert_\infty \leq 10^{-6}$. Check each condition by a second computation.
:::

::: exercise exr:labs-lean {level=2 lean=true}
In Mathlib the class `IsUltrametricDist X` says that the metric space `X` satisfies the strong triangle inequality `dist_triangle_max x y z`. Prove the rule for triangles: if two sides are different, the third side is the larger of the two. Do not use the lemma `dist_eq_max_of_dist_ne_dist`, which is this statement.

```lean
import Mathlib.Topology.MetricSpace.Ultra.Basic

example {X : Type*} [PseudoMetricSpace X] [IsUltrametricDist X] (x y z : X)
    (h : dist x y ≠ dist y z) :
    dist x z = max (dist x y) (dist y z) := by
  sorry
```
:::

::: lean exr:labs-lean
:::

## Talk about it

- The tree of @fig:labs-tree is the same for $\mathbb{Q}_3$ and $\mathbb{F}_3((t))$. Which questions about the two fields can the tree answer, and which not?
- The product formula makes $\infty$ a place like the primes. In which statements of this chapter does the place $\infty$ of $\mathbb{Q}$ still need its own proof?
- Teach it: explain to a friend, with the tree of @fig:labs-tree, why every triangle in $\mathbb{Q}_3$ has two equal sides.
- A small project: draw the tree of $\mathbb{Z}_5$ down to the radius $\frac1{25}$. Mark the paths of $\frac12$, $\frac13$ and $\frac23$, and read their distances from the picture.
