---
title: The pairing and the trace
---

## Forms act on cohomology

Let $A$ be a ring, $n \geq 1$, $P = \mathbb{P}^n_A$ and $S = A[x_0, \dots, x_n]$. A form $F \in S_d$ gives the morphism $\mathcal{O}(m) \to \mathcal{O}(m + d)$, $s \mapsto Fs$, and so a map
$$ F : H^i(P, \mathcal{O}(m)) \to H^i(P, \mathcal{O}(m + d)) . $$ {#eq:cpsp-action}
On cochains it multiplies each section with $F$. So it is additive in $F$, and the product $FG$ acts as $F$ after $G$. For $i = 0$ it is the product of forms. For $i = n$ it is the product of $F$ with fractions, and after the multiplication we leave out all monomials with an exponent $\geq 0$.

::: example ex:cpsp-transpose (A multiplication and its transpose)
Let $n = 1$ and $F = x_0^2 + x_1^2$. The map $F : S_1 \to S_3$ sends $x_0$ to $x_0^3 + x_0x_1^2$ and $x_1$ to $x_0^2x_1 + x_1^3$. The map $F : H^1(\mathcal{O}(-5)) \to H^1(\mathcal{O}(-3))$ goes from a module of rank $4$ to a module of rank $2$:

| class | $\frac{1}{x_0^4x_1}$ | $\frac{1}{x_0^3x_1^2}$ | $\frac{1}{x_0^2x_1^3}$ | $\frac{1}{x_0x_1^4}$ |
| --- | --- | --- | --- | --- |
| $F$ times the class | $\frac{1}{x_0^2x_1}$ | $\frac{1}{x_0x_1^2}$ | $\frac{1}{x_0^2x_1}$ | $\frac{1}{x_0x_1^2}$ |

For the first class the other product is $\frac{x_1}{x_0^4}$, which is $0$ in $H^1$. The matrix of the second map is the transpose of the matrix of the first map, if we use the bases that belong to each other under $x^a \leftrightarrow x^{-1-a}$.
:::

Let $\eta \in H^n(P, \mathcal{O}(-n - 1))$ be the class of $\frac{1}{x_0x_1 \cdots x_n}$. By @thm:cpsp-cohomology this module is free with the basis $\eta$. A bilinear map $V \times W \to L$ of $A$-modules is *perfect* if both maps $V \to \operatorname{Hom}_A(W, L)$ and $W \to \operatorname{Hom}_A(V, L)$ are isomorphisms.

::: theorem thm:cpsp-pairing (Forms and top classes are dual) {lean="none: the statement uses the cohomology of the twisting sheaves on projective space, which this library has not stated yet"}
Let $A$ be a ring, $n \geq 1$ and $m \in \mathbb{Z}$. The bilinear map
$$ H^0(P, \mathcal{O}(m)) \times H^n(P, \mathcal{O}(-m - n - 1)) \to H^n(P, \mathcal{O}(-n - 1)) = A\eta , \qquad (F, \alpha) \mapsto F\alpha $$ {#eq:cpsp-pairing}
is perfect. For exponents $a, b$ with $|a| = |b| = m$ and all $a_j, b_j \geq 0$ the product of $x^a$ and the class of $x^{-1-b} = \prod_j x_j^{-1-b_j}$ is $\eta$ for $a = b$, and it is $0$ for $a \neq b$. If $F \in S_d$, then $F : H^n(P, \mathcal{O}(-m - d - n - 1)) \to H^n(P, \mathcal{O}(-m - n - 1))$ is the transpose of $F : S_m \to S_{m+d}$.
:::

::: proof
The product of the two monomials is $\prod_j x_j^{a_j - b_j - 1}$. For $a = b$ this is $\frac{1}{x_0 \cdots x_n}$. For $a \neq b$ we have $|a| = |b|$, so $a_j > b_j$ for some $j$. Then the exponent of $x_j$ is at least $0$, and the class is $0$. The monomials $x^a$ are a finite basis of $S_m$. The classes $x^{-1-b}$ are a basis of the second module, since $c \mapsto -1 - c$ exchanges the exponents with all $c_j \geq 0$ and those with all $c_j \leq -1$, and the degree becomes $-m - n - 1$. So the two bases are dual, and the pairing is perfect. For $m < 0$ both modules are $0$. The last claim is $(FG)\alpha = G(F\alpha)$ for $G \in S_m$.
:::

The pairing is the [[cup-product-sheaf|cup product]] of Section 2.8, for a class of degree $0$. By @eq:cech-cup a section $s$ and a cochain $c$ give $s \cdot c_{0 \dots n}$. For $n = 1$ the theorem is @ex:cech-pairing.

If $A = k$ is a field and $F \neq 0$, then $F : S_m \to S_{m+d}$ is injective. So its transpose is onto: *a nonzero form acts on the top groups as a surjective map*. In the example above the rank is $2$.

## A form with a pole along each coordinate hyperplane

The module $A\eta$ has a basis, but the basis depends on the coordinates. If we replace each $x_i$ by $2x_i$ (and $2$ is a unit in $A$), then $\eta$ becomes $2^{-n-1}\eta$. The canonical sheaf repairs this.

We write $\Omega^p = \Lambda^p\Omega_{P/A}$ and $\omega = \Omega^n$, the canonical sheaf (@def:smo-canonical). Let $V$ be the free module $S_1$, with the basis $dx_0, \dots, dx_n$ if we think of its elements as differentials. The [[euler-sequence|Euler sequence]] (@thm:smo-euler) becomes
$$ 0 \to \Omega^1 \xrightarrow{\ \theta\ } V \otimes_A \mathcal{O}(-1) \xrightarrow{\ \delta\ } \mathcal{O} \to 0 , \qquad \theta(dg) = \sum_j \frac{\partial g}{\partial x_j}\,dx_j , \qquad \delta(dx_j) = x_j . $$ {#eq:cpsp-euler-sequence}
On each $U_i$ the sequence splits, so $\Lambda^p\theta : \Omega^p \to \Lambda^pV \otimes \mathcal{O}(-p)$ is injective. We regard $\Omega^p$ as a subsheaf. The map $\delta$ extends to the exterior powers by
$$ \delta(v_1 \wedge \dots \wedge v_p) = \sum_{k=1}^{p} (-1)^{k-1}\delta(v_k)\,v_1 \wedge \dots \wedge \widehat{v_k} \wedge \dots \wedge v_p . $$ {#eq:cpsp-contraction}
Let $\sigma = \delta(dx_0 \wedge \dots \wedge dx_n) = \sum_{i=0}^{n} (-1)^ix_i\,dx_0 \wedge \dots \wedge \widehat{dx_i} \wedge \dots \wedge dx_n$. For $n = 1$ this is $x_0\,dx_1 - x_1\,dx_0$.

::: lemma lem:cpsp-sigma (The canonical sheaf by one form) {lean="none: the statement uses the sheaf of differentials of a morphism of schemes, which Mathlib does not have"}

1. The map $g \mapsto g\sigma$ is an isomorphism $\mathcal{O}(-n - 1) \to \omega$. On $U_0$ with $t_i = x_i/x_0$ we have $dt_1 \wedge \dots \wedge dt_n = x_0^{-n-1}\sigma$.
2. Let $x_i' = \sum_j g_{ij}x_j$ with $(g_{ij}) \in \operatorname{GL}_{n+1}(A)$, and let $\sigma'$ be the form $\sigma$ for the coordinates $x_i'$. Then $\sigma' = \det(g)\,\sigma$.
:::

::: proof
We have $\theta(dt_i) = x_0^{-1}dx_i - x_0^{-2}x_i\,dx_0$. In the product of these $n$ elements $dx_0$ can occur once. So
$$ dt_1 \wedge \dots \wedge dt_n = x_0^{-n}\,dx_1 \wedge \dots \wedge dx_n - \sum_{i=1}^{n} x_0^{-n-1}x_i\,dx_1 \wedge \dots \wedge dx_0 \wedge \dots \wedge dx_n , $$
where $dx_0$ stands at the place of $dx_i$. If we move it to the front, we get the factor $(-1)^{i-1}$. So the sum is $x_0^{-n-1}\sigma$. The left side is a basis of $\omega$ on $U_0$, and $x_0^{-n-1}$ is a basis of $\mathcal{O}(-n-1)$ there. So $g \mapsto g\sigma$ is an isomorphism over $U_0$.

In part 2 the formula @eq:cpsp-contraction does not mention coordinates, and $\delta(dx_i') = \sum_j g_{ij}x_j = x_i'$. So $\sigma' = \delta(dx_0' \wedge \dots \wedge dx_n')$, and $dx_0' \wedge \dots \wedge dx_n' = \det(g)\,dx_0 \wedge \dots \wedge dx_n$ by @prop:talg-det-top. For another set $U_i$ in part 1 exchange $x_0$ and $x_i$. By part 2 this changes $\sigma$ by a sign, and the computation on $U_0$ applies.
:::

So $H^i(P, \omega) = 0$ for $i \neq n$, and $H^n(P, \omega)$ is free of rank $1$. Its basis is the class of
$$ \tau = \frac{\sigma}{x_0x_1 \cdots x_n} = \frac{dt_1}{t_1} \wedge \dots \wedge \frac{dt_n}{t_n} \qquad \text{on } U_0 \cap \dots \cap U_n . $$ {#eq:cpsp-tau}
The **trace map** is the isomorphism $t : H^n(P, \omega) \to A$ with $t([\tau]) = 1$. For $n = 1$ it sends the class of $f(t_1)\,dt_1$ on $U_0 \cap U_1$ to the coefficient of $t_1^{-1}$ in $f$, the residue of the form at $t_1 = 0$.

## The trace does not depend on coordinates

Exchange $x_0$ and $x_1$ on $\mathbb{P}^1$. Then $\sigma$ changes its sign. But the cover is now $U_0' = U_1$, $U_1' = U_0$. The Čech class of a section $s$ over $U_0' \cap U_1'$ is given by $c_{0'1'} = s$, which is $c_{10} = s$ in the old numbers, so $c_{01} = -s$. This sign changes too, and the class of $\tau$ is the same. The next proposition says this for all changes of coordinates.

::: proposition prop:cpsp-trace (The trace is canonical) {lean="none: the statement uses the canonical sheaf of projective space, which this library has not stated yet"}
Let $x_0', \dots, x_n'$ be another basis of the $A$-module $S_1$. Let $U_i' = D_+(x_i')$, let $\sigma'$ be the form $\sigma$ for these coordinates, and let $\tau' = \frac{\sigma'}{x_0' \cdots x_n'}$. Then the class of $\tau'$ for the cover $(U_i')$ and the class of $\tau$ for the cover $(U_i)$ are equal in $H^n(P, \omega)$. So $t$ does not depend on the coordinates.
:::

::: proof
Let $x_i' = \sum_j g_{ij}x_j$. Let $\eta' \in H^n(P, \mathcal{O}(-n - 1))$ be the class of $\frac{1}{x_0' \cdots x_n'}$ for the cover $(U_i')$. The scheme $P$ is also the projective space with the coordinates $x_i'$. So by @thm:cpsp-cohomology $\eta'$ is a basis, and $\eta' = u\eta$ with a unit $u \in A^\times$. By @lem:cpsp-sigma the claim is $\det(g) \cdot \eta' = \eta$, that is, $u = \det(g)^{-1}$.

*A universal case.* Let $R = \mathbb{Z}[a_{ij}][\det^{-1}]$ with $(n + 1)^2$ variables $a_{ij}$, and let $u_R$ be the unit for the matrix $(a_{ij})$. The homomorphism $R \to A$, $a_{ij} \mapsto g_{ij}$, gives a morphism $\mathbb{P}^n_A \to \mathbb{P}^n_R$. It pulls the covers for $x$ and $x'$ back to the covers for $x$ and $x'$. By part 5 of @thm:cpsp-cohomology, for both systems of coordinates, it sends $\eta$ to $\eta$ and $\eta'$ to $\eta'$. So $u$ is the image of $u_R$. It is enough to show $u_R = \det^{-1}$.

*The units of $R$.* The polynomial $\det$ is irreducible in $\mathbb{Z}[a_{ij}]$. To see this let $\det = FG$. Each monomial of $\det$ has exactly one variable from each row, so $\det$ is homogeneous of degree $1$ in the variables of each row. Then $F$ and $G$ are homogeneous in the variables of each row too, and one of them has degree $1$ and the other degree $0$. The same holds for columns. Let $I$ be the set of the rows and $J$ the set of the columns that occur in $F$. If $i \in I$ and $j \notin J$, then $a_{ij}$ occurs neither in $F$ nor in $G$. But it occurs in $\det$. So there is no such pair, and in the same way there is no pair with $i \notin I$ and $j \in J$. Hence $I$ and $J$ are both empty or both full, and one factor is a constant. It divides the coefficients of $\det$, which are $\pm 1$. So it is $\pm 1$.

The ring $\mathbb{Z}[a_{ij}]$ has unique factorization (@cor:pring-z-ufd). A unit of $R$ is $f/\det^r$ such that $f$ divides a power of $\det$. So $f = \pm\det^{r'}$, and $u_R = \varepsilon\det^s$ with $\varepsilon = \pm 1$ and $s \in \mathbb{Z}$.

*Two special matrices.* For the identity matrix over $\mathbb{Z}$ we have $\eta' = \eta$. So $\varepsilon = 1$. For the matrix $\lambda \cdot 1$ over $\mathbb{Z}[\lambda, \lambda^{-1}]$ the two covers are equal, and $\eta' = \lambda^{-n-1}\eta$. Here $\det = \lambda^{n+1}$, so $s = -1$.
:::

The proof never computes the class of $\frac{1}{x_0' \cdots x_n'}$ in the old cover. This is not easy by hand: already for $x_0' = x_0 + x_1$ one needs a common refinement of the two covers.

::: corollary cor:cpsp-duality (Duality for the twisting sheaves) {lean="none: the statement uses the canonical sheaf of projective space, which this library has not stated yet"}
For all $m \in \mathbb{Z}$ the bilinear map $H^0(P, \mathcal{O}(m)) \times H^n(P, \omega(-m)) \to A$, $(F, \alpha) \mapsto t(F\alpha)$, is perfect. It does not depend on coordinates.
:::

::: proof
By @lem:cpsp-sigma we have $\omega(-m) \cong \mathcal{O}(-m - n - 1)$. The pairing becomes @eq:cpsp-pairing, followed by the isomorphism $\eta \mapsto 1$. The action of $F$ and the trace do not use coordinates.
:::

Chapter 5 extends this corollary to all coherent sheaves on $\mathbb{P}^n_k$ and then to other projective schemes.

::: check chk:cpsp-pairing

1. On $\mathbb{P}^2$ compute $F\alpha$ for $F = x_0^2 - 3x_1x_2$ and the class $\alpha$ of $\frac{1}{x_0^3x_1x_2} + \frac{1}{x_0x_1^2x_2^2}$.
2. Write $\sigma$ for $n = 2$, and check $dt_1 \wedge dt_2 = x_0^{-3}\sigma$.
3. Let $A = \mathbb{Z}[\frac{1}{5}]$, $n = 1$, $x_0' = 5x_0$ and $x_1' = x_1$. Write $\eta'$, $\sigma'$ and $\tau'$ in terms of $\eta$, $\sigma$ and $\tau$.
4. What is $t$ of the class of $\frac{(1 + t_1)^3}{t_1^2}\,dt_1$ on $\mathbb{P}^1$?
:::
