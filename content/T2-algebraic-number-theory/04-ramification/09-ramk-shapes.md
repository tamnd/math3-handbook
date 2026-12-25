---
title: The shapes of splitting
---

We return to the second experiment of @sec:ramk-opening. The question was which primes $p \equiv 1 \pmod 3$ have three solutions of $x^3 \equiv 2$. We can now say how often each shape occurs, and why no congruence decides it.

## A count

The discriminant of $x^3 - 2$ is $-108$, so every prime other than $2$ and $3$ is unramified in $L = \mathbb{Q}(\sqrt[3]{2}, \omega)$, and its Frobenius class is one of the three classes of $S_3$. By @prop:ramk-cycles the class determines the shape in $K = \mathbb{Q}(\sqrt[3]{2})$. There are $1227$ such primes below $10000$, and @alg:ramk-frobenius counts them.

| shape in $K$ | Frobenius class | primes below 10000 | share | class size over 6 |
| --- | --- | --- | --- | --- |
| splits completely | identity | 200 | 0.1630 | 0.1667 |
| norms $p$ and $p^2$ | 3 transpositions | 616 | 0.5020 | 0.5000 |
| inert | 2 cycles of length 3 | 411 | 0.3350 | 0.3333 |

The shares are close to $\frac16$, $\frac12$ and $\frac13$ (@fig:ramk-shapes). Chebotarev's theorem, which A5 states as @thm:cgal-chebotarev, says that these are the limits. Every element of the group is the Frobenius element equally often. The theorem is stated in this volume and not proved. The share $\frac12$ needs less. It is the share of the primes $p \equiv 2 \pmod 3$, and these are half of all primes by the strong form of Dirichlet's theorem.

::: figure fig:ramk-shapes {fig=t2-ramk-shapes width=0.9}
The shares of the three shapes in $\mathbb{Q}(\sqrt[3]{2})$ among the primes from $5$ to $X$, for $X$ up to $10000$. The dashed lines are $\frac12$, $\frac13$ and $\frac16$. On the right is the factorization of $p$ for each curve, where $\mathfrak{p}$ and $\mathfrak{q}$ have the norms $p$ and $p^2$.
:::

## No congruence decides

For a quadratic field the shape of $p$ depends only on $p$ modulo $\lvert d_K \rvert$, as Chapter 8 proves. For $K = \mathbb{Q}(\sqrt[3]{2})$ there is no such number.

::: proposition prop:ramk-no-congruence (Complete splitting is not a congruence in a nonabelian field) {lean="none: the proof uses the density theorem of Chebotarev, which Mathlib does not have"}
Let $K$ be a number field, let $L$ be its Galois closure over $\mathbb{Q}$, and suppose that $\operatorname{Gal}(L/\mathbb{Q})$ is not abelian. Then for every $m \geq 1$ there are infinitely many primes $p \equiv 1 \pmod m$ that split completely in $K$, and infinitely many primes $p \equiv 1 \pmod m$ that do not.
:::

::: proof
We use Chebotarev's theorem. Let $M = L(\zeta_m)$, a Galois extension of $\mathbb{Q}$. A prime that is unramified in $M$ and has the Frobenius element $1$ there splits completely in $M$. So it splits completely in $K$ and in $\mathbb{Q}(\zeta_m)$, and it is $1$ modulo $m$ by @thm:ramk-cyclotomic. There are infinitely many of these primes. Here and below we leave out the finitely many primes that divide $m$.

The field $L$ is not contained in $\mathbb{Q}(\zeta_m)$, because $\operatorname{Gal}(L/\mathbb{Q})$ would be a quotient of an abelian group. So $M \neq \mathbb{Q}(\zeta_m)$, and there is $\sigma \neq 1$ in $\operatorname{Gal}(M/\mathbb{Q}(\zeta_m))$. Infinitely many primes $p$ have $\sigma$ in their Frobenius class. The class of $\sigma$ lies in the normal subgroup $\operatorname{Gal}(M/\mathbb{Q}(\zeta_m))$, so $p \equiv 1 \pmod m$. Since $\sigma \neq 1$ and $M = L(\zeta_m)$, the restriction of $\sigma$ to $L$ is not $1$. So $p$ does not split completely in $L$, and by @prop:ramk-split-subfield it does not split completely in $K$.
:::

So the pair $19$ and $109$ of Section 1 has infinitely many companions for each modulus. The complete statement is that the primes that split completely in $K$ are given by congruences exactly when the Galois closure of $K$ is abelian over $\mathbb{Q}$. The article [@wyman1972] explains this with many examples. One direction is @prop:ramk-no-congruence. The other uses the Kronecker-Weber theorem (A5, @thm:cycl-kronecker-weber), which puts every abelian field into some $\mathbb{Q}(\zeta_m)$.

A rule for $\sqrt[3]{2}$ exists, but it is of another type. For example, $x^3 \equiv 2 \pmod p$ has three solutions for a prime $p \equiv 1 \pmod 3$ exactly when $p = a^2 + 27b^2$ with integers $a$ and $b$ [@cox2013]. So $31 = 4 + 27$ and $43 = 16 + 27$ have three solutions. In class field theory this becomes a congruence again, for ideals of $\mathbb{Q}(\omega)$ in place of integers.

::: check chk:ramk-shapes
1. How often, in the long run, does a prime split completely in a field $K$ of degree $n$ whose Galois closure has the group $S_n$?
2. The field of a root of $x^3 - 3x + 1$ is Galois over $\mathbb{Q}$ and has $d_K = 81$. Which shapes occur for unramified primes, and with which shares?
3. Write $109$ and $127$ in the form $a^2 + 27b^2$.
:::
