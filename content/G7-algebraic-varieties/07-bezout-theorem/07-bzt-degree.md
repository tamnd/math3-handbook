---
title: Degree in projective space
---

## The Hilbert polynomial

A general plane meets the twisted cubic in $3$ points. The twisted cubic $C$ is the set of the points $[s^3 : s^2t : st^2 : t^3]$. Substitution sends the forms of degree $m$ onto the binary forms of degree $3m$, and the kernel is $I(C)_m$. So the parts of its homogeneous coordinate ring have the dimensions $1, 4, 7, 10, \dots$, that is $3m + 1$. The factor of $m$ is the number of points in a general plane. In this way we define the degree of every projective variety, and prove a count like @thm:bzt-bezout.

Let $S = k[x_0, \dots, x_n]$, and let $X \subseteq \mathbb{P}^n$ be a nonempty projective variety, possibly reducible. Its homogeneous coordinate ring $S(X) = S/I(X)$ is a graded ring. The number $\dim_k S(X)_m$ counts the forms of degree $m$ up to those that vanish on $X$. By @thm:hsam-hilbert there is exactly one polynomial $P_X \in \mathbb{Q}[m]$ with $\dim_k S(X)_m = P_X(m)$ for all large $m$.

::: definition def:bzt-hilbert-polynomial (Hilbert polynomial)
The polynomial $P_X$ is the **Hilbert polynomial of a projective variety** $X \subseteq \mathbb{P}^n$.
:::

::: lean def:bzt-hilbert-polynomial
:::

::: proposition prop:bzt-hilbert-dimension (Dimension and leading coefficient) {lean="none: the Lean files define the Hilbert polynomial, but Mathlib has no relation between its degree and the dimension of a projective variety"}
Let $X \subseteq \mathbb{P}^n$ be a nonempty projective variety of dimension $r$. Then $P_X$ has degree $r$, and its leading coefficient is $\delta/r!$ with an integer $\delta \ge 1$.
:::

::: proof
We compare $S(X)$ with a polynomial ring. By @thm:vdim-projection there are linear forms $L_0, \dots, L_r$ without a common zero on $X$, and the map $[L_0 : \dots : L_r] : X \to \mathbb{P}^r$ is surjective. Let $T = k[t_0, \dots, t_r]$ act on $S(X)$ through $t_i \mapsto L_i$.

*A finite module.* The ideal $I(X) + (L_0, \dots, L_r)$ has no zero in $\mathbb{P}^n$, so it contains $S_c$ for some $c$ (@thm:pvar-nullstellensatz). Hence $S(X)_m = \sum_i L_iS(X)_{m - 1}$ for $m \ge c$, and the pieces of degree less than $c$ generate $S(X)$ over $T$. If a form $P \in T$ acts as $0$, then $P(L_0, \dots, L_r)$ vanishes on $X$. By surjectivity $P$ vanishes on $\mathbb{P}^r$, so $P = 0$. Thus $T \to S(X)$ is injective.

*The count.* Let $\delta$ be the largest number of homogeneous elements of $S(X)$ that are linearly independent over $T$. It is at least $1$, because $1$ is independent. It is at most the number of generators. Let $u_1, \dots, u_\delta$ be such elements, of degrees $a_1, \dots, a_\delta$, and let $N$ be the free submodule with this basis. For each homogeneous $v \in S(X)$ there is a form $q \ne 0$ in $T$ with $qv \in N$. We apply this to finitely many generators. So one form $q \ne 0$ kills $S(X)/N$, and this module is finitely generated over $T/(q)$. Now $\dim T_m = \binom{m + r}{r}$, and $\dim (T/(q))_m$ is for large $m$ a polynomial of degree less than $r$, or $0$. Hence
$$ \dim_k S(X)_m = \sum_{j = 1}^{\delta} \binom{m - a_j + r}{r} + (\text{at most a constant times } m^{r - 1}) , $$
and the leading term is $\delta m^r/r!$. For $r = 0$ the last term is $0$ for large $m$.
:::

::: definition def:bzt-degree (Degree)
Let $X \subseteq \mathbb{P}^n$ be a nonempty projective variety of dimension $r$. The **degree of a projective variety** $X$ is $\deg X = r!$ times the leading coefficient of $P_X$.
:::

::: lean def:bzt-degree
:::

::: example ex:bzt-degrees (Some degrees)
1. $\mathbb{P}^n$ has $P(m) = \binom{m + n}{n}$ and degree $1$.
2. Let $F$ be a form of degree $d$ without repeated factors, $n \ge 1$, and $X = V(F)$. By unique factorization $(F)$ is a radical ideal, so $I(X) = (F)$ (@thm:pvar-nullstellensatz), and $P_X(m) = \binom{m + n}{n} - \binom{m - d + n}{n}$ has the leading term $dm^{n - 1}/(n - 1)!$. So $\deg X = d$. For a plane curve $P_X(m) = dm - \frac{1}{2}d(d - 3)$.
3. For $s$ points and large $m$ there is a form of degree $m$ that is not $0$ at one of them and $0$ at the others: take a product of linear forms. So $P_X = s$, and the degree is the number of points.
4. The twisted cubic $C$ has $P_C(m) = 3m + 1$ and degree $3$ (@fig:bzt-hilbert).
:::

::: figure fig:bzt-hilbert {fig=g7-bzt-hilbert width=0.6}
The dimensions of the parts of degree $m$ of the homogeneous coordinate rings of the twisted cubic (filled) and of a plane cubic (open). The Hilbert polynomials $3m + 1$ and $3m$ have the same leading coefficient $3$, the degree. For the plane cubic the value at $m = 0$ is $1$ and not $0$.
:::

## Lengths

If we cut $X$ with a hypersurface, a component $Z$ of the cut can count several times. The number is a length, that is, the number of quotients in a chain of submodules with simple quotients (A6, @def:flen-length). To find it, we split a graded module into pieces $S/P$ with prime ideals $P$. For a graded module $M$ let $M(-a)$ be the module with the degrees moved: $M(-a)_m = M_{m - a}$.

Here is a small case. In $\mathbb{P}^3$ with the coordinates $x, y, z, w$ we cut the cone $xy = z^2$ with the plane $x = 0$. The ring of the cut is $S/(x, z^2)$, and its zero set is the line with the ideal $P = (x, z)$. The class of $z$ generates a submodule that is isomorphic to $(S/P)(-1)$, and the quotient by it is $S/P$. So there are two pieces, and the line counts twice.

::: lemma lem:bzt-filtration (A chain of graded submodules) {lean="none: Mathlib has no filtrations of graded modules with quotients (S/P)(-a) by homogeneous prime ideals"}
Let $I \subset S$ be a homogeneous ideal with $Y = V(I) \ne \emptyset$ in $\mathbb{P}^n$ and $r = \dim Y$. For a component $Z$ of $Y$ let $\mu_Z$ be the length of the localization $(S/I)_{I(Z)}$ over $S_{I(Z)}$.

1. There are graded submodules $0 = M_0 \subset M_1 \subset \dots \subset M_l = S/I$ with $M_i/M_{i - 1} \cong (S/P_i)(-a_i)$, where $P_i \supseteq I$ is a homogeneous prime ideal.
2. $I(Z)$ occurs exactly $\mu_Z$ times among $P_1, \dots, P_l$, and $1 \le \mu_Z < \infty$.
3. For large $m$ the number $\dim_k (S/I)_m$ is a polynomial in $m$ of degree $r$ with the leading coefficient $\frac{1}{r!}\sum_{\dim Z = r} \mu_Z \deg Z$.
:::

::: proof
*Part 1.* Let $M \ne 0$ be a finitely generated graded $S$-module. Among the annihilators of the nonzero homogeneous elements of $M$ choose a maximal one, $P = \operatorname{Ann}(u)$. It is a homogeneous ideal. If $a, b \notin P$ are homogeneous, then $bu \ne 0$. We have $P \subseteq \operatorname{Ann}(bu)$, and by the choice of $P$ the two are equal. So $abu \ne 0$, and $ab \notin P$. Hence $P$ is prime: for arbitrary $a, b \notin P$, look at the parts of the highest degrees that are not in $P$. The submodule $Su$ is $(S/P)(-a)$, where $a$ is the degree of $u$. Continue with $M/Su$. The process stops because $M$ is Noetherian.

*Part 2.* Localize the chain at $Q = I(Z)$. Let $P_i \subseteq Q$. By @thm:pvar-nullstellensatz $P_i = I(W)$ with $W = V(P_i)$ irreducible, and $Z \subseteq W \subseteq Y$. Since $Z$ is a component, $W = Z$ and $P_i = Q$. Then $(S/P_i)_Q$ is a field, of length $1$. If $P_i \not\subseteq Q$, then $(S/P_i)_Q = 0$. Length is additive (A6, @thm:flen-length-additive), so $Q$ occurs $\mu_Z$ times. Since $I \subseteq Q$, the module $(S/I)_Q$ is not $0$.

*Part 3.* $\dim_k(S/I)_m$ is the sum of the numbers $\dim_k(S/P_i)_{m - a_i}$. If $V(P_i) = \emptyset$, this number is $0$ for large $m$. Otherwise $P_i = I(W)$ with an irreducible $W \subseteq Y$, and the number is $P_W(m - a_i)$. By @prop:bzt-hilbert-dimension it has degree $\dim W$. The dimension $r$ occurs only if $W$ is a component $Z$ of dimension $r$. Then the leading coefficient is $\deg Z/r!$, and by part 2 this happens $\mu_Z$ times.
:::

For $I = I(X)$ all $\mu_Z$ are $1$, because the localization of a radical ideal at a minimal prime is the maximal ideal. So $\deg X$ is the sum of the degrees of the components of the highest dimension.

::: definition def:bzt-component-multiplicity (Multiplicity of a component)
Let $X \subseteq \mathbb{P}^n$ be an irreducible projective variety with $\dim X \ge 1$, and $F$ a form of degree at least $1$ that is not $0$ on $X$. For a component $Z$ of $X \cap V(F)$ let $i_Z(X, F)$ be the length of the localization of $S/(I(X) + (F))$ at $I(Z)$.
:::

::: lean def:bzt-component-multiplicity
:::

By the lemma it is a finite number $\ge 1$. To compute it, choose a point $p \in Z$ and a linear form $L$ with $L(p) \ne 0$. A form $H$ of degree $h$ is $(H/L^h)L^h$, and $H/L^h$ is a function near $p$. So
$$ S_{I(p)} \ \text{ is the localization of } \ \mathcal{O}_{\mathbb{P}^n, p}[L] \ \text{ at the prime ideal } \ \mathfrak{m}\mathcal{O}_{\mathbb{P}^n, p}[L] , $$ {#eq:bzt-cone-ring}
where $\mathfrak{m}$ is the maximal ideal of $\mathcal{O}_{\mathbb{P}^n, p}$. The ideal is prime because the quotient by it is $k[L]$. It does not contain $L$, so $L$ becomes a unit.

In the plane let $X = V(F_1)$ with $F_1$ irreducible, and $Z = \{ p \}$. In $S_{I(p)}$ the forms $F_1$ and $G$ differ only by powers of the unit $L$ from functions near $p$, and these generate $(F_1, G)_p$. The ring $\mathcal{O}_p/(F_1, G)_p$ has a chain of ideals with $i_p(F_1, G)$ quotients isomorphic to $k$. Since $\mathcal{O}_p[L]$ is free over $\mathcal{O}_p$, each of them becomes $k[L]$ in $\mathcal{O}_p[L]/(F_1, G)_p$. No nonzero polynomial with coefficients in $k$ lies in the prime ideal. So all of them become units, and each quotient becomes the field $k(L)$, of length $1$. Hence $i_Z(X, G) = i_p(F_1, G)$, and the new number extends the old one.

::: theorem thm:bzt-hypersurface (Cutting with a hypersurface) {lean="none: Mathlib has no Hilbert polynomial of a projective variety with its degree, so the degree of a hypersurface section has no statement there"}
Let $X \subseteq \mathbb{P}^n$ be an irreducible projective variety of dimension $r \ge 1$, and let $F$ be a form of degree $e \ge 1$ that is not $0$ on $X$. Then every component $Z$ of $X \cap V(F)$ has dimension $r - 1$, and
$$ \sum_Z i_Z(X, F) \deg Z = e \cdot \deg X . $$
:::

::: proof
By @thm:vdim-hypersurface the cut is not empty and all its components have dimension $r - 1$. Put $I = I(X) + (F)$. The ring $S(X)$ is a domain, and $F$ is not $0$ in it. So for each $m$ the sequence
$$ 0 \longrightarrow S(X)_{m - e} \xrightarrow{\ F\ } S(X)_m \longrightarrow (S/I)_m \longrightarrow 0 $$
is exact, and $\dim_k(S/I)_m = P_X(m) - P_X(m - e)$ for large $m$. With $P_X = \frac{\deg X}{r!}m^r + \cdots$ the leading term of the difference is
$$ \frac{\deg X}{r!} \cdot re \cdot m^{r - 1} = \frac{e \deg X}{(r - 1)!}\,m^{r - 1} . $$
By part 3 of @lem:bzt-filtration, for $I$ and the dimension $r - 1$, the leading coefficient is $\frac{1}{(r - 1)!}\sum_Z i_Z(X, F)\deg Z$.
:::

For an irreducible curve $X$ in $\mathbb{P}^2$ this is @thm:bzt-bezout again.

## Cutting down to points

A property holds for *general* linear forms $L_1, \dots, L_r$ if it holds for all points $(L_1, \dots, L_r)$ of a nonempty open subset of the affine space $W = (k^{n + 1})^r$.

::: proposition prop:bzt-linear-section (General linear sections) {lean="none: Mathlib has no degree of a projective variety and no general linear sections, so this statement is not there"}
Let $X \subseteq \mathbb{P}^n$ be an irreducible projective variety of dimension $r \ge 1$. For general linear forms $L_1, \dots, L_r$ the set $X \cap V(L_1, \dots, L_r)$ consists of exactly $\deg X$ points. This holds in every characteristic.
:::

::: proof
For $p \in X$ the linear forms that vanish at $p$ form a space $p^\perp$ of dimension $n$. Let $p$ be smooth on $X$, and let $\mathbb{T}_pX$ be the projective tangent space of @def:tspc-projective, of dimension $r$. The linear forms that vanish on $\mathbb{T}_pX$ have codimension $r$ in $p^\perp$.

*Bad tuples.* Let $L_1, \dots, L_r \in p^\perp$. We call the tuple bad at $p$ if $p$ is singular on $X$, or if $p$ is smooth and some combination $\sum c_iL_i$ with $c \ne 0$ vanishes on $\mathbb{T}_pX$. We show that the bad tuples lie in a proper closed subset of $W$, where $\dim W = (n + 1)r$. The pairs of a singular point $p$ and a tuple in $(p^\perp)^r$ form a set of dimension at most $(r - 1) + nr$. The triples of a smooth point $p$, a point $[c] \in \mathbb{P}^{r - 1}$ and a tuple in $(p^\perp)^r$ with $\sum c_iL_i = 0$ on $\mathbb{T}_pX$ form a set of dimension $r + (r - 1) + (nr - r)$, because the last condition is $r$ independent linear equations. For both counts apply @thm:vdim-fibres to each component of the set and the closure of its image under the projection that forgets the tuple. The general fibre has the dimension of the component minus that of the image. So the dimension of the component is at most the dimension of the base plus the largest dimension of a fibre. Both numbers are smaller than $(n + 1)r$. So the closures of the two images in $W$ are not all of $W$.

*The local ring.* Let the tuple lie outside these closures, and let $p \in X$ with $L_i(p) = 0$ for all $i$. Then $p$ is smooth on $X$. Choose $M$ with $M(p) \ne 0$ and put $l_i = L_i/M$. A combination of the $L_i$ that vanishes on the tangent space of $X$ at $p$ in the affine part $M \ne 0$ also vanishes on its closure $\mathbb{T}_pX$ (@lem:tspc-chart). So the differentials of the $l_i$ at $p$ are linearly independent on the tangent space. Hence $l_1, \dots, l_r$ are local parameters at $p$ (@def:tspc-parameters), and for each $i$ the ring $\mathcal{O}_{X, p}/(l_1, \dots, l_i)$ is a regular local ring of dimension $r - i$ (A7, @prop:rlr-quotient). So it is a domain (A7, @thm:rlr-domain).

*Induction.* Let $X_i = X \cap V(L_1, \dots, L_i)$. We claim that $X_i$ has pure dimension $r - i$ and that the degrees of its components add to $\deg X$. For $i = 0$ there is nothing to prove. Let it hold for $i - 1$, and let $Z'$ be a component of $X_{i - 1}$. It has dimension $r - i + 1 \ge 1$. By @cor:vdim-many-equations each component of $Z' \cap V(L_i, \dots, L_r)$ has dimension at least $0$, and the set contains a point $p$. The ideal $(l_1, \dots, l_{i - 1})$ of $\mathcal{O}_{X, p}$ is prime, and near $p$ its zero set is $X_{i - 1}$. So it is the ideal of $X_{i - 1}$ at $p$, and $Z'$ is the only component through $p$. In the quotient $\mathcal{O}_{Z', p}$ the function $l_i$ is not $0$, since the dimension falls by $1$ when we divide by it. So $L_i$ is not $0$ on $Z'$, and we can use @thm:bzt-hypersurface for $Z'$ and $L_i$.

Let $Z$ be a component of $Z' \cap V(L_i)$. As before $Z$ contains a point $p$ of $V(L_1, \dots, L_r)$. The ring $\mathcal{O}_{Z', p}/(l_i) = \mathcal{O}_{X, p}/(l_1, \dots, l_i)$ is a domain. By @eq:bzt-cone-ring the localization of $S/(I(Z') + (L_i))$ at $I(p)$ is a domain too. So its localization at $I(Z)$ is a field, and $i_Z(Z', L_i) = 1$. Also $Z$ lies in no other component of $X_{i - 1}$, since $p$ lies in $Z'$ only. So the components of $X_i$ are the components of the sets $Z' \cap V(L_i)$, each one once, and their degrees add to $\sum_{Z'} \deg Z' = \deg X$.

For $i = r$ the components are points, of degree $1$. So there are $\deg X$ of them.
:::

The twisted cubic meets the plane $\sum a_ix_i = 0$ in the points with $a_0s^3 + a_1s^2t + a_2st^2 + a_3t^3 = 0$. These are three points, unless the binary cubic has a repeated factor.

::: check chk:bzt-degree
1. An irreducible curve $X \subset \mathbb{P}^3$ has $P_X(m) = 4m$. What are its dimension and its degree? How many points has it in common with a general plane?
2. Let $X \subset \mathbb{P}^3$ be a smooth quadric surface and $H$ a plane that cuts it in two lines. Check @thm:bzt-hypersurface for $X$ and $H$.
3. In how many points does the plane $x_0 = x_3$ meet the twisted cubic? Why does the answer in characteristic $3$ not contradict @prop:bzt-linear-section?
:::
