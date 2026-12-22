---
title: Exercises
---

$U$ is bounded and open, if nothing else is said. $A$ is symmetric and measurable with the bounds $a_0$ and $a_1$. $C_n$ is the constant of @thm:eks-abp.

::: exercise exr:eks-four-dimensions {level=1}
Let $n = 4$ and $b = 5$ in @prop:eks-nonuniqueness. Find $\gamma$ and all $p$ with $u \in W^{2,p}(B_1)$. How large must $b$ be for a second solution in $W^{2,3}(B_1)$?
:::

::: exercise exr:eks-cosine {level=1}
Let $u = \cos x$ on $(-3, 3)$. Show that the upper contact set is $[-y_*, y_*]$, and find $y_*$ to two decimals from the tangent that passes through an end point of the graph. Compare the slopes at the contact points with @eq:eks-slopes.
:::

::: exercise exr:eks-means {level=1}
Let $M$ be a symmetric $n \times n$ matrix with $M \ge 0$.

1. Show $n (\det M)^{1/n} \le \operatorname{tr} M$. When are both sides equal?
2. Let $M > 0$. Find a symmetric matrix $A > 0$ with $\det A = 1$ and $\operatorname{tr}(AM) = n (\det M)^{1/n}$. What does this say about @eq:eks-det-trace?
:::

::: exercise exr:eks-classify {level=1}
Which of these equations for $u$ on an open set in $\mathbb{R}^2$ are fully nonlinear elliptic equations? For which of them does @eq:eks-f-elliptic hold, or the inequality for differences that replaces it in @ex:eks-operators?

1. $\Delta u = |\nabla u|^2$.
2. $\max (\Delta u, \ 2 \, \partial_{11} u + \partial_{22} u) = 0$.
3. $\partial_{11} u \, \partial_{22} u - (\partial_{12} u)^2 = 1$.
4. $(1 + (\partial_2 u)^2) \, \partial_{11} u - 2 \, \partial_1 u \, \partial_2 u \, \partial_{12} u + (1 + (\partial_1 u)^2) \, \partial_{22} u = 0$.
:::

::: exercise exr:eks-nonuniqueness {level=2}
Prove @prop:eks-nonuniqueness.

1. Show that $0 < \gamma < 1$ is the same as $b > n - 2$, and find the eigenvalues of $A(x)$.
2. Derive the two formulas for the second derivatives of $|x|^\gamma$ below the proposition.
3. Show that $|x|^\gamma \in W^{2,p}(B_1)$ if and only if $(2 - \gamma) \, p < n$.
:::

::: exercise exr:eks-one-dimension {level=2}
Let $U = (0, d)$, let $a \ge a_0 > 0$ be measurable, and let $u \in C([0, d])$ have a derivative $u'$ that is absolutely continuous on compact subintervals, with $-a u'' \le f$ almost everywhere. Let $m = \max(u(0), u(d), 0)$.

1. Prove without the contact set
$$ \max u \le m + \frac{d}{4 a_0} \int_{\{ u > m \}} f_+ \, dx . $$
2. Show that $\frac{d}{4 a_0}$ cannot be replaced by a smaller number.
3. Which constant does @thm:eks-abp give?
:::

::: exercise exr:eks-small-volume {level=2}
Prove @prop:eks-small-volume. Write $c = c_+ - c_-$, and move the term with $c_-$ to the right side.
:::

::: exercise exr:eks-approximation {level=2}
Let $n \ge 2$ and $b > n - 2$, and let $A$ be the matrix @eq:eks-radial-matrix. Let $\psi \in C^\infty(\mathbb{R})$ with $0 \le \psi \le 1$, $\psi(s) = 0$ for $s \le \frac12$ and $\psi(s) = 1$ for $s \ge 1$, and let $A_k(x) = I + b \, \psi(k |x|) \, \frac{x \otimes x}{|x|^2}$.

1. Find a function $v = \kappa (1 - |x|^2)$ with $-A : D^2 v = 1$ in $B_1 \setminus \{ 0 \}$.
2. Let $u_k$ be the solution of $-A_k : D^2 u_k = 1$ in $B_1$ with $u_k = 0$ on $\partial B_1$. Show that $u_k \to v$ uniformly on $\bar B_1$, and find a rate.
3. For small $p$ the functions $v + t (|x|^\gamma - 1)$ with $t \in \mathbb{R}$ are strong solutions for $A$ too. Which of them does the approximation choose, and why?
:::

::: exercise exr:eks-line {level=2}
Take @lem:eks-covering in dimension $1$, with $[0, 1]$ in the place of $Q_1$, and let $\delta = \frac12$.

1. Let $E = [0, \frac14] \cup [\frac12, \frac58]$. Find the largest dyadic intervals $Q$ with $|E \cap Q| > \frac12 |Q|$, their predecessors, and the smallest set $G$ that is allowed. Check the lemma.
2. Show that the lemma is false without the hypothesis $|E| \le \delta$.
:::

::: exercise exr:eks-liouville {level=2}
Let $u \in W^{2,n}_{\mathrm{loc}}(\mathbb{R}^n)$ satisfy $A : D^2 u = 0$ almost everywhere in $\mathbb{R}^n$. Let $\gamma$ be the exponent of @thm:eks-holder.

1. Show: if $|u(x)| \le K (1 + |x|)^\beta$ for a $\beta$ with $0 \le \beta < \gamma$, then $u$ is constant.
2. Show: if $u$ is bounded from below, then $u$ is constant.
:::

::: exercise exr:eks-flat-boundary {level=2}
Let $B_r^+ = \{ x \in B_r : x_n > 0 \}$, and let $u \in W^{2,n}(B_2^+)$ satisfy $-A : D^2 u = f$ almost everywhere in $B_2^+$ and $u = 0$ for $x_n = 0$. Let $Sx = (x_1, \dots, x_{n-1}, -x_n)$, and let $\tilde u = u$ for $x_n \ge 0$ and $\tilde u(x) = -u(Sx)$ for $x_n < 0$.

1. Show $\tilde u \in W^{2,n}(B_2)$.
2. Find the equation for $\tilde u$ in $B_2$, and show that its matrix has the bounds $a_0$ and $a_1$.
3. Conclude that @eq:eks-holder holds in $B_1^+$ up to the flat side.
4. For smooth $A$, is the new matrix continuous? Why was this a trouble in Chapter 6, and why is it none here?
:::

::: exercise exr:eks-drift {level=3}
Prove @prop:eks-abp-drift. Let first $u$ be of class $C^2$ in $U$, and let $M = \max_{\bar U} u - m > 0$ and $\mu > 0$ with $\mu \ge \lVert f_+ \rVert_{L^n(U)}$.

1. Show at the contact points with $u > m$
$$ (-A : D^2 u)^n \le 2^{n-1} \Big( \frac{f_+^n}{\mu^n} + |b|^n \Big) \big( |\nabla u|^n + \mu^n \big) . $$
2. Use @eq:eks-area with $g(p) = (|p|^n + \mu^n)^{-1}$, and compute the integral of $g$ over $B_{M/d}$. Conclude
$$ M \le d \mu \, \big( e^{K / \omega_n} - 1 \big)^{1/n} , \qquad K = \frac{2^{n-1} \big( 1 + \lVert b \rVert_{L^n(U)}^n \big)}{(n a_0)^n} . $$
3. Extend this to $u \in W^{2,n}_{\mathrm{loc}}(U) \cap C(\bar U)$. Where do you need that $b$ is bounded?
:::

::: exercise exr:eks-c1-proof {level=3}
Prove @prop:eks-c1-estimate. Let $\gamma$ be the exponent of @thm:eks-holder, let $[v]_s$ be the supremum of $\frac{|v(x) - v(y)|}{|x - y|^\gamma}$ over all $x \ne y$ in $B_s$, and let $S = \sup_{B_1} |u|$. Let $\frac12 \le s < t \le \frac34$ and $t' = \frac{s + t}{2}$.

1. Use @thm:eks-holder for $w_h(x) = \frac1h (u(x + he) - u(x))$ with $|e| = 1$ in small balls, and let $h \to 0$. Show $[\nabla u]_s \le C (t - s)^{-\gamma} \sup_{B_{t'}} |\nabla u|$.
2. Show for $y \in B_{t'}$ and $0 < \rho \le \frac{t - s}{4}$ that $|\nabla u(y)| \le \rho^\gamma [\nabla u]_t + \frac2\rho S$.
3. Choose $\rho = \eta (t - s)$ with a small universal $\eta$, and use @lem:esc-absorb.
4. Bound $\sup_{B_{1/2}} |\nabla u|$.
:::

::: exercise exr:eks-plane {level=3}
Let $U \subset \mathbb{R}^2$ be bounded, open and convex. Let $|A|^2 = \sum a_{ij}^2$ and $\theta = \frac{\operatorname{tr} A}{|A|^2}$. The norms without a name are those of $L^2(U)$.

1. Show $|\Delta w - \theta A : D^2 w| \le q \, |D^2 w|$ almost everywhere for $w \in H^2(U)$, with $q = \frac{a_1 - a_0}{\sqrt{a_0^2 + a_1^2}} < 1$.
2. Show with @thm:edq-convex that $\lVert D^2 w \rVert \le \frac{1}{1 - q} \lVert \theta A : D^2 w \rVert$ for $w \in H^2(U) \cap H_0^1(U)$.
3. Show that for each $f \in L^2(U)$ there is exactly one $u \in H^2(U) \cap H_0^1(U)$ with $-A : D^2 u = f$ almost everywhere. For given $w$ solve $-\Delta u = \theta f + \theta A : D^2 w - \Delta w$ first.
4. In dimension $n$ the same argument works if $\sup \big( n - \frac{(\operatorname{tr} A)^2}{|A|^2} \big) < 1$. This is the condition of Cordes [@cordes1956]. For which $b > 0$ does the matrix @eq:eks-radial-matrix satisfy it for $n = 3$? Compare with the $b$ for which $|x|^\gamma \in W^{2,2}(B_1)$.
:::

::: exercise exr:eks-hitting {level=4 source=krylovsafonov1979}
Let $B = B_{2 \sqrt n}$, let $F \subset Q_1$ be compact with $|F| > 0$, and let $w \in W^{2,n}_{\mathrm{loc}}(B \setminus F) \cap C(\bar B)$ with $0 \le w \le 1$, $w = 1$ on $F$, $w = 0$ on $\partial B$ and $A : D^2 w = 0$ almost everywhere in $B \setminus F$. In the language of random paths $w(x)$ is the probability that the path from $x$ hits $F$ before it leaves $B$. Let $M$ and $\mu$ be the constants of @lem:eks-measure.

1. Let $|F| > 1 - \mu$. Show $w \ge \frac1M$ on $Q_3$.
2. Let $0 < \eta \le 1$. Suppose that $w$ is defined in the ball $B_{2n}$ in the same way, instead of $B$. Show: if $|F| \ge \eta$, then $w \ge c$ on $Q_3$, where $c > 0$ depends only on $n$, $a_0$, $a_1$ and $\eta$. Follow the proof of @eq:eks-induction for the function $\lambda w$ with $\lambda = (\min_{Q_3} w)^{-1}$, for the heights $M^k < \lambda$.
3. Let $u \in W^{2,n}_{\mathrm{loc}}(\mathbb{R}^n)$ with $A : D^2 u = 0$ and $0 \le u \le 1$ in $Q_{4 \sqrt n}$. Show with @thm:eks-weak-harnack that the oscillation of $u$ on $Q_3$ is at most $1 - c$ with a universal $c > 0$. So a bound for sets of positive measure, as in the title of the article, is enough for Hölder continuity.
:::

::: exercise exr:eks-two-limits {level=4 source=nadirashvili1997}
Let $\partial U$ be of class $C^\infty$, let $f$ be bounded, and let $g \in C^2(\bar U)$. Let $A_1, A_2, \dots$ be continuous on $\bar U$ with the bounds $a_0$ and $a_1$ and $A_k \to A$ almost everywhere. Let $u_k$ be the solution of $-A_k : D^2 u_k = f$ in $U$ with $u_k = g$ on $\partial U$.

1. Show that a subsequence converges uniformly on compact subsets of $U$.
2. Suppose that there is a $u \in W^{2,n}(U)$ with $-A : D^2 u = f$ almost everywhere and $u = g$ on $\partial U$. Show that $u_k \to u$ uniformly on $\bar U$ for the whole sequence and for each choice of the $A_k$.
3. Nadirashvili found for $n \ge 3$ a matrix $A$ and two sequences of this kind with different limits. What follows for this $A$ from part 2? Why is there no such example for convex $U$ in the plane?
:::

::: exercise exr:eks-compute {level=2 compute=true}
Take the grid with $N = 64$ on the unit square. At each interior point let $A$ have the eigenvalues $1$ and $5$ and an axis with a random angle, independent of the other points. Solve $L_h u = 0$ with @alg:eks-scheme, where $u = 1$ at the boundary points with $x_1 > \frac12$ and $u = 0$ at the others. Compute the oscillation of $u$ in the discs of radius $2h$, $4h$, $8h$ and $16h$ about the center of the square. Which Hölder exponent do you read off? Compare with @thm:eks-holder.
:::

::: exercise exr:eks-lean-means {level=1 lean=true}
State and prove in Lean: for real $a$, $b$ and $c$ with $a x^2 + 2bxy + cy^2 \ge 0$ for all $x$ and $y$ we have $ac - b^2 \ge 0$ and $2 \sqrt{ac - b^2} \le a + c$. This is @eq:eks-det-trace for $n = 2$ and $A = I$.
:::

## Talk about it

- Explain to a friend with a sheet of paper and a bowl why a high top must be touched by many planes.
- Why can one move a derivative in $\operatorname{div}(A \nabla u)$ but not in $A : D^2 u$? What replaces the test function in this chapter?
- A proof gives $\varepsilon = 3.6 \cdot 10^{-12}$. Is this a useful theorem? Name two results of this chapter that need only $\varepsilon > 0$.
- Project: play the game from the start of the chapter with a die on a board of $9 \times 9$ squares. At each square one person says "row" or "column". For "row" the token moves in its row if the die shows $1$ to $5$, and in its column if it shows $6$. For "column" it is the other way. A coin decides between the two directions. How much can this person change the chance to leave through the east side?
