---
title: Exercises
---

::: exercise exr:lcmp-digits {level=1}
Find the first six digits of $\frac17$ and of $-1$ in $\mathbb{Q}_5$, with the digits 0, 1, 2, 3, 4.
:::

::: exercise exr:lcmp-series-coefficients {level=1}
Find the first six coefficients of $\frac{1}{1 + t + t^3}$ in $\mathbb{F}_2[[t]]$. What is the period of the sequence of all coefficients?
:::

::: exercise exr:lcmp-residue-field {level=1}
Let $K$ be the completion of $\mathbb{F}_2(t)$ at the place of $P = t^2 + t + 1$. Describe the residue field of $K$, give a set of representatives, and find the digits of $t^3$. What is $\lvert P \rvert_K$?
:::

::: exercise exr:lcmp-which-converge {level=1}
Which of these series converge in $\mathbb{Q}_3$?
$$ \text{(a)} \;\; \sum_{n \geq 1} \frac{3^n}{n^2} \qquad \text{(b)} \;\; \sum_{n \geq 0} \bigl( 2^{3^n} + 1 \bigr) \qquad \text{(c)} \;\; \sum_{n \geq 1} \frac{1}{n(n + 1)} $$
:::

::: exercise exr:lcmp-exponential {level=2}
Show that the series $\sum_{n \geq 0} \frac{p^n}{n!}$ converges in $\mathbb{Q}_p$ for each odd prime $p$ and diverges for $p = 2$.
:::

::: exercise exr:lcmp-product {level=2}
Let $K$ be complete with a nonarchimedean absolute value, and let $a_n \in K$ with $1 + a_n \neq 0$ for all $n \geq 0$. Show that the products $P_n = (1 + a_0)(1 + a_1) \cdots (1 + a_n)$ converge to a limit other than 0 exactly when $a_n \to 0$.
:::

::: exercise exr:lcmp-density {level=2}
Let $x \in \mathbb{R}$, $y \in \mathbb{Q}_2$, $\varepsilon > 0$ and $N \geq 1$. Find a rational number $r$ with $\lvert r - x \rvert < \varepsilon$ in $\mathbb{R}$ and $\lvert r - y \rvert_2 \leq 2^{-N}$. So $\mathbb{Q}$, embedded by $r \mapsto (r, r)$, is dense in $\mathbb{R} \times \mathbb{Q}_2$. Hint: change $r$ by numbers $\frac{2^Nj}{3^M}$. Then give such an $r$ for $x = 1$, $y = 0$, $\varepsilon = \frac{1}{10}$ and $N = 3$.
:::

::: exercise exr:lcmp-compact-subgroup {level=2}
Let $K$ be a field with a nonarchimedean absolute value and $H$ a compact subgroup of $K^\times$. Show that $H \subseteq U_K$. So for a local field $U_K$ is the largest compact subgroup of $K^\times$.
:::

::: exercise exr:lcmp-index {level=2}
Let $K$ have a discrete valuation with the uniformizer $\pi$, and let its residue field have $q$ elements. Show that $\mathcal{O}_K/\pi^n\mathcal{O}_K$ has $q^n$ elements. Conclude for a local field $K$ that $\lvert x \rvert_K^{-1}$ is the index of $x\mathcal{O}_K$ in $\mathcal{O}_K$, for all $x \in \mathcal{O}_K$ with $x \neq 0$.
:::

::: exercise exr:lcmp-not-isomorphic {level=2}
Let $p$ and $l$ be different primes.

1. Let $p$ be odd. Show that the order of each root of unity in $\mathbb{Q}_p$ divides $p - 1$.
2. Show that the fields $\mathbb{Q}_p$ and $\mathbb{Q}_l$ are not isomorphic. Use @prop:padl-roots-of-unity if both primes are odd, and @prop:padl-squares if one of them is 2.
:::

::: exercise exr:lcmp-infinite-algebraic {level=3}
Let $K$ be a local field and $L$ a field that contains $K$, with an absolute value that extends the one of $K$. Suppose that $L$ is locally compact. Show that $L$ is a finite extension of $K$. So no infinite algebraic extension of $K$ is locally compact.
:::

::: exercise exr:lcmp-transcendental {level=3}
Let $k$ be a field. Show that the series $x = \sum_{i \geq 1} t^{i!}$ in $k((t))$ is not algebraic over $k(t)$. For $k$ finite or countable, show by counting that $k((t))$ has uncountably many elements that are not algebraic over $k(t)$.
:::

::: exercise exr:lcmp-no-subsequence {level=3}
Let $K$ be a field with a nontrivial nonarchimedean absolute value. Show directly that $\mathcal{O}_K$ is not compact in each of the two cases below.

1. The residue field is infinite. Find a sequence in $\mathcal{O}_K$ with no convergent subsequence, and a continuous function $\mathcal{O}_K \to \mathbb{R}$ that is not bounded.
2. The valuation is not discrete. Find a sequence in $\mathfrak{m}_K$ with no convergent subsequence, and a continuous function $\mathcal{O}_K \to \mathbb{R}$ that is bounded and has no largest value.
:::

::: exercise exr:lcmp-finite-index {level=3}
1. Let $K$ be a local field of characteristic 0. Show that the additive group of $K$ has no subgroup of finite index other than $K$.
2. Show that the additive group of $\mathbb{F}_q((t))$ has infinitely many open subgroups of index $q$.
:::

::: exercise exr:lcmp-closed-subgroups {level=3}
Show that each closed subgroup of the additive group $\mathbb{Z}_p$ is an ideal of $\mathbb{Z}_p$, and list all of them. Find a closed subgroup of $\mathbb{F}_p[[t]]$ that is not an ideal.
:::

::: exercise exr:lcmp-rational-exponents {level=4 source=hahn1907}
Let $k$ be a field. We take formal sums $x = \sum_{r \in \mathbb{Q}} a_rt^r$ with $a_r \in k$. The *support* of $x$ is the set of the $r$ with $a_r \neq 0$. For $x \neq 0$ let $v(x)$ be the smallest element of the support, if there is one, and let $\lvert x \rvert = c^{-v(x)}$ with $c > 1$.

1. Let $K$ be the set of the sums whose support has only finitely many elements below each bound. Show that $K$ is a field, that it is complete, that its value group is dense in the positive real numbers, and that its residue field is $k$.
2. Find an element of $K$ that is in none of the fields $k((t^{1/n}))$.
3. A set of rational numbers is *well-ordered* if each of its nonempty subsets has a smallest element. Hahn studied sums over well-ordered sets [@hahn1907]. Show that the product of two sums with well-ordered supports is defined and has a well-ordered support.
4. Let $k$ have the characteristic $p > 0$ and let $y = \sum_{n \geq 1} t^{-1/p^n}$. Show that $y^p - y = \frac1t$, and that $y \notin K$.
:::

::: exercise exr:lcmp-thousand-digits {level=2 compute=true}
Let $x \in \mathbb{Z}_7$ have the digit 1 at the places $0, 1, 4, 9, 16, \ldots$, the squares, and the digit 0 at all others. Let $y \in \mathbb{F}_7[[t]]$ have the same digits. Compute the first 1,000 digits of $\frac1x$ and of $\frac1y$ with @alg:lcmp-inverse, and check them by a multiplication. Give the first ten digits and the last five. How many of the digits are 0?
:::

::: exercise exr:lcmp-lean {level=2 lean=true}
Prove the first part of @prop:lcmp-series in Lean: in a complete field with a nonarchimedean absolute value the partial sums converge if the terms go to 0. In Mathlib the hypothesis on the absolute value is `IsUltrametricDist`.

```lean
import Mathlib

open Filter Topology

example {K : Type*} [NormedField K] [IsUltrametricDist K] [CompleteSpace K]
    (a : ℕ → K) (h : Tendsto a atTop (𝓝 0)) :
    ∃ s, Tendsto (fun n => ∑ i ∈ Finset.range n, a i) atTop (𝓝 s) := by
  sorry
```
:::

::: lean exr:lcmp-lean
:::

## Talk about it

1. In $\mathbb{Q}_p$ a series converges as soon as its terms go to 0. Which facts of a course on real series become easier, and which become false?
2. The rings $\mathbb{Z}_2$ and $\mathbb{F}_2[[t]]$ are the same metric space. Which questions about a ring can be answered with the metric only, and for which do you need the carries?
3. A local field has infinitely many uniformizers, and none is better than the others. Compare this with the choice of a unit of length, or of a basis in a vector space. Which formulas of this chapter depend on the choice?
4. The definition of a local field asks for a finite residue field. What would we lose if we allowed $\mathbb{C}((t))$?
5. *Teach it.* Explain to a friend, with a pencil and no formula for the limit, why the sum $1 + 2 + 4 + 8 + \cdots$ is $-1$ in $\mathbb{Q}_2$. Use the picture of the discs, and let your friend find the sum $1 + 3 + 9 + \cdots$ in $\mathbb{Q}_3$.

A small project: take the quadratic extensions of $\mathbb{Q}$ by $\sqrt{-1}$, $\sqrt2$, $\sqrt{-2}$, $\sqrt3$, $\sqrt{-3}$, $\sqrt5$ and $\sqrt7$. For each prime $p \leq 13$ find the completions of the field at the places over $p$. Make a table that shows for which $p$ there are two places, and look for a rule in the residues of $p$.
