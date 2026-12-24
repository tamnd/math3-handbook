---
title: Exercises
---

::: exercise exr:capm-third-card {level=1}
The cards are the 81 points of $\mathbb{F}_3^4$.

1. Which card completes a line with $(0, 1, 2, 1)$ and $(2, 1, 0, 0)$?
2. How many lines contain a given card?
3. At the end of a game 78 cards have been taken away as 26 lines. Show that the last three cards form a line. (What is the sum of all 81 points?)
:::

::: exercise exr:capm-bowl {level=1}
Show that the nine points $(a, b, a^2 + b^2)$ with $a, b \in \mathbb{F}_3$ are a cap set in $\mathbb{F}_3^3$. (For three elements with the sum 0, what is the sum of their squares?)
:::

::: exercise exr:capm-m-three {level=1}
List all monomials in $x_1, x_2, x_3$ with exponents at most 2 and total degree at most 2, and conclude that $M(3) = 10$. How many of the 27 monomials with exponents at most 2 have degree exactly 3?
:::

::: exercise exr:capm-product-rank {level=1}
Let $u, v, w$ be functions on the finite sets $A$, $B$ and $C$ with values in a field $F$, and let $T(x, y, z) = u(x) \, v(y) \, w(z)$. What is the slice rank of $T$? Give an example of a function with slice rank 1 that is not of this form.
:::

::: exercise exr:capm-all-functions {level=2}
Let $p$ be a prime and $n \ge 1$.

1. For $a \in \mathbb{F}_p^n$ find a polynomial with exponents at most $p - 1$ that is 1 at $a$ and 0 at all other points.
2. Show that each function $\mathbb{F}_p^n \to \mathbb{F}_p$ is given by exactly one polynomial with exponents at most $p - 1$.
3. Let $g : \mathbb{F}_p^n \to \mathbb{F}_p$ be 0 at all points except one. What is the total degree of its polynomial?
:::

::: exercise exr:capm-cauchy-davenport {level=2}
Let $p$ be a prime, and let $A, B \subseteq \mathbb{F}_p$ be nonempty. Let $A + B$ be the set of all sums $a + b$ with $a \in A$ and $b \in B$. Show that
$$ \lvert A + B \rvert \ge \min(p, \; \lvert A \rvert + \lvert B \rvert - 1) . $$

1. First let $\lvert A \rvert + \lvert B \rvert > p$. Show that $A + B = \mathbb{F}_p$.
2. Now let $\lvert A \rvert + \lvert B \rvert \le p$. Suppose that $A + B$ is contained in a set $C$ with $\lvert A \rvert + \lvert B \rvert - 2$ elements, and look at $\prod_{c \in C} (x + y - c)$.
:::

::: exercise exr:capm-double-cover {level=2}
Let $n \ge 1$. Now $m$ hyperplanes in $\mathbb{R}^n$, where the same hyperplane may occur more than once, cover each vertex of $\{0, 1\}^n$ except 0 at least twice, and they do not contain 0. Show that $m \ge n + 1$, and that $m = n + 1$ is possible.
:::

::: exercise exr:capm-permutation {level=2}
Let $p$ be a prime and $1 \le k < p$. Let $a_1, \dots, a_k \in \mathbb{F}_p$ be any elements, and let $b_1, \dots, b_k \in \mathbb{F}_p$ be different. Show that there is a permutation $\sigma$ of $\{1, \dots, k\}$ such that the sums $a_1 + b_{\sigma(1)}, \dots, a_k + b_{\sigma(k)}$ are all different [@alon2000].

1. Write the claim as a condition on $f = \prod_{i < j} (x_i - x_j)(a_i + x_i - a_j - x_j)$ on the grid $\{b_1, \dots, b_k\}^k$.
2. Use $\prod_{i < j} (x_j - x_i) = \sum_{\pi} \operatorname{sgn}(\pi) \, x_1^{\pi(1)} \cdots x_k^{\pi(k)}$, where $\pi$ goes through the bijections from $\{1, \dots, k\}$ to $\{0, \dots, k-1\}$, to find the coefficient of $x_1^{k-1} \cdots x_k^{k-1}$ in $f$.
:::

::: exercise exr:capm-line-counts {level=2}
Let $A \subseteq \mathbb{F}_3^n$ be a cap with $s$ points.

1. How many lines of $\mathbb{F}_3^n$ have exactly two, exactly one and no point in $A$?
2. Compare the numbers for the product cap $\{0, 1\}^2 \times \{0, 1\}^2$ and for the cap with 20 points in dimension 4.
3. A cap is *complete* if no point can be added to it. Show that the product of two complete caps is complete. Conclude that $\{0, 1\}^n$ is a complete cap for each $n \ge 1$, although it is not a largest one for $n \ge 3$.
:::

::: exercise exr:capm-matrix-rank {level=2}
Let $M : A \times B \to F$ be a matrix, with finite sets $A$ and $B$.

1. Show that the rank of $M$ is the smallest $r$ such that $M(x, y)$ is a sum of $r$ products $u(x) \, g(y)$. So the rank is the slice rank for two variables.
2. Let $C$ be a finite nonempty set, and let $T(x, y, z) = M(x, y)$ on $A \times B \times C$. What is the slice rank of $T$?
:::

::: exercise exr:capm-diagonal-k {level=2}
Let $k \ge 2$. For functions of $k$ variables on $A^k$ a slice is a product of a function of one variable and a function of the other $k - 1$ variables. Let $T : A^k \to F$ be nonzero exactly at the points $(x, x, \dots, x)$. Show by induction on $k$ that the slice rank of $T$ is $\lvert A \rvert$.
:::

::: exercise exr:capm-field-five {level=2}
Let $A \subseteq \mathbb{F}_5^n$ contain no three different points $x, y, z$ with $x + z = 2y$. Let $M_5(n)$ be the number of $\alpha \in \{0, 1, 2, 3, 4\}^n$ with $\alpha_1 + \dots + \alpha_n \le \frac{4n}{3}$.

1. Show that $\lvert A \rvert \le 3 M_5(n)$.
2. Compute $M_5(4)$ by hand, and compare the bound with $5^4$.
:::

::: exercise exr:capm-optimum {level=3}
Let $\varphi(u) = u^{-2/3} (1 + u + u^2)$ for $0 < u \le 1$.

1. Show that $\varphi$ has its minimum at the positive root $u_0$ of $4u^2 + u - 2 = 0$.
2. Show that $\varphi(u_0) = \frac 38 \big( 207 + 33 \sqrt{33} \big)^{1/3}$. (Use the equation for $u_0$ to write $\varphi(u_0)^3$ without higher powers of $u_0$.)
:::

::: exercise exr:capm-other-equations {level=3}
Let $p$ be a prime and $n \ge 1$.

1. Let $p \ge 5$. Find a set of $p^{n-1}$ points in $\mathbb{F}_p^n$ that contains no points $x, y, z$, different or not, with $x + y + z = 0$. Which step of the proof of @thm:capm-ellenberg-gijswijt fails for this equation?
2. Let $a, b, c \in \mathbb{F}_p$ be nonzero with $a + b + c = 0$. Let $A \subseteq \mathbb{F}_p^n$ contain no three different points with $ax + by + cz = 0$. Show that there is a number $\theta_p < p$, which depends only on $p$, with $\lvert A \rvert \le 3 \, \theta_p^n$.
:::

::: exercise exr:capm-more-values {level=3}
Let $D \ge 3$. We call three different vectors in $\{0, 1, \dots, D-1\}^n$ a sunflower if in each coordinate their values are all equal or all different. Let $\mathcal{F} \subseteq \{0, 1, \dots, D-1\}^n$ contain no sunflower.

1. Let $D = 3$. Show that $\lvert \mathcal{F} \rvert \le 3 M(n)$.
2. Show for all $D \ge 3$ that $\lvert \mathcal{F} \rvert \le \big( \frac D3 \cdot 2.7552 \big)^n$. (Choose three of the $D$ values at random in each coordinate.)
3. What does this give for $D = 4$, and why is it better than the trivial bound for every $D$?
:::

::: exercise exr:capm-olson {level=3}
Let $q_1, \dots, q_r$ be powers of the same prime $p$ with $q_i \ge 2$, let $G = \mathbb{Z}_{q_1} \times \dots \times \mathbb{Z}_{q_r}$, and let $m > \sum_{i=1}^{r} (q_i - 1)$. This exercise proves a theorem of J. Olson [@olson1969]: among any $m$ elements $g_1, \dots, g_m$ of $G$, repeated or not, there are one or more with the sum 0.

1. Let $q$ be a power of $p$. Show that for whole numbers $s \ge 1$ the number $\binom{s-1}{q-1}$ is 1 modulo $p$ if $q$ divides $s$, and 0 modulo $p$ otherwise. (Use $(1 + t)^q \equiv 1 + t^q$ modulo $p$.)
2. Let $a_1, \dots, a_m \ge 1$ be whole numbers. Find a polynomial $P \in \mathbb{F}_p[x_1, \dots, x_m]$ of total degree at most $q - 1$ that is 1 at the points $x \in \{0, 1\}^m$ with $\sum_j a_j x_j \equiv 0$ modulo $q$, and 0 at all other points of $\{0, 1\}^m$. (Look at the coefficient of $t^k$ in $\prod_j \big( 1 + x_j ((1 + t)^{a_j} - 1) \big)$.)
3. Prove the theorem with @thm:capm-nullstellensatz.
4. Let $q$ be a power of a prime. Show that a finite graph without loops with average degree above $2q - 2$ and largest degree at most $2q - 1$ contains a $q$-regular subgraph.
:::

::: exercise exr:capm-dimension-four {level=4 source=davismaclagan2003}
Show that a cap in $\mathbb{F}_3^4$ has at most 20 points. Suppose that $A$ is a cap with 21 points. The space has 40 classes of three parallel hyperplanes. For each class let $P$ be the number of pairs of points of $A$ in a common hyperplane of the class, and $T$ the number of triples.

1. Show that the sum of $P$ over all classes is $13 \binom{21}{2} = 2730$, and that the sum of $T$ is $4 \binom{21}{3} = 5320$.
2. Which numbers of points can the three hyperplanes of a class have? Compute $3T - 16P$ in all cases.
3. Conclude that each class has the numbers $9, 9, 3$ or $7, 7, 7$, and find a contradiction.
:::

::: exercise exr:capm-compute-m {level=2 compute=true}
Write a program for $M(n)$ with exact whole numbers.

1. Find all digits of $M(100)$, and check its root in the table of @sec:capm-computing.
2. For which $n$ with $2 \le n \le 100$ is $M(n)^{1/n}$ smaller than $M(n-1)^{1/(n-1)}$? Explain the pattern.
3. What is the largest $n$ for which $3M(n)$ is more than one percent of $3^n$?
:::

::: exercise exr:capm-lean {level=2 lean=true}
State and prove in Lean with Mathlib: each set of 5 points of the plane over the field `ZMod 3` contains three different points with the sum 0. The plane has only $2^9 = 512$ subsets, and 126 of them have 5 points, so a complete check by the kernel is possible.
:::

## Talk about it

- The proof for cap sets never looks at the shape of a cap. It uses only one fact: the equation $x + y + z = 0$ has no solutions in it but the trivial ones. Is this a strength or a weakness of the method?
- *Teach it.* Give a group the 27 cards with the same filling. Let them find the largest set without a line that they can. Then show the count of pairs in planes from @prop:capm-small-caps with their best set, and let them find where 10 cards would fail.
- Project: Write a search for large caps in dimension 5 that uses a symmetry group. Choose a group of linear maps, and build caps only from whole orbits. How near to 45 do you come, and how much faster is the search?
