---
title: "Link: endomorphisms acting on the Tate module"
---

A6 studies the endomorphism ring of a module. This section lets $\operatorname{End}(E)$ act on the Tate module and reads the degree and the trace off the matrices.

## End(E) acting on the Tate module {#sec:isog-endomorphism-modules link=A6}

A6, Chapter 1, defines the endomorphism ring $\operatorname{End}_R(M)$ of a module (@def:lmod-endomorphism-ring) and shows $\operatorname{End}_R(R^n) \cong M_n(R^{\mathrm{op}})$ (@thm:lmod-end-free). For the commutative ring $R = \mathbb{Z}_\ell$ the opposite ring is $R$ itself. Let $\ell \neq p$ be prime. An endomorphism $\alpha$ commutes with $\ell$, so it maps compatible sequences to compatible sequences, and $\alpha_\ell(P_k) = (\alpha P_k)$ is $\mathbb{Z}_\ell$-linear. Since $T_\ell(E) \cong \mathbb{Z}_\ell^2$, we get a ring homomorphism
$$ \operatorname{End}(E) \to \operatorname{End}_{\mathbb{Z}_\ell}(T_\ell(E)) \cong M_2(\mathbb{Z}_\ell) , \qquad \alpha \mapsto \alpha_\ell . $$ {#eq:isog-tate-rep}
It is injective. If $\alpha_\ell = 0$, then $\alpha$ kills every $P_k$ in every sequence, and every point of $E[\ell^k]$ occurs as such a $P_k$. So $\alpha$ kills the infinite group of all points of $\ell$-power order. A nonzero isogeny has a finite kernel, so $\alpha = 0$.

The matrix $\alpha_\ell$ records the degree and the trace. Take compatible bases and $\zeta_k = e_{\ell^k}(P_k, Q_k)$. Part 5 of @thm:isog-weil-properties gives $\zeta_k^{\deg \alpha} = e_{\ell^k}(\alpha P_k, \alpha Q_k)$, and the computation in the proof of @prop:isog-galois-gl2 gives $\zeta_k^{\det \alpha_\ell}$. So $\det \alpha_\ell \equiv \deg \alpha$ modulo $\ell^k$ for every $k$, and
$$ \det \alpha_\ell = \deg \alpha , \qquad \operatorname{tr} \alpha_\ell = \alpha + \hat{\alpha} . $$
For the trace, apply the first formula to $1 - \alpha$. A 2 by 2 matrix $A$ has $\det(I - A) = 1 - \operatorname{tr} A + \det A$, and $\deg(1 - \alpha) = 1 - (\alpha + \hat{\alpha}) + \deg \alpha$ by the proof of @thm:isog-endomorphism-classification. So the characteristic polynomial of $\alpha_\ell$ is the polynomial $T^2 - tT + \deg \alpha$ of that theorem. For the Frobenius endomorphism of a curve over $\mathbb{F}_q$,
$$ \#E(\mathbb{F}_q) = \deg(1 - \varphi) = \det(I - \varphi_\ell) . $$
This is the form of the point count that generalizes to curves of higher genus and to varieties.

For $[i]$ on $y^2 = x^3 - x$, the matrix $A = [i]_\ell$ has $A^2 = -I$, trace 0 and determinant 1. Modulo 2 it describes the action on $E[2]$. In the basis $(1, 0)$, $(-1, 0)$ of $E[2]$, the map $[i]$ swaps the two points, so its matrix is $\bigl(\begin{smallmatrix} 0 & 1 \\ 1 & 0 \end{smallmatrix}\bigr)$. Its square is $I$, which is $-I$ modulo 2, as it should be.

The injectivity of @eq:isog-tate-rep extends to the map $\operatorname{End}(E) \otimes \mathbb{Z}_\ell \to M_2(\mathbb{Z}_\ell)$ [@silverman2009, Theorem III.7.4]. Since $M_2(\mathbb{Z}_\ell)$ has rank 4 over $\mathbb{Z}_\ell$, this bounds the rank of $\operatorname{End}(E)$ by 4, which is the first step in the proof of part 2 of @thm:isog-endomorphism-classification.

::: check chk:isog-link-a6
1. Find $\det$ and $\operatorname{tr}$ of $\varphi_\ell$ for $y^2 = x^3 + x + 1$ over $\mathbb{F}_5$.
2. Why can no endomorphism act on $T_\ell(E)$ by the matrix $2I$ unless it is $[2]$?
:::
