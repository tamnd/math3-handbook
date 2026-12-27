---
title: Other fibre functors
---

Now we know only the category $\operatorname{Rep}_K(G)$ with its tensor product, and we have to choose the spaces ourselves. Is there only one way?

::: definition def:tnfg-fibre-functor (Fibre functor)
A **fibre functor** on a [[tensor-category|tensor category]] $\mathcal{C}$ over $K$ is a $K$-linear exact strong monoidal functor $\omega' \colon \mathcal{C} \to \mathsf{Vect}_K$. If $\mathcal{C}$ is symmetric, then $\omega'$ is *symmetric* if it satisfies @eq:tnfg-symmetric. An isomorphism of fibre functors is a monoidal natural isomorphism.
:::

By @cor:rgpv-faithful a fibre functor is faithful and has values of finite dimension. The name comes from topology: a system of vector spaces over the points of a space has a fibre at each point.

## Over an algebraically closed field

By @prop:tnfg-points a fibre functor $\omega'$ on $\operatorname{Rep}_K(G)$ is isomorphic to $\omega$ exactly if the algebra $\omega'(K^G)$ has a homomorphism to $K$.

::: theorem thm:tnfg-unique (Uniqueness of the symmetric fibre functor)
Let $K$ be an algebraically closed field of any characteristic and $G$ a finite group. Each symmetric fibre functor on $\operatorname{Rep}_K(G)$ is isomorphic to the forgetful functor.
:::

::: proof
Let $\omega'$ be a symmetric fibre functor and $B = \omega'(K^G)$. This algebra has finite dimension, and $B \neq 0$ by @cor:rgpv-faithful. The product $m$ of $K^G$ is commutative, so $m \circ \sigma = m$ for the flip $\sigma$. By @eq:tnfg-symmetric we get $\omega'(m) \circ \varphi \circ \tau = \omega'(m) \circ \omega'(\sigma) \circ \varphi = \omega'(m) \circ \varphi$, so $B$ is commutative. Let $J$ be a maximal ideal of $B$. Then $B / J$ is a finite extension field of $K$, so it is $K$. The map $B \to B/J = K$ is a homomorphism of algebras, and @prop:tnfg-points gives the isomorphism $\omega' \cong \omega$.
:::

So over such a field the category $\operatorname{Rep}_K(G)$, with its $K$-linear structure, its tensor product and its symmetry, determines the group $G$ up to isomorphism (@exr:tnfg-determines). For $D_4$ and $Q_8$ compare @cor:rphf-d4-q8. The symmetry is needed: there are groups that are not isomorphic and have equivalent monoidal categories of representations over $\mathbb{C}$ [@etingofgelaki2001]. And @exr:tnfg-quaternions has a fibre functor that is not symmetric, and not isomorphic to $\omega$ over any field of characteristic different from 2.

## Over the rational numbers

Now let $K$ be any field of characteristic different from 2. As in @sec:tnfg-opening write $V = V_+ \oplus V_-$ for a representation of $\mathbb{Z}/2$, and let $L$ be the line with $g = -1$. For $d \in K^\times$ let $\omega_d$ be the forgetful functor with $\varphi_0 = 1$ and
$$ \varphi(v \otimes w) = \begin{cases} d \, v \otimes w & \text{if } v \in V_- \text{ and } w \in W_- , \\ v \otimes w & \text{if } v \in V_+ \text{ or } w \in W_+ . \end{cases} $$ {#eq:tnfg-twisted}
We call $\omega_d$ a *twisted fibre functor*. For $d = 1$ it is $\omega$.

::: proposition prop:tnfg-twisted (Twisted fibre functors for the group of order 2)
Let $K$ be a field of characteristic different from 2.

1. For each $d \in K^\times$ the functor $\omega_d$ is a symmetric fibre functor on $\operatorname{Rep}_K(\mathbb{Z}/2)$.
2. $\omega_d \cong \omega_{d'}$ exactly if $d = c^2 d'$ for some $c \in K^\times$.
3. $\omega_d(K^{\mathbb{Z}/2}) \cong K[y]/(y^2 - d)$ as an algebra.
:::

::: proof
*Part 1.* The factor in @eq:tnfg-twisted is $1$ or $d$. On $v \otimes w \otimes w'$ both sides of @eq:mnct-lax-assoc give $d$ if at least two of the three vectors are in the minus parts, and $1$ if at most one is. For the unit the factor is $1$. The rule is symmetric in $v$ and $w$. So $\omega_d$ is a symmetric fibre functor.

*Part 2.* Let $\mu \colon L \otimes L \to K$ be the isomorphism with $1 \otimes 1 \mapsto 1$. Let $\eta \colon \omega_d \Rightarrow \omega_{d'}$ be a monoidal isomorphism and $\eta_L = c$. By naturality for $\mu$ and $\eta_K = 1$ we have $\eta_{L \otimes L} = 1$. So @eq:mnct-transformation on $L \otimes L$ says $d = d' c^2$. Conversely let $d = c^2 d'$. Then $\eta_V = 1$ on $V_+$ and $\eta_V = c$ on $V_-$ is a monoidal isomorphism.

*Part 3.* The functions $1$ and $y$ with $y(0) = 1$ and $y(1) = -1$ are a basis of $K^{\mathbb{Z}/2}$, and $y$ is in the minus part. In $K^{\mathbb{Z}/2}$ we have $y^2 = 1$, so in $\omega_d(K^{\mathbb{Z}/2})$ we have $y^2 = d$.
:::

There are no other fibre functors on $\operatorname{Rep}_K(\mathbb{Z}/2)$ up to isomorphism (@exr:tnfg-all-fibre).

::: example ex:tnfg-sqrt-two (The case $d = 2$ over the rational numbers)
Let $K = \mathbb{Q}$. The algebra $\omega_2(\mathbb{Q}^{\mathbb{Z}/2})$ is $\mathbb{Q}[y]/(y^2 - 2) = \mathbb{Q}(\sqrt{2})$. This field has no homomorphism to $\mathbb{Q}$, so $\omega_2 \not\cong \omega$ (@fig:tnfg-twist). Over $\mathbb{R}$ we can take $c = \sqrt{2}$, and the two functors become isomorphic. The classes of $\mathbb{Q}^\times$ modulo squares are given by the squarefree integers $\pm 1, \pm 2, \pm 3, \pm 5, \dots$, so over $\mathbb{Q}$ there are infinitely many fibre functors.
:::

::: figure fig:tnfg-twist {fig=f14-tnfg-twist width=0.95}
Two fibre functors for $\mathbb{Z}/2$ over $\mathbb{Q}$. Left: for $\omega$ the algebra of functions has $y^2 = 1$, with two rational points. Right: for $\omega_2$ it has $y^2 = 2$, and the points $\pm \sqrt{2}$ are not rational.
:::

::: check chk:tnfg-fibre-functors
1. For which $d \in \mathbb{R}^\times$ is $\omega_d \cong \omega$ over $\mathbb{R}$? How many fibre functors does $\operatorname{Rep}_{\mathbb{R}}(\mathbb{Z}/2)$ have up to isomorphism?
2. Where does the proof of @thm:tnfg-unique use that $\omega'$ is symmetric?
:::
