---
title: Exercises
---

::: exercise exr:ldec-weight {level=1}
Let $k = 4$. Find the $(1, k - 1)$-weighted degree of $x^3 y^2$. Which monomials have the weighted degree 3?
:::

::: exercise exr:ldec-count-six {level=1}
Let $k = 3$. Count the monomials of weighted degree at most 6, and compare with the estimate in @eq:ldec-count.
:::

::: exercise exr:ldec-johnson-sixteen {level=1}
Compute $n - \sqrt{n(k - 1)}$ for $\operatorname{RS}_q[16, 2]$. Then compute $J_{16}(15/16)$. Which is the largest radius $e$ that each of them allows for $q = 16$?
:::

::: exercise exr:ldec-count-lower {level=2}
Let $k \ge 2$ and $D \ge 0$. Prove that $N_k(D) \ge (m + 1)(D + 1) - (k - 1)m(m + 1)/2$ for every integer $m \ge 0$. For which $m$ is this an equality?
:::

::: exercise exr:ldec-welch {level=2}
Let $1 < k \le n$ and $t = \lfloor (n - k)/2 \rfloor$. Let $\deg f < k$, and suppose that $f(\alpha_i) \ne y_i$ for at most $t$ indices $i$. Let $(E, N)$ be a solution of @eq:bwd-welch. Deduce $N = fE$ from @prop:ldec-divides.
:::

::: exercise exr:ldec-product {level=2}
Let $P, Q \in F[x, y]$ be nonzero with the multiplicities $r$ and $s$ at $(a, b)$. Prove that $PQ$ has the multiplicity $r + s$ there.
:::

::: exercise exr:ldec-range-better {level=2}
Prove that $J_q(\delta) \ge \delta/2 + \delta^2/(8\theta)$ for $0 \le \delta \le \theta$.
:::

::: exercise exr:ldec-tree {level=2}
Run @alg:ldec-roth-ruckenstein by hand for $k = 2$ on $Q = (y - 1 - x)(y - 1 - 2x)(y - 3)$ over $\mathbb{F}_5$. How many calls are there for each $s$?
:::

::: exercise exr:ldec-unfold {level=2}
A word of a folded Reed-Solomon code with the parameters $n$, $k$ and $m$ has $e$ wrong letters of its $n/m$ letters. Show how @alg:ldec-gs finds the message if $e/(n/m) < 1 - \sqrt{(k - 1)/n}$ and $k \ge 2$.
:::

::: exercise exr:ldec-lean {level=2 lean=true}
In Lean 4 with Mathlib, let $p \ne 0$ be a polynomial over a field, and let $a$ be a root of multiplicity at least $r$. Prove that $(x - a)^r$ divides $p$, by `Polynomial.le_rootMultiplicity_iff`. Mathlib gives the polynomial 0 the root multiplicity 0. Which direction of the equivalence is then false for $p = 0$?
:::

::: exercise exr:ldec-mean {level=3}
Let $c_1, \dots, c_M$ be words of $A^n$ in pairs at distance at least $d$, with $1 \le d \le \theta n$. Let $y \in A^n$, and let $e$ be the mean of the $M$ distances $d(c_i, y)$. Prove the first inequality of @eq:ldec-johnson for this $e$, if $e < n J_q(d/n)$. Why does the proof not give the bound $qdn$?
:::

::: exercise exr:ldec-random-linear {level=3}
Let $0 < \rho < \theta$, $0 < \varepsilon < 1 - h_q(\rho)$, $k = \lfloor (1 - h_q(\rho) - \varepsilon)n \rfloor \ge 1$ and $s = \lceil 1/\varepsilon \rceil + 1$. Choose a matrix $G \in \mathbb{F}_q^{k \times n}$ uniformly at random. Prove that with probability at least $1 - q^{-\varepsilon n}$ every ball of radius $\lfloor \rho n \rfloor$ contains $mG$ for fewer than $q^s$ messages $m \in \mathbb{F}_q^k$.
:::

::: exercise exr:ldec-list-count {level=3}
Let $k \ge 2$ and let $t$ be a positive integer with $t^2 > 2n(k - 1)$. Prove without any polynomial $Q$ that at most $2n/t$ polynomials of degree less than $k$ agree with $y$ in at least $t$ places.
:::

::: exercise exr:ldec-soft {level=3}
Let $k \ge 2$. To each pair $(\alpha_i, \beta)$ with $\beta \in \mathbb{F}_q$ let an integer $m_{i\beta} \ge 0$ be given. Let $Q \ne 0$ have weighted degree at most $D$ and multiplicity at least $m_{i\beta}$ at $(\alpha_i, \beta)$ for all $i$ and $\beta$.

1. Prove that $y - f(x)$ divides $Q$ if $\deg f < k$ and $\sum_i m_{i, f(\alpha_i)} > D$.
2. How many linear conditions are there? Which $m_{i\beta}$ give @thm:ldec-multiplicity?
:::

::: exercise exr:ldec-compute {level=3 compute=true}
For $(n, k) = (16, 2)$, $(32, 4)$, $(64, 4)$ and $(255, 32)$ run @alg:ldec-parameters for $r = 1, \dots, 400$. For each radius that occurs, give the least $r$. Compare with $n - \sqrt{n(k - 1)}$. Then decode a random word of $\operatorname{RS}_{16}[16, 2]$ with 11 errors (seed 1), and print the list.
:::

::: exercise exr:ldec-paper {level=4 source=guruswamisudan1999}
Let $T \subseteq \mathbb{F}_q^2$ be a set of $N \ge 1$ points, where several points may have the same first coordinate. Let $k \ge 2$, and let $t$ be a positive integer with $t^2 > N(k - 1)$.

1. Give explicit $r$ and $D$ with two properties. First, there is a polynomial $Q \ne 0$ of weighted degree at most $D$ with multiplicity at least $r$ at each point of $T$. Second, $y - f(x)$ divides each such $Q$ if $\deg f < k$ and the graph of $f$ contains at least $t$ points of $T$.
2. Prove that there are fewer than $Nt$ such $f$.
3. Find the choice of the parameters in the paper, and compare it with yours.
:::
