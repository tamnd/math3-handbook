---
title: Exercises
---

::: exercise exr:uqe-permutation {level=1}
Let $T$ be a permutation of a finite set $X$. Find $M(X, T)$ and its ergodic measures. When is $T$ uniquely ergodic?
:::

::: exercise exr:uqe-three-ergodic {level=1}
Name three ergodic measures of the doubling map. Which pairs of them are mutually singular?
:::

::: exercise exr:uqe-fibonacci-word {level=1}
Write the first ten letters of the infinite word that begins with each $\zeta^n(a)$ of @ex:uqe-fibonacci. What is the share of $a$ among them?
:::

::: exercise exr:uqe-torus-rotation {level=1}
Is the rotation of $\mathbb{T}^2$ by $(\sqrt2, 2\sqrt2)$ uniquely ergodic? If not, find an invariant function in $C(\mathbb{T}^2)$ that is not constant.
:::

::: exercise exr:uqe-constant-limit {level=2}
Let $T : X \to X$ be continuous on a compact metric space. Prove that $T$ is uniquely ergodic exactly if for each $f \in C(X)$ there is a number $c(f)$ with $A_N f(x) \to c(f)$ for each $x \in X$. The convergence is not assumed to be uniform.
:::

::: exercise exr:uqe-no-limit {level=2}
Find a point of $\Sigma_2$ that is generic for no measure. Describe two measures that are limits of subsequences of $\frac1N \sum_{n<N} \delta_{\sigma^n x}$.
:::

::: exercise exr:uqe-odometer-mixing {level=2}
Prove that the odometer in base $2$ is minimal and not weakly mixing. Find an eigenfunction for the eigenvalue $e^{2\pi i / 8}$.
:::

::: exercise exr:uqe-powers-of-three {level=2}
For $n \le 1000$ the numbers $3^{n^2}$ have the leading digits $1$ to $9$ with the counts $309, 173, 132, 88, 71, 74, 64, 51, 38$. What are the limit shares? Which count is farthest from the law?
:::

::: exercise exr:uqe-thue-morse-matrix {level=2}
1. Find the matrix $Q$ of the Thue-Morse substitution, its eigenvalues, its Perron vector and the frequencies of the letters.
2. Write the rows $\zeta_3(w)$ for the six words of length $3$, and prove with them that all six have the frequency $\frac16$.
:::

::: exercise exr:uqe-uncountable {level=3}
Prove that the doubling map has uncountably many ergodic measures in $M(\mathbb{T}, T)$.
:::

::: exercise exr:uqe-circle-homeo {level=3}
Let $f$ be a homeomorphism of the circle that keeps the orientation and has an irrational rotation number $\rho$. By @thm:erg-circle-homeo it has exactly one invariant measure $\mu$.

1. Prove that $\mu(\{x\}) = 0$ for each point $x$.
2. Let $h(x) = \mu([0, x)) \bmod 1$. Prove that $h$ is continuous and that $h \circ f = R_\rho \circ h$.
3. Prove that $f$ is minimal exactly if $h$ is a homeomorphism.
:::

::: exercise exr:uqe-linear-term {level=3}
Let $n^2\alpha$ with $n \ge 0$ be equidistributed modulo $1$. Prove that $n^2 \alpha + n\beta$ is equidistributed modulo $1$ for each real $\beta$. Use one skew product for all $\beta$, and show that the averages of $e^{2\pi i l (n^2 \alpha + n\beta)}$ over $n < N$ tend to $0$ uniformly in $\beta$, for each integer $l \ne 0$.
:::

::: exercise exr:uqe-word-count {level=3}
Let $P(l)$ be the number of words of length $l$ in the language of the Thue-Morse substitution.

1. Prove that $P(l) \le 8l$ for each $l \ge 1$.
2. Prove that $P(2j) = P(j) + P(j + 1)$ and $P(2j + 1) = 2P(j + 1)$ for $j \ge 2$.
3. Find $P(l)$ for $l \le 8$.
:::

::: exercise exr:uqe-skew-k {level=3}
Let $\alpha$ be irrational and $k \ne 0$ an integer. Prove that Lebesgue measure is ergodic for $F(x, y) = (x + \alpha, y + kx)$ on $\mathbb{T}^2$. What are all invariant measures of $F$?
:::

::: exercise exr:uqe-minimal-torus {level=4 source=furstenberg1961}
Prove @thm:uqe-minimal-torus. Let $q_1 = 1000$ and $q_{i+1} = 1000^{i+1} q_i$, and let $\alpha = \sum_{i \ge 1} \frac{1}{q_i}$. Let $g_i : \mathbb{T} \to [0, 1]$ be the function of period $\frac{1}{q_i}$ that is a tent of height $1$ on $[0, \frac{100^{-i}}{q_i}]$ and $0$ on the rest of $[0, \frac{1}{q_i}]$.

1. Show that $G = \sum_i g_i$ is finite almost everywhere, and that $\sum_i (g_i \circ R_\alpha - g_i)$ converges uniformly to a continuous function $c$.
2. Show that $m$ is not ergodic for $F(x, y) = (x + \alpha, y + c(x))$.
3. Suppose that $F$ is not minimal. Find an integer $l \ge 1$ and a continuous $h : \mathbb{T} \to \mathbb{T}$ with $h(x) = l \, G(x) \bmod 1$ almost everywhere.
4. Show that this is impossible.
:::

::: exercise exr:uqe-minimal-subshift {level=4 source=oxtoby1952}
Prove @thm:uqe-minimal-subshift. Take $n_i = 2^{i+3}$ in @eq:uqe-oxtoby, and let $X$ be the set of the two-sided sequences whose finite words all occur in some $A_i$ or $B_i$.
:::

::: exercise exr:uqe-discrepancies {level=2 compute=true}
Compute the star discrepancy of $n^2\sqrt2$, $n^2\pi$ and $n^3\sqrt2$ modulo $1$ for $N = 10^2, 10^3, \dots, 10^6$. Fit a line to $\log D_N^*$ against $\log N$ and give the three slopes. How do you get enough digits of $n^3\sqrt2 \bmod 1$?
:::

::: exercise exr:uqe-lean {level=2 lean=true}
Prove in Lean with Mathlib that a convex combination of two invariant probability measures is an invariant probability measure.
:::

## Talk about it

A program draws a level histogram of $10^6$ points of an orbit. A friend says: "So the map is uniquely ergodic." What does the histogram support? What would you prove next?
