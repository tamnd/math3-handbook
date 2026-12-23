---
title: Exercises
---

::: exercise exr:prc-permutation {level=1}
Let $T$ be a permutation of a set with $n$ points, and give each point the measure $\frac1n$. Show that each point of each set $A$ returns to $A$ infinitely often. Find $r_A$ for $A = \{x\}$, and check @eq:prc-kac.
:::

::: exercise exr:prc-doubling {level=1}
Find the law of the return time to $[0, \frac12)$ for the doubling map, and its mean.
:::

::: exercise exr:prc-integers {level=1}
Let $T(x) = x + 1$ on $\mathbb{Z}$ with the counting measure. Which step in the proof of @thm:prc-poincare fails? For which sets $A$ does each point of $A$ return infinitely often?
:::

::: exercise exr:prc-cat-square {level=1}
The cat map is ergodic, as Chapter 4 proves. Find the mean return time to the square $S = [0, \frac14)^2$. Show that a quarter of $S$ is back in $S$ after one step.
:::

::: exercise exr:prc-soon-sharp {level=2}
For each $N \ge 1$ find a system and a set $A$ with $\mu(A) = \frac1N$ and $\mu(A \cap T^{-n}A) = 0$ for $1 \le n < N$.
:::

::: exercise exr:prc-induced-ergodic {level=2}
Let the system be ergodic, invertible or not, and $\mu(A) > 0$. Show that $T_A$ with the measure $\mu_A$ is ergodic.
:::

::: exercise exr:prc-differences {level=2}
Let $\mu(A) > 0$, and let $n_1 < n_2 < \cdots$ be positive integers. Show that $\mu(A \cap T^{-(n_j - n_i)}A) > 0$ for some $i < j$.
:::

::: exercise exr:prc-vdw-finite {level=2}
Deduce @cor:prc-vdw-finite from @thm:prc-vdw.
:::

::: exercise exr:prc-colorings {level=2}
Find by hand all colorings of $1, \dots, 8$ by R and B with no progression of three terms in one color.
:::

::: exercise exr:prc-waiting {level=3}
Let the system be ergodic, invertible or not, and $\mu(A) > 0$. Show that $\int_X r_A \, d\mu = \frac12 \int_A r_A (r_A + 1) \, d\mu$.
:::

::: exercise exr:prc-aperiodic {level=3}
Let $(X, \mathcal{B}, \mu, T)$ be a standard system in which almost no point is periodic. Prove the conclusion of @thm:prc-rokhlin. First cover almost all of $X$ by countably many sets $F_i$ for which $F_i, T^{-1}F_i, \dots, T^{-(N-1)}F_i$ are pairwise disjoint.
:::

::: exercise exr:prc-conservative {level=3}
Let $T$ keep a σ-finite measure $\mu$.

1. Show that $T$ is conservative exactly if for each $A$ almost every point of $A$ returns to $A$ infinitely often.
2. Prove part 3 of @thm:prc-hopf.
:::

::: exercise exr:prc-divergence {level=3}
Let $T$ keep a σ-finite measure $\mu$, and let $f > 0$ be integrable with $\sum_{n \ge 0} f(T^n x) = \infty$ for almost every $x$. Show that $T$ is conservative.
:::

::: exercise exr:prc-cat-period {level=3}
The program finds that the period of the cat map on the grid is at most $3N$ for $N \le 300$. Prove that it is at most $N^2 - 1$ for each $N \ge 2$.
:::

::: exercise exr:prc-boshernitzan {level=4 source=boshernitzan1993}
Let $X$ be a metric space with $\mathcal{H}^\beta(X) < \infty$ for some $\beta > 0$ (@def:haus-measure), and let $T$ keep a probability measure on its Borel sets. Show that $\liminf_{n \to \infty} n^{1/\beta} d(T^n x, x) < \infty$ for almost every $x$. Use Kac's theorem for the pieces of a cover.
:::

::: exercise exr:prc-gallai {level=4 source=furstenbergweiss1978}
1. Let $T_1, \dots, T_l$ be homeomorphisms of a nonempty compact metric space $X$ that commute, and $\varepsilon > 0$. Show that there are $x \in X$ and $n \ge 1$ with $d(T_j^n x, x) < \varepsilon$ for $1 \le j \le l$.
2. Deduce Gallai's theorem. Let $F \subset \mathbb{Z}^d$ be finite, and color $\mathbb{Z}^d$ by $r$ colors. Then there are $a \in \mathbb{Z}^d$ and $n \ge 1$ such that $a + nF$ has one color.
:::

::: exercise exr:prc-vdw-compute {level=2 compute=true}
Write @alg:prc-vdw as a program. Find $W(2, 3)$, $W(3, 3)$ and $W(2, 4)$ with the longest colorings. Then let the color R avoid progressions of $3$ terms and the color B progressions of $k$ terms. Find the least $N$ for which this is impossible on $1, \dots, N$, for $k = 4, 5, 6$.
:::

::: exercise exr:prc-lean {level=2 lean=true}
State and prove in Lean: for a permutation $\sigma$ of a finite set and each point $x$ there is an $n \ge 1$ with $\sigma^n x = x$.
:::

## Talk about it

- Explain to a friend why a film of a gas that runs long enough shows the start again, and why nobody waits for it.
- Discuss in a group: after ten tosses without $000$, is $000$ due?
- Teach Kac's theorem with the columns of @fig:prc-kac, cut from paper.
- Project: animate a picture of your own under the cat map, and find sizes with a short period.
