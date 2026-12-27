---
title: Trace and dimension
---

The trace of a matrix is $\sum_i e^i(f(e_i))$. Read from the right, this is: make $\sum_i e_i \otimes e^i$, apply $f$ to the first factor, and contract. The strand of $V$ becomes a closed loop with the box $f$ on it. But after $f$ the object $V$ stands on the left of $V^*$, and $\operatorname{ev}$ wants it on the right. How can the loop close if there is no swap?

## Closing the loop

The dual of $X^*$ has the evaluation $\operatorname{ev}_{X^*} \colon X^{**} \otimes X^* \to I$. So we need a way from $X$ to $X^{**}$. In a category in which each object has a left dual, $X \mapsto X^{**}$ is a functor with $f \mapsto f^{**}$. By part 3 of @prop:rgpv-mates, used twice, $X^{**} \otimes Y^{**}$ is a left dual of $(X \otimes Y)^*$, and we identify it with $(X \otimes Y)^{**}$.

::: definition def:rgpv-pivotal (Pivotal category)
Let $\mathcal{C}$ be a monoidal category in which each object has a left dual. A *pivotal structure* on $\mathcal{C}$ is a natural isomorphism with the components $a_X \colon X \to X^{**}$ and
$$ a_{X \otimes Y} = a_X \otimes a_Y $$ {#eq:rgpv-pivotal}
for all objects $X$ and $Y$. A **pivotal category** is such a category together with a pivotal structure. We write
$$ \widetilde{\operatorname{ev}}_X = \operatorname{ev}_{X^*} \circ (a_X \otimes 1_{X^*}) \colon X \otimes X^* \to I , \qquad \widetilde{\operatorname{coev}}_X = (1_{X^*} \otimes a_X^{-1}) \circ \operatorname{coev}_{X^*} \colon I \to X^* \otimes X . $$ {#eq:rgpv-other-turns}
:::

These two are the turns in the other direction. They make $X^*$ a right dual of $X$, since $X \cong X^{**}$ is a left dual of $X^*$. So a pivotal category is rigid.

::: definition def:rgpv-trace (Trace and dimension)
Let $f \colon X \to X$ be a morphism of a pivotal category. The right and the left **categorical trace** of $f$ are the scalars
$$ \operatorname{tr}_r(f) = \widetilde{\operatorname{ev}}_X \circ (f \otimes 1_{X^*}) \circ \operatorname{coev}_X , \qquad \operatorname{tr}_l(f) = \operatorname{ev}_X \circ (1_{X^*} \otimes f) \circ \widetilde{\operatorname{coev}}_X $$ {#eq:rgpv-trace}
in $\operatorname{End}(I)$. The right and the left **categorical dimension** of $X$ are $\dim_r X = \operatorname{tr}_r(1_X)$ and $\dim_l X = \operatorname{tr}_l(1_X)$.
:::

The index names the side of $f$ on which the strand returns (@fig:rgpv-traces). Other books use other names for the two sides.

::: figure fig:rgpv-traces {fig=f14-rgpv-traces width=0.8}
The two traces of $f$. Left: the right trace, where the strand goes down through $f$ and returns on the right as $X^*$. Right: the left trace, where it returns on the left. The marked turns are $\widetilde{\operatorname{ev}}_X$ and $\widetilde{\operatorname{coev}}_X$, and they contain the pivotal structure.
:::

On a plane no move brings the returning strand from the right side of $f$ to the left side. On a sphere the loop can pass over the back.

::: definition def:rgpv-spherical (Spherical category)
A **spherical category** is a pivotal category with $\operatorname{tr}_l(f) = \operatorname{tr}_r(f)$ for each endomorphism $f$ of each object. Then we write $\operatorname{tr} f$ and $\dim X$.
:::

## The symmetric case

::: theorem thm:rgpv-symmetric-pivotal (Symmetric categories are spherical)
Let $\mathcal{C}$ be a compact closed category. For each object $X$ there is exactly one morphism $a_X \colon X \to X^{**}$ with
$$ \operatorname{ev}_{X^*} \circ (a_X \otimes 1_{X^*}) = \operatorname{ev}_X \circ \sigma_{X, X^*} . $$ {#eq:rgpv-canonical}
These morphisms are a pivotal structure, and with it $\mathcal{C}$ is a spherical category. The trace is
$$ \operatorname{tr} f = \operatorname{ev}_X \circ \sigma_{X, X^*} \circ (f \otimes 1_{X^*}) \circ \operatorname{coev}_X . $$ {#eq:rgpv-symmetric-trace}
:::

::: proof
The plan: we get $a_X$ from the uniqueness of duals. Then we test naturality and @eq:rgpv-pivotal after the composite with an evaluation, where they become statements about the symmetry.

*Existence.* By @prop:rgpv-braided-duals $X$ is a left dual of $X^*$, with $\operatorname{ev}_X \circ \sigma_{X, X^*}$ and $\sigma_{X, X^*} \circ \operatorname{coev}_X$. So is $X^{**}$. By @prop:rgpv-dual-unique there is exactly one $a_X$ with @eq:rgpv-canonical. It is an isomorphism, and
$$ \widetilde{\operatorname{ev}}_X = \operatorname{ev}_X \circ \sigma_{X, X^*} , \qquad \widetilde{\operatorname{coev}}_X = \sigma_{X, X^*} \circ \operatorname{coev}_X . $$ {#eq:rgpv-symmetric-turns}

*Naturality.* Let $f \colon X \to Y$. By @eq:rgpv-slide for $f^*$, then by @eq:rgpv-canonical for $X$ and the naturality of $\sigma$,
$$ \begin{aligned} \operatorname{ev}_{Y^*} \circ (f^{**} a_X \otimes 1_{Y^*}) &= \operatorname{ev}_{X^*} \circ (a_X \otimes f^*) = \operatorname{ev}_X \circ \sigma_{X, X^*} \circ (1_X \otimes f^*) \\ &= \operatorname{ev}_X \circ (f^* \otimes 1_X) \circ \sigma_{X, Y^*} = \operatorname{ev}_Y \circ (1_{Y^*} \otimes f) \circ \sigma_{X, Y^*} \\ &= \operatorname{ev}_Y \circ \sigma_{Y, Y^*} \circ (f \otimes 1_{Y^*}) = \operatorname{ev}_{Y^*} \circ (a_Y f \otimes 1_{Y^*}) . \end{aligned} $$
By @thm:rgpv-dual-adjunction $k \mapsto \operatorname{ev}_{Y^*} \circ (k \otimes 1_{Y^*})$ is injective. So $f^{**} a_X = a_Y f$.

*Tensor products.* By @eq:rgpv-dual-tensor for $Y^* \otimes X^*$ the evaluation of $X^{**} \otimes Y^{**}$ is $\operatorname{ev}_{X^*} \circ (1 \otimes \operatorname{ev}_{Y^*} \otimes 1)$. After $a_X \otimes a_Y$ on the first two factors it is
$$ (\operatorname{ev}_X \sigma_{X, X^*}) \circ (1_X \otimes \operatorname{ev}_Y \sigma_{Y, Y^*} \otimes 1_{X^*}) \colon X \otimes Y \otimes Y^* \otimes X^* \to I . $$
After $a_{X \otimes Y}$ it is $\operatorname{ev}_Y \circ (1 \otimes \operatorname{ev}_X \otimes 1) \circ \sigma_{X \otimes Y, Y^* \otimes X^*}$ by @eq:rgpv-canonical. By naturality we can do all symmetries first. Then both morphisms are a permutation of the four factors into the order $X^* \, X \, Y^* \, Y$, followed by $\operatorname{ev}_X \otimes \operatorname{ev}_Y$. The permutation is the same, so they are equal by @cor:brcr-symmetric-coherence. As before, $a_{X \otimes Y} = a_X \otimes a_Y$.

*Spherical.* The formula @eq:rgpv-symmetric-trace is the definition of $\operatorname{tr}_r(f)$ with @eq:rgpv-symmetric-turns. By naturality of $\sigma$ it is equal to $\operatorname{ev}_X \circ (1_{X^*} \otimes f) \circ \sigma_{X, X^*} \circ \operatorname{coev}_X = \operatorname{tr}_l(f)$.
:::

::: example ex:rgpv-super-trace (Spaces and super spaces)
For a finite-dimensional space with the swap, @eq:rgpv-symmetric-trace is $\sum_i e^i(f(e_i))$, the usual trace $\operatorname{Tr}(f)$ of @prop:tp-trace-contraction.

Let $V = V_0 \oplus V_1$ be a super vector space with $\dim V_0 = p$ and $\dim V_1 = q$. A morphism $f \colon V \to V$ keeps degrees, so it has an even part $f_0$ and an odd part $f_1$. The functional $e^i$ has the degree of $e_i$, and $\sigma(e_i \otimes e^i) = (-1)^{\lvert e_i \rvert} \, e^i \otimes e_i$. So
$$ \operatorname{tr} f = \operatorname{Tr}(f_0) - \operatorname{Tr}(f_1) , \qquad \dim V = p - q . $$ {#eq:rgpv-super}
For $p = q = 1$, $f_0 = 5$ and $f_1 = 3$ we get $\operatorname{tr} f = 2$ and $\dim V = 0$, although $V \neq 0$.
:::

The dimension is a scalar. It does not count vectors. In characteristic $3$ the space $K^3$ has the dimension $0$ too.

## Rules for traces

::: proposition prop:rgpv-trace-rules (Rules for traces)
Let $\mathcal{C}$ be a pivotal category.

1. For $f \colon X \to Y$ and $g \colon Y \to X$ we have $\operatorname{tr}_r(g f) = \operatorname{tr}_r(f g)$ and $\operatorname{tr}_l(g f) = \operatorname{tr}_l(f g)$.
2. Let $\mathcal{C}$ also be a linear monoidal category over $K$ with $\operatorname{End}(I) = K$, or let $\mathcal{C}$ be spherical. For $f \colon X \to X$ and $g \colon Y \to Y$ we have $\operatorname{tr}_r(f \otimes g) = \operatorname{tr}_r(f) \operatorname{tr}_r(g)$ and $\operatorname{tr}_l(f \otimes g) = \operatorname{tr}_l(f) \operatorname{tr}_l(g)$. So $\dim(X \otimes Y) = \dim X \cdot \dim Y$ in the spherical case.
:::

::: proof
*Part 1.* We slide $g$ and $f$ once round the loop. By @eq:rgpv-slide $(f \otimes 1_{X^*}) \circ \operatorname{coev}_X = (1_Y \otimes f^*) \circ \operatorname{coev}_Y$. By the naturality of $a$ and @eq:rgpv-slide for $g^*$,
$$ \widetilde{\operatorname{ev}}_X \circ (g \otimes 1_{X^*}) = \operatorname{ev}_{X^*} \circ (g^{**} a_Y \otimes 1_{X^*}) = \operatorname{ev}_{Y^*} \circ (a_Y \otimes g^*) = \widetilde{\operatorname{ev}}_Y \circ (1_Y \otimes g^*) . $$ {#eq:rgpv-slide-back}
Since $g^* f^* = (f g)^*$, we get
$$ \operatorname{tr}_r(g f) = \widetilde{\operatorname{ev}}_Y \circ (1_Y \otimes g^* f^*) \circ \operatorname{coev}_Y = \widetilde{\operatorname{ev}}_Y \circ (f g \otimes 1_{Y^*}) \circ \operatorname{coev}_Y = \operatorname{tr}_r(f g) , $$
where the second step is @eq:rgpv-slide for $f g$. For the left trace the same argument uses $\operatorname{ev}_X \circ (1_{X^*} \otimes g) = \operatorname{ev}_Y \circ (g^* \otimes 1_Y)$ and $(1_{X^*} \otimes f) \circ \widetilde{\operatorname{coev}}_X = (f^* \otimes 1_Y) \circ \widetilde{\operatorname{coev}}_Y$, which follows from the naturality of $a$.

*Part 2.* By @eq:rgpv-dual-tensor and @eq:rgpv-pivotal the turns of $X \otimes Y$ are nested, with $X$ outside:
$$ \operatorname{coev}_{X \otimes Y} = (1_X \otimes \operatorname{coev}_Y \otimes 1_{X^*}) \circ \operatorname{coev}_X , \qquad \widetilde{\operatorname{ev}}_{X \otimes Y} = \widetilde{\operatorname{ev}}_X \circ (1_X \otimes \widetilde{\operatorname{ev}}_Y \otimes 1_{X^*}) . $$
So the loop of $g$ lies inside the loop of $f$ (@fig:rgpv-trace-tensor). With the scalar $s = \operatorname{tr}_r(g)$ this is
$$ \operatorname{tr}_r(f \otimes g) = \widetilde{\operatorname{ev}}_X \circ (f \otimes s \otimes 1_{X^*}) \circ \operatorname{coev}_X = \operatorname{tr}_r(f \otimes s) , $$
where $f \otimes s$ is a morphism $X \to X$. If $\mathcal{C}$ is linear and $s = c \cdot 1_I$ with $c \in K$, then $f \otimes s = c f$, and the result is $c \operatorname{tr}_r(f)$. If $\mathcal{C}$ is spherical, then $\operatorname{tr}_r(f \otimes s) = \operatorname{tr}_l(f \otimes s)$. In the left trace $s$ stands on the right of the whole loop, so this is $\operatorname{tr}_l(f) \, s = \operatorname{tr}_r(f) \, s$. For $\operatorname{tr}_l(f \otimes g)$ the loop of $f$ is the inner one, and the mirror image of the argument applies.
:::

::: figure fig:rgpv-trace-tensor {fig=f14-rgpv-trace-tensor width=0.95}
The trace of $f \otimes g$. Left: the two boxes on two nested loops. Middle: the inner loop shrinks to the scalar $\operatorname{tr}(g)$, which stands between the strands $X$ and $X^*$. Right: the scalar stands beside the loop of $f$. This step needs more than a pivotal structure.
:::

By @pit:strd-scalar a scalar does not pass a strand in general, so a pivotal structure does not suffice for the last step.

## Characters as dimensions

::: proposition prop:rgpv-pivotal-graded (Pivotal structures on graded spaces)
Let $G$ be a group and let $\mathcal{C}$ be the category of the finite-dimensional objects of $\mathsf{Vect}_K(G)$. The pivotal structures on $\mathcal{C}$ correspond to the homomorphisms $d \colon G \to K^\times$. For $d$ and an endomorphism $f$ of $V$, with the restriction $f_g$ to $V_g$,
$$ \operatorname{tr}_r(f) = \sum_{g \in G} d(g) \operatorname{Tr}(f_g) , \qquad \operatorname{tr}_l(f) = \sum_{g \in G} d(g)^{-1} \operatorname{Tr}(f_g) . $$ {#eq:rgpv-graded-trace}
So the line of degree $g$ has the dimensions $d(g)$ and $d(g)^{-1}$, and the category is spherical exactly if $d(g)^2 = 1$ for all $g \in G$.
:::

::: proof
The dual $V^*$ is the dual space, where a functional that is $0$ outside $V_g$ has the degree $g^{-1}$. Let $\iota_V \colon V \to V^{**}$ be the evaluation map $\iota_V(v)(f) = f(v)$. It keeps degrees, it is natural, and $\iota_{V \otimes W} = \iota_V \otimes \iota_W$. So $\iota$ is a pivotal structure, and each other one has the form $a = \iota \circ \theta$ with a natural isomorphism $\theta \colon 1 \Rightarrow 1$ that satisfies $\theta_{V \otimes W} = \theta_V \otimes \theta_W$.

On the line $K_g$ the map $\theta$ is multiplication by some $d(g) \in K^\times$. Each $v \in V_g$ is the image of a morphism $K_g \to V$, so by naturality $\theta_V$ is multiplication by $d(g)$ on $V_g$. Then $\theta_{V \otimes W} = \theta_V \otimes \theta_W$ holds exactly if $d(gh) = d(g) d(h)$ for all $g, h \in G$. Conversely each homomorphism $d$ gives such a $\theta$.

Let $e_1, \dots, e_n$ be a basis of $V$ from elements of $V_{g_1}, \dots, V_{g_n}$. By @eq:rgpv-other-turns $\widetilde{\operatorname{ev}}(e_i \otimes e^j)$ is $d(g_i)$ for $i = j$ and $0$ otherwise, and $\widetilde{\operatorname{coev}}(1) = \sum_i d(g_i)^{-1} \, e^i \otimes e_i$. This gives @eq:rgpv-graded-trace. If $d(g)^2 = 1$ for all $g$, the two traces agree. If they agree, then the lines give $d(g) = d(g)^{-1}$.
:::

::: example ex:rgpv-not-spherical (A category that is not spherical)
Let $G = \mathbb{Z}/3$ and let $\zeta \neq 1$ be a cube root of unity in $K$. With $d(k) = \zeta^k$ the line of degree $1$ has $\dim_r = \zeta$ and $\dim_l = \zeta^2$. In $K = \mathbb{F}_7$ we can take $\zeta = 2$. Then the two dimensions are $2$ and $4$, and their product is $1$. With $d = 1$ the same monoidal category is spherical. So being spherical is a property of the pivotal structure.
:::

::: check chk:rgpv-trace
1. Compute $\dim_r V$ and $\dim_l V$ for $V = K_0 \oplus K_1 \oplus K_2$ in @ex:rgpv-not-spherical.
2. Which homomorphism $d$ on $\mathbb{Z}/2$ gives the dimension $p - q$ of a super vector space?
3. Let $X$ and $Y$ be objects of a pivotal category with $X \cong Y$. Why is $\dim_r X = \dim_r Y$?
:::
