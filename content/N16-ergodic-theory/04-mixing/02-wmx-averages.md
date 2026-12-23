---
title: Ergodicity by averages
---

The overlap $\mu(A \cap T^{-n}B)$ of a translation has no limit, but its mean over $n$ has one. This characterizes ergodicity, and it is enough to test a small family of functions. The next lemma supplies such families.

::: lemma lem:wmx-pi-dense (Dense span)
Let $\mathcal{C} \subseteq \mathcal{B}$ be a π-system with $X \in \mathcal{C}$ that generates $\mathcal{B}$. Then the linear combinations of the functions $1_C$ with $C \in \mathcal{C}$ are dense in $L^2(\mu)$.
:::

::: proof
Let $f \in L^2$ be orthogonal to all $1_C$. The same holds for its real and imaginary part, so let $f = f^+ - f^-$ be real. The finite measures $E \mapsto \int_E f^+ \, d\mu$ and $E \mapsto \int_E f^- \, d\mu$ agree on $\mathcal{C}$. By @thm:salg-uniqueness they are equal, so $f^+ = f^-$ almost everywhere, and $f = 0$. By @prop:hilb-perp-perp the closed span of the functions $1_C$ is $L^2$.
:::

The rectangles $A \times B$ in a product space are such a π-system. So are the cylinders in $\Sigma_k$, together with $\emptyset$ and $\Sigma_k$.

::: proposition prop:wmx-cesaro (Ergodicity by averages)
For each system, invertible or not, the following are equivalent.

1. The system is ergodic.
2. For all $f, g \in L^2$ we have $\frac1N \sum_{n=0}^{N-1} \langle U^n f, g \rangle \to \int f \, d\mu \int \overline{g} \, d\mu$.
3. The limit of 2 holds for all $f, g$ in some family $\mathcal{F} \subseteq L^2$ whose linear span is dense in $L^2$.
4. For all $A, B \in \mathcal{B}$ we have $\frac1N \sum_{n=0}^{N-1} \mu(A \cap T^{-n}B) \to \mu(A)\mu(B)$.
:::

::: proof
*From 1 to 2.* In an ergodic system the fixed vectors of $U$ are the constants, and the projection onto them is $f \mapsto \int f \, d\mu$. By @thm:bkh-von-neumann the means $A_N f$ tend to $\int f \, d\mu$ in $L^2$. Take the inner product with $g$.

*From 2 to 4.* Take $f = 1_B$ and $g = 1_A$.

*From 4 to 3.* Let $\mathcal{F}$ be the family of the indicator functions.

*From 3 to 2.* Let $b_N(f, g) = \frac1N \sum_{n<N} \langle U^n f, g \rangle - \int f \, d\mu \int \overline{g} \, d\mu$. It is linear in $f$ and conjugate linear in $g$, and $\lvert b_N(f, g) \rvert \le 2 \lVert f \rVert \lVert g \rVert$. So $b_N(f, g) \to 0$ holds for $f$ and $g$ in the span of $\mathcal{F}$. For general $f, g$ choose $f', g'$ in the span near them. The difference $b_N(f - f', g) + b_N(f', g - g')$ is small, uniformly in $N$.

*From 4 to 1.* Let $T^{-1}A = A$ and take $B = A$. All terms of the mean are $\mu(A)$, so $\mu(A) = \mu(A)^2$.
:::

## Markov shifts

Let $P$ be a stochastic matrix with a stationary law $\pi$. The states with $\pi_i = 0$ occur with probability $0$, so only the other states matter. For a word $u$ of length $a$, a word $v$ and $n \ge a$, we add the measures of all words that start with $u$ and have $v$ at the place $n$. By @eq:mps-markov this gives
$$ \mu([u] \cap \sigma^{-n}[v]) = \mu[u] \, (P^{n-a+1})_{u_{a-1} v_0} \, \frac{\mu[v]}{\pi_{v_0}} \qquad \text{if } \pi_{v_0} > 0 . $$ {#eq:wmx-markov-correlation}

::: theorem thm:wmx-markov (Ergodic Markov shifts)
Let $P$ be a stochastic $k \times k$ matrix, $\pi P = \pi$ a stationary law and $S = \{ i : \pi_i > 0 \}$.

1. If $i \in S$ and $P_{ij} > 0$, then $j \in S$. So the part $P_S$ of $P$ with rows and columns in $S$ is a stochastic matrix.
2. The Markov shift of $P$ and $\pi$, one-sided or two-sided, is ergodic exactly if $P_S$ is irreducible. In particular it is ergodic if $P$ is irreducible.
:::

::: proof
1. If $j \notin S$, then $0 = \pi_j = \sum_i \pi_i P_{ij}$, so $P_{ij} = 0$ for each $i \in S$.
2. Almost every sequence has all its symbols in $S$, so we may remove the other states and assume $S = \{0, \dots, k - 1\}$ and $P_S = P$. All $\pi_i$ are positive now.

   Let $P$ be irreducible, and let $q_N$ be row $i$ of $\frac1N \sum_{n=1}^{N} P^n$. It is a probability vector, and $q_N P - q_N$ is $\frac1N$ times the difference of row $i$ of $P^{N+1}$ and of $P$, so it tends to $0$. Hence each limit of a subsequence of $(q_N)$ is a stationary law. By @thm:stationary-exists-unique there is only one, so $q_N \to \pi$. Now average @eq:wmx-markov-correlation over $n$. The finitely many $n < a$ do not matter, so the means of $\mu([u] \cap \sigma^{-n}[v])$ tend to $\mu[u] \, \pi_{v_0} \mu[v] / \pi_{v_0} = \mu[u] \mu[v]$. For the one-sided shift, @lem:wmx-pi-dense and form 3 of @prop:wmx-cesaro finish the proof. For the two-sided shift use the cylinders that fix the symbols from $-s$ to $s$, with all $s \ge 0$. They are the sets $\sigma^s[u]$ with $u$ of length $2s + 1$, and $\mu(\sigma^s[u] \cap \sigma^{-n} \sigma^t[v]) = \mu([u] \cap \sigma^{-(n+s-t)}[v])$ for $n \ge t$. So the means have the same limit.

   Let $P$ not be irreducible. Then there are states $i, j$ with $(P^n)_{ij} = 0$ for all $n \ge 1$. By @eq:wmx-markov-correlation $\mu([i] \cap \sigma^{-n}[j]) = \pi_i (P^n)_{ij} = 0$ for all $n \ge 1$, though $[i]$ and $[j]$ have positive measure. This contradicts form 5 of @thm:mps-ergodic-forms.
:::

## Toral maps

Let $M$ be an integer $d \times d$ matrix with $\det M \ne 0$. By @thm:mps-toral the map $Tx = Mx$ of $\mathbb{T}^d$ keeps $m$. It is invertible only for $\lvert \det M \rvert = 1$. The doubling map is the case $d = 1$, $M = 2$. A complex number $\lambda$ is a root of unity if $\lambda^p = 1$ for some $p \ge 1$.

::: theorem thm:wmx-toral (Ergodic toral maps)
The map $Tx = Mx$ of $\mathbb{T}^d$ with $\det M \ne 0$ is ergodic exactly if no eigenvalue of $M$ is a root of unity.
:::

::: proof
Let $B = M^{\mathsf T}$. It has the same eigenvalues as $M$, it maps $\mathbb{Z}^d$ one-to-one into itself, and $e_k \circ T = e_{Bk}$ by @eq:mps-wave-toral.

Suppose first that $B^p k \ne k$ for all $p \ge 1$ and all $k \in \mathbb{Z}^d \setminus \{0\}$. Let $f \in L^2$ be invariant, with the Fourier coefficients $c_k$. In $f \circ T = \sum_k c_k e_{Bk}$ the wave $e_{Bk}$ has the coefficient $c_k$, so $c_{Bk} = c_k$. Let $k \ne 0$. The points $k, Bk, B^2k, \dots$ are all different, since $B^i k = B^j k$ with $i < j$ gives $B^{j-i} k = k$. All of them have the coefficient $c_k$, and the sum of the $\lvert c_l \rvert^2$ is finite, so $c_k = 0$. Thus $f = c_0$, and $T$ is ergodic.

Now let $B^p k = k$ for some $p \ge 1$ and $k \ne 0$, with $p$ as small as possible. The function $e_k + e_{Bk} + \dots + e_{B^{p-1}k}$ is invariant. It is a sum of $p$ different waves, none of them constant, so $T$ is not ergodic.

When does such a pair $p, k$ exist? If $B^p k = k$, then $1$ is an eigenvalue of $B^p$, and the eigenvalues of $B^p$ are the powers $\lambda^p$ of the eigenvalues $\lambda$ of $B$. So some $\lambda$ is a root of unity. Conversely, let $\lambda^p = 1$ for an eigenvalue $\lambda$. Then $\det(B^p - 1) = 0$. A singular matrix with rational entries has a rational vector $k \ne 0$ in its kernel, and a multiple of $k$ is in $\mathbb{Z}^d$.
:::

The cat map has the eigenvalues $\frac{3 \pm \sqrt5}{2}$, so it is ergodic. @fig:wmx-characters shows the two cases of the proof.

::: figure fig:wmx-characters {fig=n16-wmx-characters width=0.95}
Orbits of the wave numbers $k \in \mathbb{Z}^2$ under $M^{\mathsf T}$. Left: for the cat map the orbit of $(1, 0)$ runs away to infinity. Right: for the matrix with rows $(0, -1)$ and $(1, 0)$ the orbit has four points.
:::

::: check chk:wmx-averages
1. A stochastic matrix has the rows $(\frac12, \frac12, 0)$, $(\frac13, \frac23, 0)$ and $(0, \frac12, \frac12)$. Is its Markov shift ergodic?
2. For which integers $a \ne 0$ is $x \mapsto ax$ on $\mathbb{T}$ ergodic?
3. Let $R$ be the rotation of the circle by $\frac12$. Find $\lim_N \frac1N \sum_{n<N} m(A \cap R^{-n}A)$ for $A = [0, \frac12)$ and for $A = [0, \frac14)$. Does the first value show that $R$ is ergodic?
:::
