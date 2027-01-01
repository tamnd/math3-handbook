---
title: Eigenvalues are continuous
---

The eigenvalues of a matrix do not come in a natural order. A small change of the matrix can make two eigenvalues meet and then pass each other, so the "first" eigenvalue need not be a continuous function. We therefore compare two lists of eigenvalues as unordered lists. For this we pair the entries of one list with the entries of the other list in the best way.

::: definition def:pert-matching (Matching distance) {lean="none: Mathlib has multisets and permutations, but no name for this distance"}
Let $\alpha = (\alpha_1, \dots, \alpha_n)$ and $\beta = (\beta_1, \dots, \beta_n)$ be lists of complex numbers. Their **matching distance** is
$$ d(\alpha, \beta) = \min_{\pi} \max_{1 \le i \le n} |\alpha_i - \beta_{\pi(i)}| , $$ {#eq:pert-matching}
where $\pi$ runs through the permutations of $\{1, \dots, n\}$.
:::

The minimum exists, since there are only $n!$ permutations. A permutation $\pi$ is a way to pair each $\alpha_i$ with one $\beta_{\pi(i)}$, and $d(\alpha, \beta)$ is the smallest possible length of the longest pair. For $n = 1$ it is $|\alpha_1 - \beta_1|$. For $\alpha = (0, 1)$ and $\beta = (1.1, 0.2)$ the identity gives the pairs $(0, 1.1)$ and $(1, 0.2)$ with the longest length $1.1$. The other permutation gives the pairs $(0, 0.2)$ and $(1, 1.1)$, so $d(\alpha, \beta) = 0.2$.

::: lemma lem:pert-matching-metric (The matching distance is a distance on lists) {lean="none: Mathlib has no matching distance"}
Let $\alpha$, $\beta$ and $\gamma$ be lists of $n$ complex numbers.

1. $d(\alpha, \beta)$ does not change when we reorder $\alpha$ or $\beta$.
2. $d(\alpha, \beta) = d(\beta, \alpha)$.
3. $d(\alpha, \gamma) \le d(\alpha, \beta) + d(\beta, \gamma)$.
4. $d(\alpha, \beta) = 0$ if and only if $\beta$ is a reordering of $\alpha$.
:::

::: proof
1. Reorder $\beta$ to $\beta'$ with $\beta'_j = \beta_{\tau(j)}$ for a permutation $\tau$. The pairing $\pi$ for $\beta'$ is the pairing $\tau \circ \pi$ for $\beta$, and $\pi \mapsto \tau \circ \pi$ is a bijection of the set of permutations. So both minima run over the same sets of pairs. The same argument holds for $\alpha$.

2. A pairing $\pi$ of $\alpha$ with $\beta$ has the same pairs as the pairing $\pi^{-1}$ of $\beta$ with $\alpha$, since $|\alpha_i - \beta_{\pi(i)}| = |\beta_j - \alpha_{\pi^{-1}(j)}|$ for $j = \pi(i)$.

3. Choose $\pi$ with $\max_i |\alpha_i - \beta_{\pi(i)}| = d(\alpha, \beta)$ and $\tau$ with $\max_j |\beta_j - \gamma_{\tau(j)}| = d(\beta, \gamma)$. For each $i$,
$$ |\alpha_i - \gamma_{\tau(\pi(i))}| \le |\alpha_i - \beta_{\pi(i)}| + |\beta_{\pi(i)} - \gamma_{\tau(\pi(i))}| \le d(\alpha, \beta) + d(\beta, \gamma) . $$
So the pairing $\tau \circ \pi$ has all its pairs at most this long.

4. $d(\alpha, \beta) = 0$ means that $\beta_{\pi(i)} = \alpha_i$ for all $i$ and some $\pi$, which says that $\beta$ is a reordering of $\alpha$.
:::

So $d$ is a distance on the set of lists of $n$ complex numbers when we do not distinguish the reorderings of a list. In this sense $\Lambda(A)$ is one point, although its order is not fixed. For two Hermitian matrices the pairing in decreasing order and @cor:man-weyl give
$$ d(\Lambda(A), \Lambda(B)) \le \max_k |\lambda_k(A) - \lambda_k(B)| \le \lVert A - B \rVert . $$ {#eq:pert-hermitian-matching}

## Roots of polynomials

The eigenvalues of $A$ are the roots of its characteristic polynomial, and the coefficients of this polynomial are polynomials in the entries of $A$. So we first show that the roots of a monic polynomial move continuously with its coefficients. By the fundamental theorem of algebra (@sec:complex-eigenvalues), each monic polynomial $p$ of degree $n \ge 1$ over $\mathbb{C}$ factors as $p(z) = (z - \alpha_1) \cdots (z - \alpha_n)$. We call $(\alpha_1, \dots, \alpha_n)$ the list of roots of $p$.

Two facts prepare the proof. First, the factorization is unique up to order. Let $(z - \alpha_1) \cdots (z - \alpha_n) = (z - \beta_1) \cdots (z - \beta_n)$. Put $z = \alpha_1$: the left side is $0$, so some factor $\alpha_1 - \beta_j$ is $0$. Reorder the $\beta$'s so that $\beta_1 = \alpha_1$. Polynomials over $\mathbb{C}$ have no zero divisors, so we can cancel the factor $z - \alpha_1$. Induction on $n$ shows that $(\beta_1, \dots, \beta_n)$ is a reordering of $(\alpha_1, \dots, \alpha_n)$.

Second, the roots are bounded by the coefficients. Let $p(z) = z^n + a_{n-1}z^{n-1} + \dots + a_0$ and $R = \max(1, |a_0| + \dots + |a_{n-1}|)$. If $|z| > R$, then $|z| > 1$, so $|z|^j \le |z|^{n-1}$ for $j \le n - 1$, and
$$ |a_{n-1}z^{n-1} + \dots + a_0| \le (|a_0| + \dots + |a_{n-1}|)|z|^{n-1} \le R|z|^{n-1} < |z|^n . $$
So $p(z) \ne 0$. Each root of $p$ has $|z| \le R$.

::: theorem thm:pert-roots (The roots depend continuously on the coefficients) {lean="none: Mathlib has the roots of a polynomial as a multiset, but not their continuity in the coefficients"}
Let $n \ge 1$, and let $p_k(z) = z^n + a^{(k)}_{n-1}z^{n-1} + \dots + a^{(k)}_0$ for $k = 1, 2, \dots$ and $p(z) = z^n + a_{n-1}z^{n-1} + \dots + a_0$ be monic polynomials with $a^{(k)}_j \to a_j$ as $k \to \infty$ for each $j$. Let $\alpha^{(k)}$ be the list of roots of $p_k$ and $\alpha$ the list of roots of $p$. Then $d(\alpha^{(k)}, \alpha) \to 0$.
:::

::: proof
Suppose that the claim is false. Then there are an $\varepsilon > 0$ and infinitely many $k$ with $d(\alpha^{(k)}, \alpha) \ge \varepsilon$. We keep only these $k$, and we get a subsequence of the $p_k$. We find a further subsequence along which $d(\alpha^{(k)}, \alpha) \to 0$, and this is a contradiction.

Convergent sequences are bounded. So there is a number $R_0$ with $\max(1, \sum_j |a^{(k)}_j|) \le R_0$ for all $k$. By the bound before the theorem, all the roots of all the $p_k$ satisfy $|z| \le R_0$. Write $\alpha^{(k)} = (z^{(k)}_1, \dots, z^{(k)}_n)$ in any order. The real parts and the imaginary parts of the numbers $z^{(k)}_i$ give $2n$ bounded sequences of real numbers. By the Bolzano-Weierstrass theorem (@thm:bolzano-weierstrass) the first of them has a convergent subsequence. Along this subsequence the second one has a convergent subsequence, and so on. After $2n$ steps we have a subsequence $k_1 < k_2 < \cdots$ such that $z^{(k_m)}_i \to w_i$ as $m \to \infty$, for each $i$.

Expand the product. The coefficient of $z^j$ in $p_k(z) = \prod_i (z - z^{(k)}_i)$ is a sum of products of the roots. It is $(-1)^{n-j}$ times the sum of all products of $n - j$ of the numbers $z^{(k)}_i$ with different indices. By the rules for limits of sums and products, these coefficients converge along the subsequence to the coefficients of $q(z) = \prod_i (z - w_i)$. They also converge to the coefficients of $p$. So $p = q$. By the uniqueness of the factorization, $(w_1, \dots, w_n)$ is a reordering of $\alpha$, and by part 1 of @lem:pert-matching-metric we may compute with $w$ in place of $\alpha$. The identity pairing gives
$$ d(\alpha^{(k_m)}, \alpha) = d(\alpha^{(k_m)}, w) \le \max_i |z^{(k_m)}_i - w_i| \to 0 \qquad (m \to \infty) . $$
This contradicts $d(\alpha^{(k_m)}, \alpha) \ge \varepsilon$ for all $m$.
:::

## Eigenvalues

::: corollary cor:pert-continuity (Eigenvalues are continuous) {lean="none: Mathlib has no matching distance on the eigenvalues of a matrix"}
Let $A \in M_n$.

1. If $A_k \to A$ entry by entry, then $d(\Lambda(A_k), \Lambda(A)) \to 0$.
2. For each $\varepsilon > 0$ there is a $\rho > 0$ such that $d(\Lambda(B), \Lambda(A)) < \varepsilon$ for all $B \in M_n$ with $\lVert B - A \rVert < \rho$.
3. Let $t \mapsto A(t)$ be a continuous map from an interval $J$ into $M_n$. For each $t_0 \in J$ and $\varepsilon > 0$ there is a $\rho > 0$ with $d(\Lambda(A(t)), \Lambda(A(t_0))) < \varepsilon$ for all $t \in J$ with $|t - t_0| < \rho$.
:::

::: proof
1. The [[characteristic-polynomial|characteristic polynomial]] $\det(zI - A)$ is monic of degree $n$, and its roots, with their multiplicities, form the list $\Lambda(A)$. By the expansion of the determinant as a sum over permutations, each of its coefficients is a polynomial in the entries of $A$. So the coefficients for $A_k$ converge to those for $A$, and @thm:pert-roots gives the claim.

2. Suppose that the claim fails for some $\varepsilon > 0$. Then for each $k$ there is a $B_k$ with $\lVert B_k - A \rVert < 1/k$ and $d(\Lambda(B_k), \Lambda(A)) \ge \varepsilon$. Each entry of a matrix has an absolute value at most its norm, since $|b_{ij}| = |e_i^*Be_j|$. So $B_k \to A$ entry by entry, and part 1 gives a contradiction.

3. The map is continuous, so $\lVert A(t) - A(t_0) \rVert < \rho_0$ for $t$ near $t_0$, where $\rho_0$ is the number of part 2 for $A(t_0)$ and $\varepsilon$.
:::

The continuity holds for the whole list, and in general not for single eigenvalues. Let $A(z) = \begin{pmatrix} 0 & z \\ 1 & 0 \end{pmatrix}$ for $z \in \mathbb{C}$. Its eigenvalues are the two square roots of $z$, and @exr:pert-no-continuous-choice shows that no continuous function $\mu(z)$ on the disc $|z| \le 1$ satisfies $\mu(z)^2 = z$. So the list $\Lambda(A(z))$ is continuous in $z$, but no single eigenvalue can be chosen continuously on the disc.

The proof of @thm:pert-roots gives no rate. The opening example shows that no rate better than $\lVert B - A \rVert^{1/n}$ can hold in general. Section 6.5 proves a bound with this rate.

::: check chk:pert-continuity
1. Find $d(\alpha, \beta)$ for $\alpha = (0, 0, 3)$ and $\beta = (2.9, 0.1, -0.1)$.
2. Bound the roots of $z^3 - 2z + 5$ by the bound before @thm:pert-roots.
3. Let $A = \operatorname{diag}(1, 2)$ and $B = \operatorname{diag}(2, 1)$. Find $\lVert A - B \rVert$ and $d(\Lambda(A), \Lambda(B))$.
:::
