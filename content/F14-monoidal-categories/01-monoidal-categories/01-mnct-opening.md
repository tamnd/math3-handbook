---
title: Three products
---

Sets, vector spaces and functors can be multiplied. What must one say about these products so that a proof for one of them is a proof for all?

## Sets

Let $X = Y = Z = \{0, 1\}$. The set $(X \times Y) \times Z$ has the element $((0, 1), 1)$, whose first entry is a pair. The set $X \times (Y \times Z)$ has the element $(0, (1, 1))$, whose first entry is a number. So the two sets are not equal. The map
$$ \alpha \colon (X \times Y) \times Z \to X \times (Y \times Z) , \qquad ((x, y), z) \mapsto (x, (y, z)) , $$ {#eq:mnct-alpha-sets}
is a bijection. With a point $1 = \{\ast\}$ we also have bijections $1 \times X \to X$, $(\ast, x) \mapsto x$, and $X \times 1 \to X$, $(x, \ast) \mapsto x$.

Let $p_n$ be the number of ways to bracket $n$ factors. The last product that we form splits the factors into the first $k$ and the last $n - k$. So $p_1 = 1$ and
$$ p_n = p_1 p_{n-1} + p_2 p_{n-2} + \dots + p_{n-1} p_1 . $$
This gives $p_2 = 1$, $p_3 = 1 + 1 = 2$, $p_4 = 2 + 1 + 2 = 5$ and $p_5 = 5 + 2 + 2 + 5 = 14$. So five sets have 14 products, and many routes of maps $\alpha$ lead from one to another. Do all routes agree?

## Vector spaces

Let $U$, $V$ and $W$ be vector spaces over a field $K$. The spaces $(U \otimes V) \otimes W$ and $U \otimes (V \otimes W)$ are different too. The map
$$ \alpha \colon (u \otimes v) \otimes w \mapsto u \otimes (v \otimes w) $$
is an isomorphism. A2 proves this for spaces of finite dimension (@thm:tp-isomorphisms), and the argument for bimodules in @sec:mnct-examples covers all spaces. Is there a reason to choose this one? The map $-\alpha$ with $(u \otimes v) \otimes w \mapsto -u \otimes (v \otimes w)$ is an isomorphism too. It needs no choice of bases either.

Four factors show the difference. We can go from $((U \otimes V) \otimes W) \otimes X$ to $U \otimes (V \otimes (W \otimes X))$ in two steps or in three (@fig:mcc-pentagon). With $\alpha$ both routes give the same map. With $-\alpha$ the short route has the sign $(-1)^2 = 1$ and the long route has the sign $(-1)^3 = -1$. If $1 \neq -1$ in $K$ and no space is zero, the two results are different. So a natural isomorphism is not enough. We must also ask for an equation on four factors.

## Functors

Let $F$, $G$ and $H$ be functors from a category $\mathcal{C}$ to itself. Their product is the composite. Both $(F \circ G) \circ H$ and $F \circ (G \circ H)$ send an object $X$ to $F(G(H(X)))$, and they agree on morphisms too. So the two functors are equal, and brackets have no meaning. The unit is the identity functor, and $1 \circ F = F = F \circ 1$ exactly.

## One statement in three places

Here is a fact that holds in all three cases. Two maps from the point to itself commute, since there is only one. Two linear maps $K \to K$ commute, since they are multiplications by scalars. Two natural transformations of the identity functor to itself commute too: for $\sigma, \tau \colon 1_{\mathcal{C}} \Rightarrow 1_{\mathcal{C}}$ the naturality square of $\sigma$ for the morphism $\tau_X \colon X \to X$ says $\sigma_X \circ \tau_X = \tau_X \circ \sigma_X$.

Each time the statement is about the endomorphisms of the unit of the product. For one common proof we need a short list of axioms that holds in each example and that is strong enough.

::: check chk:mnct-opening
1. Write the five ways to bracket four factors $a$, $b$, $c$, $d$. Which of them can you reach from $((ab)c)d$ in one step that moves one pair of brackets to the right?
2. Compute $p_6$.
3. For which numbers $c \in K$ do both routes of the pentagon agree when $\alpha$ is replaced by $c \alpha$?
:::
