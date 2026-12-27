---
title: Holomorphic in each variable is enough
---

Section 1.1 left a question open. Let $f$ be a function on an open set $\Omega \subseteq \mathbb{C}^n$ that is holomorphic in each single variable when the others are fixed. Is $f$ holomorphic, without the hypothesis that it is continuous or bounded?

For real variables the answer is no. The function $g(x, y) = \frac{xy}{x^2 + y^2}$ with $g(0, 0) = 0$ is real analytic in $x$ for each fixed $y$, and in $y$ for each fixed $x$. But $g(x, x) = \frac12$ for $x \ne 0$, so $g$ is not continuous at 0. With complex numbers this example fails: $\frac{zw}{z^2 + w^2}$ has a pole in $z$ at $\pm i w$. Hartogs proved in 1906 that there is no example at all.

::: theorem thm:plsh-separate (Hartogs' theorem on separate analyticity) {lean="none: not in Mathlib"}
Let $\Omega \subseteq \mathbb{C}^n$ be open. If $f \colon \Omega \to \mathbb{C}$ is holomorphic in each variable, then $f \in \mathcal{O}(\Omega)$. This is **Hartogs' theorem on separate analyticity**.
:::

By part 2 of @prop:hsev-osgood it is enough to show that each point of $\Omega$ has a neighborhood on which $f$ is bounded. The proof does this in four steps.

1. By induction $f$ is holomorphic in $z' = (z_1, \ldots, z_{n-1})$ together. Baire's theorem gives a thin polydisc on which $f$ is bounded. It is thin in $z'$ and has the full width in $z_n$.
2. There $f$ is a power series in $z'$ whose coefficients $c_\nu(z_n)$ are holomorphic.
3. For each fixed $z_n$ this series converges in a large polydisc. This gives an upper limit for the size of the coefficients at each point $z_n$.
4. Hartogs' lemma makes this limit uniform. So the series is bounded on a large polydisc, which contains the given point.

@fig:plsh-separate shows the three polydiscs.

::: figure fig:plsh-separate {fig=n15-plsh-separate width=0.95 panels=2}
The polydiscs in the proof for $n = 2$ and $R = 1$, in the plane of $\operatorname{Re} z_1$ and $\operatorname{Re} z_2$. Left: Baire's theorem gives a narrow set around $p$ with the full height, on which $f$ is bounded. The set on which each single series converges is wide. Right: Hartogs' lemma gives a bound on a set that is wide enough to contain a neighborhood of the point 0.
:::

::: proof
We use induction on $n$. For $n = 1$ there is nothing to prove. Let $n \ge 2$, and let the theorem be true for $n - 1$ variables. Let a point of $\Omega$ be given. After a translation it is 0. Choose $R > 0$ such that all $z$ with $\lvert z \rvert_\infty \le R$ lie in $\Omega$. For $z' \in \mathbb{C}^{n-1}$ we write $\lvert z' \rvert_\infty$ for the largest $\lvert z_j \rvert$, and $P'(p, s)$ for the polydisc in $\mathbb{C}^{n-1}$ with center $p$ and all radii $s$.

*Step 1.* The set $X = \{ z' : \lvert z' \rvert_\infty \le R \}$ is a complete metric space. For $M = 1, 2, \ldots$ let
$$ E_M = \{ z' \in X : \lvert f(z', z_n) \rvert \le M \text{ for all } \lvert z_n \rvert \le R \} . $$ {#eq:plsh-baire}
For fixed $z_n$ the function $f(\cdot, z_n)$ is holomorphic in each of the $n - 1$ variables near $X$. By induction it is holomorphic, so it is continuous. Hence $E_M$ is an intersection of closed sets, and it is closed. For fixed $z' \in X$ the function $f(z', \cdot)$ is continuous on the disc $\lvert z_n \rvert \le R$, so it is bounded there. This means that $X$ is the union of the sets $E_M$. By part 3 of @cor:baire-category the interiors of the $E_M$ together are dense in $X$. So there are an $M \ge 1$, a point $p$ with $\lvert p \rvert_\infty < \frac R4$ and a number $s > 0$ with $P'(p, s) \subseteq E_M$.

*Step 2.* On $P'(p, s) \times D(0, R)$ we have $\lvert f \rvert \le M$. By part 2 of @prop:hsev-osgood $f$ is holomorphic there. By @thm:hsev-taylor
$$ f(z', z_n) = \sum_\nu c_\nu(z_n) \, (z' - p)^\nu , \qquad c_\nu(z_n) = \frac{1}{\nu!} \, \partial^\nu f(p, z_n) , $$ {#eq:plsh-series}
where $\nu$ runs through the multi-indices for $z'$. By @thm:hsev-equivalent the functions $c_\nu$ are holomorphic on $D(0, R)$. By Cauchy's estimates $\lvert c_\nu \rvert \le M s^{-\lvert \nu \rvert}$ there.

*Step 3.* Fix $z_n \in D(0, R)$. The function $f(\cdot, z_n)$ is holomorphic on $P'(p, \frac34 R)$, since this polydisc lies in $X$. Its Taylor coefficients at $p$ are the $c_\nu(z_n)$. So the series @eq:plsh-series converges absolutely on this polydisc, and its sum is $f(z', z_n)$. In particular, for $0 < t < \frac34 R$ we have $\lvert c_\nu(z_n) \rvert \, t^{\lvert \nu \rvert} \le 1$ for all $\nu$ except finitely many. For $k \ge 1$ put
$$ v_k(z_n) = \max_{\lvert \nu \rvert = k} \frac1k \log \lvert c_\nu(z_n) \rvert , \qquad \log 0 = -\infty . $$ {#eq:plsh-coefficients}
Then $\limsup_k v_k(z_n) \le -\log t$ for each $t < \frac34 R$. So $\limsup_k v_k(z_n) \le -\log(\frac34 R)$ for each $z_n \in D(0, R)$.

*Step 4.* The functions $v_k$ are subharmonic on $D(0, R)$. For $\log \lvert c_\nu \rvert$ is subharmonic by @ex:plsh-log. If $v_k(a) = \frac1k \log \lvert c_\nu(a) \rvert$ for one $\nu$, then this number is at most the mean of $\frac1k \log \lvert c_\nu \rvert$ over a small circle around $a$, and at most the mean of $v_k$. The bound of step 2 gives $v_k \le \log M - \log s$ for all $k$. So @lem:plsh-hartogs applies, with $c = -\log(\frac34 R)$, the compact set $\lvert z_n \rvert \le \frac R2$ and $\varepsilon = \log \frac32$. We get a $k_0$ with
$$ \lvert c_\nu(z_n) \rvert \le \Bigl( \frac2R \Bigr)^{\lvert \nu \rvert} \qquad \text{for } \lvert z_n \rvert \le \tfrac R2 \text{ and } \lvert \nu \rvert \ge k_0 . $$ {#eq:plsh-uniform}
Let $z' \in P'(p, \frac38 R)$. For $\lvert \nu \rvert \ge k_0$ the term of the series is at most $(\frac34)^{\lvert \nu \rvert}$, and the sum of these numbers over all $\nu$ is $4^{n-1}$ by @eq:hsev-geometric. The finitely many other terms are bounded too, by step 2. So $f$ is bounded on $P'(p, \frac38 R) \times D(0, \frac R2)$. Since $\lvert p \rvert_\infty < \frac R4$, this set contains all $z$ with $\lvert z \rvert_\infty < \frac R8$.
:::

The proof shows how weak the information from Baire's theorem is. We do not know $M$, and we do not know how small $s$ is. This does not matter: the bound $\log M - \log s$ is only needed as the common bound in Hartogs' lemma. The good constant $\frac34 R$ comes from the upper limits.

From now on we may call a function holomorphic as soon as it is holomorphic in each variable. It is not enough to test $f$ on a smaller family of lines. The function $f(z, w) = 1$ for $zw = 0$ and $f(z, w) = 0$ for $zw \ne 0$ is holomorphic on the line $w = 0$ and on the line $z = 0$. But on the line $w = 1$ it is not continuous at $z = 0$.

::: check chk:plsh-separate
1. Where does the proof use that the disc for $z_n$ in $E_M$ has the full radius $R$, and not only some radius?
2. Why is the theorem for $n - 1$ variables needed to see that $E_M$ is closed?
3. Let $f$ be a function on $\mathbb{C}^2$ that is a polynomial in $z$ for each fixed $w$, and a polynomial in $w$ for each fixed $z$. Which theorem says that $f$ is holomorphic?
:::
