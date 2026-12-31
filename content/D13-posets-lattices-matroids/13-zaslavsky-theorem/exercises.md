---
title: Exercises
---

::: exercise exr:zsl-parking-two {level=1}
Let $n = 2$. For each of the $9$ sequences $w = (w_1, w_2)$ with $w_i \in \{1, 2, 3\}$, run the round parking of the proof of @thm:zsl-parking and find the empty place $e(w)$. Check that the sequences with $e(w) = 3$ are the three parking functions of length $2$, and that each class $\{w, w + 1, w + 2\}$ holds one of them.
:::

::: exercise exr:zsl-four-lines {level=1}
Can four lines in $\mathbb{R}^2$ make exactly $8$ regions? Give an example or a reason, and check your answer with @eq:zsl-zaslavsky.
:::

::: exercise exr:zsl-planes {level=2}
Let $\mathcal{A}$ be an arrangement of $m$ hyperplanes in $\mathbb{R}^n$. Use part 1 of @lem:zsl-recursion and induction to show that
$$ R(\mathcal{A}) \le \binom{m}{0} + \binom{m}{1} + \dots + \binom{m}{n} . $$
Show that equality holds for some arrangement of $m$ hyperplanes. What is the largest number of regions of $m$ planes in $\mathbb{R}^3$?
:::

::: exercise exr:zsl-type-b {level=2}
Let $\mathcal{A}$ be the arrangement of the $n^2$ hyperplanes $x_i = 0$ for $1 \le i \le n$ and $x_i = x_j$, $x_i = -x_j$ for $1 \le i < j \le n$, in $\mathbb{R}^n$. Show that $R(\mathcal{A}) = 2^n n!$ in two ways: from the signs of the $x_i$ and the order of the numbers $\lvert x_i \rvert$, and from the polynomial of @exr:har-type-b.
:::

::: exercise exr:zsl-catalan {level=2}
Use @eq:har-catalan and @thm:zsl-zaslavsky to show that the Catalan arrangement $\mathcal{C}_n$ has $n! \, C_{n-1}$ relatively bounded regions, where $C_n$ is the Catalan number of @thm:catalan-formula. Check the value $12$ for $n = 3$ in the table of @sec:zsl-counting.
:::

::: exercise exr:zsl-shi-bounded {level=2}
Let $n \ge 2$. Show that the Shi arrangement $\mathcal{S}_n$ has rank $n - 1$ and exactly $(n - 1)^{n-1}$ relatively bounded regions. Check the value $4$ for $n = 3$ in @fig:zsl-shi.
:::

::: exercise exr:zsl-braid-faces {level=2}
An *ordered partition* of $[n]$ into $k$ blocks is a sequence $(B_1, \dots, B_k)$ of nonempty, pairwise disjoint sets with union $[n]$. Let $\mathcal{B}_n$ be the braid arrangement in $\mathbb{R}^n$.

1. Use the sign vectors with the value $0$ of @sec:zsl-faces to show that the faces of $\mathcal{B}_n$ of dimension $k$ correspond to the ordered partitions of $[n]$ into $k$ blocks.
2. Find $f_1$, $f_2$ and $f_3$ for $\mathcal{B}_3$, and check @eq:zsl-euler.
:::

::: exercise exr:zsl-beta-uniform {level=2}
Let $1 \le r \le n - 1$. Show that $\beta(U_{r,n}) = \binom{n-2}{r-1}$. Use part 1 of @thm:zsl-beta and induction on $n$. Also find $\beta(U_{0,n})$ and $\beta(U_{n,n})$ for $n \ge 1$.
:::

::: exercise exr:zsl-beta-dual {level=2}
Let $M$ be a matroid on a set $E$ with $\lvert E \rvert \ge 2$, and let $M^{*}$ be its dual. Use @eq:zsl-beta-sum and @eq:mdm-dual-rank to show that $\beta(M^{*}) = \beta(M)$. Find a matroid on one element for which this is false.
:::

::: exercise exr:zsl-compute {level=2 compute=true}
Write a program that finds the regions of an arrangement in $\mathbb{R}^3$ with rational equations by their sign vectors. It must decide with exact arithmetic whether a system of strict linear inequalities has a solution. Run it on these five arrangements in $\mathbb{R}^3$, with $1 \le i < j \le 3$ in each case:

- the braid arrangement $\mathcal{B}_3$, $x_i - x_j = 0$;
- the Shi arrangement $\mathcal{S}_3$, $x_i - x_j = 0$ and $x_i - x_j = 1$;
- the Catalan arrangement $\mathcal{C}_3$, $x_i - x_j = -1$, $0$ and $1$;
- the Linial arrangement, $x_i - x_j = 1$;
- the semiorder arrangement, $x_i - x_j = -1$ and $x_i - x_j = 1$.

Check that the numbers of regions are $6$, $16$, $30$, $7$ and $19$.
:::

::: exercise exr:zsl-pak-stanley {level=4 source=stanley2007}
This exercise proves @thm:zsl-pak-stanley. Let $R$ be a region of $\mathcal{S}_n$, let $x \in R$, and let $\lambda = \lambda(R)$. For $a \in [n]$ put
$$ C_a = \{ b < a : x_b < x_a \} \cup \{ b > a : x_b < x_a - 1 \} . $$

1. Show that $\lambda_a = \lvert C_a \rvert$ for each $a$.
2. Show that $\lambda_a$ is at most the number of $b$ with $x_b < x_a$. Conclude that $\lambda + (1, \dots, 1)$ is a parking function.
3. Show that if $s \in C_a$, then $C_s \cup \{s\} \subseteq C_a$. Conclude that if $\lambda_s$ is the largest entry of $\lambda$, then $s$ lies in no set $C_a$.
4. Let $s$ be the smallest index with the largest entry $\lambda_s$. Put $z_b = x_b$ for $b < s$ and $z_b = x_b + 1$ for $b > s$. Show that $C_s$ is the set of the $\lambda_s$ indices $b \neq s$ with the smallest $z_b$. Show that $\lambda$ determines $R$, by induction on $n$.
5. Conclude that the map of @thm:zsl-pak-stanley is a bijection.
:::

::: exercise exr:zsl-lean {level=2 lean=true}
In Lean, prove that the $n$ points $1, 2, \dots, n$ cut the line $\mathbb{R}$ into $n + 1$ regions. In the form below, a point $x$ off the points is sent to the number of the points strictly below $x$. The claim is that this number takes exactly the values $0, 1, \dots, n$.

```lean
import Mathlib

theorem regions_of_points (n : ℕ) :
    Set.range (fun x : {x : ℝ // ∀ j < n, x ≠ (j : ℝ) + 1} =>
      ((Finset.range n).filter (fun j : ℕ => (j : ℝ) + 1 < x)).card) = Set.Iic n := by
  sorry
```
:::

## Talk about it

- Explain to a friend why three lines through one point make $6$ regions and three lines in general position make $7$, with the polynomials of @sec:zsl-opening.
- *Teach it.* Show at a blackboard how one new line in @fig:zsl-add cuts old regions in two, and why the cut regions match the regions of the new line.
- The proof of @thm:zsl-zaslavsky never draws a region. Discuss which parts of the proof need the real numbers, and why the same count fails over $\mathbb{C}$.
- Project: Use `Regions` and `ShiLabel` of `examples/D13/regions` to label the $125$ regions of $\mathcal{S}_4$. Check that each parking function of length $4$ occurs once.
