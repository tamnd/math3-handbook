---
title: Graded modules
---

## A module and its sheaf

Let $M = k[x, y]/(x^2, xy)$ over a field $k$. The monomials $1, x, y, y^2, y^3, \dots$ form a basis. So $\dim_k M_m$ is $1, 2, 1, 1, 1, \dots$ for $m = 0, 1, 2, 3, 4, \dots$.

On the piece $x \neq 0$ of $\mathbb{P}^1_k$ the sheaf $\widetilde{M}$ is $0$, because $x^2$ kills $M$. On the piece $y \neq 0$ the relation $xy = 0$ makes $x/y$ zero. So $\widetilde{M}$ is the skyscraper sheaf $k$ at the point $(0 : 1)$, and $h^0(\widetilde{M}(m)) = 1$ for all $m \in \mathbb{Z}$ (@fig:sfin-graded). The module and the sections of its sheaf agree in all degrees $m \geq 2$. For $m = 1$ the element $x$ is lost, and for $m < 0$ the sections do not come from $M$.

::: figure fig:sfin-graded {fig=g14-sfin-graded width=0.95}
Dots: the dimension of $M_m$ for $M = k[x, y]/(x^2, xy)$. Rings: $h^0(\widetilde{M}(m))$. They agree at $m = 0$ and for all $m \geq 2$.
:::

## The comparison

Let $A$ be a Noetherian ring, $S = A[x_0, \dots, x_n]$ and $P = \mathbb{P}^n_A$. Let $M$ be a graded $S$-module. By @prop:qcoh-twist we have $\widetilde{M}(m) \cong \widetilde{M(m)}$. An element $u \in M_m$ gives on each $U_i$ the element $u/1$ of $M(m)_{(x_i)}$. These sections agree on the overlaps. So we have a map
$$ M_m \to H^0(P, \widetilde{M}(m)) . $$ {#eq:sfin-graded-map}
For all $m$ together this is a map of graded $S$-modules $M \to \Gamma_\ast(\widetilde{M})$, with $\Gamma_\ast$ as in @eq:qcoh-gamma-star. For $e \in \mathbb{Z}$ we write $M_{\geq e} = \bigoplus_{m \geq e} M_m$ and $\Gamma_{\geq e}(\mathcal{F}) = \bigoplus_{m \geq e} H^0(P, \mathcal{F}(m))$.

::: theorem thm:sfin-gamma-star (Graded modules and coherent sheaves) {lean="none: the statement uses the sheaf of a graded module on projective space, which this library has not stated yet"}
Let $A$ be a Noetherian ring, $n \geq 0$, $S = A[x_0, \dots, x_n]$ and $P = \mathbb{P}^n_A$.

1. For a finitely generated graded $S$-module $M$ the map @eq:sfin-graded-map is an isomorphism for all large $m$.
2. For a coherent sheaf $\mathcal{F}$ on $P$ and $e \in \mathbb{Z}$ the graded $S$-module $\Gamma_{\geq e}(\mathcal{F})$ is finitely generated, and its sheaf is $\mathcal{F}$.
3. For two finitely generated graded $S$-modules $M$ and $N$ we have $\widetilde{M} \cong \widetilde{N}$ if and only if $M_{\geq e} \cong N_{\geq e}$ as graded $S$-modules for some $e$.
:::

::: proof

1. The module $M$ is finitely generated and $S$ is Noetherian. So there is an exact sequence
$$ \bigoplus_j S(-b_j) \to \bigoplus_i S(-a_i) \to M \to 0 $$
of graded modules with finite sums. On each $U_i$ the sheaf of a graded module is a part of a localization, so the sequence of sheaves is exact too. We twist by $m$. For large $m$ the global sections stay exact by @eq:sfin-exact-sections, applied to this sequence of three sheaves followed by $0$. Hence we have two exact rows, with the maps @eq:sfin-graded-map between them:
$$ \begin{aligned} \bigoplus_j S_{m - b_j} &\to \bigoplus_i S_{m - a_i} \to M_m \to 0 , \\ \bigoplus_j H^0(P, \mathcal{O}(m - b_j)) &\to \bigoplus_i H^0(P, \mathcal{O}(m - a_i)) \to H^0(P, \widetilde{M}(m)) \to 0 . \end{aligned} $$
For $n \geq 1$ the first two vertical maps are isomorphisms by @thm:qcoh-sections. For $n = 0$ the space $P$ is $\operatorname{Spec} A$, both $S_d$ and $H^0(P, \mathcal{O}(d))$ are $x_0^dA$ if $d \geq 0$, and it is enough to take $m$ at least all $a_i$ and $b_j$. By @thm:chcx-five the third vertical map is an isomorphism.

2. By part 3 of @thm:qcoh-serre $\mathcal{F} \cong \widetilde{M}$ for a finitely generated graded $M$. Let $m_1 \geq e$ be such that part 1 holds for $m \geq m_1$. Then $\Gamma_{\geq m_1}(\mathcal{F}) \cong M_{\geq m_1}$, a submodule of a finite module over a Noetherian ring. It has finitely many generators. For $e \leq m < m_1$ the $A$-modules $H^0(P, \mathcal{F}(m))$ are finite by @thm:sfin-serre. Their generators and those of $\Gamma_{\geq m_1}(\mathcal{F})$ generate $\Gamma_{\geq e}(\mathcal{F})$. Its sheaf is the sheaf of $\Gamma_\ast(\mathcal{F})$ by part 1 of @exr:qcoh-large-degrees, and this is $\mathcal{F}$ by @thm:qcoh-gamma-star.

3. If $M_{\geq e} \cong N_{\geq e}$, then the sheaves are isomorphic by @exr:qcoh-large-degrees. Conversely, let $\widetilde{M} \cong \widetilde{N}$. For large $e$ part 1 gives isomorphisms of graded $S$-modules $M_{\geq e} \cong \Gamma_{\geq e}(\widetilde{M}) \cong \Gamma_{\geq e}(\widetilde{N}) \cong N_{\geq e}$.
:::

So a coherent sheaf on $P$ is a finite graded module up to finitely many degrees. In particular $\widetilde{M} = 0$ exactly if $M_m = 0$ for all large $m$. Over a field $A = k$ each $M_m$ has finite dimension, and a finitely generated graded $M$ has no elements in degrees far below $0$. So over $k$ the modules with the sheaf $0$ are those of finite length, such as $k[x, y]/(x^2, xy, y^5)$.

The module $\Gamma_\ast(\mathcal{F})$ over all degrees need not be finitely generated. For the skyscraper sheaf above it is nonzero in each degree $m < 0$. A finitely generated graded $S$-module is $0$ in all degrees below the least degree of a generator.

## Projectively normal subschemes

Now let $k$ be a field and $X$ a nonempty closed subscheme of $\mathbb{P}^n_k$ with $n \geq 1$. Let $I \subseteq S = k[x_0, \dots, x_n]$ be its saturated ideal (@thm:prj-saturation). For a form $F \in S_m$ the following are the same: $F$ lies in $I$; some $x_i^NF$ lies in $I$ for each $i$; the restriction of $F$ to $\mathcal{O}_X(m)$ is $0$ on each piece of $X$. So the homogeneous coordinate ring $T = S/I$ is a subring of $\bigoplus_{m \geq 0}H^0(X, \mathcal{O}_X(m))$. The ring $T$ belongs to the cone over $X$, and it depends on the embedding.

::: definition def:sfin-projectively-normal (Projectively normal) {lean="none: the definition uses the saturated ideal of a closed subscheme of projective space, which this library has not stated yet"}
A nonempty closed subscheme $X$ of $\mathbb{P}^n_k$ with the saturated ideal $I$ is **projectively normal** if $S/I$ is an integrally closed domain.
:::

For the quartic $C$ of Section 4.1 the ring $T$ is $k[s^4, s^3t, st^3, t^4]$. The element $s^2t^2 = (s^3t)^2/s^4$ lies in its field of fractions, and its square is $s^4 \cdot t^4 \in T$. But $s^2t^2 \notin T$. So $C$ is not projectively normal, although $C \cong \mathbb{P}^1_k$ is normal. The missing element is the generator of $H^1(\mathcal{I}(1))$. This is no accident.

::: proposition prop:sfin-projectively-normal (Projectively normal means no gaps) {lean="none: the statement uses the cohomology of an ideal sheaf on projective space, which this library has not stated yet"}
Let $X \subseteq \mathbb{P}^n_k$, $n \geq 1$, be an integral normal closed subscheme of dimension at least $1$. The following are equivalent.

1. $X$ is projectively normal.
2. The map $S_m \to H^0(X, \mathcal{O}_X(m))$ is onto for all $m \geq 0$.
3. $H^1(\mathbb{P}^n_k, \mathcal{I}_X(m)) = 0$ for all $m \in \mathbb{Z}$.
:::

::: proof
Let $K$ be the function field of $X$, and let $U_i$ now be the piece $x_i \neq 0$ of $X$. We leave out the coordinates that vanish on $X$, so each $U_i$ is nonempty and affine. Its ring $B_i = \mathcal{O}_X(U_i)$ is a Noetherian domain with the field of fractions $K$. It is integrally closed by @prop:mph-normal-affine. Since $X$ is integral, a section of $\mathcal{O}_X(m)$ that is $0$ on one $U_i$ is $0$.

*Negative degrees.* Let $m > 0$ and $0 \neq s \in H^0(X, \mathcal{O}_X(-m))$. The ring $H^0(X, \mathcal{O}_X)$ is a domain of finite dimension over $k$, by @thm:sfin-serre, so it is a field. It contains $x_i^ms \neq 0$. Hence $x_i^m$ has no zero on $X$, and $X = U_i$ is affine with a field as its ring. Then $\dim X = 0$, against the hypothesis. So $H^0(X, \mathcal{O}_X(m)) = 0$ for all $m < 0$.

*The ring $R = \bigoplus_{m \geq 0} H^0(X, \mathcal{O}_X(m))$ is integrally closed.* Fix one coordinate $x_0$ among those left, and send $s \in H^0(X, \mathcal{O}_X(m))$ to $(s/x_0^m)t^m \in K[t, t^{-1}]$. This is an injective ring map. A section over $U_i$ is $bx_i^m$ with $b \in B_i$. With $t_i = (x_i/x_0)t$ the image is therefore the intersection of the rings $B_i[t_i, t_i^{-1}]$, because the degrees $m < 0$ give nothing. All of these rings have the field of fractions $K(t)$. So it is enough that $B[t, t^{-1}]$ is integrally closed for each $B = B_i$.

Let $f \in K(t)$ be integral over $B[t, t^{-1}]$. The ring $K[t, t^{-1}]$ is a localization of $K[t]$, so it is integrally closed (@prop:intx-ufd-normal, @prop:intx-normal-local), and it contains $f$. The ring $B[t, t^{-1}, f]$ is a finite module over $B[t, t^{-1}]$. So one $c \neq 0$ in $B$ gives $cf^r \in B[t, t^{-1}]$ for all $r \geq 0$. Let $a \in K$ be the leading coefficient of $f$. Then $ca^r \in B$ for all $r$, so $B[a] \subseteq c^{-1}B$. Since $B$ is Noetherian, $B[a]$ is a finite $B$-module. So $a$ is integral over $B$ and lies in $B$. We subtract the leading term and repeat. All coefficients of $f$ lie in $B$.

*$R$ is the integral closure of $T$ in its field of fractions.* By @thm:sfin-gamma-star $R$ is a finite $S$-module, so it is integral over $T$. Let $u \in R_m$. The same theorem for the module $T$ shows $T_{m'} = R_{m'}$ for large $m'$. So $x_0^Nu \in T$ for a large $N$, and $u$ is a fraction of elements of $T$.

Hence $T$ is integrally closed if and only if $T = R$. This is the equivalence of 1 and 2. For $n \geq 2$ the group $H^1(\mathbb{P}^n_k, \mathcal{O}(m))$ is $0$ for all $m$. As in @eq:sfin-gap the group $H^1(\mathcal{I}_X(m))$ is then the cokernel of $S_m \to H^0(X, \mathcal{O}_X(m))$. For $m < 0$ it is $0$ by the first step, so 2 and 3 are equivalent. For $n = 1$ the only possible $X$ is $\mathbb{P}^1_k$. There $\mathcal{I}_X = 0$ and $T = S$, and all three statements hold.
:::

The three ranges of $m$ use three different facts: $m < 0$ uses the dimension, $m = 0$ says $H^0(X, \mathcal{O}_X) = k$, and $m > 0$ is the question about restrictions of forms. Here is what happens at the borders.

- Let $X$ be a rational point of $\mathbb{P}^n_k$ with $n \geq 2$. Then $T \cong k[x_0]$ is integrally closed. But $h^1(\mathcal{I}_X(m)) = 1$ for all $m < 0$. So the dimension is needed.
- The curve $\mathbb{P}^1_{\mathbb{C}}$ over $k = \mathbb{R}$ is integral and normal of dimension $1$, and $H^0(\mathcal{O}) = \mathbb{C}$. The map $S_0 = \mathbb{R} \to \mathbb{C}$ is not onto. So no embedding over $\mathbb{R}$ is projectively normal.
- An integral normal complete intersection of dimension at least $1$ is projectively normal, by statement 2 and part 1 of @thm:cpsp-intersection.

If $H^0(X, \mathcal{O}_X) = k$, then the gaps can be removed by a new embedding. For $d \geq 1$ the monomials of degree $d$ in $x_0, \dots, x_n$ define a closed immersion $v_d$ of $\mathbb{P}^n_k$ into a projective space $\mathbb{P}^N_k$ (@prop:prj-veronese and part 2 of @prop:prj-maps). Moreover $v_d^\ast\mathcal{O}(1) \cong \mathcal{O}(d)$ by @exr:lbd-segre.

::: corollary cor:sfin-veronese (High Veronese embeddings) {lean="none: the statement uses projectively normal subschemes, which this library has not stated yet"}
Let $X \subseteq \mathbb{P}^n_k$, $n \geq 1$, be an integral normal closed subscheme of dimension at least $1$ with $H^0(X, \mathcal{O}_X) = k$. Then $v_d(X)$ is projectively normal for all large $d$.
:::

::: proof
By @thm:sfin-gamma-star there is a $d_0 \geq 1$ such that $S_m \to H^0(X, \mathcal{O}_X(m))$ is onto for all $m \geq d_0$. Let $d \geq d_0$, and let $S'$ be the polynomial ring of $\mathbb{P}^N_k$. The sheaf $\mathcal{O}(m)$ of $\mathbb{P}^N_k$ restricts to $\mathcal{O}_X(dm)$ on $X \cong v_d(X)$. A monomial of degree $dm$ is a product of $m$ monomials of degree $d$. So $S'_m \to S_{dm}$ is onto, and $S'_m \to H^0(X, \mathcal{O}_X(dm))$ is onto for $m \geq 1$. For $m = 0$ it is onto by hypothesis. Now use @prop:sfin-projectively-normal.
:::

For the quartic $C$ all gaps are in degree $1$. So $d = 2$ is enough: $v_2(C)$ is a projectively normal curve of degree $8$ in $\mathbb{P}^9_k$.

::: check chk:sfin-graded

1. Let $M = k[x, y]/(x^2, xy, y^5)$. Find $\dim_k M_m$ for all $m$ and the sheaf $\widetilde{M}$.
2. Let $X$ be the disjoint union of two rational points of $\mathbb{P}^2_k$. For which $m$ is $S_m \to H^0(X, \mathcal{O}_X(m))$ onto? Is $X$ projectively normal?
3. Why is the twisted cubic projectively normal?
:::
