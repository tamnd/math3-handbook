---
title: Exercises
---

::: exercise exr:har-coordinate {level=1}
Let $0 \le k \le n$, and let $\mathcal{A}$ consist of the hyperplanes $x_1 = 0, \dots, x_k = 0$ of $\mathbb{K}^n$. Show that $L(\mathcal{A})$ is isomorphic to the Boolean lattice $B_k$ and that $\chi(\mathcal{A}, t) = t^{n-k} (t - 1)^k$.
:::

::: exercise exr:har-parallel {level=1}
Let $m \ge 1$, let $a \neq 0$ in $\mathbb{K}^n$, and let $b_1, \dots, b_m \in \mathbb{K}$ be different. Show that the hyperplanes $a \cdot x = b_i$ have $\chi = t^{n-1} (t - m)$.
:::

::: exercise exr:har-square {level=1}
Let $\mathcal{A}$ consist of the four lines $x = 0$, $x = 1$, $y = 0$ and $y = 1$ of $\mathbb{R}^2$. Draw $L(\mathcal{A})$, show that $\chi(\mathcal{A}, t) = (t - 2)^2$, and compare the value at $t = -1$ with the number of pieces of the plane.
:::

::: exercise exr:har-product {level=1}
Let $\mathcal{A}$ be an arrangement in $\mathbb{K}^n$ and $\mathcal{B}$ an arrangement in $\mathbb{K}^{n'}$. Show that $L(\mathcal{A} \times \mathcal{B}) \cong L(\mathcal{A}) \times L(\mathcal{B})$, and that $\chi(\mathcal{A} \times \mathcal{B}, t) = \chi(\mathcal{A}, t) \, \chi(\mathcal{B}, t)$.
:::

::: exercise exr:har-general {level=2}
Let $\mathcal{A}$ be an arrangement of $m$ hyperplanes in $\mathbb{K}^n$ in general position. Show that
$$ \chi(\mathcal{A}, t) = \sum_{k=0}^{\min(m, n)} (-1)^k \binom{m}{k} t^{n-k} . $$
Check the formula with the lines of @ex:har-general-lines.
:::

::: exercise exr:har-braid-zero {level=2}
Let $\mathcal{A}$ consist of the hyperplanes $x_i = x_j$ for $1 \le i < j \le n$ and $x_i = 0$ for $1 \le i \le n$, in $\mathbb{Q}^n$. Show that $\chi(\mathcal{A}, t) = (t - 1)(t - 2) \cdots (t - n)$ in two ways: by @thm:har-finite-field, and by a graph and @prop:har-graphical.
:::

::: exercise exr:har-type-b {level=2}
Let $\mathcal{A}$ consist of the hyperplanes $x_i = 0$ for $1 \le i \le n$ and $x_i = x_j$, $x_i = -x_j$ for $1 \le i < j \le n$, in $\mathbb{Q}^n$. Count the points off the hyperplanes over $\mathbb{F}_p$ for odd primes $p$, and show that $\chi(\mathcal{A}, t) = (t - 1)(t - 3) \cdots (t - 2n + 1)$.
:::

::: exercise exr:har-linial {level=2 compute=true}
The *Linial arrangement* consists of the hyperplanes $x_i - x_j = 1$ for $1 \le i < j \le n$, in $\mathbb{Q}^n$. Find its characteristic polynomial for $n = 3$ by hand. Then compute it for $n \le 5$ with `Linial` and `CharMobius` of `examples/D13/arrangement`, and give the values $(-1)^n \chi(-1)$. Which of the polynomials split into factors of degree $1$ with integer roots?
:::

::: exercise exr:har-four-cycle {level=2}
Let $G$ be the cycle with the edges $12$, $23$, $34$ and $14$. Show that $\chi(\mathcal{A}_G, t) = t (t - 1)(t^2 - 3t + 3)$, and deduce that $\mathcal{A}_G$ is not supersolvable.
:::

::: exercise exr:har-semiorder {level=3 source=stanley2007}
Let $\mathcal{A}$ consist of the $n(n-1)$ hyperplanes $x_i - x_j = 1$ and $x_i - x_j = -1$ for $1 \le i < j \le n$, in $\mathbb{R}^n$. Two points of $\mathbb{R}^n$ off the hyperplanes lie in the same *region* when, for each $H \in \mathcal{A}$, the numbers $a_H \cdot x - b_H$ at the two points have the same sign. For a point $x$ off the hyperplanes, let $i <_x j$ when $x_i + 1 < x_j$. Semiorders are defined in @exr:odm-semiorder, with the interval orders of @sec:odm-interval.

1. Show that $<_x$ is a semiorder on $[n]$, and that it depends only on the region of $x$.
2. Show that two points with $<_x \; = \; <_y$ lie in the same region.
3. Let $P$ be a semiorder on $[n]$ with a representation by the intervals $[\ell(i), \ell(i) + 1]$. Show that $x = c \, \ell$ is off the hyperplanes and has $<_x \; = P$ for a suitable number $c < 1$.
4. So the regions correspond to the semiorders on $[n]$. Count the semiorders on $[3]$, and compare with $(-1)^3 \chi(\mathcal{A}, -1)$ for $\chi(\mathcal{A}, t) = t^3 - 6t^2 + 12t$.
:::

::: exercise exr:har-chordal {level=4 source=stanley2007}
Let $G$ be a graph with the vertex set $V$ and the edge set $E$, and let $\mathcal{A}_G$ be supersolvable. This exercise proves that $G$ is chordal, by induction on $\lvert E \rvert$. Let $L = L(M(G))$ have the rank $r \ge 1$, let $x_0 \lessdot \dots \lessdot x_r$ be a modular chain, and let $X = x_{r-1}$ and $D = E \setminus X$.

1. Show that the chain $x_0, \dots, x_{r-1}$ is modular in $[\emptyset, X]$, and that $[\emptyset, X]$ is the lattice of flats of the graph $G_X$ with the vertex set $V$ and the edge set $X$.
2. Show that $D$ is the set of all edges of $G$ between two components $S$ and $T$ of $G_X$.
3. Let $e, f \in D$ have no common end. Apply @eq:glt-modular to $X$ and to the closure of $\{e, f\}$, and find a contradiction.
4. Deduce that the edges of $D$ have a common end $v$, and that their other ends are pairwise adjacent.
5. Show that $G$ is chordal.
:::

::: exercise exr:har-lean {level=2 lean=true}
In Lean, prove that exactly $(p - 1)^2$ points of $\mathbb{F}_p^2$ lie on neither of the lines $x = 0$ and $y = 0$. The statement uses `ZMod p` for $\mathbb{F}_p$. It holds for every $p \ge 1$, and the class `NeZero p` says that $p \neq 0$.

```lean
import Mathlib

theorem card_off_axes (p : ℕ) [NeZero p] :
    (Finset.univ.filter (fun v : ZMod p × ZMod p => v.1 ≠ 0 ∧ v.2 ≠ 0)).card
      = (p - 1) ^ 2 := by
  sorry
```
:::

## Talk about it

- Explain to a friend why three cuts of a cake give at most $7$ pieces, and why the polynomial $t^2 - 3t + 3$ knows this. Use @fig:har-cuts.
- *Teach it.* Show at a blackboard how the seating of @fig:har-seats goes back to the pair $(\alpha, (B_1, \dots, B_{p-n}))$ in the proof of @thm:har-shi.
- The finite field method counts points over $\mathbb{F}_p$, and the real picture counts pieces. Discuss why one polynomial can do both, with the braid arrangement as the example.
- Project: Use `Shi`, `Catalan` and `Count` of `examples/D13/arrangement` to count the points off $\mathcal{S}_4$ and $\mathcal{C}_4$ over $\mathbb{F}_p$ for the primes $p < 40$. For which primes does the count agree with @eq:har-shi and @eq:har-catalan?
