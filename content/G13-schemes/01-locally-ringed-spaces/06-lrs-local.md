---
title: Locally ringed spaces
---

## Values need one maximal ideal

The stalk of a general ringed space can have several maximal ideals or none. We ask for exactly one, as in a space with functions.

Recall from A6 that a commutative ring $A$ is a [[local-ring|local ring]] when $A \ne 0$ and the sum of two non-units is a non-unit (@def:flen-local-ring). Then the non-units form an ideal $\mathfrak{m}_A$, and this is the only maximal ideal (@prop:flen-local-ideal). Conversely, a ring with exactly one maximal ideal $\mathfrak{m}$ is local, since each non-unit lies in a maximal ideal (@cor:rquo-nonunit-maximal) and so in $\mathfrak{m}$.

::: definition def:lrs-local-hom (Local homomorphism)
Let $A$ and $B$ be local rings with the maximal ideals $\mathfrak{m}_A$ and $\mathfrak{m}_B$. A ring homomorphism $\varphi : A \to B$ is a **local homomorphism of local rings** if $\varphi(\mathfrak{m}_A) \subseteq \mathfrak{m}_B$.
:::

::: lean def:lrs-local-hom
:::

::: lemma lem:lrs-local-hom (Three forms of the condition)
For a homomorphism $\varphi : A \to B$ of local rings the following are equivalent.

1. $\varphi$ is local.
2. $\varphi^{-1}(\mathfrak{m}_B) = \mathfrak{m}_A$.
3. If $\varphi(a)$ is a unit of $B$, then $a$ is a unit of $A$.

In this case $\varphi$ induces a homomorphism of fields $A/\mathfrak{m}_A \to B/\mathfrak{m}_B$.
:::

::: proof
Units go to units under every ring homomorphism, so $\varphi^{-1}(\mathfrak{m}_B)$ contains no unit, and $\varphi^{-1}(\mathfrak{m}_B) \subseteq \mathfrak{m}_A$. Condition 1 is the other inclusion, so conditions 1 and 2 are equivalent. This inclusion says that a non-unit $a$ has a non-unit $\varphi(a)$, which is condition 3. The last claim follows from $\varphi(\mathfrak{m}_A) \subseteq \mathfrak{m}_B$.
:::

::: lean lem:lrs-local-hom
:::

The inclusion $\mathbb{Z}_{(p)} \to \mathbb{Q}$ is not local, since $p$ becomes a unit. The reduction $\mathbb{Z}_{(p)} \to \mathbb{F}_p$ is local.

::: definition def:lrs-locally-ringed (Locally ringed space)
A **locally ringed space** is a ringed space $(X, \mathcal{O}_X)$ such that the stalk $\mathcal{O}_{X,x}$ is a local ring for each $x \in X$. We write $\mathfrak{m}_x$ for its maximal ideal and $\kappa(x) = \mathcal{O}_{X,x}/\mathfrak{m}_x$ for its residue field. For a function $h \in \mathcal{O}_X(U)$ and $x \in U$, the *value* $h(x) \in \kappa(x)$ is the class of the germ $h_x$.

A *morphism of locally ringed spaces* is a morphism $(f, f^\flat) : X \to Y$ of ringed spaces such that $f^\flat_x : \mathcal{O}_{Y,f(x)} \to \mathcal{O}_{X,x}$ is a local homomorphism for each $x \in X$.
:::

::: lean def:lrs-locally-ringed
:::

No stalk of a locally ringed space is the zero ring. So $1 \ne 0$ in $\mathcal{O}_X(U)$ for each nonempty open set $U$. The ring $\mathcal{O}_X(\varnothing)$ is zero, but the empty set has no stalks. So the empty space is a locally ringed space too.

A composite of local homomorphisms is local (@exr:lrs-local-compose), so locally ringed spaces form a category. An isomorphism of ringed spaces between two of them is a morphism in this category, since an isomorphism of local rings is local.

## The meaning of the condition

::: proposition prop:lrs-vanish (Zeros pull back to zeros) {lean="none: the proof is long and is left to a later pass"}
Let $f : X \to Y$ be a morphism of ringed spaces, and let $X$ and $Y$ be locally ringed spaces. The following are equivalent.

1. $f$ is a morphism of locally ringed spaces.
2. For each open $V \subseteq Y$, each $h \in \mathcal{O}_Y(V)$ and each $x \in f^{-1}(V)$ with $h(f(x)) = 0$, the function $f^\flat(h)$ has the value $0$ at $x$.

In this case there is a homomorphism of fields $\kappa(f(x)) \to \kappa(x)$ that sends $h(f(x))$ to $f^\flat(h)(x)$ for all $h$. So $h(f(x)) = 0$ exactly when $f^\flat(h)(x) = 0$.
:::

::: proof
The value of $h$ at $f(x)$ is $0$ exactly when the germ $h_{f(x)}$ is in $\mathfrak{m}_{f(x)}$. The germ of $f^\flat(h)$ at $x$ is $f^\flat_x(h_{f(x)})$ by @eq:lrs-stalk-ring. Each element of $\mathcal{O}_{Y,f(x)}$ is a germ $h_{f(x)}$. So condition 2 says that $f^\flat_x$ sends $\mathfrak{m}_{f(x)}$ into $\mathfrak{m}_x$ for all $x$, and this is condition 1. The homomorphism of fields is that of @lem:lrs-local-hom, and it is injective.
:::

## Three examples

::: example ex:lrs-continuous (Continuous functions)
Let $h$ be a continuous real function near a point $x$ of a topological space $X$. If $h(x) \ne 0$, then $h$ has no zero on an open set around $x$, and $1/h$ is continuous there. So $h_x$ is a unit. If $h(x) = 0$, then $h_x$ is not a unit. So the non-units are the kernel of the ring homomorphism $\mathcal{C}_{X,x} \to \mathbb{R}$, $h_x \mapsto h(x)$. Hence $\mathcal{C}_{X,x}$ is a local ring, $\mathfrak{m}_x$ is this kernel, and $\kappa(x) = \mathbb{R}$.

So $(X, \mathcal{C}_X)$ is a locally ringed space, and the abstract value $h(x) \in \kappa(x)$ is the usual one. For a continuous $f : X \to Y$ the morphism with $f^\flat(h) = h \circ f$ satisfies condition 2 of @prop:lrs-vanish. In the same way a space with functions of G7 is a locally ringed space with $\kappa(x) = k$, by the remarks before @prop:lrs-functions.
:::

::: example ex:lrs-not-local (A morphism that is not local)
Let $R$ be a discrete valuation ring with field of fractions $K$, and let $X = \{s, \eta\}$ be the space of @ex:lrs-two-point with the inclusion $R \to K$. The stalks $R$ and $K$ are local rings, so $X$ is a locally ringed space, with $\kappa(s) = R/\mathfrak{m}_R$ and $\kappa(\eta) = K$. Let $T = (\{\ast\}, K)$. By @ex:lrs-map-from-point a morphism of ringed spaces $T \to X$ is a point of $X$ with a homomorphism from its stalk to $K$. We compare two of them (@fig:lrs-local).

1. *To the open point.* Send $\ast$ to $\eta$, with the identity $K \to K$. This homomorphism is local. A function on $X$ is an element $a \in R$, and it pulls back to $a \in K$.
2. *To the closed point.* Send $\ast$ to $s$, with the inclusion $R \to K$. This is a morphism of ringed spaces. But a generator $\pi$ of $\mathfrak{m}_R$ is a unit in $K$, so the inclusion is not local. The function $\pi$ has the value $0$ at $s$, and its pullback has the value $\pi \ne 0$.

On global functions both morphisms give the same homomorphism $R \to K$. The condition on the stalks excludes the second one, and Chapter 2 needs this.
:::

::: figure fig:lrs-local {fig=g13-lrs-local width=0.95}
Two morphisms of ringed spaces from a point with the field $K$. Left: the point goes to $\eta$, with the identity of $K$. Right: the point goes to $s$, and the inclusion of $R$ in $K$ sends the non-unit $\pi$ to a unit. Only the left one is a morphism of locally ringed spaces. A hollow circle is an open point.
:::

::: example ex:lrs-tangent (A map from the double point is a tangent direction)
Let $P = (\{\ast\}, k[\varepsilon])$. An element $a + b\varepsilon$ with $a \ne 0$ has the inverse $a^{-1} - a^{-2}b\varepsilon$, and the elements $b\varepsilon$ have the square $0$. So $k[\varepsilon]$ is a local ring with the maximal ideal $(\varepsilon)$ and the residue field $k$, and $P$ is a locally ringed space.

Let $k$ be algebraically closed, and let $Y$ be the affine line $\mathbb{A}^1$ of G7 with its regular functions. Its stalk at $a$ is the ring of the fractions $g/h$ of polynomials in $t$ with $h(a) \ne 0$. We look for the $k$-linear morphisms $P \to Y$ of locally ringed spaces. Let $\ast \mapsto a$. The function $t - a$ vanishes at $a$, so by @prop:lrs-vanish its pullback has the value $0$. Hence $t \mapsto a + b\varepsilon$ for some $b \in k$, and as in @eq:lrs-derivative a polynomial $g$ goes to
$$ g(a + b\varepsilon) = g(a) + b \, g'(a) \, \varepsilon . $$
For each $b$ this extends to the stalk in exactly one way, since each $h$ with $h(a) \ne 0$ goes to a unit. So the $k$-linear morphisms $P \to \mathbb{A}^1$ are the pairs $(a, b)$ of a point and a tangent vector at it.
:::

::: check chk:lrs-local
1. Which of these ringed spaces with one point are locally ringed: the rings $\mathbb{Z}$, $\mathbb{Z}/8$, $\mathbb{Z}/6$, $k[\varepsilon]$, the zero ring?
2. Is the inclusion $k \to k[\varepsilon]$ local? Is the homomorphism $k[\varepsilon] \to k$ local?
3. In @ex:lrs-not-local let $\ast \mapsto s$, and let the homomorphism $R \to R/\mathfrak{m}_R$ replace the inclusion, with the field $R/\mathfrak{m}_R$ on the point. Is this a morphism of locally ringed spaces?
:::
