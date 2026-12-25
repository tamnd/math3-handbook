---
title: Exercises
---

::: exercise exr:mph-three-algebras {level=1}
Which of the ring homomorphisms $\mathbb{Z} \to \mathbb{Q}$, $\mathbb{Z} \to \mathbb{Z}[1/2]$ and $\mathbb{Z} \to \mathbb{Z}[x]/(2x)$ give a morphism of finite type? Which give a finite one, and which a quasi-finite one?
:::

::: exercise exr:mph-degree-two {level=1}
Find the closed points of degree $2$ of $\mathbb{A}^1$ over $\mathbb{F}_3$. For each of them give the two conjugate elements of $\mathbb{F}_9 = \mathbb{F}_3(i)$ with $i^2 = -1$.
:::

::: exercise exr:mph-image-localization {level=1}
Let $T$ be a multiplicative subset of a ring $A$. Find the image of $\operatorname{Spec} T^{-1}A \to \operatorname{Spec} A$. Then let $A = \mathbb{Z}$, and let $T$ be the set of the integers that are prime to $10$. Is the image constructible?
:::

::: exercise exr:mph-affine-source {level=1}
1. Let $f : X \to Y$ be an affine morphism and $Y$ affine. Show that $X$ is affine.
2. Let $X$ be an affine scheme and $U$ an open set of $X$. Show that $U$ is affine exactly when the inclusion $U \to X$ is an affine morphism.
3. Let $U$ and $V$ be affine open sets of an affine scheme. Show that $U \cap V$ is affine.
:::

::: exercise exr:mph-generic-open {level=1}
Let $X$ be an irreducible scheme with the generic point $\eta$. Show that $\eta$ lies in every nonempty open set of $X$. Let $f : X' \to X$ be a morphism with $\eta \in f(X')$. Show that $f(X')$ is dense in $X$. Is the converse true?
:::

::: exercise exr:mph-closed-immersion-finite {level=2}
1. Show that a closed immersion is finite.
2. Let $f : X \to Y$ be finite and $Z$ a closed subscheme of $X$. Show that $Z \to Y$ is finite.
3. Let $Y$ be connected and $U$ an open subset, not empty and not $Y$. Show that the inclusion $U \to Y$ is not finite.
:::

::: exercise exr:mph-bijective {level=2}
Show that these morphisms are finite and bijective but not isomorphisms.

1. $\mathbb{A}^1_k \to \operatorname{Spec} k[x, y]/(y^2 - x^3)$ with $t \mapsto (t^2, t^3)$, for any field $k$.
2. $\mathbb{A}^1_k \to \mathbb{A}^1_k$ with $t \mapsto t^p$, for a field $k$ of characteristic $p$.
:::

::: exercise exr:mph-quasi-compact-base-change {level=2}
1. Let $f : X \to S$ be quasi-compact and $S' \to S$ a morphism. Show that $X_{S'} \to S'$ is quasi-compact.
2. Show that quasi-separated morphisms are kept under base change and under composition.
:::

::: exercise exr:mph-pairwise-products {level=2}
Let $k$ be a field. Find the image of $\mathbb{A}^3_k \to \mathbb{A}^3_k$, $(x, y, z) \mapsto (xy, xz, yz)$. Is it locally closed?
:::

::: exercise exr:mph-integral-not-finite-type {level=2}
1. Let $L$ be the field generated over $\mathbb{Q}$ by the square roots of all primes. Show that $\operatorname{Spec} L \to \operatorname{Spec}\mathbb{Q}$ is integral and not of finite type.
2. Let $k$ be a field and $R$ the union of the rings $k[x^{1/2^n}]$ for $n \ge 0$. Show that $\operatorname{Spec} R \to \operatorname{Spec} k[x]$ is integral. Show that its fibre over $x = 0$ is one point, and that the ring of this fibre is not Noetherian.
:::

::: exercise exr:mph-normal-double-cover {level=2}
Let $k$ be a field with $2 \ne 0$, let $g \in k[x]$ be a polynomial that is not a square in $k[x]$, and $A = k[x, y]/(y^2 - g)$.

1. Show that $A$ is a domain, and that its field of fractions has the basis $1, y$ over $k(x)$.
2. Show that $A$ is integrally closed exactly when no square $q^2$ of a nonconstant polynomial $q$ divides $g$.
3. Deduce that the cusp $y^2 = x^3$ is not normal, and that its ring does not have unique factorization. Is the circle $x^2 + y^2 = 1$ normal?
:::

::: exercise exr:mph-count-images {level=2 compute=true}
Let $h : \mathbb{A}^2 \to \mathbb{A}^2$ be $(x, y) \mapsto (xy, x^2y + x)$ with the coordinates $u, v$ on the target.

1. Write a program that finds the set of the pairs $h(x, y)$ with $x, y \in \mathbb{F}_p$, for $p \le 13$.
2. Find the image as a finite union of locally closed sets with @alg:mph-image. Compare it with the pairs of part 1, and find a formula for the number of pairs.
3. Do the same for $(x, y) \mapsto (x^2, xy)$ and $p$ odd. Why do the numbers not agree?
:::

::: exercise exr:mph-lean {level=2 lean=true}
State and prove part 3 of @prop:mph-finite-local in Lean: a morphism of schemes is finite exactly when it is integral and locally of finite type. The word locally makes no difference, because an integral morphism is affine and so quasi-compact.
:::

::: lean exr:mph-lean
:::

::: exercise exr:mph-normal-not-geometric {level=3}
Let $k$ be a field of characteristic $p$ and $a \in k$ an element that is not a $p$-th power. Let $K = k(\alpha)$ with $\alpha^p = a$.

1. Let $p$ be odd and $X = \operatorname{Spec} k[x, y]/(y^2 - x^p + a)$. Show that $X$ is normal, and that $X_K$ is integral but not normal.
2. Let $p = 2$ and $X = \operatorname{Spec} k[x, y]/(x^2 - y^3 - a)$. Show the same.
:::

::: exercise exr:mph-specialization {level=3}
A subset $C$ of a scheme $X$ is *stable under specialization* if $\overline{\{x\}} \subseteq C$ for each $x \in C$.

1. Let $X$ be a Noetherian scheme and $C$ constructible and stable under specialization. Show that $C$ is closed.
2. Let $f : X \to Y$ be a morphism of finite type with $Y$ Noetherian. Show that $f(X)$ is closed exactly when it is stable under specialization.
3. Find a subset of $\mathbb{A}^1_k$ that is stable under specialization and not closed, for each field $k$.
:::

::: exercise exr:mph-dimension-closed-point {level=3}
Let $X = \operatorname{Spec}\mathbb{Z}_{(p)}[x]$.

1. Show that $\dim X = 2$, and that $x_0 = (px - 1)$ is a closed point of $X$ with $\dim\mathcal{O}_{X,x_0} = 1$.
2. Find a closed point $x_1$ with $\dim\mathcal{O}_{X,x_1} = 2$.
3. Show that the closed subsets $Z = \{x_0\}$ and $Z = \{x_1\}$ give different values of $\dim Z + \operatorname{codim}(Z, X)$. Which hypothesis of @prop:mph-dimension fails?
:::

::: exercise exr:mph-finitely-many-points {level=3}
Let $X$ be a scheme of finite type over $\mathbb{Z}$ and $q$ a prime power.

1. Show that $X$ has only finitely many closed points whose residue field has $q$ elements.
2. Let $X$ be a closed subscheme of $\mathbb{A}^m_{\mathbb{Z}}$ and $q = p^n$. Show that there are at most $q^m/n$ of them.
3. For $X = \mathbb{A}^1_{\mathbb{Z}}$ find the numbers for $q = 2, 3, 4, 5, 7, 8, 9$.
:::

::: exercise exr:mph-ax {level=4 source=ax1969}
Let $k$ be an algebraically closed field, $X$ a scheme of finite type over $k$ and $f : X \to X$ an injective $k$-morphism. Show that $f$ is surjective.

1. Show that $X$ and $f$ come from a small ring. There are a subring $A \subseteq k$ that is finitely generated over $\mathbb{Z}$, a scheme $X_0$ of finite type over $A$ and an $A$-morphism $f_0 : X_0 \to X_0$. The base change to $k$ gives $X$ and $f$.
2. Let $k$ be an algebraic closure of $\mathbb{F}_p$. Use the finite sets of points with values in $\mathbb{F}_{q^n}$.
3. In general let $E$ be the fibre product of $f_0$ with itself, and $C \subseteq E$ the complement of the image of the diagonal $X_0 \to E$. Show that $C$ is constructible and has no point over the generic point of $\operatorname{Spec} A$.
4. Assume that $f$ is not surjective. Find a closed point $s$ of $\operatorname{Spec} A$ such that the fibre of $f_0$ over $s$ contradicts part 2.

Is each surjective $k$-morphism $X \to X$ injective?
:::

## Talk about it

1. "The image of a polynomial map is given by equations and inequations." Explain this sentence to a friend with the map $(x, y) \mapsto (x, xy)$. Where does it fail for real numbers?
2. A finite morphism, a quasi-finite morphism and a morphism with infinite fibres: describe what can happen to a point of the fibre when the point of the base moves.
3. What do you learn about an equation over $\mathbb{Z}$ from its solutions in characteristic $0$? What do you not learn?

Project: choose three polynomials in $\mathbb{Z}[x, y]$. Count the closed points of degree $1$, $2$ and $3$ over the primes below $20$. Compare the numbers with those of the line, and describe the difference.
