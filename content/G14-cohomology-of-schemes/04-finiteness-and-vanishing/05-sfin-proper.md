---
title: Proper morphisms
---

## Building sheaves from few pieces

A finite abelian group such as $\mathbb{Z}/12$ is built from $\mathbb{F}_2, \mathbb{F}_2, \mathbb{F}_3$ by two extensions. Let us use $\mathbb{Z}$ in place of the fields: the sequence $0 \to \mathbb{Z} \xrightarrow{12} \mathbb{Z} \to \mathbb{Z}/12 \to 0$ gives $\mathbb{Z}/12$ from two copies of $\mathbb{Z}$. So if a property holds for $\mathbb{Z}$, and if it goes from two members of a short exact sequence to the third one, then it holds for all finitely generated abelian groups. These are the coherent sheaves on $\operatorname{Spec}\mathbb{Z}$.

The same works on each Noetherian scheme. The method is **dévissage of coherent sheaves**, a French word for unscrewing: we take a sheaf apart until only simple pieces are left.

::: lemma lem:sfin-devissage (Dévissage) {lean="none: the statement uses coherent sheaves on schemes, which this library has not stated yet"}
Let $X$ be a Noetherian scheme and $\mathcal{C}$ a class of coherent sheaves on $X$ that is closed under isomorphism. Assume:

- (a) The zero sheaf is in $\mathcal{C}$. If two of the three sheaves in an exact sequence $0 \to \mathcal{F}' \to \mathcal{F} \to \mathcal{F}'' \to 0$ of coherent sheaves are in $\mathcal{C}$, then so is the third.
- (b) For each integral closed subscheme $Z$ of $X$ with the generic point $\eta$, some $\mathcal{G}$ in $\mathcal{C}$ has these properties: $\operatorname{Supp}\mathcal{G} \subseteq Z$, the maximal ideal of $\mathcal{O}_{X, \eta}$ kills $\mathcal{G}_\eta$, and $\dim_{\kappa(\eta)}\mathcal{G}_\eta = 1$.

Then $\mathcal{C}$ contains all coherent sheaves on $X$.
:::

Condition (b) holds for example if $\mathcal{G}$ is an $\mathcal{O}_Z$-module of rank $1$ at the generic point of $Z$.

::: proof
Assume that some coherent sheaf is not in $\mathcal{C}$. The space $X$ is Noetherian. So among the supports of such sheaves there is a minimal closed set $W$. It is not empty, since $0 \in \mathcal{C}$. Then each coherent sheaf with its support in a smaller closed subset of $W$ is in $\mathcal{C}$. Let $\mathcal{F} \notin \mathcal{C}$ have the support $W$.

*$W$ with its reduced structure.* Let $\mathcal{I}$ be the ideal sheaf of the reduced subscheme $W$. On an affine open set a power of $\mathcal{I}$ kills $\mathcal{F}$, because $\mathcal{F}$ is given by a finite module over a Noetherian ring. So $\mathcal{I}^N\mathcal{F} = 0$ for some $N$. If all layers $\mathcal{I}^j\mathcal{F}/\mathcal{I}^{j+1}\mathcal{F}$ were in $\mathcal{C}$, then $\mathcal{F}$ would be too, by (a). So one layer is not in $\mathcal{C}$. Its support is contained in $W$, so it is $W$. We replace $\mathcal{F}$ by this layer. Now $\mathcal{I}\mathcal{F} = 0$.

*$W$ is irreducible.* Let $W = W_1 \cup W_2$ with smaller closed sets, and let $\mathcal{I}_1, \mathcal{I}_2$ be their reduced ideal sheaves. Then $\mathcal{I}_1\mathcal{I}_2 \subseteq \mathcal{I}$ kills $\mathcal{F}$. In the sequence $0 \to \mathcal{I}_1\mathcal{F} \to \mathcal{F} \to \mathcal{F}/\mathcal{I}_1\mathcal{F} \to 0$ the first sheaf has its support in $W_2$ and the last one in $W_1$. So both are in $\mathcal{C}$, and $\mathcal{F} \in \mathcal{C}$. This is a contradiction. So $W$ is an integral closed subscheme $Z$. Let $\eta$ be its generic point, and $r = \dim_{\kappa(\eta)}\mathcal{F}_\eta$.

*Comparison with $\mathcal{G}$.* Take $\mathcal{G}$ from (b) for $Z$. Both $\mathcal{G}_\eta^r$ and $\mathcal{F}_\eta$ are vector spaces of dimension $r$ over $\kappa(\eta)$, so there is an isomorphism $\theta$ of $\mathcal{O}_{X,\eta}$-modules between them. Since both sheaves are coherent, $\theta$ is the stalk of an isomorphism $\mathcal{G}^r|_V \cong \mathcal{F}|_V$ on an open neighbourhood $V$ of $\eta$. Its graph is a coherent submodule of $(\mathcal{G}^r \oplus \mathcal{F})|_V$. By @prop:qcoh-extend-coherent there is a coherent $\mathcal{H} \subseteq \mathcal{G}^r \oplus \mathcal{F}$ with $\mathcal{H}|_V$ equal to the graph. So the two projections
$$ p : \mathcal{H} \to \mathcal{G}^r , \qquad q : \mathcal{H} \to \mathcal{F} $$
are isomorphisms on $V$. Their kernels and cokernels have support in $Z \setminus V$, which is a smaller closed set. So they are in $\mathcal{C}$. By (a) the sheaf $\mathcal{G}^r$ is in $\mathcal{C}$, then the image of $p$, and then $\mathcal{H}$. By (a) for $q$ the image of $q$ is in $\mathcal{C}$, and then $\mathcal{F}$. This is a contradiction.
:::

## Finiteness for proper morphisms

::: theorem thm:sfin-proper (Finiteness for proper morphisms) {lean="none: the statement uses higher direct images of coherent sheaves, which this library has not stated yet"}
Let $Y$ be a locally Noetherian scheme, $f : X \to Y$ a proper morphism, and $\mathcal{F}$ a coherent sheaf on $X$.

1. The sheaf $R^if_\ast\mathcal{F}$ is coherent for all $i \geq 0$.
2. If $Y = \operatorname{Spec} A$, then $H^i(X, \mathcal{F})$ is a finitely generated $A$-module for all $i \geq 0$, and it is $0$ for all large $i$.
:::

The plan of the proof has four steps:

- reduce to $Y = \operatorname{Spec} A$ and to the modules $H^i(X, \mathcal{F})$;
- the sheaves with finite cohomology form a class with property (a) of dévissage;
- for an integral $Z$, Chow's lemma gives a projective $Z'$ over $Z$ (@fig:sfin-chow);
- the direct image of a high twist on $Z'$ is the sheaf $\mathcal{G}$ that (b) asks for.

::: figure fig:sfin-chow {fig=g14-sfin-chow width=0.8}
Chow's lemma for an integral scheme $Z$ that is proper over $Y$. The scheme $Z'$ is projective over $Y$, and $\pi$ is an isomorphism over the open set $U$. Outside $U$ there is the closed set $B$.
:::

::: proof
*Reduction.* Let $V = \operatorname{Spec} A$ be an affine open set of $Y$. By @thm:cech-direct-image $R^if_\ast\mathcal{F}$ is quasi-coherent, and its sections over $V$ are $H^i(f^{-1}(V), \mathcal{F})$. So part 1 follows from part 2 for $f^{-1}(V) \to V$. Let $Y = \operatorname{Spec} A$ with $A$ Noetherian. The scheme $X$ is separated and has a cover by finitely many affine open sets. So $H^i(X, \mathcal{F}) = 0$ for large $i$ by @cor:cech-bound.

*The class.* Let $\mathcal{C}$ be the class of the coherent sheaves on $X$ for which all $H^i(X, \mathcal{F})$ are finite $A$-modules. It contains $0$. In the long exact sequence of $0 \to \mathcal{F}' \to \mathcal{F} \to \mathcal{F}'' \to 0$ each group stands between one group of each of the other two sheaves. If its neighbours are finite, then it is finite, because $A$ is Noetherian. So (a) holds.

*Chow's lemma.* Let $v : Z \to X$ be an integral closed subscheme. It is proper over $A$. By @exr:prj-chow there are an integral scheme $Z'$ that is projective over $A$, a surjective morphism $\pi : Z' \to Z$ over $A$, and a nonempty open $U \subseteq Z$ with $\pi^{-1}(U) \cong U$. Let $w : Z' \to \mathbb{P}^N_A$ be a closed immersion over $A$, and $\mathcal{L} = w^\ast\mathcal{O}(1)$.

We show that $\pi$ satisfies the hypotheses of @cor:sfin-direct-image with the same $\mathcal{L}$. The morphism $(w, \pi) : Z' \to \mathbb{P}^N_A \times_A Z = \mathbb{P}^N_Z$ is the composite of the graph $Z' \to Z' \times_A Z$ of $\pi$ and the base change $Z' \times_A Z \to \mathbb{P}^N_A \times_A Z$ of $w$. The graph is a closed immersion, because $Z$ is separated over $A$ (@prop:vlc-graph). So $(w, \pi)$ is a closed immersion. It pulls $\mathcal{O}(1)$ back to $\mathcal{L}$, and its projection to $Z$ is $\pi$.

*The sheaf $\mathcal{G}$.* By @cor:sfin-direct-image there is an $m$ for which $\pi_\ast\mathcal{L}^m$ is coherent and $R^i\pi_\ast\mathcal{L}^m = 0$ for all $i > 0$. Put $\mathcal{G} = v_\ast\pi_\ast\mathcal{L}^m$. It is an $\mathcal{O}_Z$-module. On $U$ it is isomorphic to the invertible sheaf $\mathcal{L}^m|_{\pi^{-1}(U)}$, so it has rank $1$ at the generic point of $Z$. By @cor:shfc-leray, first for $v$ and then for $\pi$,
$$ H^i(X, \mathcal{G}) \cong H^i(Z, \pi_\ast\mathcal{L}^m) \cong H^i(Z', \mathcal{L}^m) . $$ {#eq:sfin-chow}
These isomorphisms are linear over $A$. The last module is finite by @thm:sfin-serre, since $Z'$ is a closed subscheme of $\mathbb{P}^N_A$. So $\mathcal{G} \in \mathcal{C}$, and (b) holds. By @lem:sfin-devissage $\mathcal{C}$ contains all coherent sheaves on $X$.
:::

We could not use $\mathcal{G} = \mathcal{O}_Z$ here. We know nothing about its cohomology before the proof ends. The lemma lets us choose, for each $Z$, a sheaf that is easy to compute.

There is no vanishing theorem in this section. On a proper scheme there may be no ample sheaf, and then no twist removes the higher cohomology of all coherent sheaves (@thm:sfin-ample).

## Global functions

Let $k$ be a field and $X$ proper over $k$. By the theorem all spaces $H^i(X, \mathcal{F})$ of a coherent sheaf have finite dimension. For $i = 0$ and $\mathcal{F} = \mathcal{O}_X$ this is a statement about functions.

::: corollary cor:sfin-functions (Functions on a proper scheme) {lean="none: the proof uses the finiteness theorem for proper morphisms, which this library has not stated yet"}
Let $X$ be a proper scheme over a field $k$. Then $H^0(X, \mathcal{O}_X)$ is a $k$-algebra of finite dimension. If $X$ is integral, it is a field that is a finite extension of $k$. If moreover $k$ is algebraically closed, then $H^0(X, \mathcal{O}_X) = k$.
:::

::: proof
The first statement is part 2 of @thm:sfin-proper. If $X$ is integral, then $H^0(X, \mathcal{O}_X)$ is a domain of finite dimension over $k$. Multiplication by a nonzero element is injective, so it is onto. Hence each nonzero element has an inverse. An algebraically closed field has no larger finite extension.
:::

In @prop:vlc-constants we had $H^0 = k$ for geometrically connected and geometrically reduced $X$. The corollary says what is left without these hypotheses. For $X = \mathbb{P}^1_{\mathbb{C}}$ over $\mathbb{R}$ the field is $\mathbb{C}$, with dimension $2$. For the double point $X = \operatorname{Spec} k[t]/(t^2)$ the algebra is not a field. For $r$ disjoint copies of $\mathbb{P}^1_k$ it is $k^r$.

::: check chk:sfin-proper

1. Let $X$ be a Noetherian scheme, and let $\mathcal{C}$ satisfy (a). Assume that $\mathcal{O}_Z \in \mathcal{C}$ for each integral closed subscheme $Z$. Why does $\mathcal{C}$ contain all coherent sheaves?
2. Let $\mathcal{C}$ be the class of the coherent sheaves $\mathcal{F}$ on $\mathbb{P}^1_k$ with $h^0(\mathcal{F}) = h^1(\mathcal{F})$. Show that $\mathcal{C}$ satisfies (a). For which integral closed subschemes $Z$ does (b) fail?
3. Which step of the proof of @thm:sfin-proper fails for $X = \mathbb{A}^1_k$ over $Y = \operatorname{Spec} k$?
:::
