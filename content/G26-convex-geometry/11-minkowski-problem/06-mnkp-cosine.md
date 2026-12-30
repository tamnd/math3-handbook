---
title: The cosine transform
---

## Even measures and their transform

Cauchy's formula @eq:mnkp-shadow writes the area of each shadow of $K$ as an integral of $|\langle u, v \rangle|$ against $S_K$. This section asks how much of a measure such integrals see.

For a finite Borel measure $\mu$ on $S^{n-1}$, $n \ge 2$, the **cosine transform** of $\mu$ is the function
$$ C\mu(x) = \int_{S^{n-1}} |\langle x, v \rangle| \, d\mu(v) \qquad (x \in \mathbb{R}^n) . $$
For a continuous function $f$ on the sphere we write $Cf$ for the transform of the measure $f \sigma$. The measure $\mu$ is even if $\mu(-A) = \mu(A)$ for all Borel sets $A$. The kernel does not change when $v$ becomes $-v$, so $\mu$ and its even part $\mu_e(A) = \frac12 (\mu(A) + \mu(-A))$ have the same transform. So the transform can at best determine the even part. The goal of this section is that it does.

::: example ex:mnkp-plane-cosine (The transform in the plane)
Let $n = 2$ and $f(u(\theta)) = \cos(2k\theta)$, where $u(\theta) = (\cos\theta, \sin\theta)$ and $k \ge 0$ is an integer. With $\psi = \theta - \varphi$,
$$ \begin{aligned} Cf(u(\varphi)) &= \int_0^{2\pi} |\cos\psi| \cos(2k\psi + 2k\varphi) \, d\psi = \lambda_k \cos(2k\varphi), \\ \lambda_k &= \int_0^{2\pi} |\cos\psi| \cos(2k\psi) \, d\psi , \end{aligned} $$
since the part with $\sin(2k\psi)$ is odd around $\psi = 0$. The shift $\psi \mapsto \psi + \pi$ keeps the integrand, so $\lambda_k$ is twice the integral over $[-\pi/2, \pi/2]$, where $|\cos\psi| = \cos\psi$. With $2 \cos\psi \cos(2k\psi) = \cos((2k+1)\psi) + \cos((2k-1)\psi)$ and $\sin((2k \pm 1)\pi/2) = \pm(-1)^k$ we get
$$ \lambda_k = \frac{2(-1)^k}{2k+1} - \frac{2(-1)^k}{2k-1} = \frac{4(-1)^{k+1}}{4k^2 - 1} . $$
So $\lambda_0 = 4$, $\lambda_1 = \frac43$ and $\lambda_2 = -\frac{4}{15}$. The transform multiplies each even frequency by a number that is not $0$, and it makes the high frequencies small, as @fig:mnkp-caps shows. The same computation with $\sin(2k\theta)$ gives the same numbers.
:::

::: figure fig:mnkp-caps {fig=g26-mnkp-caps width=0.9}
Densities on the circle, drawn as the curves $r = f(u(\theta))$, and their cosine transforms divided by $4$. (a) $f = 1 + \frac12 \cos 2\theta$ and $\frac14 Cf = 1 + \frac16 \cos 2\varphi$. (b) $f = 1 + \frac12 \cos 4\theta$ and $\frac14 Cf = 1 - \frac{1}{30} \cos 4\varphi$.
:::

In higher dimensions spherical harmonics take the place of the frequencies, and each degree has its own multiplier, which depends on $n$. We do not need them. A Gaussian function gives every even polynomial as a cosine transform directly.

## Even polynomials are transforms

For a multi-index $\alpha = (\alpha_1, \dots, \alpha_n)$ let $x^\alpha = x_1^{\alpha_1} \cdots x_n^{\alpha_n}$, $|\alpha| = \alpha_1 + \dots + \alpha_n$, and $\partial^\alpha = \partial_1^{\alpha_1} \cdots \partial_n^{\alpha_n}$. A polynomial $p$ is even if $p(-x) = p(x)$; then only the monomials $x^\alpha$ with $|\alpha|$ even appear in $p$.

::: proposition prop:mnkp-even-polynomials (Even polynomials are cosine transforms) {lean="none: Mathlib has no cosine transform"}
Let $n \ge 2$. For each even polynomial $p$ on $\mathbb{R}^n$ there is a continuous even function $f_p$ on $S^{n-1}$ such that
$$ p(u) = \int_{S^{n-1}} f_p(v) \, |\langle u, v \rangle| \, d\sigma(v) \qquad \text{for all } u \in S^{n-1} . $$
:::

::: proof
It suffices to treat $p(x) = x^\alpha$ with $|\alpha| = 2k$. Let $g(y) = e^{-|y|^2}$. Then $\partial^\alpha g = q_\alpha g$ for a polynomial $q_\alpha$, so $\partial^\alpha g$ is integrable against $|y|$ (@thm:cvar-polar), and $\partial^\alpha g(-y) = \partial^\alpha g(y)$ since $|\alpha|$ is even. Put
$$ I(u) = \int_{\mathbb{R}^n} |\langle u, y \rangle| \, \partial^\alpha g(y) \, dy \qquad (u \in S^{n-1}) . $$

*First form of $I$.* Choose a rotation $R$ with $R u = e_n$ and substitute $y = R^{-1} w$ (@thm:cvar-linear). Then $|\langle u, y \rangle| = |w_n|$, and $g(R^{-1} w) = g(w)$. The chain rule turns $\partial_j$ into the derivative along $R e_j = u_j e_n + t_j$, where $u_j = \langle R e_j, e_n \rangle$ is the $j$-th coordinate of $u$ and $t_j$ lies in $\mathbb{R}^{n-1} \times \{0\}$. These derivatives commute, so $(\partial^\alpha g)(R^{-1} w)$ is $u^\alpha \partial_n^{2k} g(w)$ plus terms in which a derivative along some $t_j$ acts last. Such a term has the integral $0$ over $w' = (w_1, \dots, w_{n-1})$, for each fixed $w_n$. By @thm:fub-fubini we integrate first along the line of $t_j$, and along a line the integral of the derivative of a polynomial times $e^{-|w|^2}$ is $0$. Since $g(w) = e^{-|w'|^2} e^{-w_n^2}$, @prop:cvar-gaussian gives
$$ I(u) = u^\alpha \int_{\mathbb{R}^{n-1}} e^{-|w'|^2} \, dw' \int_{\mathbb{R}} |s| \, \phi^{(2k)}(s) \, ds = J_k \, u^\alpha, \qquad J_k = \pi^{(n-1)/2} \int_{\mathbb{R}} |s| \, \phi^{(2k)}(s) \, ds , $$
with $\phi(s) = e^{-s^2}$. For $k = 0$, $J_0 = \pi^{(n-1)/2}$. For $k \ge 1$, two integrations by parts on $[0, \infty)$ give $\int_{\mathbb{R}} |s| \phi^{(2k)}(s) \, ds = 2 \phi^{(2k-2)}(0)$, and the series $\phi(s) = \sum_j (-1)^j s^{2j} / j!$ gives $\phi^{(2k-2)}(0) = (-1)^{k-1} (2k-2)! / (k-1)!$. So $J_k \ne 0$.

*Second form of $I$.* By @thm:cvar-polar for the integrable function $|\langle u, y \rangle| \partial^\alpha g(y)$,
$$ I(u) = \int_0^\infty \int_{S^{n-1}} r |\langle u, v \rangle| \, \partial^\alpha g(r v) \, d\sigma(v) \, r^{n-1} \, dr = \int_{S^{n-1}} |\langle u, v \rangle| \, F(v) \, d\sigma(v) , $$
with $F(v) = \int_0^\infty r^n \partial^\alpha g(r v) \, dr$, after an exchange of the integrals by @thm:fub-fubini. The integrand of $F$ is bounded by $C r^n (1 + r)^{2k} e^{-r^2}$, so $F$ is continuous by dominated convergence (@thm:mct-dominated), and $F$ is even. Thus $f_p = F / J_k$ works for $p = x^\alpha$, and sums of such functions work for even polynomials.
:::

## The uniqueness theorem

::: theorem thm:mnkp-cosine (The cosine transform is injective on even measures) {lean="none: Mathlib has no cosine transform"}
Let $n \ge 2$, and let $\mu$ and $\nu$ be finite even Borel measures on $S^{n-1}$ with $C\mu(u) = C\nu(u)$ for all $u \in S^{n-1}$. Then $\mu = \nu$.
:::

The proof has four steps.

1. Integrate $C\mu$ against the functions $f_p$ of @prop:mnkp-even-polynomials.
2. Get $\int p \, d\mu = \int p \, d\nu$ for even polynomials $p$.
3. Pass to all even continuous functions by Stone-Weierstrass, and to all continuous functions by evenness.
4. Apply the uniqueness in the theorem of Riesz.

::: proof
Let $p$ be an even polynomial. All the functions are bounded and the measures are finite, so @thm:fub-fubini gives
$$ \int p \, d\mu = \int \Big( \int f_p(v) |\langle u, v \rangle| \, d\sigma(v) \Big) d\mu(u) = \int f_p(v) \, C\mu(v) \, d\sigma(v) , $$
and the same for $\nu$. So $\int p \, d\mu = \int p \, d\nu$. Let $f$ be continuous and even on the sphere and $\varepsilon > 0$. The polynomials form a subalgebra of $C(S^{n-1})$ that contains the constants and separates points, so by @thm:sw-stone-weierstrass there is a polynomial $q$ with $|f - q| < \varepsilon$ on the sphere. The even polynomial $p(x) = \frac12 (q(x) + q(-x))$ satisfies $|f(u) - p(u)| \le \frac12 |f(u) - q(u)| + \frac12 |f(-u) - q(-u)| < \varepsilon$. So $\int f \, d\mu = \int f \, d\nu$. For an odd continuous function $f$, evenness gives $\int f \, d\mu = \int f(-u) \, d\mu(u) = -\int f \, d\mu$, so $\int f \, d\mu = 0 = \int f \, d\nu$. Each continuous function is the sum of an even and an odd one. By @thm:rmk-regular and the uniqueness in @thm:rmk-riesz, $\mu = \nu$.
:::

## Zonoids

A limit of measures needs a compactness theorem, which the next lemma gives.

::: lemma lem:mnkp-weak-compact (Weak compactness) {lean="none: Mathlib has isCompact_setOfPred_finiteMeasure_le_of_compactSpace, in the language of the topology of finite measures"}
Let $n \ge 2$ and let $(\mu_k)$ be finite Borel measures on $S^{n-1}$ with $\mu_k(S^{n-1}) \le M$ for all $k$. Then a subsequence converges weakly to a finite Borel measure.
:::

::: proof
The polynomials with rational coefficients form a countable set $\{\varphi_1, \varphi_2, \dots\}$, and they are dense in $C(S^{n-1})$ by @thm:sw-stone-weierstrass and a rational approximation of the coefficients. Since $|\int \varphi_j \, d\mu_k| \le M \|\varphi_j\|$, a diagonal argument gives a subsequence $(\mu_{k_l})$ along which $\int \varphi_j \, d\mu_{k_l}$ converges for each $j$. For $f \in C(S^{n-1})$ and $\|f - \varphi_j\| < \varepsilon$,
$$ \Big| \int f \, d\mu_{k_l} - \int f \, d\mu_{k_{l'}} \Big| \le 2 M \varepsilon + \Big| \int \varphi_j \, d\mu_{k_l} - \int \varphi_j \, d\mu_{k_{l'}} \Big| , $$
so $\Lambda(f) = \lim_l \int f \, d\mu_{k_l}$ exists. It is a positive linear functional on $C(S^{n-1})$, so @thm:rmk-riesz gives a finite Borel measure $\mu$ with $\Lambda(f) = \int f \, d\mu$.
:::

In @sec:plbd-cases a zonoid is a limit of zonotopes in the Hausdorff metric. The zonotope $c + [-a_1, a_1] + \dots + [-a_k, a_k]$ has the support function $\langle c, x \rangle + \sum_i |\langle a_i, x \rangle|$ (@prop:pltp-zonotope). This is $\langle c, x \rangle + C\rho(x)$ for the even measure $\rho = \sum_i \frac{|a_i|}{2} (\delta_{a_i/|a_i|} + \delta_{-a_i/|a_i|})$, the sum over $a_i \ne 0$.

::: theorem thm:mnkp-zonoid (Zonoids and even measures) {lean="none: Mathlib has no zonoids"}
Let $n \ge 2$. A convex body $Z$ in $\mathbb{R}^n$ is a zonoid if and only if there are a point $c$ and a finite even Borel measure $\rho$ on $S^{n-1}$ with
$$ h_Z(x) = \langle c, x \rangle + C\rho(x) \qquad \text{for all } x \in \mathbb{R}^n . $$ {#eq:mnkp-zonoid}
Then $c$ is the centre of $Z$, and $\rho$ is unique.
:::

::: proof
Uniqueness: $h_Z(u) - h_Z(-u) = 2\langle c, u \rangle$ fixes $c$, and then @thm:mnkp-cosine fixes $\rho$. The function $C\rho$ is even, so $Z - c$ is symmetric.

Let $Z_k \to Z$ with zonotopes $Z_k$, $h_{Z_k} = \langle c_k, \cdot \rangle + C\rho_k$. By @eq:cbod-metric, $h_{Z_k} \to h_Z$ uniformly on the sphere. Since $\int \langle c_k, u \rangle \, d\sigma(u) = 0$, part 2 of @thm:mixv-cauchy and @thm:fub-tonelli give
$$ \int_{S^{n-1}} h_{Z_k} \, d\sigma = \int \int |\langle u, v \rangle| \, d\sigma(u) \, d\rho_k(v) = 2\kappa_{n-1} \rho_k(S^{n-1}) , $$
so the masses $\rho_k(S^{n-1})$ are bounded. Also $2\langle c_k, u \rangle = h_{Z_k}(u) - h_{Z_k}(-u) \to h_Z(u) - h_Z(-u)$, so $c_k \to c$ with $2\langle c, u \rangle = h_Z(u) - h_Z(-u)$. By @lem:mnkp-weak-compact a subsequence of $(\rho_k)$ converges weakly to a measure $\rho$, which is even since each $\rho_k$ is. For fixed $x$ the function $v \mapsto |\langle x, v \rangle|$ is continuous, so $C\rho_k(x) \to C\rho(x)$, and @eq:mnkp-zonoid follows.

Conversely, let @eq:mnkp-zonoid hold. Let $S^+$ be the set of unit vectors whose first nonzero coordinate is positive, so that the sphere is the disjoint union of $S^+$ and $-S^+$. For $k \ge 1$ divide $S^+$ into finitely many Borel sets $A_j$ of diameter less than $1/k$, as in the proof of @lem:mnkp-discrete, and choose $a_j \in A_j$. Let $Z_k = c + \sum_j [-2\rho(A_j) a_j, 2\rho(A_j) a_j]$. For $|x| \le 1$ and $v \in \pm A_j$ we have $\big| |\langle x, v \rangle| - |\langle x, a_j \rangle| \big| \le |v \mp a_j| < 1/k$, so
$$ | h_Z(x) - h_{Z_k}(x) | = \Big| \sum_j \int_{A_j \cup (-A_j)} \big( |\langle x, v \rangle| - |\langle x, a_j \rangle| \big) \, d\rho(v) \Big| \le \frac{\rho(S^{n-1})}{k} . $$
So $Z_k \to Z$ by @eq:cbod-metric, and $Z$ is a zonoid.
:::

Not every symmetric body is a zonoid. A zonoid satisfies an inequality of Hlawka that the octahedron breaks.

::: example ex:mnkp-octahedron (The octahedron is not a zonoid)
For real numbers $a, b, d$,
$$ |a| + |b| + |d| + |a + b + d| \ge |a + b| + |b + d| + |d + a| . $$
Both sides are symmetric in the three numbers and keep their values when all three change sign. Two of the three numbers have the same sign, so we can take $a, b \ge 0$. Then the inequality reads $|d| + |a + b + d| \ge |b + d| + |a + d|$. For $d \ge 0$ and for $d \le -(a + b)$ both sides are equal. For $-(a + b) < d < 0$ it reads $|b + d| + |a + d| \le a + b$, and this holds for each choice of the signs of $b + d$ and $a + d$. Put $a = \langle x, v \rangle$, $b = \langle y, v \rangle$, $d = \langle z, v \rangle$ and integrate against $\rho$. The linear parts $\langle c, \cdot \rangle$ cancel, so each zonoid satisfies
$$ h_Z(x) + h_Z(y) + h_Z(z) + h_Z(x + y + z) \ge h_Z(x + y) + h_Z(y + z) + h_Z(z + x) . $$
The octahedron $O = \operatorname{conv}\{ \pm e_1, \pm e_2, \pm e_3 \}$ has $h_O(x) = \max_i |x_i|$. For $x = (1, 1, 0)$, $y = (1, 0, 1)$ and $z = (0, 1, 1)$ the left side is $1 + 1 + 1 + 2 = 5$ and the right side is $2 + 2 + 2 = 6$. So $O$ is not a zonoid.
:::

::: check chk:mnkp-cosine

1. Find the cosine transform of $\delta_{e_1} + \delta_{-e_1}$ on $S^{n-1}$. Which body has it as its support function?
2. In the plane, find a density $f$ with $Cf(u(\varphi)) = 3 + \cos 2\varphi$.
3. Check the inequality of Hlawka for the cube $[-1, 1]^3$, with $h(x) = |x_1| + |x_2| + |x_3|$, at the points of @ex:mnkp-octahedron.
:::
