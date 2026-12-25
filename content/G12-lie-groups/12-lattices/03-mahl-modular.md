---
title: The modular group
---

Let $G = SL(n, \mathbb{R})$ and $\Gamma = SL(n, \mathbb{Z})$. This section describes $G/\Gamma$ for $n = 2$ and computes the covolume. We first need coordinates on $G$ in which the Haar measure is easy, and we take them for all $n$ at once. Let $K = SO(n)$, let $A$ be the group of the diagonal matrices $a = \operatorname{diag}(a_1, \dots, a_n)$ with $a_i > 0$ and $\det a = 1$, and let $N$ be the group of the upper triangular matrices with $1$ on the diagonal.

::: lemma lem:mahl-kan (Haar measure in the coordinates $KAN$) {lean="none: the proof is long and is left to a later pass"}
Each $g \in SL(n, \mathbb{R})$ is $g = kan$ in exactly one way, with $k \in K$, $a \in A$, $n \in N$. The map $(k, a, n) \mapsto kan$ is a homeomorphism from $K \times A \times N$ to $G$. A Haar measure of $G$ is
$$ d\mu_G(kan) = \rho(a) \, dk \, da \, dn , \qquad \rho(a) = \prod_{i < j} \frac{a_i}{a_j} , $$ {#eq:mahl-kan}
where $dk$ and $da$ are Haar measures of $K$ and $A$, and $dn = \prod_{i < j} dn_{ij}$.
:::

::: proof
Let $v_1, \dots, v_n$ be the columns of $g$. The Gram-Schmidt process gives orthonormal vectors $k_1, \dots, k_n$ and numbers $a_i > 0$, $n_{ij}$ with
$$ v_j = a_jk_j + \sum_{i < j} a_in_{ij}k_i . $$ {#eq:mahl-gram}
This is $g = kan$. The factors are unique and depend continuously on $g$. Also $\det k = \pm 1$ has the sign of $\det g = 1$, so $k \in K$ and $\det a = 1$.

Let $B = AN$. The group $K \times B$ acts on $G$ by $(k, b)\cdot g = kgb^{-1}$. By the first part this action is transitive, and only the unit has a fixed point, so there is one invariant Radon measure on $G$ up to a factor. The group $G$ is unimodular (@prop:lhaa-unimodular), so $\mu_G$ is such a measure. We show that $\rho(a) \, dk \, da \, dn$ is another one. It is invariant under $K$. Right multiplication by $n' \in N$ replaces $n$ by $nn'$. The new entry $n_{ij} + n'_{ij} + \sum_{i < l < j} n_{il}n'_{lj}$ is $n_{ij}$ plus a function of entries nearer to the diagonal in the same row, so $dn$ does not change. Right multiplication by $a' \in A$ gives $kana' = k(aa')(a'^{-1}na')$. The entry $n_{ij}$ gets the factor $a'_j/a'_i$, so $dn$ gets the factor $\rho(a')^{-1}$, and $\rho(aa') = \rho(a)\rho(a')$ cancels it.
:::

The numbers $t_i = a_i/a_{i + 1}$ for $1 \le i < n$ are coordinates on $A$. They identify $A$ with the product of $n - 1$ groups $(0, \infty)$, so we can take $da = \prod_i dt_i/t_i$. In $\rho$ the number $t_l$ occurs once for each pair $i \le l < j$, so $\rho(a) = \prod_l t_l^{l(n - l)}$.

Now let $n = 2$. Write $x = n_{12}$ and $y = a_2/a_1 = 1/t_1$. As $a_1a_2 = 1$, we have $a_1 = y^{-1/2}$ and $a_2 = y^{1/2}$. Hence
$$ d\mu_G = t_1 \, dk \, \frac{dt_1}{t_1} \, dx = dk \, \frac{dx \, dy}{y^2} , $$ {#eq:mahl-hyperbolic}
where $K$ has mass $1$. The basis is $v_1 = y^{-1/2}k_1$, $v_2 = y^{-1/2}(xk_1 + yk_2)$. If we read the vectors as complex numbers, then $v_2/v_1 = x + iy$. So the point $\tau(g) = v_2/v_1$ of the upper half-plane is the shape of the basis, and $K$ turns it.

Let $\gamma = \begin{pmatrix} p & q \\ r & s \end{pmatrix} \in \Gamma$. The columns of $g\gamma$ are $pv_1 + rv_2$ and $qv_1 + sv_2$, so
$$ \tau(g\gamma) = \frac{s\,\tau(g) + q}{r\,\tau(g) + p} . $$ {#eq:mahl-moebius}
Thus the orbits of the maps $\tau \mapsto (s\tau + q)/(r\tau + p)$ on the half-plane are the shapes of the lattices $g\mathbb{Z}^2$. Each such $\Lambda$ has one orbit, and the problem is to choose one point in each orbit. @fig:mahl-modular shows the choice.

::: theorem thm:mahl-modular (The modular group is a lattice) {lean="none: Mathlib has the fundamental domain, but not its finite measure"}
Let $\mathcal{F} = \{ \tau : \operatorname{Im}\tau > 0, \; |\tau| \ge 1, \; |\operatorname{Re}\tau| \le \frac12 \}$.

1. Each orbit of $SL(2, \mathbb{Z})$ in the upper half-plane meets $\mathcal{F}$.
2. If $\tau$ is an interior point of $\mathcal{F}$ and its image under $\gamma \in SL(2, \mathbb{Z})$ is in $\mathcal{F}$, then $\gamma = \pm I$.
3. The area of $\mathcal{F}$ for $dx \, dy/y^2$ is $\pi/3$.
4. $SL(2, \mathbb{Z})$ is a lattice in $SL(2, \mathbb{R})$. With the measure @eq:mahl-hyperbolic its covolume is $\pi/6$. The lattice is not cocompact.
:::

::: figure fig:mahl-modular {fig=g12-mahl-modular width=0.86}
The domain $\mathcal{F}$ (dark) and some of its images under $SL(2, \mathbb{Z})$. The arrows show how the boundary of $\mathcal{F}$ is glued: $\tau \mapsto \tau + 1$ on the sides, and $\tau \mapsto -1/\tau$ on the arc.
:::

::: proof
1\. Let $\Lambda = g\mathbb{Z}^2$, and let $w_1$ be a shortest nonzero vector of $\Lambda$. It is primitive, so it is the first vector of a basis $w_1, w_2$ of $\Lambda$ (this is shown in the proof of @lem:gexp-discrete). Change the sign of $w_2$ if the orientation is negative. Then add a multiple of $w_1$ to $w_2$ such that $\tau' = w_2/w_1$ has $|\operatorname{Re}\tau'| \le \frac12$. As $|w_2| \ge |w_1|$, we have $|\tau'| \ge 1$, so $\tau' \in \mathcal{F}$. The two positive bases of $\Lambda$ differ by an element of $SL(2, \mathbb{Z})$.

2\. Let $v_1 = 1$ and $v_2 = \tau$. Since $|\tau| > 1$ and $|\operatorname{Re}\tau| < \frac12$, we have for integers $m$ and $k \ne 0$
$$ |m + k\tau|^2 = m^2 + 2mk\operatorname{Re}\tau + k^2|\tau|^2 > m^2 - |mk| + k^2 \ge 1 . $$ {#eq:mahl-form-bound}
So $\pm 1$ are the only shortest vectors of the lattice $\mathbb{Z} + \mathbb{Z}\tau$. Let $w_1, w_2$ be the basis that $\gamma$ gives, with $\tau' = w_2/w_1 \in \mathcal{F}$. By the same computation with $\ge$ in place of $>$, the vector $w_1$ is a shortest vector for the shape $\tau'$. Hence $w_1 = \pm 1$. Then $w_2 = \pm(\tau + m)$ with $m \in \mathbb{Z}$, and $\tau' = \tau + m$. As $|\operatorname{Re}\tau| < \frac12$ and $|\operatorname{Re}\tau'| \le \frac12$, we get $m = 0$. So $\gamma = \pm I$.

3\. The area is
$$ \int_{-1/2}^{1/2} \int_{\sqrt{1 - x^2}}^\infty \frac{dy}{y^2} \, dx = \int_{-1/2}^{1/2} \frac{dx}{\sqrt{1 - x^2}} = 2\arcsin\tfrac12 = \frac\pi3 . $$ {#eq:mahl-area}

4\. Let $F = \{ g : \tau(g) \in \mathcal{F} \}$. By part 1 it meets each coset. By part 2 a coset whose shape is not on the boundary of $\mathcal{F}$ or its images meets $F$ in exactly two points $\pm g$. The boundary and its countably many images have measure $0$. So @lem:mahl-count gives $\operatorname{covol}(\Gamma) = \mu_G(F)/2 = \pi/6$.

If $G/\Gamma$ were compact, there would be a compact set $C$ with $C\Gamma = G$. (Finitely many images of open sets with compact closure cover the quotient.) The numbers $|gv|$ with $g \in C$ and $v \in \mathbb{Z}^2 \setminus \{0\}$ have a lower bound $c > 0$, since $|gv| \ge |v|/\lVert g^{-1} \rVert$. Then each lattice of covolume $1$ would have all its nonzero vectors of length $\ge c$. But $\operatorname{diag}(1/t, t)\mathbb{Z}^2$ has a vector of length $1/t$.
:::

::: example ex:mahl-special-points (Two special shapes)
The square lattice $\mathbb{Z}^2$ has the shape $\tau = i$. Its rotation by $90°$ gives an element of order $4$ in $SL(2, \mathbb{Z})$ that fixes $i$. The *hexagonal lattice* has the shape $\tau = \frac12 + \frac{\sqrt3}{2}i$, the corner of $\mathcal{F}$. Its rotation by $60°$ gives an element of order $6$. The other corner $-\frac12 + \frac{\sqrt3}{2}i$ is the same lattice with another basis. At all other points of $\mathcal{F}$ only $\pm I$ fix the point (@exr:mahl-hexagonal).
:::

The random lattice of Section 12.1 now has a precise meaning. The invariant probability measure on $X_2$ is $6/\pi$ times the measure $\lambda$. Its shape has on $\mathcal{F}$ the density $\frac{3}{\pi} \, dx \, dy/y^2$, and its direction is uniform and independent of the shape.

::: check chk:mahl-modular
1. In @eq:mahl-moebius find the matrices for $\tau \mapsto \tau + 1$ and $\tau \mapsto -1/\tau$.
2. What part of all lattices has a shape with $\operatorname{Im}\tau > 2$?
3. Where does the proof of part 2 need $|\tau| > 1$ and not only $|\tau| \ge 1$?
:::
