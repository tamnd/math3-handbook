---
title: Overlaps on average
---

If the sum of the measures diverges and the sets were independent, almost every number would lie in infinitely many of them. The sets $A_q$ are not independent. But it is enough that they overlap on average not much more than independent sets do.

::: lemma lem:dmet-quasi-independence (Sets that are independent on average) {lean="none: Mathlib has the second Borel-Cantelli lemma only for independent sets"}
Let $A_1, A_2, \dots$ be measurable subsets of $[0, 1)^N$ with $\sum_q\operatorname{leb}(A_q) = \infty$, and let $E$ be the set of the points that lie in infinitely many $A_q$. Let
$$ S_Q = \sum_{q\leq Q}\operatorname{leb}(A_q), \qquad D_Q = \sum_{q\leq Q}\sum_{r\leq Q}\operatorname{leb}(A_q \cap A_r) . $$ {#eq:dmet-sums}
Then $\operatorname{leb}(E) \geq \limsup_{Q\to\infty}S_Q^2/D_Q$.
:::

::: proof
Let $M < Q$, and let $f(x)$ be the number of the $q$ with $M < q \leq Q$ and $x \in A_q$. Let $U$ be the set where $f > 0$. The inequality of Cauchy and Schwarz for $f = f \cdot 1_U$ gives $(\int f)^2 \leq \operatorname{leb}(U)\int f^2$. Here $\int f = S_Q - S_M$ and $\int f^2 \leq D_Q$. So the union of the $A_q$ with $q > M$ has a measure of at least $(S_Q - S_M)^2/D_Q$ for each $Q > M$. For $Q \to \infty$ the quotient of $S_Q - S_M$ and $S_Q$ tends to $1$. So the measure of the union is at least $\limsup S_Q^2/D_Q$, for each $M$. The set $E$ is the intersection of these unions, which decrease with $M$. Now use the continuity of the measure (N6, @thm:salg-continuity).
:::

If $\operatorname{leb}(A_q \cap A_r) = \operatorname{leb}(A_q)\operatorname{leb}(A_r)$ for all $q \neq r$, then $D_Q \leq S_Q^2 + S_Q$, and the lemma gives $\operatorname{leb}(E) = 1$. This is the second lemma of Borel and Cantelli, for sets that are independent in pairs.

## The overlap of two sets

::: lemma lem:dmet-overlap (The overlap for $q$ and $r$) {lean="none: Mathlib has no estimate of these overlaps"}
For all $\psi \geq 0$ and all $q \neq r$ we have $\operatorname{leb}(A_q \cap A_r) \leq 8\psi(q)\psi(r)$.
:::

::: proof
Let $\delta$ and $\Delta$ be the smaller and the larger of $\psi(q)/q$ and $\psi(r)/r$. If $\Delta = 0$ there is nothing to show. The set $A_q \cap A_r$ is covered by the intersections of an interval round $\frac aq$ and an interval round $\frac br$. Each has a length of at most $2\delta$, and it is empty unless the distance of $\frac aq$ and $\frac br$ on the circle is less than $\delta + \Delta \leq 2\Delta$. We count such pairs.

The number $k = ar - bq$ modulo $qr$ describes the difference $\frac aq - \frac br = \frac k{qr}$ on the circle. It is not $0$, for two equal reduced fractions have the same denominator. It is a multiple of $d = \gcd(q, r)$. The map $(a, b) \mapsto ar - bq$ from $\mathbb{Z}/q \times \mathbb{Z}/r$ to $\mathbb{Z}/qr$ is a homomorphism of groups, and its image consists of the $qr/d$ multiples of $d$. So each value comes from exactly $d$ pairs. The number of the multiples $k \neq 0$ of $d$ with $\lvert k\rvert < 2\Delta qr$ is at most $2 \cdot 2\Delta qr/d$. So there are at most $4\Delta qr$ pairs, and the measure is at most $2\delta \cdot 4\Delta qr = 8\psi(q)\psi(r)$.
:::

The bound does not have the factors $\varphi(q)/q$ and $\varphi(r)/r$ of the product $\operatorname{leb}(A_q)\operatorname{leb}(A_r)$. This is the weak point of the lemma, and the reason for the hypothesis in the theorem of Duffin and Schaeffer.

::: example ex:dmet-overlap (The overlap for 12 and 18)
There are $\varphi(12)\varphi(18) = 4 \cdot 6 = 24$ pairs of reduced fractions, and $\frac a{12} - \frac b{18} = \frac{3a - 2b}{36}$. Since $a$ and $b$ are prime to $6$, so is $3a - 2b$. The distances $\frac1{36}, \frac5{36}, \frac7{36}, \frac{11}{36}, \frac{13}{36}, \frac{17}{36}$ occur, each for four pairs. Take $\psi(12) = \psi(18) = \frac12$. The radii are $\frac1{24}$ and $\frac1{36}$, with the sum $\frac5{72}$. So only the distance $\frac1{36}$ counts, and each of its four pairs has an intersection of length $\frac5{72} - \frac2{72} = \frac1{24}$. Together this is $\frac16$ (@fig:dmet-overlap). Independent sets would have $\frac13 \cdot \frac13 = \frac19$. A computation from the intervals gives $\frac16$ too.

With $\psi = \frac14$ at both places the overlap is $4 \cdot \frac1{144} = \frac1{36}$, exactly the product of the measures. With $\psi = \frac18$ it is $0$.
:::

::: figure fig:dmet-overlap {fig=t8-dmet-overlap width=0.95}
The sets $A_{12}$ and $A_{18}$ for $\psi(12) = \psi(18) = \frac12$, and their intersection. It consists of four intervals of length $\frac1{24}$.
:::

## The theorem

::: theorem thm:dmet-duffin-schaeffer (Duffin and Schaeffer) {lean="none: Mathlib has no divergent half for reduced fractions"}
Let $\psi \geq 0$ with $\sum_q\psi(q) = \infty$. Suppose that there is $c > 0$ with
$$ \sum_{q\leq Q}\psi(q)\frac{\varphi(q)}q \geq c\sum_{q\leq Q}\psi(q) $$ {#eq:dmet-average}
for infinitely many $Q$. Then $\operatorname{leb}(W(\psi)) = 1$.
:::

The plan: we throw away the $q$ for which $\varphi(q)/q$ is small, and we cut $\psi$ at $\frac12$. Then the measures are known exactly. We bound $D_Q$ by $S_Q^2$ and get a set of positive measure. The zero-one law does the rest.

::: proof
*The step to $\psi \leq \frac12$.* Let $G$ be the set of all $q$ with $\varphi(q)/q \geq \frac c2$. For each $Q$ with @eq:dmet-average the $q \leq Q$ outside $G$ add at most $\frac c2\sum_{q\leq Q}\psi(q)$ to the left side. So the $q \in G$ add at least $\frac c2\sum_{q\leq Q}\psi(q)$. This is unbounded, hence $\sum_{q\in G}\psi(q) = \infty$. Let $\psi_1(q) = \min(\psi(q), \frac12)$ for $q \in G$ and $\psi_1(q) = 0$ for $q \notin G$. Then $\sum_q\psi_1(q) = \infty$: either $\psi_1(q) = \frac12$ infinitely often, or $\psi_1 = \psi$ on $G$ from some place on. Since $\psi_1 \leq \psi$, we have $W(\psi_1) \subseteq W(\psi)$. From now on let $A_q$ be the sets for $\psi_1$.

*The sums.* Let $T_Q = \sum_{q\leq Q}\psi_1(q)$. By @eq:dmet-measure and the choice of $G$ we have $S_Q \geq cT_Q$ for all $Q$. In $D_Q$ the terms with $q = r$ have the sum $S_Q \leq 2T_Q$. By @lem:dmet-overlap the other terms have at most the sum $8T_Q^2$. So
$$ \frac{S_Q^2}{D_Q} \geq \frac{c^2T_Q^2}{8T_Q^2 + 2T_Q} \to \frac{c^2}8 > 0 . $$ {#eq:dmet-ds-quotient}
By @lem:dmet-quasi-independence $\operatorname{leb}(W(\psi_1)) \geq c^2/8$. So $\operatorname{leb}(W(\psi)) > 0$, and by @thm:dmet-gallagher it is $1$.
:::

This is the **Duffin-Schaeffer theorem** of 1941 [@duffinschaeffer1941]. The proof needs less than @eq:dmet-average: it is enough that for some $c > 0$ the sum of $\psi(q)$ over the $q$ with $\varphi(q)/q \geq c$ diverges. So the theorem holds for every $\psi$ that is $0$ outside the primes, if the sum diverges.

::: corollary cor:dmet-khinchin (Khinchin) {lean="none: Mathlib has only the convergent half"}
Let $\psi \geq 0$ not increase. Then $\operatorname{leb}(W(\psi)) = 1$ if $\sum_q\psi(q) = \infty$, and $\operatorname{leb}(W(\psi)) = 0$ if $\sum_q\psi(q) < \infty$.
:::

::: proof
The second claim is part of @prop:dmet-convergence. Let the sum diverge, and let $B_k$ be the block of the $q$ with $2^k < q \leq 2^{k+1}$. By @eq:dmet-phi-block there is $k_0$ such that for $k \geq k_0$
$$ \sum_{q\in B_k}\psi(q)\frac{\varphi(q)}q \geq \psi(2^{k+1})\frac{4^k/2}{2^{k+1}} = \frac{2^{k+1}\psi(2^{k+1})}8 \geq \frac18\sum_{q\in B_{k+1}}\psi(q) . $$ {#eq:dmet-khinchin-blocks}
Add this for $k_0 \leq k < K$. The sum of $\psi(q)\varphi(q)/q$ over $q \leq 2^K$ is at least $\frac18$ of the sum of $\psi(q)$ over $2^{k_0+1} < q \leq 2^{K+1}$. This is at least $\frac1{16}\sum_{q\leq2^K}\psi(q)$ for large $K$. So @eq:dmet-average holds with $c = \frac1{16}$ and $Q = 2^K$.
:::

You win the first bet of @sec:dmet-opening with probability $1$. For $q\psi(q)$ that does not increase, N16 proves this with continued fractions (@thm:gkm-khinchin-approx).

## Without the average condition

Khinchin's theorem needs that $\psi$ does not increase. Duffin and Schaeffer found the reason in the fractions that are not reduced.

::: example ex:dmet-counterexample (A divergent sum with almost no solutions)
Let $N$ be a product of different primes and $\varepsilon > 0$. For the divisors $q > 1$ of $N$ let $\psi(q) = \frac{\varepsilon q}N$. If $\lvert\xi - \frac aq\rvert < \frac{\psi(q)}q = \frac\varepsilon N$ for any integer $a$, then $\xi$ has a distance less than $\frac\varepsilon N$ from a fraction with the denominator $N$. So all these $\xi$ lie in one set of measure at most $2\varepsilon$, but
$$ \sum_{q\mid N,\,q>1}\psi(q) = \varepsilon\Bigl(\prod_{p\mid N}\bigl(1 + \tfrac1p\bigr) - \frac1N\Bigr), \qquad \sum_{q\mid N,\,q>1}\psi(q)\frac{\varphi(q)}q = \varepsilon\Bigl(1 - \frac1N\Bigr) . $$ {#eq:dmet-block-sums}
For $N = 2 \cdot 3 \cdot 5 \cdot 7 \cdot 11 \cdot 13 = 30030$ and $\varepsilon = \frac14$ the first sum is $0.8055\ldots$ and the second is $0.2499\ldots$.

The product in @eq:dmet-block-sums can be made as large as we like, for $\sum\frac1p$ diverges (T1, @prop:cheb-reciprocals). So choose $N_1, N_2, \dots$ with no common prime factors, such that the product for $N_j$ is at least $2^j + 1$, and take $\varepsilon_j = 2^{-j}$. Let $\psi$ be $0$ at all other $q$. Each block adds at least $1$ to $\sum\psi(q)$, so the sum diverges. The sets of the blocks have measures of at most $2 \cdot 2^{-j}$. By the lemma of Borel and Cantelli almost every $\xi$ has only finitely many solutions of $\lVert q\xi\rVert < \psi(q)$, with or without reduced fractions. And $\sum\psi(q)\varphi(q)/q \leq \sum2^{-j} < \infty$, as it must be.
:::

::: check chk:dmet-duffin-schaeffer
1. Why does the count in @lem:dmet-overlap fail for $q = r$?
2. What does @lem:dmet-quasi-independence give if all $A_q$ are the same set of measure $\frac12$?
3. For which $c$ does @eq:dmet-average hold if $\psi$ is $0$ outside the powers of $2$?
:::
