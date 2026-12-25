---
title: Specialization
---

## Points that move into other points

The points of a scheme are not of equal size. In the plane $\mathbb{A}^2_k$ the generic point $\eta$ is dense. The generic point $\xi$ of the line $x = 0$ has this line as its closure, and the origin $o$ is closed (@fig:vlc-specialization). We say that $\eta$ specializes to $\xi$, and $\xi$ to $o$. Section 3.3 introduced these words, and now they become a tool.

::: figure fig:vlc-specialization {fig=g13-vlc-specialization width=0.95}
A chain of specializations. The generic point $\eta$ of the plane stands for the whole surface, the point $\xi$ for a curve in it, and $o$ is a closed point on the curve. Below, the primes $(0) \subset (x) \subset (x, y)$ of $k[x, y]$. A step to the right is a step to a smaller closure and a larger prime.
:::

::: definition def:vlc-specialization (Specialization)
Let $X$ be a scheme and $x, y \in X$. The point $x$ is a **specialization** of $y$, and $y$ is a *generization* of $x$, if $x \in \overline{\{y\}}$. A subset $T$ of $X$ is *stable under specialization* if it contains with each point all specializations of this point.
:::

::: lean def:vlc-specialization
:::

In $\operatorname{Spec} A$ the prime $\mathfrak{q}$ is a specialization of $\mathfrak{p}$ exactly when $\mathfrak{p} \subseteq \mathfrak{q}$. If $x$ lies in an open set $U$, then all generizations of $x$ lie in $U$. A continuous map $f$ takes a specialization of $y$ to a specialization of $f(y)$.

Every closed set is stable under specialization. The converse is false. The set of all closed points of $\mathbb{A}^1_k$ is stable under specialization, and it is not closed. It is the image of the disjoint union of the schemes $\operatorname{Spec}\kappa(x)$ over all closed points $x$. This union is not quasi-compact, and the next theorem shows that this is the reason.

::: theorem thm:vlc-closed-image (Images and specialization) {lean="none: the proof is long and is left to a later pass"}
Let $f : X \to Y$ be a quasi-compact morphism.

1. Each point of $\overline{f(X)}$ is a specialization of a point of $f(X)$.
2. The set $f(X)$ is closed in $Y$ if and only if it is stable under specialization.
:::

::: proof
Part 2 follows from part 1. For part 1 let $y \in \overline{f(X)}$, and let $V$ be an affine open set of $Y$ that contains $y$. Then $y$ lies in the closure of $f(X) \cap V$ in $V$. So we may replace $Y$ by $V$ and $X$ by $f^{-1}(V)$, and assume that $Y = \operatorname{Spec} A$ and that $X$ is quasi-compact. Then $X$ is a finite union of affine open sets $U_i$. We replace $X$ by the disjoint union of the $U_i$. This does not change the image. A finite disjoint union of affine schemes is affine, so $X = \operatorname{Spec} B$.

Let $I$ be the kernel of $A \to B$. If $a \in A$ vanishes on $f(X)$, then its image in $B$ is nilpotent, so some power of $a$ is in $I$. So $\overline{f(X)} = V(I)$, and the prime $\mathfrak{p}$ of $y$ contains $I$. By @prop:prsp-minimal-exist, applied to $A/I$, there is a prime $\mathfrak{q}$ with $I \subseteq \mathfrak{q} \subseteq \mathfrak{p}$ that is minimal among the primes that contain $I$. We show that $\mathfrak{q} \in f(X)$. The ring $A/I$ is a subring of $B$. Localization at $\mathfrak{q}$ is exact, so $(A/I)_{\mathfrak{q}} \subseteq B_{\mathfrak{q}}$, and $B_{\mathfrak{q}} \ne 0$. A prime of $B_{\mathfrak{q}}$ lies over a prime of $(A/I)_{\mathfrak{q}}$, and this ring has only one prime. So there is a prime of $B$ over $\mathfrak{q}$.
:::

With the reduced structure on a closed subset the theorem describes closed maps.

::: corollary cor:vlc-closed-map (Closed maps lift specializations) {lean="none: the proof is long and is left to a later pass"}
Let $f : X \to Y$ be a quasi-compact morphism. The following are equivalent.

1. $f(Z)$ is closed for every closed subset $Z$ of $X$.
2. For each $x \in X$ and each specialization $y'$ of $f(x)$ there is a specialization $x'$ of $x$ with $f(x') = y'$.
:::

::: proof
Let 1 hold. The set $f(\overline{\{x\}})$ is closed and contains $f(x)$. So it contains $y'$. Now let 2 hold, and let $Z$ be a closed subset, with its reduced structure (@prop:fpr-reduced). The closed immersion $Z \to X$ is quasi-compact, so $Z \to Y$ is quasi-compact. By 2 the image of $Z$ is stable under specialization, because $Z$ contains all specializations of its points. By @thm:vlc-closed-image it is closed.
:::

## Every specialization comes from a valuation ring

Let $R$ be a [[valuation-ring|valuation ring]] with the fraction field $K$. It is a local domain, so $\operatorname{Spec} R$ has a generic point and one closed point, and the first specializes to the second. A morphism $\operatorname{Spec} R \to X$ takes them to two points of $X$, the second a specialization of the first. Every specialization in $X$ arises in this way, and we can prescribe the field $K$. @fig:vlc-domination shows the rings that we use.

::: figure fig:vlc-domination {fig=g13-vlc-domination width=0.95}
Left: a closed set $Z$ with its generic point $\eta$ and a point $x$ on it. Right: the local ring $A$ of $x$ on $Z$ lies in the field $\kappa(\eta)$, and this field lies in $K$. The valuation ring $R$ lies between $A$ and $K$. Its maximal ideal meets $A$ in the maximal ideal of $A$.
:::

::: proposition prop:vlc-valuation (Specializations and valuation rings) {lean="none: the proof is long and is left to a later pass"}
Let $X$ be a scheme, $\eta \in X$, and let $x$ be a specialization of $\eta$. Let $\sigma : \kappa(\eta) \to K$ be a homomorphism to a field $K$. Then there are a valuation ring $R$ of $K$ and a morphism $h : \operatorname{Spec} R \to X$ such that

1. the composite $\operatorname{Spec} K \to \operatorname{Spec} R \to X$ is the morphism of the pair $(\eta, \sigma)$;
2. $h$ maps the closed point of $\operatorname{Spec} R$ to $x$.
:::

::: proof
Let $Z = \overline{\{\eta\}}$ with its reduced structure. This is an integral scheme with the generic point $\eta$, and $x \in Z$. The local ring $A = \mathcal{O}_{Z,x}$ is a local domain with the fraction field $\kappa(\eta)$. So $\sigma$ embeds $A$ in $K$. By @thm:dede-existence there is a valuation ring $R$ of $K$ that contains $\sigma(A)$ and dominates it. Let $h$ be the composite
$$ \operatorname{Spec} R \to \operatorname{Spec}\mathcal{O}_{Z,x} \to Z \to X . $$ {#eq:vlc-valuation}
On $\operatorname{Spec} K$ it is given by $A \subseteq \kappa(\eta) \to K$, and this is the pair $(\eta, \sigma)$. The preimage in $A$ of the maximal ideal of $R$ is the maximal ideal of $A$. So the closed point goes to the closed point of $\operatorname{Spec} A$, and then to $x$.
:::

The scheme $X$ may have nilpotent functions at $\eta$, and $\eta$ need not be the generic point of a component of $X$. The reduced closed subscheme $Z$ removes both difficulties. We allow a field $K$ that is larger than $\kappa(\eta)$, because in the criteria $K$ belongs to a point of another scheme.

::: example ex:vlc-rank-two (Two steps in one valuation ring)
Take $X = \mathbb{A}^2_k = \operatorname{Spec} k[x, y]$ and the valuation $v$ on $K = k(x, y)$ of @ex:dede-lex. The value of a polynomial is the smallest pair $(i, j)$ in the lexicographic order such that $x^iy^j$ occurs in it. Let $R$ be the valuation ring. Then $k[x, y] \subset R$, because all these pairs are at least $(0, 0)$. The ring $R$ has the primes
$$ 0 \ \subset\ \mathfrak{p} = \{ \varphi : v(\varphi) = (i, j) \text{ with } i > 0 \text{, or } \varphi = 0 \} \ \subset\ \mathfrak{m} = \{ \varphi : v(\varphi) > (0, 0) \text{, or } \varphi = 0 \} . $$ {#eq:vlc-rank-two}
A polynomial lies in $\mathfrak{p}$ when $x$ occurs in each of its terms, and in $\mathfrak{m}$ when it has no constant term. So the intersections with $k[x, y]$ are $0$, $(x)$ and $(x, y)$. The morphism $\operatorname{Spec} R \to \mathbb{A}^2_k$ runs through the whole chain $\eta$, $\xi$, $o$ of @fig:vlc-specialization. For a discrete valuation ring $\operatorname{Spec} R$ has two points, so it shows one step.
:::

Let $X$ be locally Noetherian, let $x \ne \eta$, and let $K$ be a finitely generated extension of $\kappa(\eta)$. Then $R$ can be chosen as a discrete valuation ring. The reason is a sharper form of @thm:dede-existence for Noetherian local domains [@stacksproject2026, Tag 00PH]. We do not prove it, and our proofs do not use it.

::: check chk:vlc-specialization
1. List all pairs $(\mathfrak{p}, \mathfrak{q})$ in $\operatorname{Spec}\mathbb{Z}$ such that $\mathfrak{q}$ is a specialization of $\mathfrak{p}$.
2. Is the image of $\operatorname{Spec}\mathbb{Z}_{(3)} \to \operatorname{Spec}\mathbb{Z}$ stable under specialization? Is it closed?
3. The morphism $\operatorname{Spec}\mathbb{Q} \to \operatorname{Spec}\mathbb{Z}$ is quasi-compact. Check part 1 of @thm:vlc-closed-image for it.
4. Let $X = \mathbb{A}^1_k = \operatorname{Spec} k[t]$ with the generic point $\eta$. Let $x$ be the point $0$, and let $\sigma$ be the identity of $K = \kappa(\eta) = k(t)$. Which valuation ring $R$ do you get in @prop:vlc-valuation?
:::
