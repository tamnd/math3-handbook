---
title: Geometric points
---

## A real point with two complex lines

The polynomial $x^2 + y^2$ is irreducible over $\mathbb{R}$. So $X = \operatorname{Spec}\mathbb{R}[x, y]/(x^2 + y^2)$ is an integral scheme. Over $\mathbb{C}$ it is $(x + iy)(x - iy)$, and $X_{\mathbb{C}}$ is the union of two lines. The two lines meet at the origin, the only point of $X$ with the residue field $\mathbb{R}$ (@fig:fpr-geometric). The complex conjugation exchanges the lines. So over $\mathbb{R}$ they are one curve.

::: figure fig:fpr-geometric {fig=g13-fpr-geometric width=0.9}
The scheme $x^2 + y^2 = 0$. Below: over $\mathbb{R}$ there is one irreducible curve with one real point. Above: over $\mathbb{C}$ there are two lines, and the conjugation $\sigma$ exchanges them. The open dots are a closed point of $X$ with the residue field $\mathbb{C}$ and the two points over it.
:::

A property that survives all extensions of the field says more about the equations and less about the field. We name such properties with the word *geometrically*. A point can also be taken with a field that is large enough.

::: definition def:fpr-geometric-point (Geometric point)
A **geometric point** of a scheme $X$ is a morphism $\operatorname{Spec}\Omega \to X$ with an algebraically closed field $\Omega$.
:::

::: lean def:fpr-geometric-point
:::

A geometric point is a point $x \in X$ with a homomorphism $\kappa(x) \to \Omega$ (@prop:schm-points). Let $k$ be a field with an algebraic closure $\overline{k}$, and let $X$ be a $k$-scheme that has a cover by spectra of finitely generated $k$-algebras. By @eq:fpr-base-change the $k$-morphisms $\operatorname{Spec}\overline{k} \to X$ are the $\overline{k}$-rational points of $X_{\overline{k}}$. By @prop:nlst-residue-fields they are the closed points of the affine pieces of $X_{\overline{k}}$. For $X = \operatorname{Spec} k[x_1, \dots, x_n]/(F_1, \dots, F_r)$ they are the solutions in $\overline{k}^n$. A closed point $x$ of $X$ is the image of at most $[\kappa(x) : k]$ of them, one for each $k$-homomorphism $\kappa(x) \to \overline{k}$.

## Geometric properties

::: definition def:fpr-geometrically (Geometrically irreducible, reduced, connected)
Let $X$ be a scheme over a field $k$. It is a **geometrically irreducible scheme** over $k$ if $X_K$ is irreducible for each extension field $K$ of $k$. It is *geometrically reduced* if each $X_K$ is reduced, and *geometrically connected* if each $X_K$ is connected. It is *geometrically integral* if each $X_K$ is integral.
:::

::: lean def:fpr-geometrically
:::

The field $k$ is part of the definition. The scheme $\operatorname{Spec}\mathbb{C}$ is geometrically irreducible over $\mathbb{C}$ but not over $\mathbb{R}$. The definition asks for all fields $K$. We show that $K = \overline{k}$ is enough. The algebra comes from G7.

::: lemma lem:fpr-domain (Domains over an algebraically closed field) {lean="none: the proof is long and is left to a later pass"}
Let $k$ be an algebraically closed field, and let $A$ and $B$ be $k$-algebras that are domains. Then $A \otimes_k B$ is a domain.
:::

::: proof
Let $uv = 0$ in $A \otimes_k B$. Finitely many elements of $A$ and $B$ occur in $u$ and $v$. They generate subalgebras $A_0$ and $B_0$, and $A_0 \otimes_k B_0 \to A \otimes_k B$ is injective, because modules over a field are flat (@prop:injf-projective-flat). So $uv = 0$ in $A_0 \otimes_k B_0$. This ring is a domain by @cor:avar-tensor-domain. Hence $u = 0$ or $v = 0$.
:::

::: proposition prop:fpr-geometric-test (The algebraic closure is enough) {lean="none: the proof is long and is left to a later pass"}
Let $X$ be a scheme over a field $k$. If $X_{\overline{k}}$ is irreducible, then $X$ is geometrically irreducible.
:::

::: proof
*A common field.* Let $K$ be an extension field of $k$. The ring $\overline{k} \otimes_k K$ is not $0$. Let $L$ be a residue field of it. Then $L$ contains $\overline{k}$ and $K$. We have $X_L = (X_K)_L$, and the projection $X_L \to X_K$ is surjective by @prop:fpr-points. The image of an irreducible space is irreducible. So it is enough that $X_L$ is irreducible. It is $(X_{\overline{k}})_L$. So we can assume that $k = \overline{k}$ and that $X$ is irreducible.

*Reduced schemes are enough.* The closed immersion $X_{\mathrm{red}} \to X$ has the base change $(X_{\mathrm{red}})_L \to X_L$. This is a closed immersion, and it is surjective by @prop:fpr-points. So it is a homeomorphism, and we can replace $X$ by $X_{\mathrm{red}}$. This scheme is integral (@prop:schm-integral).

*Integral pieces.* Let $U = \operatorname{Spec} A$ be a nonempty affine open set of $X$. Then $A$ is a domain, and the open piece $U_L = \operatorname{Spec}(A \otimes_k L)$ of $X_L$ is irreducible by @lem:fpr-domain. Two such pieces $U_L$ and $V_L$ meet, since $U \cap V \ne \varnothing$ and $X_L \to X$ is surjective. Let $O$ and $O'$ be nonempty open sets of $X_L$. Then $O$ meets some $U_L$, and $O'$ meets some $V_L$. In the irreducible space $U_L$ the nonempty open sets $O \cap U_L$ and $U_L \cap V_L$ meet. So $O$ meets $V_L$. In $V_L$ the nonempty open sets $O \cap V_L$ and $O' \cap V_L$ meet. So $O \cap O' \ne \varnothing$.
:::

The same is true for connected schemes. The last step of the solution of @exr:fpr-rational-connected proves it. For reduced schemes it is a part of the next result.

## Reduced over a perfect field

::: proposition prop:fpr-perfect (Reduced schemes over a perfect field) {lean="none: the proof is long and is left to a later pass"}
Let $X$ be a scheme over a field $k$.

1. If $k$ is perfect and $X$ is reduced, then $X$ is geometrically reduced.
2. For each field $k$: if $X_{\overline{k}}$ is reduced, then $X$ is geometrically reduced.
:::

Recall that $k$ is perfect if each irreducible polynomial over $k$ is separable (@def:sepn-perfect). This holds in characteristic $0$, and in characteristic $p$ exactly when each element is a $p$-th power (@thm:sepn-perfect-fields).

::: proof
1. The scheme $X$ is covered by affine open sets, so let $X = \operatorname{Spec} A$ with a reduced $k$-algebra $A$, and let $K$ be an extension field of $k$. We show that $A \otimes_k K$ is reduced. Several times we use that $M \mapsto M \otimes_k N$ keeps injective maps over the field $k$.

   *Finitely generated algebras.* A nilpotent element of $A \otimes_k K$ is a finite sum of tensors. So it lies in $A_0 \otimes_k K$ for a finitely generated subalgebra $A_0$ of $A$. This is a subring, and $A_0$ is reduced. So we can assume that $A$ is finitely generated.

   *Fields.* Now $A$ is Noetherian, so it has finitely many minimal primes $\mathfrak{p}_1, \dots, \mathfrak{p}_m$ (@thm:prsp-components). Their intersection is the nilradical $(0)$. Let $F_i$ be the field of fractions of $A/\mathfrak{p}_i$. Then $A \to F_1 \times \dots \times F_m$ is injective, and so is $A \otimes_k K \to \prod_i F_i \otimes_k K$. So it is enough that $F \otimes_k K$ is reduced for a finitely generated extension field $F$ of $k$.

   *A separable extension.* Since $k$ is perfect, @lem:vdim-separating gives elements $t_1, \dots, t_r$ of $F$ that are algebraically independent over $k$, such that $F$ is finite and separable over $E = k(t_1, \dots, t_r)$. By @thm:sepn-primitive-element $F = E[y]/(G)$ with a separable irreducible polynomial $G$. The ring $E \otimes_k K$ is a ring of fractions of $k[t_1, \dots, t_r] \otimes_k K = K[t_1, \dots, t_r]$, with nonzero denominators. So it is a subring of $M = K(t_1, \dots, t_r)$. Now $F$ is a free $E$-module. So
   $$ F \otimes_k K = F \otimes_E (E \otimes_k K) \subseteq F \otimes_E M = M[y]/(G) . $$ {#eq:fpr-separable}
   The polynomials $G$ and $G'$ have the greatest common divisor $1$ over $E$, and so also over $M$ (@thm:sepn-multiple-root). So $G$ has no multiple irreducible factor over $M$. By @thm:tnsm-fields the ring $M[y]/(G)$ is a product of fields, and it is reduced.
2. Let $K$ be an extension field of $k$, and let $L$ be a field that contains $\overline{k}$ and $K$ as in the proof of @prop:fpr-geometric-test. The field $\overline{k}$ is perfect. By part 1 the scheme $X_L = (X_{\overline{k}})_L$ is reduced. For an affine open set $\operatorname{Spec} A$ of $X$ the ring $A \otimes_k K$ is a subring of $A \otimes_k L$. So $X_K$ is reduced.
:::

A field that is not perfect always has a counterexample to part 1. Let $a \in k$ have no $p$-th root in $k$, and let $K = k(u)$ with $u^p = a$. Since $a$ has no $p$-th root, $x^p - a$ is irreducible, and the computation is the same as in part 2 of @ex:fpr-fields: $K \otimes_k K = K[\varepsilon]/(\varepsilon^p)$. So $\operatorname{Spec} K$ is reduced and not geometrically reduced over $k$.

::: example ex:fpr-geometric (Curves over the rational numbers)
1. The circle $C_{\mathbb{Q}}$ is geometrically integral. Over $\overline{\mathbb{Q}}$ put $u = x + iy$ and $v = x - iy$. Then $x^2 + y^2 - 1 = uv - 1$, and the ring is $\overline{\mathbb{Q}}[u, u^{-1}]$, a domain. So $C_{\overline{\mathbb{Q}}}$ is irreducible and reduced, and the two propositions apply.
2. The scheme $x^2 - 2y^2 = 0$ over $\mathbb{Q}$ is integral. Over $\mathbb{Q}(\sqrt{2})$ it is the union of two lines. It is geometrically connected, because both lines contain the origin.
3. The scheme $x^2 = 2$ in $\mathbb{A}^2_{\mathbb{Q}}$ is integral with the ring $\mathbb{Q}(\sqrt{2})[y]$. Over $\mathbb{Q}(\sqrt{2})$ it is the disjoint union of two lines. It is not geometrically connected.
:::

In the third example there is no point with the residue field $\mathbb{Q}$. This is not an accident: a connected $k$-scheme with a $k$-rational point is geometrically connected (@exr:fpr-rational-connected).

::: check chk:fpr-geometric
1. For which $c \in \mathbb{Q}$ is the scheme $x^2 - cy^2 = 0$ in $\mathbb{A}^2_{\mathbb{Q}}$ geometrically irreducible? For which $c$ is it geometrically reduced?
2. How many geometric points with $\Omega = \mathbb{C}$ of $\operatorname{Spec}\mathbb{Q}[x]/(x^3 - 2)$ are there? How many points has the scheme?
3. Let $X$ be a geometrically irreducible scheme over $k$ and $K$ an extension field of $k$. Is $X_K$ geometrically irreducible over $K$?
4. Where does the proof of @prop:fpr-perfect use that $k$ is perfect?
:::
