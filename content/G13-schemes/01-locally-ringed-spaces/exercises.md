---
title: Exercises
---

Rings are commutative with $1$, and $k$ is a field.

::: exercise exr:lrs-skyscraper {level=1}
Let $X = \{s, \eta\}$ be the space of @ex:lrs-two-point, and let $A \ne 0$ be an abelian group. Find all sections, restriction maps and stalks of the skyscraper sheaves $s_\ast A$ and $\eta_\ast A$. Which of the two is a constant sheaf?
:::

::: exercise exr:lrs-double-point {level=1}
Let $n \ge 1$. Show that $k[x]/(x^n)$ has exactly one prime ideal and exactly $n + 1$ ideals. Which elements of the ring are units?
:::

::: exercise exr:lrs-support {level=1}
Let $X = \{s_1, s_2, \eta\}$ be the space with the smallest open sets $U_{s_i} = \{s_i, \eta\}$ and $\{\eta\}$. By @prop:shv-finite a sheaf of vector spaces over $k$ on $X$ is given by its values on these three sets and two linear maps.

1. Let the values be $k$, $k$ and $0$. Find $\Gamma(X, \mathcal{F})$ and the support of the section $(1, 0)$.
2. Let $\mathcal{F}$ be the constant sheaf $\underline{k}$. Which subsets of $X$ are supports of global sections?
:::

::: exercise exr:lrs-one-point {level=1}
Describe all ringed spaces with one point and all morphisms between them. Which spaces are locally ringed, and which morphisms are morphisms of locally ringed spaces? Give a morphism of ringed spaces between two locally ringed spaces with one point that is not a morphism of locally ringed spaces.
:::

::: exercise exr:lrs-basis-morphisms {level=2}
Let $\mathcal{B}$ be a basis of the topology of $X$ that need not be closed under intersections. Let $\mathcal{F}$ and $\mathcal{G}$ be sheaves of abelian groups on $X$, and let $\varphi_U : \mathcal{F}(U) \to \mathcal{G}(U)$ for $U \in \mathcal{B}$ be homomorphisms that commute with the restriction maps between members of $\mathcal{B}$.

1. Show that there is exactly one morphism $\varphi : \mathcal{F} \to \mathcal{G}$ with these maps on the members of $\mathcal{B}$.
2. Show that $\varphi$ is an isomorphism if all $\varphi_U$ with $U \in \mathcal{B}$ are bijective.
3. On the space $X$ of @exr:lrs-support let $\mathcal{G} = \underline{\mathbb{Z}}$. Let $\mathcal{F}$ have the values $\mathbb{Z}$ on $U_{s_1}$ and $U_{s_2}$ and the value $\mathbb{Z}^2$ on $\{\eta\}$, with the restriction maps $m \mapsto (m, 0)$ and $m \mapsto (0, m)$. Find a morphism $\varphi : \mathcal{F} \to \mathcal{G}$ that is onto on each member of the basis $\{U_{s_1}, U_{s_2}, \{\eta\}\}$, but not on $X$.
:::

::: exercise exr:lrs-basis-stalks {level=2}
Let $\mathcal{B}$ be a basis closed under finite intersections. Let $P$ be a presheaf of abelian groups on $X$ whose values on $\mathcal{B}$ form a sheaf on $\mathcal{B}$, and let $\mathcal{F}'$ be the sheaf that extends these values (@thm:lrs-basis).

1. Construct a morphism of presheaves $\theta : P \to \mathcal{F}'$ that is bijective on each $U \in \mathcal{B}$ and on each stalk.
2. Show that $\mathcal{F}'$ with $\theta$ is the sheafification of $P$ (@def:shv-sheafification).
3. Apply this to the presheaf on $\mathbb{R}$ with $P(\varnothing) = 0$ and $P(U) = A$ for all other $U$, with the identity as restriction map.
:::

::: exercise exr:lrs-direct-products {level=2}
For sheaves of abelian groups $\mathcal{F}_i$ on $X$ let $\prod_i \mathcal{F}_i$ be the presheaf with the sections $\prod_i \mathcal{F}_i(U)$.

1. Show that it is a sheaf, and that $f_\ast \prod_i \mathcal{F}_i = \prod_i f_\ast \mathcal{F}_i$ for each continuous map $f : X \to Y$.
2. Show that for finitely many sheaves the stalk of the product is the product of the stalks.
3. Let $X = \mathbb{R}$, and let all $\mathcal{F}_i$ for $i = 1, 2, 3, \dots$ be the sheaf of continuous functions. Find a section of the product that has a nonzero germ at $0$, although each of its entries has the germ $0$ at $0$.
:::

::: exercise exr:lrs-smooth {level=2}
Let $C^\infty$ be the sheaf of the real functions on $\mathbb{R}$ with derivatives of all orders.

1. Show that $(\mathbb{R}, C^\infty)$ is a locally ringed space, and find its residue fields.
2. Show that the identity map of $\mathbb{R}$ with the inclusions $C^\infty(V) \to \mathcal{C}(V)$ is a morphism of locally ringed spaces $(\mathbb{R}, \mathcal{C}) \to (\mathbb{R}, C^\infty)$.
3. Show that $(\mathbb{R}, \mathcal{C})$ and $(\mathbb{R}, C^\infty)$ are not isomorphic by any map. Which germs are cubes?
:::

::: exercise exr:lrs-local-compose {level=2}
Let $\varphi : A \to B$ and $\psi : B \to C$ be homomorphisms of local rings.

1. Show that $\psi \circ \varphi$ is local if $\varphi$ and $\psi$ are local.
2. Show that $\varphi$ is local if $\psi \circ \varphi$ is local. Give an example in which $\psi \circ \varphi$ is local and $\psi$ is not.
3. Show that $\varphi$ is local if it is onto.
:::

::: exercise exr:lrs-functions {level=3}
Prove @prop:lrs-functions. For a $k$-linear morphism $(f, f^\flat)$, let $h \in \mathcal{O}_Y(V)$ and $x \in f^{-1}(V)$, and show that $f^\flat(h)(x) = h(f(x))$. Where do you use that $f^\flat$ is linear over $k$, and where the third condition of @def:vspc-space?
:::

::: exercise exr:lrs-monodromy {level=3}
Let $S^1$ be the circle that we get from $[0, 1]$ when we glue $0$ and $1$ to one point $o$, with the map $p : [0, 1] \to S^1$. Let $\mathcal{F}$ be a sheaf of vector spaces over $k$ on $S^1$ that is locally constant with stalks of finite dimension.

1. Show that each locally constant sheaf $\mathcal{G}$ of vector spaces on $[0, 1]$ is isomorphic to a constant sheaf, so that $\Gamma([0, 1], \mathcal{G}) \to \mathcal{G}_t$ is bijective for each $t$.
2. Let $V = \mathcal{F}_o$ and $\mathcal{G} = p^{-1}\mathcal{F}$. Then $\mathcal{G}_0 = \mathcal{G}_1 = V$. Let $T : V \to V$ send the germ at $0$ of a global section of $\mathcal{G}$ to its germ at $1$. Show that $\mathcal{F}$ is isomorphic to the sheaf $\mathcal{F}_T$ whose sections over $W$ are the locally constant maps $v : p^{-1}(W) \to V$ with $v(0) = T v(1)$ if $o \in W$.
3. Show that $\mathcal{F}_T$ and $\mathcal{F}_{T'}$ for invertible matrices $T$ and $T'$ are isomorphic exactly when $T' = A T A^{-1}$ for an invertible matrix $A$.
4. Find $\Gamma(S^1, \mathcal{F}_T)$, and compare with @ex:lrs-twisted.
:::

::: exercise exr:lrs-germs-square {level=3}
Let $\mathfrak{m}$ be the maximal ideal of the ring $\mathcal{C}_{\mathbb{R}, 0}$ of the germs of continuous functions at $0$.

1. Show that $\mathfrak{m} = \mathfrak{m}^2$.
2. Show that $\mathfrak{m}$ is not finitely generated.
3. Let $\mathfrak{n}$ be the maximal ideal of the ring of the germs at $0$ of functions with derivatives of all orders. Show that $\mathfrak{n} = (x)$ and $\mathfrak{n}^2 \ne \mathfrak{n}$. What is the dimension of $\mathfrak{n}/\mathfrak{n}^2$ over $\mathbb{R}$?
:::

::: exercise exr:lrs-flasque {level=3}
Call a sheaf $\mathcal{F}$ of abelian groups on $X$ *flasque* if $\mathcal{F}(U) \to \mathcal{F}(V)$ is onto for all open sets $V \subseteq U \subseteq X$.

1. Show that $f_\ast\mathcal{F}$ is flasque if $\mathcal{F}$ is flasque.
2. Let $0 \to \mathcal{F}' \to \mathcal{F} \to \mathcal{F}'' \to 0$ be exact with $\mathcal{F}'$ flasque. Show that $0 \to \mathcal{F}'(X) \to \mathcal{F}(X) \to \mathcal{F}''(X) \to 0$ is exact. Use Zorn's lemma for the pairs $(U, s)$ in which $s \in \mathcal{F}(U)$ lifts a given section of $\mathcal{F}''(X)$ over $U$.
3. Show that $\mathcal{F}''$ is flasque if $\mathcal{F}'$ and $\mathcal{F}$ are flasque.
4. What does part 2 say about the sheaf $\underline{2 \pi i \mathbb{Z}}$ of @ex:lrs-not-exact? Give a section that does not extend.
:::

::: exercise exr:lrs-inverse-presheaf {level=3}
For a continuous map $f : X \to Y$ and a sheaf of abelian groups $\mathcal{G}$ on $Y$, let $P(U) = \operatorname{colim}_{V \supseteq f(U)} \mathcal{G}(V)$. The sheafification of the presheaf $P$ is $f^{-1}\mathcal{G}$.

1. Let $X$ consist of two open points and $Y$ of one point, and let $\mathcal{G} = \underline{\mathbb{Z}}$. Show that $P$ is not a sheaf.
2. Let $Y = \{a, b, \eta\}$ with the smallest open sets $\{a, \eta\}$, $\{b, \eta\}$ and $\{\eta\}$, let $X = \{a, b\}$ with the inclusion map, and let $\mathcal{G} = \underline{\mathbb{Z}}$. Show that $P$ is not a sheaf, although $f$ is injective and a homeomorphism onto a closed set.
3. Show that $P$ is a sheaf if $f$ is injective and maps open sets to open sets.
4. Show that $P(U) \to f^{-1}\mathcal{G}(U)$ is always injective.
:::

::: exercise exr:lrs-tensor {level=3}
Let $\mathcal{A} \to \mathcal{B}$ and $\mathcal{A} \to \mathcal{C}$ be morphisms of sheaves of rings on $Y$. Let $\mathcal{B} \otimes_{\mathcal{A}} \mathcal{C}$ be the sheafification of the presheaf of rings $V \mapsto \mathcal{B}(V) \otimes_{\mathcal{A}(V)} \mathcal{C}(V)$.

1. Show that $(\mathcal{B} \otimes_{\mathcal{A}} \mathcal{C})_y \cong \mathcal{B}_y \otimes_{\mathcal{A}_y} \mathcal{C}_y$ for each $y \in Y$. Compare the homomorphisms from both rings to a ring $D$.
2. Let $f : X \to Y$ be continuous. Construct an isomorphism of sheaves of rings from $f^{-1}\mathcal{B} \otimes_{f^{-1}\mathcal{A}} f^{-1}\mathcal{C}$ to $f^{-1}(\mathcal{B} \otimes_{\mathcal{A}} \mathcal{C})$.
:::

::: exercise exr:lrs-gelfand {level=4 source=gelfandkolmogorov1939}
Let $C(X) = \Gamma(X, \mathcal{C}_X)$, and for $x \in X$ let $\mathfrak{n}_x$ be the ideal of the $h \in C(X)$ with $h(x) = 0$. Let $X$ and $Y$ be compact Hausdorff spaces.

1. Show that $x \mapsto \mathfrak{n}_x$ is a bijection from $X$ to the set of the maximal ideals of $C(X)$.
2. Show that the sets $X_h$ for $h \in C(X)$ are a basis of the topology of $X$.
3. Show that each ring homomorphism $C(Y) \to C(X)$ is $h \mapsto h \circ f$ for exactly one continuous map $f : X \to Y$. Conclude that $X$ and $Y$ are homeomorphic if the rings $C(X)$ and $C(Y)$ are isomorphic.
4. Show that $C(\mathbb{R})$ has a maximal ideal that is not one of the $\mathfrak{n}_x$.
:::

::: exercise exr:lrs-five-points {level=2 compute=true}
Let $X = \{a_1, a_2, a_3, d, e\}$ with the smallest open sets $U_{a_i} = \{a_i, d, e\}$, $\{d\}$ and $\{e\}$. Let $\mathcal{F}$ be the sheaf of vector spaces over $\mathbb{F}_5$ with the value $\mathbb{F}_5$ on each of these five sets. The restriction maps from $a_i$ to $d$ are $1$, and those from $a_1$, $a_2$ and $a_3$ to $e$ are $1$, $2$ and $2$. Use @alg:lrs-sections to find the dimension of $\mathcal{F}(W)$ for every open set $W$. Explain the result by hand for any three factors $q_1, q_2, q_3 \in \mathbb{F}_5^\times$ in place of $1$, $2$ and $2$. For which factors is $\mathcal{F}$ isomorphic to a constant sheaf?
:::

::: exercise exr:lrs-lean-field {level=2 lean=true}
Show that each ring homomorphism from a field to a local ring is local. What does this say about the morphisms of ringed spaces from a locally ringed space to the point $(\{\ast\}, K)$ with a field $K$? Then prove the first statement in Lean.

```lean
import Mathlib.RingTheory.LocalRing.RingHom.Basic

example {K R : Type*} [Field K] [CommRing R] [IsLocalRing R] (f : K →+* R) : IsLocalHom f := by
  sorry
```
:::

::: lean exr:lrs-lean-field
:::

## Talk about it

- Explain to a friend what the function $\varepsilon$ on the double point remembers of a curve.
- Discuss with your group: which sheaves are constant on each piece of a cover, but not constant? Look at the sections of a Möbius band.
- Teach the main idea in your own words: what is a value of a function on a locally ringed space, and why must a morphism respect the value $0$?
- Project: draw a finite space with six points that imitates a sphere, two points for each of the dimensions $0$, $1$ and $2$. Put a one-dimensional space at each point and a sign on each arrow. Which choices of signs give a sheaf, and which of these sheaves are constant? Use the program of @sec:lrs-computing.
