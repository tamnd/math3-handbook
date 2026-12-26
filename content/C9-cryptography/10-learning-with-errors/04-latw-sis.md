---
title: Short integer solutions
---

The running lattice is the set of integer points $(x, y)$ with $3x - y \equiv 0 \pmod{11}$. It is the solution set of one linear equation modulo $11$. Take more equations and more unknowns, choose the coefficients at random, and ask for a short solution. This is the problem on which Ajtai built the first lattice cryptography in 1996, and it is the first of the two average-case problems of this chapter.

## The problem

Fix a dimension $n$, a modulus $q$, the number $m$ of columns and a bound $\beta$. For an $n \times m$ matrix $A$ with entries in $\mathbb{Z}_q = \mathbb{Z}/q\mathbb{Z}$ put
$$ \Lambda_q^{\perp}(A) = \{ z \in \mathbb{Z}^m : Az \equiv 0 \pmod q \} . $$ {#eq:latw-perp}

::: definition def:latw-sis (The SIS problem)
In the **short integer solution problem** $\mathrm{SIS}_{n, q, \beta, m}$ the input is a matrix $A \in \mathbb{Z}_q^{n \times m}$ with independent uniform entries. The task is to find $z \in \mathbb{Z}^m$ with $Az \equiv 0 \pmod q$ and $0 < \lvert z \rvert \le \beta$.
:::

The set @eq:latw-perp is a subgroup of $\mathbb{Z}^m$ that contains $q\mathbb{Z}^m$, so it is a lattice of full rank in $\mathbb{R}^m$, and the SIS problem asks for a short nonzero vector of it. Its determinant is its index in $\mathbb{Z}^m$, by @prop:fab-index-det. The map $z \mapsto Az \bmod q$ sends $\mathbb{Z}^m$ onto the column space of $A$, with the kernel $\Lambda_q^{\perp}(A)$. So if the columns of $A$ span $\mathbb{Z}_q^n$, then $\det \Lambda_q^{\perp}(A) = q^n$. For a prime $q$ and $m \ge n$ this holds for all but a small part of the matrices.

The running lattice is $\Lambda_{11}^{\perp}(A)$ for the $1 \times 2$ matrix $A = (3, -1)$, with $n = 1$, $m = 2$ and $q = 11$. Its determinant is $11 = q^n$, and its shortest vectors $\pm(1, 3)$ solve $\mathrm{SIS}_{1, 11, \beta, 2}$ for every $\beta \ge \sqrt{10}$.

Two remarks fix the range of the bound. If $\beta \ge q$, the vector $(q, 0, \ldots, 0)$ is a solution for every $A$, so the problem is interesting only for $\beta < q$. If $\beta$ is too small, there may be no solution at all. A pigeonhole argument shows how large $\beta$ must be.

::: proposition prop:latw-sis-exists (Solutions exist)
If $m > n \log_2 q$, then every $A \in \mathbb{Z}_q^{n \times m}$ has a solution $z \in \{-1, 0, 1\}^m$, $z \ne 0$, so $\mathrm{SIS}_{n, q, \beta, m}$ has a solution whenever $\beta \ge \sqrt m$.
:::

::: proof
There are $2^m$ vectors $x \in \{0, 1\}^m$ and only $q^n < 2^m$ values of $Ax \bmod q$. So two vectors $x \ne x'$ have $Ax \equiv Ax'$. Then $z = x - x'$ is nonzero, has entries in $\{-1, 0, 1\}$, and satisfies $Az \equiv 0$ and $\lvert z \rvert \le \sqrt m$.
:::

Minkowski's bound @cor:latw-shortest gives a second answer, $\lambda_1(\Lambda_q^{\perp}(A)) \le \sqrt m \, q^{n/m}$, which is useful when $m$ is close to $n$. Neither argument says how to find the short vector. The pigeonhole proof compares $2^m$ vectors, and $m$ is in the hundreds.

::: example ex:latw-sis (A small instance)
Take $n = 1$, $q = 11$, $m = 4$ and $A = (1, 2, 4, 7)$. Here $m = 4 > \log_2 11 = 3.46$, so a solution with entries in $\{-1, 0, 1\}$ exists. Indeed $4 + 7 = 11$, so $z = (0, 0, 1, 1)$ works, with $\lvert z \rvert = \sqrt 2$. The sums of the $16$ subsets of $\{1, 2, 4, 7\}$ give at most $11$ residues, and the subsets $\{4, 7\}$ and $\emptyset$ collide at $0$. The pair $\{1, 2, 4\}$ and $\{7\}$ also collides, at $7$, and gives the solution $(1, 1, 1, -1)$ of length $2$.
:::

## A hash function from SIS

A solution of SIS is a collision of a linear map. That makes SIS the security assumption of a hash function, which Ajtai proposed with his theorem [@ajtai1996].

::: proposition prop:latw-ajtai-hash (Ajtai's hash function)
Let $m > n \log_2 q$, and for $A \in \mathbb{Z}_q^{n \times m}$ let $f_A \colon \{0, 1\}^m \to \mathbb{Z}_q^n$ be $f_A(x) = Ax \bmod q$.

(a) $f_A$ compresses: it has $2^m$ inputs and only $q^n < 2^m$ outputs, so it is not injective.

(b) A collision $f_A(x) = f_A(x')$ with $x \ne x'$ gives the solution $x - x'$ of $\mathrm{SIS}_{n, q, \sqrt m, m}$.

(c) Conversely, a solution $z \in \{-1, 0, 1\}^m$ of $Az \equiv 0$ gives a collision of $f_A$.
:::

The proof is @exr:latw-ajtai-hash. So finding collisions of $f_A$ for a random $A$ is as hard as solving SIS on the vectors with entries in $\{-1, 0, 1\}$. Section 4.3 of this volume defines collision resistance for families of hash functions. In its terms, (b) says that the family $\{f_A\}$ is collision resistant if $\mathrm{SIS}_{n, q, \sqrt m, m}$ is hard. With $n = 64$, $q = 257$ and $m = 1024$, the key $A$ has $65536$ entries modulo $257$, more than half a million bits, and $f_A$ maps $1024$ bits to $64$ numbers modulo $257$, about $512$ bits. The function is slow and its key is large, but it is a hash function whose security rests on a lattice problem.

## Ajtai's theorem

How hard is SIS? A random instance could in principle be easy, as the random basis of $\mathbb{Z}^n$ in @pit:latw-hard-instances was. Ajtai proved that this does not happen: solving SIS on average, for random $A$, is at least as hard as solving a lattice problem on every lattice. Later work improved the factors, and we state the theorem in the form of Micciancio and Regev, as Peikert's survey gives it [@ajtai1996; @micciancioregev2007; @peikert2016].

::: theorem thm:latw-ajtai (Ajtai's theorem)
Let $m = m(n)$ be bounded by a polynomial in $n$, let $\beta = \beta(n) > 0$, and let $q \ge \beta \cdot p(n)$ for a suitable polynomial $p$. Suppose an efficient algorithm solves $\mathrm{SIS}_{n, q, \beta, m}$ with non-negligible probability over the random matrix $A$ and its own coins. Then there is an efficient algorithm that solves $\mathrm{GapSVP}_\gamma$ and $\mathrm{SIVP}_\gamma$ on every lattice of rank $n$, with high probability, for an approximation factor $\gamma = \beta \cdot p'(n)$, where $p'$ is a polynomial.
:::

The proof is long, and we give only its plan; @exr:latw-ajtai asks you to fill in its steps. Let $L$ be any lattice of rank $n$, and suppose that we already hold $n$ independent vectors of $L$ of length $r$. Choose $m$ random points of $L$ whose distribution is a wide discrete Gaussian, the law that @sec:latw-gaussian defines. Reduce each point modulo a fine grid inside a cell of $L$, and read off its position in the grid as a vector in $\mathbb{Z}_q^n$. These $m$ vectors are the columns of $A$, and they are close to uniform by the smoothing lemma of @sec:latw-gaussian. A solution $z$ of SIS for $A$ is a short integer combination of the columns that lands on a point of the grid near $0$. The same combination of the lattice points is a vector of $L$ about $q$ times shorter than $r$, up to factors of $\beta$ and $\sqrt m$. Repeat this to collect $n$ independent shorter vectors, and repeat the whole step until the length reaches $\gamma \lambda_n(L)$. The proof of Regev's theorem in @sec:latw-worst-case has the same shape, with one more difficulty.

::: remark rem:latw-sis-attack (What the theorem does and does not say)
The theorem is a reduction in the sense of @def:secd-reduction. It says that an efficient algorithm for random SIS gives an efficient algorithm for worst-case lattice problems. Nobody knows an efficient algorithm for the latter with polynomial $\gamma$, and @sec:latw-minkowski described the evidence. The theorem does not say how to choose $n$, $q$ and $m$ for a given level of security. For that, designers estimate the cost of the best known attacks, which run LLL and its stronger relatives on $\Lambda_q^{\perp}(A)$ directly.
:::

The subset-sum problem shows the other side. Given positive integers $a_1, \ldots, a_m$ and a target $s$, find $x \in \{0, 1\}^m$ with $\sum_i a_i x_i = s$. It looks like SIS with $n = 1$ and no modulus. When the $a_i$ are large compared with $2^m$, the solution is an unusually short vector of a lattice, and LLL finds it, as in the attack on short nonces in @sec:latw-lll. This is how the knapsack ciphers of the 1980s fell; @exr:latw-subset-sum builds the lattice. Ajtai's theorem explains the difference. SIS has a large dimension $n$, and its random instances are as hard as the hardest lattices of rank $n$. Subset sum has $n = 1$, and its hard instances, if there are any, have no such guarantee.

::: check chk:latw-sis
1. Find a nonzero $z \in \{-1, 0, 1\}^3$ with $(2, 3, 5) z \equiv 0 \pmod 7$.
2. Why must $\beta$ be less than $q$ for SIS to be interesting?
3. What is the determinant of $\Lambda_q^{\perp}(A)$ when $A$ is the $n \times n$ identity matrix, and what is the lattice?
:::
