---
title: Locally surjective maps
---

In presheaves, a map is mono or epi exactly when it is injective or surjective at each stage (@prop:pshf-mono-epi). In sheaves the monos stay the same, but the epis are the locally surjective maps of @def:shfs-local. Also, a map of sheaves that is mono and epi is an isomorphism.

## Two maps that agree on a subpresheaf

The test for epis uses two maps out of a sheaf that agree exactly on the elements that are locally in a given subpresheaf.

::: lemma lem:shfs-glue-two (Two copies glued along a subpresheaf) {lean="none: Mathlib proves the epi criterion by another route, and this chapter has no Lean ties"}
Let $G$ be a sheaf and $A \subseteq G$ a subpresheaf. Let $P = G \sqcup_A G$ be the pushout in $\mathsf{PSh}(\mathcal{C})$ of the inclusion of $A$ with itself, with the maps $\iota_1, \iota_2 \colon G \to P$. Let $u_1 = \eta \iota_1$ and $u_2 = \eta \iota_2 \colon G \to \mathbf{a} P$. Then for $y \in G(c)$,
$$ u_1(y) = u_2(y) \iff \{ f \colon y \cdot f \in A \} \text{ covers } c . $$
:::

::: proof
The pushout is formed at each stage. In sets, the pushout of an injection $A(c) \to G(c)$ with itself is two copies of $G(c)$, glued along $A(c)$. So $\iota_1(y) = \iota_2(y')$ if and only if $y = y' \in A(c)$, and $\iota_i(y) = \iota_i(y')$ only if $y = y'$.

By @lem:shfs-unit-local, $\eta(p) = \eta(p')$ implies that $p$ and $p'$ agree on a covering sieve. Conversely, if they do, then so do $\eta(p)$ and $\eta(p')$, which are then equal since $\mathbf{a} P$ is separated. Thus $u_1(y) = u_2(y)$ if and only if $\iota_1(y \cdot f) = \iota_2(y \cdot f)$ for each $f$ in some covering sieve. That is, the sieve $\{ f \colon y \cdot f \in A \}$ contains a covering sieve, so it covers by @prop:gtop-saturation.
:::

## Monos and epis

::: theorem thm:shfs-epi (Monos and epis of sheaves) {lean="none: Mathlib has the two parts as CategoryTheory.Sheaf.Hom.mono_iff_presheaf_mono and CategoryTheory.Sheaf.isLocallySurjective_iff_epi, and this chapter has no Lean ties"}
Let $\varphi \colon F \to G$ be a map of sheaves on a site $(\mathcal{C}, J)$.

1. $\varphi$ is a mono in $\mathsf{Sh}(\mathcal{C}, J)$ if and only if $\varphi$ is injective at each stage.
2. $\varphi$ is an epi in $\mathsf{Sh}(\mathcal{C}, J)$ if and only if $\varphi$ is locally surjective.
:::

::: proof
1. A map that is injective at each stage is a mono in presheaves, so also in sheaves. Conversely, let $\varphi$ be a mono, and let $x, x' \in F(c)$ with $\varphi(x) = \varphi(x')$. By the Yoneda lemma (@thm:yon-lemma) and @thm:shfs-sheafification, maps $\mathbf{a} \mathsf{y}(c) \to F$ of sheaves correspond to elements of $F(c)$. For the maps $\tilde{x}$ and $\tilde{x}'$ of $x$ and $x'$, both $\varphi \tilde{x}$ and $\varphi \tilde{x}'$ are the map of $\varphi(x) = \varphi(x')$. Since $\varphi$ is a mono, $\tilde{x} = \tilde{x}'$, and $x = x'$.

2. Let $\varphi$ be locally surjective, and let $\alpha, \beta \colon G \to H$ be maps of sheaves with $\alpha \varphi = \beta \varphi$. Let $y \in G(c)$. For $f$ in the covering sieve $\{ f \colon y \cdot f \in \varphi(F) \}$, write $y \cdot f = \varphi(x)$. Then $\alpha(y) \cdot f = \alpha \varphi(x) = \beta \varphi(x) = \beta(y) \cdot f$. Since $H$ is separated, $\alpha(y) = \beta(y)$. So $\varphi$ is an epi.

   Conversely, let $\varphi$ be an epi. Apply @lem:shfs-glue-two to the image $A = \varphi(F)$, a subpresheaf of $G$. For $x \in F(c)$, $\iota_1 \varphi(x) = \iota_2 \varphi(x)$, since $\varphi(x) \in A$. So $u_1 \varphi = u_2 \varphi$, and $u_1 = u_2$ since $\varphi$ is an epi. By the lemma, the sieve $\{ f \colon y \cdot f \in \varphi(F) \}$ covers $c$ for each $y \in G(c)$. So $\varphi$ is locally surjective.
:::

Part 1 tests with $\mathbf{a} \mathsf{y}(c)$, since $\mathsf{y}(c)$ need not be a sheaf. For a subcanonical topology, $\mathsf{y}(c)$ will do.

::: corollary cor:shfs-balanced (Monos are equalizers) {lean="none: Mathlib has balanced categories as CategoryTheory.Balanced, and this chapter has no Lean ties"}
1. Each mono $m \colon A \to F$ in $\mathsf{Sh}(\mathcal{C}, J)$ is an equalizer of two maps $F \to Q$.
2. A map of sheaves that is a mono and an epi is an isomorphism.
:::

::: proof
1. By @thm:shfs-epi we can take $A$ to be a subpresheaf of $F$, with $m$ the inclusion. Let $u_1, u_2 \colon F \to Q = \mathbf{a}(F \sqcup_A F)$ be the maps of @lem:shfs-glue-two. Equalizers of sheaves are formed at each stage (@prop:shfs-limits-colimits). So the equalizer of $u_1$ and $u_2$ is the subpresheaf of the $y$ for which $S = \{ f \colon y \cdot f \in A \}$ covers. This holds for $y \in A(c)$, since then $S$ is maximal. Conversely, let $S$ cover $c$. The matching family $(y \cdot f)_{f \in S}$ for the sheaf $A$ has an amalgamation $a \in A(c)$. In $F$, both $a$ and $y$ amalgamate it, so $y = a \in A(c)$. Thus the equalizer is $A$.

2. Let $m$ be a mono and an epi. By part 1, $m$ is an equalizer of some $u_1, u_2$. Then $u_1 m = u_2 m$, so $u_1 = u_2$, since $m$ is an epi. The equalizer of a map with itself is the identity, so $m$ is an isomorphism.
:::

## The exponential map on a circle

The standard epi of sheaves that is not surjective at each stage is the exponential map. Let $X = S^1 = \{ z \in \mathbb{C} : \lvert z \rvert = 1 \}$. For open $U \subseteq X$ let $C(U, \mathbb{C})$ and $C(U, \mathbb{C}^\times)$ be the continuous functions on $U$ with values in $\mathbb{C}$ and in $\mathbb{C} \setminus \{0\}$. Both are sheaves on $\mathsf{Open}(X)$, and $f \mapsto \exp \circ f$ is a map $\exp \colon C(-, \mathbb{C}) \to C(-, \mathbb{C}^\times)$.

::: example ex:shfs-exp (Epi and not surjective)
The map $\exp$ is locally surjective, so it is an epi of sheaves by @thm:shfs-epi. It is not surjective at $X$.

*Locally surjective.* Let $g \in C(U, \mathbb{C}^\times)$ and $x \in U$. By continuity, an open neighborhood $V \subseteq U$ of $x$ maps into the disk around $g(x)$ with the radius $\lvert g(x) \rvert$. On $V$, the function $w \mapsto \lambda + \operatorname{Log}(g(w) / g(x))$, with a fixed $\lambda$ such that $e^\lambda = g(x)$ and the principal logarithm $\operatorname{Log}$ on the right half plane, is a continuous logarithm of $g$. So the sieve of the $V$ on which $g$ has a logarithm covers $U$. F6 uses the same argument on $\mathbb{C} \setminus \{0\}$ (@prop:shv-exponential).

*Not surjective.* Let $z \in C(X, \mathbb{C}^\times)$ be the inclusion, and suppose that $\exp \circ f = z$. Let $h(t) = f(e^{it}) - it$ for $t \in [0, 2 \pi]$. Then $e^{h(t)} = 1$, so $h$ is continuous with values in $2 \pi i \mathbb{Z}$, and it is constant. But $h(2 \pi) = f(1) - 2 \pi i = h(0) - 2 \pi i$, a contradiction.
:::

@fig:shfs-exponential-map shows two arcs with logarithms of $z$. They agree on one part of the overlap and differ by $2 \pi i$ on the other, so they do not glue.

::: figure fig:shfs-exponential-map {fig=f10-shfs-exponential-map width=0.95}
The circle with the arcs $U_1 = S^1 \setminus \{-1\}$ and $U_2 = S^1 \setminus \{1\}$. On $U_1$ the logarithm of $z$ is $i t$ with $t \in (-\pi, \pi)$, and on $U_2$ it is $i t$ with $t \in (0, 2 \pi)$. On the upper half of the overlap they agree, and on the lower half they differ by $2 \pi i$. The program checks both logarithms and the two differences at sample points.
:::

::: check chk:shfs-epis
1. For the trivial topology, which maps of sheaves are epis?
2. Is the map $\exp$ of @ex:shfs-exp surjective at an open arc $U \neq X$? Is it injective at any nonempty open set?
3. A map of sheaves that is a mono and an epi is bijective at each stage. Why does @ex:shfs-exp not contradict this?
:::
