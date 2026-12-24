---
title: Rectifiability from slices
---

By @prop:fefl-slices-whole the slices of a rectifiable current are finite sums of points with whole multiplicities. This section proves the converse, and the converse is the engine of the chapter. It turns a statement about sets of dimension $m$ into one about points.

::: theorem thm:fefl-rectifiable-slices (Rectifiability from slices) {lean="none: Mathlib has no currents and no rectifiable sets"}
Let $T$ be a normal current of dimension $m \ge 1$ on $\mathbb{R}^n$ with compact support. Suppose that for each coordinate projection $\pi$ to $m$ coordinates and almost every $y \in \mathbb{R}^m$ the slice $T_y$ is a finite sum of points with whole multiplicities. Then $T$ is rectifiable.
:::

One projection is not enough. The flow through a square in @ex:curr-spread has the slices $0$ by the coordinate $x_2$, but its slices by $x_1$ are spread over segments. The zero slice counts as an empty sum. For $m = n$ the theorem says that $[\![\mathbb{R}^n]\!] \llcorner u$ is rectifiable if $u$ has whole values almost everywhere.

The proof has four steps. The points of the slices lie on countably many Lipschitz graphs. So the measure $\lVert T \rVert$ lives on a rectifiable set. Then a blow-up gives the direction of $\vec{T}$, and the slices give the multiplicity.

## The points lie on graphs

::: lemma lem:fefl-graphs (The points of the slices lie on graphs) {lean="none: Mathlib has no currents"}
Let $T$ and $\pi$ be as in the theorem. There are countably many Lipschitz maps $g_i \colon \mathbb{R}^m \to \mathbb{R}^n$ such that for almost every $y$ all points of the sum $T_y$ lie in $\bigcup_i g_i(\mathbb{R}^m)$.
:::

::: proof
Let $N$ be the null set of part 3 of @thm:fefl-slices-bv, together with the $y$ for which $T_y$ is not a finite sum of points with whole multiplicities. Take whole numbers $\lambda \ge 1$, $q \ge 1$ and $z \ne 0$, and put $\rho = \frac1q$. Let $X(\lambda, \rho, z)$ be the set of the points $x \in \mathbb{R}^n$ for which $y = \pi(x)$ satisfies the following:

- $y \notin N$ and $M\nu(y) \le \lambda$;
- $T_y$ has the multiplicity $z$ at $x$, and all other points of $T_y$ have at least the distance $\rho$ from $x$.

By @lem:fefl-maximal, $M\nu(y) < \infty$ for almost every $y$. So for almost every $y$ all points of $T_y$ lie in the union of these countably many sets.

Let $x, x' \in X(\lambda, \rho, z)$ with $|x - x'| < \frac \rho2$, and let $y = \pi(x)$ and $y' = \pi(x')$. Test the slices with $\varphi(w) = \max \big( 0, \frac \rho2 - |w - x| \big)$. This function has the Lipschitz constant $1$ and values in $[0, 1]$. In $T_y$ only the point $x$ counts, so $T_y(\varphi) = z \frac \rho2$. The points of $T_{y'}$ other than $x'$ have at least the distance $\rho$ from $x'$, so they are outside the support of $\varphi$. So $T_{y'}(\varphi) = z \big( \frac \rho2 - |x - x'| \big)$. Now @eq:fefl-slices-lipschitz gives
$$ |x - x'| \le |z| \, |x - x'| = |T_y(\varphi) - T_{y'}(\varphi)| \le 2 c \lambda \, |\pi(x) - \pi(x')| . $$ {#eq:fefl-graph}
Cut $X(\lambda, \rho, z)$ into countably many parts of diameter less than $\frac \rho2$. On each part $\pi$ is injective, and its inverse is Lipschitz on a subset of $\mathbb{R}^m$. By @thm:lipf-kirszbraun it extends to a Lipschitz map $g_i$ on $\mathbb{R}^m$.
:::

The proof does not ask if the sets $X(\lambda, \rho, z)$ are measurable. The images $g_i(\mathbb{R}^m)$ are countable unions of compact sets, and only these images are used below.

## The current on the graphs

::: proof {of=thm:fefl-rectifiable-slices}
*Step 1: the set.* For a multi-index $I$ let $W_I = \bigcup_i g_i(\mathbb{R}^m)$ be the set of @lem:fefl-graphs for the projection to the coordinates in $I$. Let $A$ be a Borel set that does not meet $W_I$. Then $T_y(A) = 0$ for almost every $y$, and @eq:fefl-slice-measure gives $T_I(A) = 0$. Let $W$ be the union of all $W_I$. Outside $W$ all measures $T_I = \langle dx^I, \vec{T} \rangle \, \lVert T \rVert$ are $0$. Since $\vec{T} \ne 0$ almost everywhere, $\lVert T \rVert(\mathbb{R}^n \setminus W) = 0$.

The set $W$ is a countable union of sets with finite measure $\mathcal{H}^m$. By @thm:curr-absolute, $\lVert T \rVert$ is $0$ on sets with $\mathcal{H}^m = 0$. So the theorem of Radon and Nikodym (@thm:radn-radon-nikodym) gives a Borel function $\theta \ge 0$ with $\lVert T \rVert = \theta \, \mathcal{H}^m \llcorner W$. Let $E$ be the part of $W$ with $0 < \theta < \infty$. This set is $m$-rectifiable, and $\lVert T \rVert = \theta \, \mathcal{H}^m \llcorner E$. The sets $E_k = \{ x \in E : \theta(x) > \frac1k \}$ have finite measure, and their union is $E$.

*Step 2: the direction.* Fix $k$. We claim that $\vec{T}(x)$ is an orientation of the approximate tangent plane $V = T_xE_k$ at $\mathcal{H}^m$-almost every $x \in E_k$. At almost every such $x$ the plane $V$ exists (@thm:rcfb-tangent), and three more facts hold:

- $x$ is a Lebesgue point of $\theta \, \vec{T}$ for the measure $\mathcal{H}^m \llcorner E_k$ (@cor:hcov-lebesgue-points);
- the density of the measure $\lVert T \rVert \llcorner (\mathbb{R}^n \setminus E_k)$ of dimension $m$ at $x$ is $0$, by part 1 of @thm:hcov-density-comparison, because this measure of $E_k$ is $0$;
- the upper density of $\lVert \partial T \rVert$ of dimension $m$ at $x$ is finite. By the same theorem the set where it is at least $t$ has at most the measure $\frac1t \mathbf{M}(\partial T)$.

Let $v \perp V$ be a unit vector with the dual covector $v^\flat$, and let $\alpha$ be a constant $(m-1)$-covector. Take $\zeta \in C_c^\infty(B(0, 1))$ with $\int_V \zeta \, d\mathcal{H}^m = 1$. For $r > 0$ let $w = \frac{z - x}{r}$ and $f_r(z) = r \, \zeta(w) \, \langle v, w \rangle$. Then $df_r = \zeta(w) \, v^\flat + \langle v, w \rangle \, d\zeta(w)$. By the third fact
$$ r^{-m} \, |T(df_r \wedge \alpha)| = r^{-m} \, |\partial T(f_r \alpha)| \le c \, r \cdot r^{-m} \, \lVert \partial T \rVert( B(x, r) ) \to 0 \qquad (r \to 0) . $$
By the first two facts and @eq:rcfb-tangent the left side has the limit $\theta(x)$ times the absolute value of
$$ \int_V \big\langle \big( \zeta \, v^\flat + \langle v, w \rangle \, d\zeta \big) \wedge \alpha , \, \vec{T}(x) \big\rangle \, d\mathcal{H}^m(w) = \langle v^\flat \wedge \alpha, \, \vec{T}(x) \rangle , $$ {#eq:fefl-direction}
because $\langle v, w \rangle = 0$ on $V$. So this number is $0$ for all $v \perp V$ and all $\alpha$. Take an orthonormal basis $e_1, \dots, e_n$ with $e_1, \dots, e_m \in V$. Then the coefficient of $\vec{T}(x)$ at $e_K$ is $0$ if $K$ contains an index larger than $m$. So $\vec{T}(x)$ is a multiple of $e_1 \wedge \dots \wedge e_m$, and $\lVert \vec{T}(x) \rVert = 1$ makes the factor $\pm 1$.

By @cor:rcfb-locality these planes agree for different $k$. So $\tau = \vec{T}$ is an orientation of $E$.

*Step 3: the multiplicity.* Fix $k$ and $I$, with the projection $\pi$. As in the proof of @prop:fefl-slices-whole, the coarea formula on $E_k$ gives for each Borel set $A \subset E_k$ and each Borel set $C \subset \mathbb{R}^m$
$$ \int_C T_y(A) \, dy = T_I(A \cap \pi^{-1}(C)) = \int_C \, \sum_{x \in A, \, \pi(x) = y} \operatorname{sgn} \langle dx^I, \tau(x) \rangle \, \theta(x) \, dy . $$
Use this for the countably many sets $A = E_k \cap Q$, where $Q$ is a finite union of balls with rational centers and radii. For almost every $y$ the two measures $T_y \llcorner E_k$ and $\sum \pm \theta(x) [\![x]\!]$ agree on all these sets, so they are equal. So $\theta(x)$ is a whole number for each $x \in E_k \cap \pi^{-1}(y)$ with $\langle dx^I, \tau(x) \rangle \ne 0$.

Let $Z \subset E_k$ be the set where $\theta$ is not whole. By the coarea formula $\int_Z |\langle dx^I, \tau \rangle| \, d\mathcal{H}^m$ is the integral over $y$ of the number of points of $Z$ over $y$. Points with $\langle dx^I, \tau \rangle = 0$ occur only over a null set of $y$, by the same formula. So the integral is $0$. This holds for each $I$, and $\sum_I \langle dx^I, \tau \rangle^2 = |\tau|^2 = 1$. So $\mathcal{H}^m(Z) = 0$. Therefore $\theta$ has values in $\{1, 2, 3, \dots\}$ almost everywhere on $E$, and $T$ is the rectifiable current given by $E$, $\theta$ and $\tau$.
:::

Step 2 did not use whole numbers. It shows that a normal current that lives on a rectifiable set is always tangent to this set. Whole numbers were needed in two places: the points of a slice cannot be too many, and in @eq:fefl-graph a multiplicity cannot be close to $0$.

::: check chk:fefl-rectifiable-slices
1. Let $T$ be the average of the currents $[\![(0, y), (1, y)]\!]$ over $0 \le y \le 1$. Which step of the proof fails?
2. Let $T = \frac12 [\![S]\!]$ for the unit circle $S$. Which conclusions of the three steps are still true?
3. In the proof of @lem:fefl-graphs, why do we fix the multiplicity $z$ before we compare two points?
:::
