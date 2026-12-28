---
title: Higher direct images
---

A morphism $f : X \to Y$ cuts $X$ into the sets $f^{-1}(V)$ over the open sets $V$ of $Y$. Can you compute the cohomology of $X$ in two steps, first over small $V$ and then over $Y$? This section gives the sheaves on $Y$ that hold the first step.

## The definition

Let $f : X \to Y$ be a morphism of ringed spaces. The direct image $f_\ast$ sends $\mathcal{O}_X$-modules to $\mathcal{O}_Y$-modules, with $(f_\ast\mathcal{F})(V) = \mathcal{F}(f^{-1}(V))$, and it is left exact.

::: definition def:shfc-direct-image (Higher direct images) {lean="none: the definition is left to a later pass, with the results that use it"}
The $i$-th **higher direct image** $R^if_\ast : \mathsf{Mod}(\mathcal{O}_X) \to \mathsf{Mod}(\mathcal{O}_Y)$ is the $i$-th right derived functor of $f_\ast$.
:::

If $Y$ is one point with the ring $\Gamma(X, \mathcal{O}_X)$, then $R^if_\ast\mathcal{F}$ is $H^i(X, \mathcal{F})$. For a general $Y$ it is a family of such groups, one for each small open set of $Y$.

::: proposition prop:shfc-direct-image (Rules for higher direct images) {lean="none: Mathlib has the direct image of modules, and the statement on its derived functors is left to a later pass"}
Let $f : X \to Y$ be a morphism of ringed spaces, $\mathcal{F}$ an $\mathcal{O}_X$-module and $i \geq 0$.

1. $R^if_\ast\mathcal{F}$ is the sheaf associated with the presheaf $V \mapsto H^i(f^{-1}(V), \mathcal{F})$. It can be computed with any resolution of $\mathcal{F}$ by flasque modules. As a sheaf of abelian groups it is the $R^if_\ast$ of A10. If $\mathcal{F}$ is flasque, then $R^if_\ast\mathcal{F} = 0$ for $i > 0$.
2. For $V \subseteq Y$ open and $g : f^{-1}(V) \to V$ the restriction of $f$, we have $(R^if_\ast\mathcal{F})|_V = R^ig_\ast(\mathcal{F}|_{f^{-1}(V)})$.
3. If $f$ is a homeomorphism onto a closed subset of $Y$, such as a closed immersion, then $R^if_\ast\mathcal{F} = 0$ for $i > 0$.
:::

::: proof
1. Let $\mathcal{F} \to \mathcal{G}^\bullet$ be a resolution by flasque modules. The cohomology sheaf of the complex $f_\ast\mathcal{G}^\bullet$ in degree $i$ is associated with the presheaf $V \mapsto H^i(\mathcal{G}^\bullet(f^{-1}(V)))$, and this group is $H^i(f^{-1}(V), \mathcal{F})$ by @thm:drvf-flasque. An injective resolution is of this kind (@lem:shfc-injective-flasque), and it computes $R^if_\ast\mathcal{F}$. For a flasque $\mathcal{F}$ the presheaf is $0$ in the degrees $i > 0$. So flasque modules are acyclic for $f_\ast$, and every resolution by them computes $R^if_\ast$ (@thm:drvf-acyclic). A10 has the same description for sheaves of abelian groups (@thm:grss-leray).
2. Both sides are associated with the same presheaf on $V$.
3. In this case $f_\ast$ is exact: its stalks are those of $\mathcal{F}$ at the points of $f(X)$, and $0$ elsewhere.
:::

By part 2 you can compute $R^if_\ast\mathcal{F}$ on each set of an open cover of $Y$. This is how later chapters study it: they take $Y$ affine first.

## From the target back to the source

The sheaves $R^qf_\ast\mathcal{F}$ and the group $H^n(X, \mathcal{F})$ are connected by the Leray spectral sequence $E_2^{p,q} = H^p(Y, R^qf_\ast\mathcal{F}) \Rightarrow H^{p+q}(X, \mathcal{F})$ (@thm:grss-leray). For this chapter two consequences are enough.

::: corollary cor:shfc-leray (The two ends of Leray) {lean="none: the statement uses higher direct images, which this library has not stated yet"}
Let $f : X \to Y$ be a morphism of ringed spaces and $\mathcal{F}$ an $\mathcal{O}_X$-module.

1. If $R^qf_\ast\mathcal{F} = 0$ for all $q > 0$, then $H^i(X, \mathcal{F}) \cong H^i(Y, f_\ast\mathcal{F})$ for all $i \geq 0$. The isomorphism is linear over $\Gamma(Y, \mathcal{O}_Y)$.
2. Without any hypothesis there is the exact sequence
$$ 0 \to H^1(Y, f_\ast\mathcal{F}) \to H^1(X, \mathcal{F}) \to H^0(Y, R^1f_\ast\mathcal{F}) \to H^2(Y, f_\ast\mathcal{F}) \to H^2(X, \mathcal{F}) . $$ {#eq:shfc-low-corner}
:::

::: proof
1. In the spectral sequence only the row $q = 0$ is nonzero (@fig:shfc-leray). No differential starts or ends at a nonzero place, so $E_2^{i,0} = E_\infty^{i,0} = H^i(X, \mathcal{F})$. You can also see it on a resolution, and this gives the linear structure. Let $\mathcal{F} \to \mathcal{G}^\bullet$ be a resolution by flasque modules. The complex $f_\ast\mathcal{G}^\bullet$ has the cohomology sheaves $R^qf_\ast\mathcal{F}$, so it is a resolution of $f_\ast\mathcal{F}$, and its terms are flasque. Both groups are the cohomology of $\Gamma(Y, f_\ast\mathcal{G}^\bullet) = \Gamma(X, \mathcal{G}^\bullet)$.
2. This is @eq:grss-five-term for the functors $f_\ast$ and $\Gamma(Y, -)$.
:::

::: figure fig:shfc-leray {fig=g14-shfc-leray width=0.95}
The page $E_2$ of the Leray spectral sequence. Left: the low corner, with the one differential that decides if a class of $H^0(Y, R^1f_\ast\mathcal{F})$ comes from $H^1(X, \mathcal{F})$. Right: only the row $q = 0$ is nonzero. Every differential starts or ends in a zero, so the row is the cohomology of $X$.
:::

::: example ex:shfc-double-cover (A double cover of the line)
Let $k$ be a field of characteristic other than $2$ and $f : X \to Y$ the morphism $\mathbb{A}^1_k \to \mathbb{A}^1_k$, $t \mapsto s = t^2$. A polynomial in $t$ is $a(s) + b(s)t$ in exactly one way. So $f_\ast\mathcal{O}_X = \mathcal{O}_Y \oplus \mathcal{O}_Y t$. It is free of rank $2$, and each fibre of $f$ has two points when it is counted with multiplicity.

The fibres are finite, but $R^1f_\ast$ need not vanish for a sheaf of abelian groups. Let $\mathcal{F} = j_!\underline{\mathbb{Z}}_U$ with $U = X \setminus \{1, -1\}$. Then $H^1(X, \mathcal{F}) = \mathbb{Z}$ by @ex:shfc-sharp. A nonempty open set $V$ of $Y$ gives the same count on $f^{-1}(V)$. If $1 \in V$, then $f^{-1}(V)$ contains both points, and $H^1(f^{-1}(V), \mathcal{F}) = \mathbb{Z}$. If $1 \notin V$, then $\mathcal{F}$ is the constant sheaf on $f^{-1}(V)$, and the group is $0$. So $R^1f_\ast\mathcal{F}$ is the skyscraper sheaf $\mathbb{Z}$ at the point $1$ of $Y$.

The sections of $f_\ast\mathcal{F}$ over $V$ are $0$ if $1 \in V$ and $\mathbb{Z}$ if not. This is the extension by zero of $\underline{\mathbb{Z}}$ from $Y \setminus \{1\}$. One point misses nothing, so $H^1(Y, f_\ast\mathcal{F}) = 0$. The sequence @eq:shfc-low-corner is $0 \to 0 \to \mathbb{Z} \to \mathbb{Z} \to 0$: the class on $X$ is seen over one point of $Y$.
:::

## What we do not know yet

This chapter has rules, bounds and pictures, but it has computed few groups on schemes. We do not know if $H^i(X, \mathcal{F}) = 0$ for a quasi-coherent sheaf on an affine scheme. We found subspaces of $H^1(\mathbb{P}^1_k, \mathcal{O}(-r))$, but not the groups. A flasque resolution is of no help here, since its terms are too large to write down. Chapter 2 proves that affine schemes have no higher cohomology. Then a cover by finitely many affine open sets gives a small complex, and every group of this chapter can be computed with matrices.

::: check chk:shfc-direct-images
1. Let $j : U \to X$ be the inclusion of the open point in the space of @ex:shfc-two-point. Compute $j_\ast\mathcal{F}$ and $R^ij_\ast\mathcal{F}$ for all $i > 0$.
2. Let $f : X \to Y$ and $g : Y \to W$ be morphisms of ringed spaces with $R^if_\ast\mathcal{F} = 0$ for $i > 0$. Show that $R^i(gf)_\ast\mathcal{F} \cong R^ig_\ast(f_\ast\mathcal{F})$.
3. In @ex:shfc-double-cover take $U = X \setminus \{0\}$. Compute $R^1f_\ast(j_!\underline{\mathbb{Z}}_U)$ and $H^1(X, j_!\underline{\mathbb{Z}}_U)$.
:::
