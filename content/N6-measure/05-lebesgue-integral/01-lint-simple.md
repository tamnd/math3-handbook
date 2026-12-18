---
title: The integral of a simple function
---

The simple function $\varphi$ of @fig:lint-opening takes the value $2$ on a set of measure about $0.56$. Over that set the area under $\varphi$ is a union of rectangles of height $2$ and total width $0.56$, so it is $2 \cdot 0.56$. The other levels add their own rectangles. So the area under a simple function is a sum of values times measures, and this sum needs no limit.

## The definition

On a measure space $(X, \mathcal{A}, \mu)$ the measure of a set can be $\infty$. So we use the arithmetic of $[0, \infty]$: $a + \infty = \infty$, $a \cdot \infty = \infty$ for $a > 0$, and $0 \cdot \infty = 0$. The last rule says that the value $0$ on a set of infinite measure adds no area, as for the function $0$ on $\mathbb{R}$.

::: definition def:lint-simple-integral (Integral of a simple function)
Let $\varphi \ge 0$ be a simple function on a measure space $(X, \mathcal{A}, \mu)$, with the standard form $\varphi = \sum_{i=1}^k a_i \mathbf{1}_{A_i}$ of @def:mfn-simple. The **integral of a simple function** $\varphi$ is
$$ \int \varphi \, d\mu = \sum_{i=1}^k a_i \, \mu(A_i) \in [0, \infty] . $$
:::

For example, $\mathbf{1}_{\mathbb{Q}}$ on $\mathbb{R}$ with Lebesgue measure $m$ has the integral $1 \cdot m(\mathbb{Q}) + 0 \cdot m(\mathbb{R} \setminus \mathbb{Q}) = 0 + 0 \cdot \infty = 0$. The Riemann integral of N1 cannot see this function at all (@prop:ri-dirichlet).

## Other forms of the same function

In Chapter 4 the function $\varphi = \mathbf{1}_{[0, 2]} + 2 \cdot \mathbf{1}_{[1, 3]}$ had the standard form with the value $1$ on $[0, 1)$, $3$ on $[1, 2]$ and $2$ on $(2, 3]$. The definition gives $1 \cdot 1 + 3 \cdot 1 + 2 \cdot 1 = 6$. The first form gives the same number at once: $1 \cdot m([0, 2]) + 2 \cdot m([1, 3]) = 2 + 4 = 6$. @fig:lint-refinement shows why. The pieces of the common refinement are the same rectangles, stacked in two ways.

::: figure fig:lint-refinement {fig=n6-lint-refinement width=0.9}
Two forms of $\varphi = \mathbf{1}_{[0, 2]} + 2 \cdot \mathbf{1}_{[1, 3]}$. Left: the two terms, one block of height $1$ over $[0, 2]$ and one block of height $2$ over $[1, 3]$, stacked. Right: the standard form, with the values $1$, $3$ and $2$ on the three pieces $[0, 1)$, $[1, 2]$ and $(2, 3]$. Both pictures have the area $6$.
:::

::: proposition prop:lint-well-defined (The integral of a simple function)
Let $\varphi, \psi \ge 0$ be simple functions on $(X, \mathcal{A}, \mu)$.

1. If $\varphi = \sum_{j=1}^m c_j \mathbf{1}_{E_j}$ with $c_j \ge 0$ and measurable sets $E_j$, which may overlap, then $\int \varphi \, d\mu = \sum_{j=1}^m c_j \, \mu(E_j)$.
2. For $a, b \ge 0$, $\int (a\varphi + b\psi) \, d\mu = a \int \varphi \, d\mu + b \int \psi \, d\mu$.
3. If $\varphi \le \psi$, then $\int \varphi \, d\mu \le \int \psi \, d\mu$.
:::

::: proof
1. For each set $J \subseteq \{1, \dots, m\}$ let $B_J$ be the set of points that lie in $E_j$ exactly for $j \in J$. The sets $B_J$ are measurable and disjoint, and $\varphi = \sum_{j \in J} c_j$ on $B_J$. Each $E_j$ is the disjoint union of the $B_J$ with $j \in J$. Each set $A_i$ of the standard form is the disjoint union of the $B_J$ with $\sum_{j \in J} c_j = a_i$. By additivity of $\mu$,
$$ \sum_i a_i \, \mu(A_i) = \sum_J \Big( \sum_{j \in J} c_j \Big) \mu(B_J) = \sum_j c_j \sum_{J \ni j} \mu(B_J) = \sum_j c_j \, \mu(E_j) . $$
All terms are in $[0, \infty]$, so the order of the sums does not matter.

2. Write $\varphi = \sum a_i \mathbf{1}_{A_i}$ and $\psi = \sum b_l \mathbf{1}_{B_l}$ in standard form. Then $a\varphi + b\psi = \sum_i a a_i \mathbf{1}_{A_i} + \sum_l b b_l \mathbf{1}_{B_l}$ is a form with overlapping sets, and part 1 gives the claim.

3. The function $\psi - \varphi \ge 0$ is simple, and $\psi = \varphi + (\psi - \varphi)$. Part 2 gives $\int \psi = \int \varphi + \int (\psi - \varphi) \ge \int \varphi$.
:::

One more fact is used in the next section. Fix a simple $\varphi = \sum a_i \mathbf{1}_{A_i} \ge 0$, and put $\nu(E) = \int \varphi \mathbf{1}_E \, d\mu = \sum_i a_i \, \mu(A_i \cap E)$ for measurable $E$. Each $E \mapsto \mu(A_i \cap E)$ is a measure, and a finite sum of measures with weights $a_i \ge 0$ is a measure. So $\nu$ is a measure, and the continuity of @thm:salg-continuity applies to it.

## Computing with exact fractions

The package `examples/N6/integral` stores a simple function on the line as a form: a list of terms $c \, \mathbf{1}_E$, where $E$ is a union of intervals $[a, b)$ with rational ends. It computes the integral in two ways, from the form and from the standard form, with exact fractions, and the tests check that the two agree.

::: algorithm alg:lint-simple (The integral of a simple function from two forms)
1. given terms $c_j \mathbf{1}_{E_j}$, each $E_j$ a union of disjoint intervals $[a, b)$
2. from the form: return $\sum_j c_j \, m(E_j)$, with $m([a, b)) = b - a$
3. from the refinement: sort all the ends $a$ and $b$ into $p_0 < p_1 < \dots < p_r$
4. for each piece $[p_{s-1}, p_s)$
5. | find the value $v = \sum \{ c_j : [p_{s-1}, p_s) \subseteq E_j \}$
6. | add $p_s - p_{s-1}$ to the measure of the level $v$
7. return $\sum_v v \cdot m(\{\varphi = v\})$
:::

Step 2 is

```go file=examples/N6/integral/integral.go region=form
s := new(big.Rat)
for _, t := range form {
    s.Add(s, new(big.Rat).Mul(t.C, Measure(t.Set)))
}
return s
```

For the function of @fig:lint-refinement, with half-open intervals in place of the closed ones, both ways give $6$. The ends of the intervals have measure $0$, so they do not change the integral. For $\frac12 \mathbf{1}_{[0, 1/3) \cup [1/2, 1)} - \frac34 \mathbf{1}_{[1/4, 3/4)} + \frac13 \mathbf{1}_{[0, 1)}$ both give $\frac38$. This form has a negative coefficient. Such functions are integrable in the sense of @sec:lint-integrable, and the algorithm works for them too.

::: check chk:lint-simple
1. Compute $\int \varphi \, dm$ for $\varphi = 3 \cdot \mathbf{1}_{[0, 1]} + \mathbf{1}_{[0, 4]}$ in two ways.
2. Let $\mu$ be the counting measure on $\mathbb{N}$. Compute $\int \mathbf{1}_{\{1, 2, 3\}} \, d\mu$ and $\int \mathbf{1}_{\mathbb{N}} \, d\mu$.
3. Why is the rule $0 \cdot \infty = 0$ needed for the integral of $\mathbf{1}_{[0, 1]}$ on $\mathbb{R}$?
:::
