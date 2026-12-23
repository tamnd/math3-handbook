---
title: Exercises
---

::: exercise exr:fmr-five {level=1}
Find a subset of $\{1, \dots, 9\}$ with five elements and no progression of three terms. Check it by the pairs of elements with the same parity.
:::

::: exercise exr:fmr-digits {level=1}
Compute the upper density of the multiples of $3$, and of the set of the positive integers with an even number of decimal digits. What is the upper Banach density of the second set?
:::

::: exercise exr:fmr-longer-blocks {level=1}
Let $E$ be the union of the intervals $[m^3, m^3 + m^2]$ with $m \ge 1$. Compute both densities, and compare them with @ex:fmr-blocks.
:::

::: exercise exr:fmr-density-zero {level=1}
Let $E$ be the set of the numbers $4^k + j \cdot 2^k$ with $k \ge 1$ and $0 \le j < k$. Show that $E$ contains progressions of each length, and that $d^*(E) = 0$.
:::

::: exercise exr:fmr-base-three {level=2}
Prove that the set $S$ of @ex:fmr-base-three contains no progression of three terms.
:::

::: exercise exr:fmr-finite-back {level=2}
Prove @thm:fmr-szemeredi, with its statement on the set of all $a$, from @cor:fmr-finite.
:::

::: exercise exr:fmr-van-der-waerden {level=2}
Derive van der Waerden's theorem (@thm:prc-vdw) from @thm:fmr-szemeredi. What do you get in addition? Is this a new proof of van der Waerden's theorem?
:::

::: exercise exr:fmr-rotation {level=2}
Let $T$ be the rotation by an irrational $\alpha$ and $A = [0, \delta)$ with $0 < \delta \le \frac12$. Without @thm:fmr-compact compute the limit of the means in @eq:fmr-positive for each $k \ge 2$. Compare it with the limit for a weakly mixing map.
:::

::: exercise exr:fmr-more-than-half {level=2}
Let $d^*(E) > \frac12$. Prove that $E \cap (E - n) \ne \emptyset$ for each integer $n$. Show that $\frac12$ cannot be replaced by a smaller number.
:::

::: exercise exr:fmr-one-is-enough {level=2}
Let $\delta > 0$, and suppose that $r_3(N) < \delta N$ for one $N$. Prove that $r_3(M) < \delta M$ for all large $M$. Use $r_3(27) = 11$ to find an $M_0$ such that $r_3(M) < 0.41 \, M$ for all $M \ge M_0$.
:::

::: exercise exr:fmr-squares {level=3}
Let $(X, \mathcal{B}, \mu, T)$ be a system and $\mu(A) > 0$. Prove that there is an $n \ge 1$ with $\mu(A \cap T^{-n^2}A) > 0$. Use the measure of @thm:kpm-herglotz for the function $1_A$ and Weyl's theorem on polynomials (@thm:uqe-weyl-polynomial). What follows for a set $E$ of integers with $d^*(E) > 0$?
:::

::: exercise exr:fmr-syndetic {level=3}
Let $T$ be ergodic and $\mu(A) > 0$. Prove that the set of the $n \ge 1$ with $\mu(A \cap T^{-n}A \cap T^{-2n}A) > 0$ is syndetic. (Hint: study the averages of @thm:fmr-roth over intervals $[M, M + N)$.)
:::

::: exercise exr:fmr-skew {level=3}
Prove that the skew product $F(x, y) = (x + \alpha, y + x)$ is a compact extension of the σ-algebra of the first coordinate. Prove that $F$ does not have discrete spectrum, by a look at one orbit in $L^2$.
:::

::: exercise exr:fmr-product {level=3}
Let $T$ be an ergodic and $S$ a weakly mixing map, both invertible on standard spaces. Prove that $T \times S$ is ergodic, and that it is a weakly mixing extension of the σ-algebra $\mathcal{Y}$ of the first coordinate.
:::

::: exercise exr:fmr-many {level=4 source=varnavides1959}
Let $\delta > 0$. Prove that there are $c > 0$ and $N_0$ such that for $N \ge N_0$ each subset of $\{1, \dots, N\}$ with at least $\delta N$ elements contains at least $c N^2$ progressions of three terms. (Hint: count the progressions of $m$ terms that meet $A$ in many points, for a fixed $m$.)
:::

::: exercise exr:fmr-commuting {level=4 source=furstenbergkatznelson1978}
Use the theorem of Furstenberg and Katznelson, which this volume does not prove: *if $T_1, \dots, T_k$ are invertible maps that commute and keep the probability measure $\mu$, and $\mu(A) > 0$, then $\liminf_{N} \frac1N \sum_{n=1}^{N} \mu(T_1^{-n}A \cap \dots \cap T_k^{-n}A) > 0$.*

1. Derive @thm:fmr-multiple-recurrence for invertible maps.
2. For $E \subseteq \mathbb{Z}^d$ let $d^*(E)$ be the upper limit, as $N \to \infty$, of the largest share of $E$ in a cube $M + [0, N)^d$ with $M \in \mathbb{Z}^d$. Let $d^*(E) > 0$, and let $V \subseteq \mathbb{Z}^d$ be finite. Prove that there are $a \in \mathbb{Z}^d$ and $n \ge 1$ with $a + nv \in E$ for all $v \in V$.
3. So a set $E \subseteq \mathbb{Z}^2$ with $d^*(E) > 0$ contains a corner $(a, b), (a + n, b), (a, b + n)$ with $n \ge 1$. Derive Roth's theorem from this. (Hint: $a + 2b$.)
:::

::: exercise exr:fmr-compute {level=2 compute=true}
Compute $r_3(N)$ for $N \le 40$, with one largest set for each value. For which $N$ is $r_3(N) > r_3(N-1)$? What does the largest set for $N = 40$ have to do with @ex:fmr-base-three?
:::

::: exercise exr:fmr-lean {level=2 lean=true}
Prove in Lean with Mathlib that $r_3(9) = 5$. Mathlib calls the largest size of a subset of $\{0, \dots, n - 1\}$ with no progression of three terms `rothNumberNat n`.
:::

## Talk about it

A friend says: "There are infinitely many primes. So Szemerédi's theorem shows that they contain progressions of each length." What is wrong? For which sets of primes would the argument work, and why is there no such set?
