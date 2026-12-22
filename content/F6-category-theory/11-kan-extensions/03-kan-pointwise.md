---
title: The pointwise formula
---

This section computes Kan extensions as colimits over comma categories, and finds the $G$-sets of @sec:kan-induced again.

## Comma categories over an object

Let $K \colon \mathcal{C} \to \mathcal{D}$ be a functor, and let $d$ be an object of $\mathcal{D}$. The comma category $(K \downarrow d)$ has as objects the pairs $(c, a)$ of an object $c$ of $\mathcal{C}$ and a morphism $a \colon K(c) \to d$. A morphism $(c, a) \to (c', a')$ is a morphism $h \colon c \to c'$ of $\mathcal{C}$ with $a' \circ K(h) = a$. The comma category $(d \downarrow K)$ is the category $(X \downarrow G)$ of @def:aft-comma for $X = d$ and $G = K$: its objects are the pairs $(c, a)$ with $a \colon d \to K(c)$.

The projection $P_d \colon (K \downarrow d) \to \mathcal{C}$ sends $(c, a)$ to $c$. A morphism $g \colon d \to d'$ gives the functor $(c, a) \mapsto (c, g \circ a)$ from $(K \downarrow d)$ to $(K \downarrow d')$, which commutes with the projections. The idea of the formula is that $(\operatorname{Lan}_K F)(d)$ must receive a map from $F(c)$ for each way $a$ to reach $d$ from the image of $K$, and nothing more.

## The formula

::: definition def:kan-pointwise (Pointwise Kan extension)
Let $(L, \eta)$ be a left Kan extension of $F \colon \mathcal{C} \to \mathcal{E}$ along $K$. For each object $d$ of $\mathcal{D}$, the morphisms
$$ \lambda_{(c, a)} = L(a) \circ \eta_c \colon F(c) \to L(d) , \qquad (c, a) \in (K \downarrow d) , $$
form a cocone over $F \circ P_d$. The extension is a **pointwise Kan extension** when this cocone is a colimit for each $d$. Dually, a right Kan extension $(R, \varepsilon)$ is pointwise when the morphisms $\varepsilon_c \circ R(a) \colon R(d) \to F(c)$, for $(c, a)$ in $(d \downarrow K)$, form a limit for each $d$.
:::

::: lean def:kan-pointwise
:::

The morphisms form a cocone: for $h \colon (c, a) \to (c', a')$, the naturality of $\eta$ gives $L(a') \circ \eta_{c'} \circ F(h) = L(a') \circ L(K(h)) \circ \eta_c = L(a) \circ \eta_c$. So a pointwise Kan extension satisfies
$$ (\operatorname{Lan}_K F)(d) = \operatorname{colim}_{(c, a) \in (K \downarrow d)} F(c) , \qquad (\operatorname{Ran}_K F)(d) = \lim_{(c, a) \in (d \downarrow K)} F(c) . $$ {#eq:kan-pointwise}

::: theorem thm:kan-pointwise (The pointwise formula)
Let $K \colon \mathcal{C} \to \mathcal{D}$ and $F \colon \mathcal{C} \to \mathcal{E}$ be functors, with $\mathcal{C}$ small and $\mathcal{D}$ locally small. For each object $d$ of $\mathcal{D}$, let $(L(d), \lambda^d)$ be a colimit of $F \circ P_d$. Then there is exactly one functor $L$ with these values such that $L(g) \circ \lambda^d_{(c, a)} = \lambda^{d'}_{(c, g \circ a)}$ for each $g \colon d \to d'$. With $\eta_c = \lambda^{K(c)}_{(c, 1_{K(c)})}$, the pair $(L, \eta)$ is a pointwise left Kan extension of $F$ along $K$. Dually, limits over the categories $(d \downarrow K)$ give a pointwise right Kan extension.
:::

::: proof
For $g \colon d \to d'$, the morphisms $\lambda^{d'}_{(c, g \circ a)}$ form a cocone over $F \circ P_d$, so exactly one $L(g)$ has the stated property. The uniqueness of factorizations through a colimit gives $L(g' \circ g) = L(g') \circ L(g)$ and $L(1_d) = 1_{L(d)}$. For $f \colon c \to c'$ in $\mathcal{C}$, the morphism $f$ goes from $(c, K(f))$ to $(c', 1_{K(c')})$ in $(K \downarrow K(c'))$. So $L(K(f)) \circ \eta_c = \lambda^{K(c')}_{(c, K(f))} = \eta_{c'} \circ F(f)$, and $\eta$ is natural. Also $L(a) \circ \eta_c = \lambda^d_{(c, a)}$, so the cocone of @def:kan-pointwise is the colimit $\lambda^d$.

Let $S \colon \mathcal{D} \to \mathcal{E}$ be a functor, and let $\alpha \colon F \Rightarrow S \circ K$. For $h \colon (c, a) \to (c', a')$ we have $S(a') \circ \alpha_{c'} \circ F(h) = S(a') \circ S(K(h)) \circ \alpha_c = S(a) \circ \alpha_c$. So the morphisms $S(a) \circ \alpha_c$ form a cocone over $F \circ P_d$, and they factor as $\beta_d \circ \lambda^d_{(c, a)}$ for exactly one $\beta_d \colon L(d) \to S(d)$. For $g \colon d \to d'$, the morphisms $S(g) \circ \beta_d$ and $\beta_{d'} \circ L(g)$ agree on each $\lambda^d_{(c, a)}$, since both give $S(g \circ a) \circ \alpha_c$. So they are equal, and $\beta$ is natural. At $(c, 1_{K(c)})$ we get $\beta_{K(c)} \circ \eta_c = \alpha_c$, which is @eq:kan-left.

Let $\beta'$ be another transformation with $\beta' K \circ \eta = \alpha$. Then $\beta'_d \circ \lambda^d_{(c, a)} = \beta'_d \circ L(a) \circ \eta_c = S(a) \circ \beta'_{K(c)} \circ \eta_c = S(a) \circ \alpha_c$. So $\beta' = \beta$ by the uniqueness of the factorization. The proof for right Kan extensions is the dual proof.
:::

::: lean thm:kan-pointwise
:::

The categories $(K \downarrow d)$ are small, since $\mathcal{C}$ is small and $\mathcal{D}$ is locally small. So when $\mathcal{E}$ is cocomplete (@def:lim-complete), each functor $F$ has a pointwise left Kan extension along $K$. Two left Kan extensions of $F$ are isomorphic by an isomorphism that respects the units, so in this case every left Kan extension of $F$ along $K$ is pointwise. In $\mathsf{Set}$, @prop:lim-set computes the colimit: $(\operatorname{Lan}_K F)(d)$ is the set of the pairs $((c, a), x)$ with $x \in F(c)$, up to the equivalence relation generated by $((c, a), x) \sim ((c', a'), F(h)(x))$ for $h \colon (c, a) \to (c', a')$.

When $K$ is fully faithful (@def:fnt-full-faithful), the object $(c, 1_{K(c)})$ is terminal in $(K \downarrow K(c))$, since each $a \colon K(c') \to K(c)$ is $K(h)$ for exactly one $h \colon c' \to c$. A colimit over a category with a terminal object $t$ is the value at $t$, with the coprojection $1$. So the unit $\eta_c$ of a pointwise left Kan extension along a fully faithful $K$ is an isomorphism, and $\operatorname{Lan}_K F$ is an extension of $F$ up to isomorphism.

## Instances

@fig:kan-comma computes the comma categories for a functor between two posets. In a poset there is at most one morphism $K(c) \to d$, so $(K \downarrow d)$ is the full subposet of the elements $c$ with $K(c) \le d$.

::: figure fig:kan-comma {fig=f6-kan-comma width=0.95}
The comma categories $(K \downarrow d)$ for a functor $K$ from the poset $x \le z \ge y$ to the chain $0 < 1 < 2$. Left: the functor $K$ with $K(x) = 0$, $K(y) = 1$ and $K(z) = 2$. Right: the comma categories $(K \downarrow 0)$, $(K \downarrow 1)$ and $(K \downarrow 2)$, with their objects in ink. They have $1$, $2$ and $3$ objects and $1$, $2$ and $5$ morphisms. The category $(K \downarrow 1)$ is discrete, and $(K \downarrow 2)$ has the terminal object $z$, so $(\operatorname{Lan}_K F)(1) = F(x) \sqcup F(y)$ and $(\operatorname{Lan}_K F)(2) = F(z)$ for each $F$. The program takes the $F$ with $F(x) = \{0\}$ and $F(y) = F(z) = \{0, 1\}$, where $F(x \le z)$ sends $0$ to $0$ and $F(y \le z)$ is the identity. It computes $\operatorname{Lan}_K F$ and $\operatorname{Ran}_K F$ and finds the sizes $1$, $3$, $2$ and $1$, $2$, $2$.
:::

Three more instances check the formula against earlier results.

1. *Colimits.* Along $! \colon \mathcal{C} \to \mathsf{1}$, the projection $(! \downarrow \ast) \to \mathcal{C}$ is an isomorphism, so @eq:kan-pointwise gives $\operatorname{colim} F$, as in @prop:kan-limits.
2. *The identity.* Along $1_{\mathcal{C}}$, the formula gives $F$ again (@exr:kan-comma-identity).
3. *Induced $G$-sets.* Along $i \colon \mathsf{B}H \to \mathsf{B}G$, the objects of $(i \downarrow \ast)$ are the elements $g \in G$, and a morphism $g' \to g$ is an $h \in H$ with $g h = g'$. So the colimit in $\mathsf{Set}$ is $G \times X$ up to $(g h, x) \sim (g, h \cdot x)$, which is @eq:kan-induced, and $g'$ acts by $[g, x] \mapsto [g' g, x]$. Dually, $(\ast \downarrow i)$ has a morphism $g \to h g$ for each $h \in H$, and its limit is the set of the families $(x_g)$ with $x_{h g} = h \cdot x_g$, which is $\operatorname{Hom}_H(G, X)$.

::: check chk:kan-pointwise
1. For the functor $K$ of @fig:kan-comma, list the objects and the morphisms of $(0 \downarrow K)$. Compute $(\operatorname{Ran}_K F)(0)$ for $|F(x)| = |F(y)| = |F(z)| = 2$, with both maps $F(x) \to F(z)$ and $F(y) \to F(z)$ equal to the identity.
2. Suppose that no morphism $K(c) \to d$ exists for any $c$. Find $(\operatorname{Lan}_K F)(d)$.
3. Let $G = \mathbb{Z}/2$ and $H = \{0\}$. Use the formula to find $|(\operatorname{Lan}_i X)(\ast)|$ and $|(\operatorname{Ran}_i X)(\ast)|$ for $|X| = 3$.
:::
