---
title: Projective bundles
---

## A projective space over each point

All results of Section 3.2 hold over every ring $A$. So they hold for a family of projective spaces. Let $Y$ be a scheme and $\mathcal{E}$ a locally free sheaf of rank $r \geq 2$ on $Y$. Let $\pi : \mathbb{P}(\mathcal{E}) \to Y$ be its [[projective-bundle|projective bundle]] (@def:fop-projective-bundle), with the universal quotient $\pi^\ast\mathcal{E} \to \mathcal{O}(1)$. So the points over $y \in Y$ are quotients of $\mathcal{E}$, as in @pit:fop-bundle.

Let $V = \operatorname{Spec} A$ be an affine open subset of $Y$ on which $\mathcal{E}$ has a basis $e_0, \dots, e_n$, where $n = r - 1$. We call $V$ a *small* open set. Then $\pi^{-1}(V) = \mathbb{P}^n_A$, and the universal quotient sends $e_j$ to $x_j$. So the module $S_1$ of Section 3.3 is $\Gamma(V, \mathcal{E})$, with $dx_j = e_j$. The small open sets are a basis of the topology of $Y$. The morphism $\pi$ is quasi-compact and separated, since $\mathbb{P}^n_A \to \operatorname{Spec} A$ is. So by @thm:cech-direct-image the [[higher-direct-image|higher direct images]] of a quasi-coherent sheaf $\mathcal{H}$ satisfy
$$ \Gamma(V, R^i\pi_\ast\mathcal{H}) = H^i(\mathbb{P}^n_A, \mathcal{H}) . $$ {#eq:cpsp-small}

Let $\operatorname{Sym}^m\mathcal{E}$ be the sheaf associated with $W \mapsto \operatorname{Sym}^m\Gamma(W, \mathcal{E})$. On $V$ it is free with the monomials of degree $m$ in the $e_j$ as a basis. We put $\operatorname{Sym}^m\mathcal{E} = 0$ for $m < 0$. Let $\omega_{\mathbb{P}(\mathcal{E})/Y} = \Lambda^{r-1}\Omega_{\mathbb{P}(\mathcal{E})/Y}$.

::: theorem thm:cpsp-projective-bundle (Direct images on a projective bundle) {lean="none: Mathlib has no projective bundles"}
Let $Y$ be a scheme, $\mathcal{E}$ a locally free sheaf of rank $r \geq 2$ on $Y$, and $\pi : \mathbb{P}(\mathcal{E}) \to Y$. Let $m \in \mathbb{Z}$.

1. $\pi_\ast\mathcal{O}(m) \cong \operatorname{Sym}^m\mathcal{E}$. In particular $\pi_\ast\mathcal{O}_{\mathbb{P}(\mathcal{E})} = \mathcal{O}_Y$.
2. $R^i\pi_\ast\mathcal{O}(m) = 0$ for all $i \neq 0, r - 1$.
3. $\omega_{\mathbb{P}(\mathcal{E})/Y} \cong \pi^\ast(\det\mathcal{E}) \otimes \mathcal{O}(-r)$, and the trace maps of Section 3.3 glue to an isomorphism $R^{r-1}\pi_\ast\omega_{\mathbb{P}(\mathcal{E})/Y} \to \mathcal{O}_Y$.
4. $R^{r-1}\pi_\ast\mathcal{O}(m) \cong (\operatorname{Sym}^{-m-r}\mathcal{E} \otimes \det\mathcal{E})^\vee$. It is $0$ for $m > -r$.
5. For every quasi-coherent sheaf $\mathcal{G}$ on $Y$ we have $\pi_\ast\pi^\ast\mathcal{G} = \mathcal{G}$, and $R^i\pi_\ast\pi^\ast\mathcal{G} = 0$ for $i > 0$. So $H^i(\mathbb{P}(\mathcal{E}), \pi^\ast\mathcal{G}) \cong H^i(Y, \mathcal{G})$ for all $i \geq 0$.
:::

::: proof
In each part we construct a map on $Y$. Whether it is an isomorphism can be checked on small open sets, by @eq:cpsp-small.

1. The $m$-th power of the universal quotient is a map $\pi^\ast\operatorname{Sym}^m\mathcal{E} \to \mathcal{O}(m)$. It corresponds to a map $\operatorname{Sym}^m\mathcal{E} \to \pi_\ast\mathcal{O}(m)$. On $V$ this is $S_m \to H^0(\mathbb{P}^n_A, \mathcal{O}(m))$, an isomorphism by @thm:cpsp-cohomology.
2. On $V$ this is part 2 of @thm:cpsp-cohomology.
3. On $\pi^{-1}(V)$ the Euler sequence @eq:cpsp-euler-sequence is
$$ 0 \to \Omega_{\mathbb{P}(\mathcal{E})/Y} \xrightarrow{\ \theta\ } \pi^\ast\mathcal{E} \otimes \mathcal{O}(-1) \xrightarrow{\ \delta\ } \mathcal{O} \to 0 . $$ {#eq:cpsp-relative-euler}
Here $\delta$ is the universal quotient, twisted by $-1$. By the chain rule $\sum_j \frac{\partial g}{\partial x_j}dx_j = \sum_j \frac{\partial g}{\partial x_j'}dx_j'$ for two bases $x_j$ and $x_j'$ of $S_1$, so $\theta$ does not depend on the basis either. Hence the sequences glue. By @lem:smo-det we get $\omega_{\mathbb{P}(\mathcal{E})/Y} \cong \det(\pi^\ast\mathcal{E} \otimes \mathcal{O}(-1)) = \pi^\ast(\det\mathcal{E}) \otimes \mathcal{O}(-r)$. By @prop:cpsp-trace the trace map $H^n(\mathbb{P}^n_A, \omega) \to A$ is the same for all bases of $\mathcal{E}$ on $V$. By part 5 of @thm:cpsp-cohomology it is compatible with smaller sets $V$. So these isomorphisms glue.

4. By part 3 and @prop:cech-projection we have $R^{r-1}\pi_\ast\mathcal{O}(-r) \otimes \det\mathcal{E} \cong \mathcal{O}_Y$. Multiplication with sections, as in @eq:cpsp-action, gives
$$ \operatorname{Sym}^{-m-r}\mathcal{E} \otimes R^{r-1}\pi_\ast\mathcal{O}(m) \to R^{r-1}\pi_\ast\mathcal{O}(-r) \cong (\det\mathcal{E})^\vee . $$
This is a map from $R^{r-1}\pi_\ast\mathcal{O}(m)$ to the dual of $\operatorname{Sym}^{-m-r}\mathcal{E} \otimes \det\mathcal{E}$. On $V$ it is an isomorphism by @thm:cpsp-pairing with $-m - n - 1 = -m - r$ in the place of $m$.

5. On $V$ let $\mathcal{G} = \widetilde{M}$. Then $\pi^\ast\mathcal{G}$ is $\mathcal{O} \otimes_A M$. Parts 1 and 2 of @thm:cpsp-cohomology with the twist $0$ give $H^0 = M$ and $H^i = 0$ for $i \neq 0, n$. By part 4 there $H^n(\mathcal{O} \otimes_A M) = H^n(\mathcal{O}) \otimes_A M = 0$. So the canonical map $\mathcal{G} \to \pi_\ast\pi^\ast\mathcal{G}$ is an isomorphism, and the $R^i$ are $0$ for $i > 0$. The last claim is part 1 of @cor:shfc-leray.
:::

::: example ex:cpsp-ruled (Bundles of lines)

1. Let $Y = \mathbb{P}^1_k$ and $\mathcal{E} = \mathcal{O} \oplus \mathcal{O}(e)$ with $e \geq 0$. The surface $X = \mathbb{P}(\mathcal{E})$ has $h^0(\mathcal{O}_X) = 1$ and $h^1(\mathcal{O}_X) = h^2(\mathcal{O}_X) = 0$ by part 5. By parts 1, 2 and 4 and @cor:shfc-leray $H^i(X, \mathcal{O}(1)) = H^i(\mathbb{P}^1_k, \mathcal{E})$. So $h^0(\mathcal{O}(1)) = e + 2$. By part 4 $R^1\pi_\ast\mathcal{O}(-2) = \mathcal{O}(-e)$.
2. Let $C$ be a plane curve of degree $d$ over $k$, and $\mathcal{E}$ of rank $2$ on $C$. Then $h^1(\mathbb{P}(\mathcal{E}), \mathcal{O}) = h^1(C, \mathcal{O}_C) = \frac{(d-1)(d-2)}{2}$ (@prop:cpsp-hypersurface), and $h^2(\mathbb{P}(\mathcal{E}), \mathcal{O}) = h^2(C, \mathcal{O}_C) = 0$. So for $d \geq 3$ this surface is not isomorphic to any surface in $\mathbb{P}^3$, for which $h^1(\mathcal{O})$ is $0$.
:::

::: check chk:cpsp-projective-bundles

1. Let $\mathcal{E} = \mathcal{O} \oplus \mathcal{O}(1) \oplus \mathcal{O}(1)$ on $\mathbb{P}^1$. Compute $\pi_\ast\mathcal{O}(2)$ and $R^2\pi_\ast\mathcal{O}(-4)$ as sums of sheaves $\mathcal{O}(a)$.
2. What does part 3 of @thm:cpsp-projective-bundle say if $Y = \operatorname{Spec} A$ and $\mathcal{E} = \mathcal{O}_Y^{n+1}$?
3. Compute $h^i(\mathbb{P}^1 \times \mathbb{P}^2, \mathcal{O})$ for all $i$ in two ways: with each of the two projections.
:::
