---
title: The dual space
---

A function $b \in L^\infty$ gives the functional $f \mapsto \int fb$ on $L^1$. On the smaller space $H^1$ more functions $b$ give bounded functionals. If $a$ is an atom on $Q$, then $\int a = 0$, and for $b \in \mathrm{BMO}$
$$ \Big| \int a b \, dx \Big| = \Big| \int_Q a (b - b_Q) \, dx \Big| \le \frac{1}{|Q|} \int_Q |b - b_Q| \, dx \le \lVert b \rVert_{\mathrm{BMO}} . $$ {#eq:hhs-atom-pairing}
So one bound holds for all atoms. As in Section 8.3, this does not yet give a functional on $H^1$. There is a second problem: $fb$ need not be integrable for $f \in H^1$.

::: example ex:hhs-divergent (A product that is not integrable)
On the line let $b(x) = \log |x|$, $r_j = e^{-2^j}$ and $a_j = \frac{1}{2 r_j} \operatorname{sgn}(x) \, 1_{\{|x| < r_j\}}$ for $j \ge 1$. The $a_j$ are atoms, and $f = \sum_j 2^{-j} a_j$ is in $H^1$. All $a_j$ have the same sign at each $x$, and the mean of $|b|$ over $(-r_j, r_j)$ is $1 + 2^j$. So
$$ \int |f b| \, dx = \sum_{j=1}^\infty 2^{-j} (1 + 2^j) = \infty . $$
But $\int a_j b = 0$ for each $j$, because $a_j$ is odd and $b$ is even. So the value of the functional at $f$ should be $0$.
:::

::: theorem thm:hhs-duality (Duality of $H^1$ and BMO) {lean="none: new; Mathlib has no BMO and no Hardy spaces of functions on the space"}
1. For each $b \in \mathrm{BMO}(\mathbb{R}^n)$ there is exactly one bounded linear functional $\ell_b$ on $H^1(\mathbb{R}^n)$ with $\ell_b(f) = \int f b \, dx$ for all finite sums $f$ of multiples of atoms. Its norm is at most $2 \lVert b \rVert_{\mathrm{BMO}}$. For each atomic decomposition $f = \sum_j c_j a_j$
$$ \ell_b(f) = \sum_{j=1}^\infty c_j \int a_j b \, dx . $$ {#eq:hhs-pairing}
If $f \in H^1$ and $fb \in L^1$, then $\ell_b(f) = \int fb \, dx$.
2. Each bounded linear functional $\ell$ on $H^1(\mathbb{R}^n)$ is $\ell_b$ for some $b \in \mathrm{BMO}$. The function $b$ is unique up to a constant, and $\lVert b \rVert_{\mathrm{BMO}} \le 12 \cdot 2^n \lVert \ell \rVert$.
:::

This is the **duality of $H^1$ and BMO**. The functional of a constant $b$ is $0$, because $\int f = 0$ for $f \in H^1$. This fits: a constant is the zero element of BMO.

In part 1 the danger is that the right side of @eq:hhs-pairing depends on the decomposition. For bounded $b$ it does not, because then it is $\int fb$. So we cut $b$ to a bounded function, and we need a bound that does not see the height of the cut.

::: proof
*Part 1, bounded $b$.* Let $b \in L^\infty$ and $f \in H^1$. For each atomic decomposition the series converges to $f$ in $L^1$. So $\int fb = \sum_j c_j \int a_j b$, and by @eq:hhs-atom-pairing $|\int fb| \le \lVert b \rVert_{\mathrm{BMO}} \sum_j |c_j|$. The infimum over the decompositions gives
$$ \Big| \int f b \, dx \Big| \le \lVert b \rVert_{\mathrm{BMO}} \, \lVert f \rVert_{H^1} \qquad (b \in L^\infty, \; f \in H^1) . $$ {#eq:hhs-bounded-pairing}

*Part 1, all $b$.* For $N > 0$ let $\varphi_N(w) = w$ for $|w| \le N$ and $\varphi_N(w) = N \frac{w}{|w|}$ for $|w| > N$. This is the projection of $\mathbb{C}$ onto a disc, so $|\varphi_N(w) - \varphi_N(w')| \le |w - w'|$. Let $b_N = \varphi_N \circ b$. By @eq:hbm-lipschitz $\lVert b_N \rVert_{\mathrm{BMO}} \le 2 \lVert b \rVert_{\mathrm{BMO}}$, and $|b_N| \le \min(N, |b|)$. Let $f \in H^1$ with $fb \in L^1$. Then $\int f b_N \to \int fb$ by dominated convergence, and @eq:hhs-bounded-pairing for $b_N$ gives
$$ \Big| \int f b \, dx \Big| \le 2 \lVert b \rVert_{\mathrm{BMO}} \, \lVert f \rVert_{H^1} \qquad (f \in H^1, \; fb \in L^1) . $$ {#eq:hhs-general-pairing}
A finite sum $f$ of multiples of atoms is bounded with compact support, and $b \in L^1_{\mathrm{loc}}$. So $fb \in L^1$. The map $f \mapsto \int fb$ is linear on the space of these $f$, and it depends only on the function $f$. By @prop:hhs-complete this space is dense in $H^1$. So by @eq:hhs-general-pairing and @thm:cmpl-extension there is exactly one bounded extension $\ell_b$. As the series $\sum_j c_j a_j$ converges in $H^1$ and $\ell_b$ is continuous, we get @eq:hhs-pairing for each decomposition.

Now let $f \in H^1$ with $fb \in L^1$. For each atom $a$ we have $\ell_{b_N}(a) = \int a b_N \to \int ab = \ell_b(a)$ for $N \to \infty$. By @eq:hhs-bounded-pairing the functionals $\ell_{b_N}$ have norms of at most $2 \lVert b \rVert_{\mathrm{BMO}}$, and the finite sums of multiples of atoms are dense. So $\ell_{b_N}(f) \to \ell_b(f)$. As $b_N$ is bounded, $\ell_{b_N}(f) = \int f b_N$, and this tends to $\int fb$.

*Part 2, one cube.* For a cube $Q$ let $X_Q$ be the closed subspace of the $f \in L^2(\mathbb{R}^n)$ with $f = 0$ outside $Q$ and $\int f = 0$. If $f \in X_Q$ and $\lVert f \rVert_2 = |Q|^{-1/2}$, then $f$ is an $L^2$ atom. So by @prop:hhs-l2-atoms
$$ |\ell(f)| \le \lVert \ell \rVert \, \lVert f \rVert_{H^1} \le 12 \cdot 2^n \, |Q|^{1/2} \, \lVert \ell \rVert \, \lVert f \rVert_2 \qquad (f \in X_Q) . $$
Hence $\ell$ is bounded on the Hilbert space $X_Q$. By @thm:hilb-riesz-frechet there is exactly one $\beta_Q \in X_Q$ with $\ell(f) = \int f \beta_Q$ for $f \in X_Q$, and $\lVert \beta_Q \rVert_2 \le 12 \cdot 2^n |Q|^{1/2} \lVert \ell \rVert$.

*Part 2, one function.* Let $Q \subseteq R$ be cubes. Let $m$ be the mean of $\beta_R$ over $Q$. Then $(\beta_R - m) 1_Q$ is in $X_Q$, and for $f \in X_Q$ we have $\int f (\beta_R - m) = \int f \beta_R = \ell(f)$. By uniqueness $\beta_R - m = \beta_Q$ on $Q$. So $\beta_R$ and $\beta_Q$ differ by a constant on $Q$. As in the proof of @thm:hbm-singular we take the cubes $Q_N = [-N, N]^n$ and constants $m_N$ such that $\beta_{Q_N} - m_N = \beta_{Q_1}$ on $Q_1$. The functions $\beta_{Q_N} - m_N$ agree where they are defined, and they give one function $b \in L^2_{\mathrm{loc}}(\mathbb{R}^n)$. Each cube $Q$ lies in some $Q_N$, so $b - \beta_Q$ is constant on $Q$. As $\beta_Q$ has the mean $0$, this gives $b - b_Q = \beta_Q$ on $Q$, and
$$ \frac{1}{|Q|} \int_Q |b - b_Q| \, dx \le |Q|^{-1/2} \, \lVert \beta_Q \rVert_2 \le 12 \cdot 2^n \lVert \ell \rVert . $$
So $b \in \mathrm{BMO}$. An atom $a$ on $Q$ is in $X_Q$, and $\ell(a) = \int a \beta_Q = \int ab$. The functionals $\ell$ and $\ell_b$ agree on atoms, so they are equal by part 1. If $\ell_b = \ell_{b'}$, then $b - b'$ is orthogonal to $X_Q$ for each $Q$, and it is constant on each cube.
:::

The theorem lets us bound norms in $H^1$ from below. For $f_N = 1_{[0, 1]} - 1_{[N, N+1]}$ and $b = \log |x|$ we have $\int_0^1 \log x \, dx = -1$ and $\int_N^{N+1} \log x \, dx \ge \log N$. So $|\ell_b(f_N)| \ge 1 + \log N$. Together with @ex:hhs-telescoping, $\lVert f_N \rVert_{H^1}$ is between two multiples of $1 + \log N$ for $N = 2^m - 1$, $m \ge 1$.

The space $H^1$ is not reflexive, so $H^1$ is not the dual of BMO (@exr:hhs-not-reflexive).

::: check chk:hhs-duality
1. Find $\ell_b(f)$ for $b = \operatorname{sgn}$ and $f = 1_{[0, 1]} - 1_{[-3, -2]}$.
2. Show that $\ell_b(f) = \lim_{N \to \infty} \int f b_N \, dx$ for each $f \in H^1$, with the $b_N$ of the proof. Compute both sides in @ex:hhs-divergent.
3. Where does part 2 use @prop:hhs-l2-atoms, and why do atoms with $|a| \le \frac{1}{|Q|}$ not fit there?
:::
