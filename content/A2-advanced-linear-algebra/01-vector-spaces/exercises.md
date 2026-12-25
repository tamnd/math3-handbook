---
title: Exercises
---

::: exercise exr:fld-arithmetic {level=1}
1. In $\mathbb{F}_5$, compute $3 + 4$, $3 \cdot 4$, $3 - 4$ and $2^{-1}$, and solve $3x + 4 = 1$.
2. Write the inverses of $1, \dots, 6$ in $\mathbb{F}_7$.
3. Compute $2^6$ and $3^6$ in $\mathbb{F}_7$.
:::

::: exercise exr:fld-solve-f5 {level=1}
1. Solve $x + y + z = 0$, $x + 2y + 3z = 1$, $x + 3y + 4z = 2$ over $\mathbb{F}_5$.
2. Find all solutions of $x + y + z = 1$, $x + 2y = 0$ over $\mathbb{F}_3$. How many are there?
3. Solve $2x + 3y = 1$, $4x + y = 3$ over $\mathbb{Q}$, over $\mathbb{F}_5$ and over $\mathbb{F}_7$.
:::

::: exercise exr:fld-plane-design {level=1}
Let $q$ be the number of elements of a finite field $F$, and consider the plane $F^2$.

1. Show that each line has $q$ points.
2. Show that $q + 1$ lines pass through each point.
3. Each pair of points lies on exactly one line. Check this count for $q = 3$: the number of pairs of points equals the number of lines times the number of pairs on each line.
:::

::: exercise exr:fld-euclid-inverses {level=2}
1. Run @alg:fld-inverse-mod-p by hand to find the inverse of 17 modulo 101. Write the remainders and the coefficients $s$ at each step.
2. Find the inverse of 7 in $\mathbb{F}_{31}$.
3. Show that the loop of @alg:fld-inverse-mod-p keeps $r_i \equiv s_i a \pmod n$ true at each step.
:::

::: exercise exr:fld-dim-hom {level=2}
1. Find $\dim \operatorname{Hom}(\mathbb{R}^2, \mathcal{P}_3)$ and $\dim \operatorname{End}(\mathbb{R}^{2 \times 2})$.
2. How many linear maps are there from $\mathbb{F}_2^2$ to $\mathbb{F}_2^3$?
3. Of the 16 operators on $\mathbb{F}_2^2$, how many are invertible? Count the invertible operators on $\mathbb{F}_q^2$ in general.
:::

::: exercise exr:fld-q-sqrt2-field {level=2}
1. Find the inverse of $3 + \sqrt{2}$ in $\mathbb{Q}(\sqrt{2})$.
2. Show that $1$, $\sqrt{2}$ is a basis of $\mathbb{Q}(\sqrt{2})$ over $\mathbb{Q}$.
3. Let $c = \sqrt[3]{2}$. Show that the set of the numbers $a + bc$ with rational $a$, $b$ is not closed under multiplication: prove that $c^2$ is not of this form. You may use that $c$ is irrational.
:::

::: exercise exr:fld-rank-mod-p {level=2}
Let $A = \begin{bmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \\ 7 & 8 & 10 \end{bmatrix}$.

1. Find $\det A$ and the rank of $A$ over $\mathbb{Q}$.
2. For which primes $p$ is the rank of $A$ over $\mathbb{F}_p$ smaller? Find that rank.
3. Explain why the rank of an integer matrix over $\mathbb{F}_p$ is never larger than its rank over $\mathbb{Q}$.
:::

::: exercise exr:fld-gaussian-binomial {level=3}
Write $\binom{n}{k}_q$ for the number @eq:fld-gaussian-binomial.

1. Show that $\binom{n}{k}_q = \binom{n}{n - k}_q$ from the formula.
2. Let $H$ be the subspace $x_n = 0$ of $\mathbb{F}_q^n$. Count the subspaces $W$ of dimension $k$ according to whether $W \subseteq H$, and prove that $\binom{n}{k}_q = \binom{n - 1}{k}_q + q^{n - k}\binom{n - 1}{k - 1}_q$.
3. Find the total number of subspaces of $\mathbb{F}_2^3$, of all dimensions.
:::

::: exercise exr:fld-r-over-q {level=3}
1. Show that $1$, $\sqrt{2}$, $\sqrt{3}$ are independent over $\mathbb{Q}$.
2. Show that $\ln 2$ and $\ln 3$ are independent over $\mathbb{Q}$.
3. Show that the numbers $\ln p$, for $p$ prime, form an independent family over $\mathbb{Q}$, and conclude again that $\mathbb{R}$ is infinite-dimensional over $\mathbb{Q}$.
:::

::: exercise exr:fld-four-elements {level=3}
Let $\mathbb{F}_4 = \{0, 1, a, a + 1\}$, where elements add as vectors over $\mathbb{F}_2$ with the basis $1$, $a$, and multiply by the usual rules and $a^2 = a + 1$.

1. Write the multiplication table, and find the inverse of each nonzero element.
2. Explain why $\mathbb{Z}/4\mathbb{Z}$ is not a field, although it also has 4 elements.
3. Use the tower law to show that a field with 8 elements contains no field with 4 elements, and that a field with 16 elements contains no field with 8 elements.
:::

::: exercise exr:fld-complements {level=3}
1. Let $U$ be a subspace of $V$. Use @thm:fld-basis-exists to prove that $U$ has a complement $W$, with $V = U \oplus W$.
2. Show that a line through the origin in $\mathbb{R}^2$ has infinitely many complements.
3. How many complements does a line through the origin in $\mathbb{F}_2^2$ have? And in $\mathbb{F}_q^2$?
:::

::: exercise exr:fld-hamel-cauchy {level=4 source=hamel1905}
A function $f \colon \mathbb{R} \to \mathbb{R}$ is additive when $f(x + y) = f(x) + f(y)$ for all $x$, $y$.

1. Show that an additive $f$ has $f(qx) = qf(x)$ for each rational $q$, so it is $\mathbb{Q}$-linear.
2. Show that an additive $f$ that is continuous is $f(x) = cx$ with $c = f(1)$.
3. Let $(h_i)_{i \in I}$ be a Hamel basis with $h_1 = 1$, and let $f$ be the $\mathbb{Q}$-linear map with $f(h_1) = 1$ and $f(h_i) = 0$ for $i \neq 1$. Show that $f$ is additive and not continuous.
4. Show that an additive function that is continuous at one point is continuous everywhere. Conclude that the $f$ of part 3 is continuous at no point.
:::

::: exercise exr:fld-dehn {level=4 source=aigner2018}
Hilbert's third problem asks whether a regular tetrahedron can be cut into finitely many polyhedral pieces that fit together to form a cube of the same volume. Max Dehn proved in 1900 that the answer is no. Take two facts as given. First, the dihedral angle $\theta = \arccos(1/3)$ of the regular tetrahedron is not a rational multiple of $\pi$. Second, let $f \colon \mathbb{R} \to \mathbb{Q}$ be $\mathbb{Q}$-linear with $f(\pi) = 0$, and let $D_f(P) = \sum_e \ell(e) f(\theta_e)$, summed over the edges $e$ of $P$ with length $\ell(e)$ and dihedral angle $\theta_e$. Then $D_f$ is the same for two polyhedra cut into the same pieces [@aigner2018, Chapter 10].

1. Show that $\pi$ and $\theta$ are independent over $\mathbb{Q}$, and use @thm:fld-basis-exists and @thm:fld-free-on-basis to find a $\mathbb{Q}$-linear $f$ with $f(\pi) = 0$ and $f(\theta) = 1$.
2. Find $D_f$ of a cube.
3. Find $D_f$ of the regular tetrahedron with edge 1, and conclude.
:::

::: exercise exr:fld-count-subspaces-f2 {level=2 compute=true}
Use `CountSubspaces` and `GaussianBinomial` of `examples/A2/field` to tabulate the number of subspaces of each dimension of $\mathbb{F}_2^n$ for $n = 1, \dots, 6$. Check that the two agree, and find the total number of subspaces of $\mathbb{F}_2^n$ for each $n$. How does the time of the brute force grow with $n$ for $k = n/2$?
:::

::: exercise exr:fld-lean-zmod5 {level=1 lean=true}
In Lean with Mathlib, `ZMod 5` is the field $\mathbb{F}_5$, and the tactic `decide` checks a statement about its finitely many elements by computation. Prove with `decide` that $3 \cdot 2 = 1$ and $3 + 4 = 2$ in `ZMod 5`, that every nonzero element of `ZMod 5` has an inverse, that some nonzero element of `ZMod 4` has none, and that $a^5 = a$ for every $a$ in `ZMod 5`.
:::

::: lean exr:fld-lean-zmod5
:::
