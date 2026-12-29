---
title: Recovering the space
---

@thm:stn-stone-space goes from an algebra to a space and back. This section goes from a space to an algebra and back. For a point $x$ of a space $X$ put
$$ \varepsilon(x) = \{ K \in \operatorname{Clop} X : x \in K \} . $$ {#eq:stn-epsilon}

::: theorem thm:stn-recover (Recovering a Boolean space) {lean="none: Mathlib has TopologicalSpace.Clopens and Profinite at commit fc4f59e577f and no form of this theorem; the tie waits for Math3/A14/Ch03Stone.lean"}
Let $X$ be a Boolean space. For each $x \in X$ the set $\varepsilon(x)$ is an ultrafilter of $\operatorname{Clop} X$, and $\varepsilon$ is a homeomorphism of $X$ onto $S(\operatorname{Clop} X)$. For each clopen set $K$ of $X$, the image $\varepsilon(K)$ is the basic set $\widehat{K}$.
:::

::: proof
If $X = \varnothing$, both spaces are empty. Let $X \ne \varnothing$, so that $\varnothing \ne X$ in $\operatorname{Clop} X$. The set $\varepsilon(x)$ contains $X$, it is closed under intersections and under passing to larger clopen sets, and it does not contain $\varnothing$. For each clopen $K$, exactly one of $K$ and $X \setminus K$ contains $x$. So $\varepsilon(x)$ is an ultrafilter by @prop:stn-prime-ultrafilter.

For a clopen set $K$,
$$ \varepsilon^{-1}(\widehat{K}) = \{ x \in X : K \in \varepsilon(x) \} = K . $$
So the inverse image of each basic open set is open, and $\varepsilon$ is continuous.

*Injective.* Let $x \ne y$. Since $X$ is a Hausdorff space, some open set $O$ contains $x$ and not $y$. Since $X$ is zero-dimensional, some clopen $K$ satisfies $x \in K \subseteq O$. Then $K \in \varepsilon(x)$ and $K \notin \varepsilon(y)$.

*Onto.* Let $U$ be an ultrafilter of $\operatorname{Clop} X$. Its members are closed sets, and the intersection of finitely many of them is a member, so it is not empty. Since $X$ is compact, some point $x$ lies in all members of $U$ (@thm:tcpt-fip). Then $U \subseteq \varepsilon(x)$. Both are ultrafilters, so $U = \varepsilon(x)$.

So $\varepsilon$ is a continuous bijection of the compact space $X$ onto $S(\operatorname{Clop} X)$, which is a Hausdorff space by @thm:stn-stone-space. By @thm:tcpt-homeomorphism it is a homeomorphism. Since $\varepsilon$ is a bijection, $\varepsilon(K) = \widehat{K}$ follows from $\varepsilon^{-1}(\widehat{K}) = K$.
:::

The proof used each part of the definition of a Boolean space. Injectivity used the Hausdorff property and the clopen basis. Compactness gave both surjectivity and the homeomorphism. Without compactness the map need not be onto. For the discrete space $\mathbb{N}$, $\operatorname{Clop} \mathbb{N} = \mathcal{P}(\mathbb{N})$, and $\varepsilon$ is the embedding of $\mathbb{N}$ into $\beta \mathbb{N}$ of @ex:stn-beta-n, whose image is not closed.

Together the two theorems say this. Up to homeomorphism, the Boolean spaces are exactly the Stone spaces. Up to isomorphism, the Boolean algebras are exactly the algebras $\operatorname{Clop} X$ of Boolean spaces. For instance, the Cantor set is homeomorphic to the Stone space of the countable algebra $\operatorname{Clop} C$ of @ex:stn-cantor-clopen. The next section shows that maps also correspond. Then an isomorphism $\operatorname{Clop} X \cong \operatorname{Clop} Y$ gives a homeomorphism $X \cong Y$.

::: check chk:stn-recover

1. Let $X = \{p, q\}$ be discrete. List $\operatorname{Clop} X$, and give $\varepsilon(p)$ and $\varepsilon(q)$.
2. Let $X = \mathbb{N}^*$. Which ultrafilter of $\operatorname{Clop} \mathbb{N}^*$ is $\varepsilon(\infty)$?
:::
