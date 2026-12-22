---
title: Atoms
---

::: definition def:hhs-atom (Atom) {lean="none: Mathlib has no atoms and no Hardy spaces of functions on the space"}
An **$H^1$ atom** is a measurable function $a$ on $\mathbb{R}^n$ for which there is a cube $Q$ with

1. $a = 0$ outside $Q$;
2. $|a| \le \frac{1}{|Q|}$ almost everywhere;
3. $\int a \, dx = 0$.
:::

So $\lVert a \rVert_1 \le 1$ for each atom, and this bound is the same for all cubes. @fig:hhs-atoms shows three atoms.

::: figure fig:hhs-atoms {fig=n13-hhs-atoms width=0.95}
Three $H^1$ atoms on the line, on the intervals $[0, 1]$, $[2, 4]$ and $[5, 9]$. The dashed rectangles show the bounds $\pm \frac{1}{|Q|}$. Each rectangle has the area $2$.
:::

If $a_1, a_2, \dots$ are atoms and $\sum_j |c_j| < \infty$, then $\sum_j c_j a_j$ converges absolutely in $L^1(\mathbb{R}^n)$, because $\lVert c_j a_j \rVert_1 \le |c_j|$. A function has many representations of this kind, so we take the best one.

::: definition def:hhs-hardy-space (The space $H^1$) {lean="none: Mathlib has no Hardy spaces of functions on the space"}
The **real Hardy space** $H^1(\mathbb{R}^n)$ is the set of all functions
$$ f = \sum_{j=1}^\infty c_j a_j , \qquad a_j \text{ atoms} , \quad c_j \in \mathbb{C} , \quad \sum_j |c_j| < \infty , $$ {#eq:hhs-decomposition}
where the series converges in $L^1(\mathbb{R}^n)$. We call @eq:hhs-decomposition an **atomic decomposition** of $f$. The norm is
$$ \lVert f \rVert_{H^1} = \inf \sum_j |c_j| , $$ {#eq:hhs-norm}
where the infimum is over all atomic decompositions of $f$, finite or infinite.
:::

If $f$ is real, we may take the real parts of the $c_j a_j$. Each $\operatorname{Re}(c_j a_j)$ is $|c_j|$ times a real atom, so real functions need only real atoms and real $c_j$.

::: proposition prop:hhs-complete (The space $H^1$ is complete) {lean="none: new; Mathlib has no atomic Hardy space"}
1. $H^1(\mathbb{R}^n)$ is a Banach space, with $\lVert f \rVert_1 \le \lVert f \rVert_{H^1}$ and $\int f \, dx = 0$ for $f \in H^1$.
2. The series @eq:hhs-decomposition converges in $H^1$. So the finite sums of multiples of atoms are dense in $H^1$.
3. For $r > 0$ and $h \in \mathbb{R}^n$ the function $g(x) = f(rx - h)$ has the norm $\lVert g \rVert_{H^1} = r^{-n} \lVert f \rVert_{H^1}$.
:::

::: proof
*Part 1.* The bound of $\lVert f \rVert_1$ holds for each decomposition, so it holds for the infimum. The integral is continuous on $L^1$, and it is $0$ for atoms. If $\lVert f \rVert_{H^1} = 0$, then $f = 0$. We combine two decompositions into one series, and this gives the triangle inequality. So $H^1$ is a normed space.

For completeness let $\sum_i \lVert f_i \rVert_{H^1} < \infty$. By @thm:nsp-absolute-series it is enough to show that $\sum_i f_i$ converges in $H^1$. For each $i$ choose a decomposition $f_i = \sum_j c_{ij} a_{ij}$ with $\sum_j |c_{ij}| \le \lVert f_i \rVert_{H^1} + 2^{-i}$. All terms $c_{ij} a_{ij}$ together form an atomic decomposition, because $\sum_{i,j} |c_{ij}| < \infty$. Its sum $f$ is in $H^1$, and $f = \sum_i f_i$ in $L^1$. The function $f - \sum_{i \le m} f_i$ has the decomposition with the terms for $i > m$. So its norm is at most $\sum_{i > m} (\lVert f_i \rVert_{H^1} + 2^{-i}) \to 0$.

*Part 2.* The rest $\sum_{j > m} c_j a_j$ is an atomic decomposition, so its norm is at most $\sum_{j > m} |c_j|$.

*Part 3.* If $a$ is an atom on $Q$, then $r^n a(rx - h)$ is an atom on the cube $\frac1r(Q + h)$. So each decomposition of $f$ gives one of $g$ with the factor $r^{-n}$, and the inverse map gives the other inequality.
:::

::: example ex:hhs-telescoping (A sum that telescopes)
Let $h_j = 2^{-j} \, 1_{[0, 2^j)}$ on the line. Then $h_j - h_{j+1}$ is $2^{-j-1}$ on $[0, 2^j)$ and $-2^{-j-1}$ on $[2^j, 2^{j+1})$. This is an atom on $[0, 2^{j+1})$, and
$$ 1_{[0, 1)} - 2^{-m} \, 1_{[0, 2^m)} = \sum_{j=0}^{m-1} (h_j - h_{j+1}) $$ {#eq:hhs-telescoping}
is a sum of $m$ atoms (@fig:hhs-telescoping). For $N = 2^m - 1$ the block $1_{[N, N+1)}$ is the mirror image of $1_{[0, 1)}$ in $[0, 2^m)$. We subtract the mirror image of the sum, and the wide block cancels. So $\lVert 1_{[0, 1)} - 1_{[N, N+1)} \rVert_{H^1} \le 2m = 2 \log_2 (N + 1)$. A mass is moved over the distance $N$ in steps that double, and each step costs a constant.
:::

::: figure fig:hhs-telescoping {fig=n13-hhs-telescoping width=0.95}
The function $1_{[0, 1)} - \frac18 1_{[0, 8)}$ (top left) and the three atoms $h_0 - h_1$, $h_1 - h_2$ and $h_2 - h_3$ whose sum it is.
:::

## Dyadic atoms

When does a given function have such a decomposition? In one cube the answer is easy. The next lemma is the model for the main theorem of Section 8.4. For $f \in L^1(Q)$ let
$$ M_Q f(x) = \sup \{ |f_R| : R \in \mathcal{D}(Q), \; x \in R \} , $$ {#eq:hhs-dyadic-maximal}
where $\mathcal{D}(Q)$ is the family of the dyadic cubes of $Q$ (Section 7.3). The absolute value stands outside the mean, so $f$ can cancel in $f_R$.

::: lemma lem:hhs-dyadic (Atoms in one cube) {lean="none: new; the dyadic case can go to the Lean file of the volume"}
Let $Q$ be a cube, and let $f \in L^1(\mathbb{R}^n)$ be $0$ outside $Q$ with $\int f = 0$ and $\int_Q M_Q f \, dx < \infty$. Then $f = \sum_j c_j a_j$, where the $a_j$ are atoms on cubes of $\mathcal{D}(Q)$, and
$$ \lVert f \rVert_{H^1} \le \sum_j |c_j| \le 6 \cdot 2^n \int_Q M_Q f \, dx . $$ {#eq:hhs-dyadic}
:::

For each height $2^k$ we replace $f$ by its mean on the cubes where a mean of $f$ gets too large. The atoms are the differences of two neighboring heights.

::: proof
Let $k \in \mathbb{Z}$. We choose the maximal cubes $R \in \mathcal{D}(Q)$ with this property: $|f_R| > 2^k$, or $|f_{R'}| > 2^k$ for a child $R'$ of $R$. Let $O_k$ be their union. If $R \ne Q$ is chosen, the parent of $R$ does not have the property, so $|f_R| \le 2^k$. For $R = Q$ this holds because $f_Q = 0$. Hence a chosen cube has a child on which $M_Q f > 2^k$, and
$$ |O_k| \le 2^n \, |\{ M_Q f > 2^k \}| . $$ {#eq:hhs-open-sets}
Let $g_k = f_R$ on each chosen $R$, and $g_k = f$ outside $O_k$. At $x \in Q \setminus O_k$ all cubes $R \ni x$ have $|f_R| \le 2^k$. So $|g_k| \le 2^k$ almost everywhere, by @thm:ldiff-lebesgue-differentiation.

*The atoms.* The property for $k + 1$ implies the property for $k$. So each cube chosen for $k + 1$ lies in a cube $R$ chosen for $k$. Outside $O_k$ we have $g_{k+1} = f = g_k$. On $R$ both $g_{k+1}$ and $g_k$ have the integral $\int_R f$, because we replaced $f$ by means over cubes inside $R$. So $(g_{k+1} - g_k) 1_R$ has the integral $0$ and the bound $3 \cdot 2^k$, and it is $3 \cdot 2^k |R|$ times an atom on $R$.

*The sum of the coefficients.* By @eq:hhs-open-sets it is
$$ \sum_{k \in \mathbb{Z}} 3 \cdot 2^k |O_k| \le 3 \cdot 2^n \int_Q \sum_{k \, : \, 2^k < M_Q f(x)} 2^k \, dx \le 6 \cdot 2^n \int_Q M_Q f \, dx . $$

*The sum of the atoms.* The series of all these atoms converges in $L^1$, and its partial sums over $k$ are $g_{m+1} - g_{-m}$. We have $|g_{-m}| \le 2^{-m}$. Also $|O_m| \to 0$ by @eq:hhs-open-sets, and the sets $O_m$ decrease, so $g_{m+1} \to f$ almost everywhere. Hence the sum is $f$.
:::

The bound $|a| \le \frac{1}{|Q|}$ can be replaced by a weaker one.

::: proposition prop:hhs-l2-atoms (Atoms in $L^q$) {lean="none: new; Mathlib has no atoms"}
Let $1 < q \le \infty$, let $Q$ be a cube, and let $a \in L^q(\mathbb{R}^n)$ be $0$ outside $Q$ with $\int a = 0$ and $\lVert a \rVert_q \le |Q|^{1/q - 1}$. Then $\lVert a \rVert_{H^1} \le 6 \cdot 2^n q'$, where $q' = \frac{q}{q - 1}$. So sums of such functions, with $\sum |c_j| < \infty$, give the same space $H^1$ and an equivalent norm.
:::

By @lem:hhs-dyadic we need only bound the integral of $M_Q a$, and @exr:hhs-l2-atoms does this. We call these functions $L^q$ atoms. For $q = 2$ they fit operators that are bounded on $L^2$. In particular each $f \in L^q$ with compact support, $q > 1$ and $\int f = 0$ is in $H^1$.

For $q = 1$ the proposition is false. An integrable function with compact support and the integral $0$ need not be in $H^1$.

::: example ex:hhs-not-hardy (Integral $0$ is not enough)
Let $f(y) = \frac{1}{y \log^2 y}$ on $(0, \frac12)$, $f = - \frac{1}{\log 2}$ on $(1, 2)$, and $f = 0$ elsewhere. As $\int_0^{1/2} \frac{dy}{y \log^2 y} = \frac{1}{\log 2}$, the integral of $f$ is $0$. For $0 < x < \frac12$ the part on $(0, \frac12)$ gives, as in @eq:hht-not-integrable,
$$ |Hf(-x)| \ge \frac{1}{2 \pi x \, |\log x|} - \frac{1}{\pi \log 2} \int_1^2 \frac{dy}{x + y} \ge \frac{1}{2 \pi x \, |\log x|} - \frac1\pi . $$
The right side is not integrable near $0$, so $Hf \notin L^1(\mathbb{R})$. In the next section we prove that $H$ maps $H^1$ to $L^1$. Hence $f \notin H^1$.
:::

::: check chk:hhs-atoms
1. Let $a$ be an atom and $|c| \le 1$. Is $ca$ an atom? Is the sum of two atoms on disjoint cubes an atom?
2. Why does @prop:hhs-complete need decompositions with infinitely many terms?
3. Find $M_Q f$ for $Q = [0, 1)$ and $f = 1$ on $[0, \frac12)$, $f = -1$ on $[\frac12, 1)$.
:::
