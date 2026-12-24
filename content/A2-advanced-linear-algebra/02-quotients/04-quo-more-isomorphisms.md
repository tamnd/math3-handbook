---
title: The second and third isomorphism theorems
---

Two more isomorphisms follow from the first. They compare quotients of sums and quotients of quotients. Both come from finding a map with the right kernel and image.

## The second isomorphism theorem

::: theorem thm:quo-second-isomorphism (Second isomorphism theorem)
Let $U$ and $W$ be subspaces of $V$. Then $u + (U \cap W) \mapsto u + W$ is an isomorphism
$$ U / (U \cap W) \cong (U + W) / W . $$ {#eq:quo-second-iso}
:::

::: proof
Let $T \colon U \to (U + W)/W$ send $u$ to $u + W$. It is linear, since it is the quotient map of $U + W$ restricted to $U$. It is onto: a coset $(u + w) + W$ equals $u + W$, since $w$ lies in $W$. Its kernel is the set of $u$ in $U$ with $u \in W$, that is, $U \cap W$. Now apply @thm:quo-first-isomorphism.
:::

::: lean thm:quo-second-isomorphism
:::

The theorem says that adding $U$ to $W$ adds as much as $U$ has outside $W$. In finite dimension, @thm:quo-dimension turns @eq:quo-second-iso into
$$ \dim U - \dim (U \cap W) = \dim (U + W) - \dim W , $$
which is the dimension formula for sums of A1 (@thm:dimension-of-sum). @fig:quo-diamond draws the four spaces with the two quotients that the theorem matches.

::: figure fig:quo-diamond {fig=a2-quo-diamond width=0.8}
The four subspaces of the second isomorphism theorem, each edge going up to a larger space. The two edges in the first colour carry isomorphic quotients, $U/(U \cap W) \cong (U + W)/W$. Swapping $U$ and $W$ gives the same for the other two edges.
:::

::: example ex:quo-two-planes (Two planes in space)
Let $U$ and $W$ be two different planes through 0 in $\mathbb{R}^3$. They meet in a line $L = U \cap W$, and $U + W = \mathbb{R}^3$. The theorem says $U/L \cong \mathbb{R}^3/W$. Both sides are lines: the cosets of $L$ in $U$ are the lines of $U$ parallel to $L$, and the cosets of $W$ are the planes parallel to $W$. Each line of $U$ parallel to $L$ lies in exactly one plane parallel to $W$.
:::

## The third isomorphism theorem

::: theorem thm:quo-third-isomorphism (Third isomorphism theorem)
Let $U \subseteq W$ be subspaces of $V$. Then $W/U$ is a subspace of $V/U$, and $(v + U) + W/U \mapsto v + W$ is an isomorphism
$$ (V/U) / (W/U) \cong V/W . $$ {#eq:quo-third-iso}
:::

::: proof
The set $W/U$ of the cosets $w + U$ with $w$ in $W$ is closed under the operations of $V/U$, so it is a subspace. Let $T \colon V/U \to V/W$ send $v + U$ to $v + W$. It is well defined by @thm:quo-universal, applied to the quotient map $V \to V/W$, which is zero on $U$ since $U \subseteq W$. It is onto. Its kernel is the set of $v + U$ with $v$ in $W$, which is $W/U$. Now apply @thm:quo-first-isomorphism.
:::

::: lean thm:quo-third-isomorphism
:::

In words: taking the quotient by $U$ and then by the image of $W$ is the same as taking the quotient by $W$ at once. @fig:quo-third-isomorphism shows the three maps.

::: figure fig:quo-third-isomorphism {fig=a2-quo-third-isomorphism width=0.8}
The third isomorphism theorem. The two quotient maps from $V$ and the map $V/U \to V/W$ with kernel $W/U$ form a triangle that commutes: going down the right side after $q_U$ is the same as $q_W$.
:::

## Subspaces of a quotient

The proof of @thm:quo-third-isomorphism used that each subspace $W$ between $U$ and $V$ gives the subspace $W/U$ of $V/U$. Every subspace of $V/U$ is of this form.

::: theorem thm:quo-correspondence (Subspaces of a quotient)
Let $U$ be a subspace of $V$, with the quotient map $q \colon V \to V/U$. The maps $W \mapsto W/U = q(W)$ and $S \mapsto q^{-1}(S)$ are inverse bijections between the subspaces $W$ of $V$ that contain $U$ and the subspaces $S$ of $V/U$. They keep inclusion.
:::

::: proof
The preimage $q^{-1}(S)$ is a subspace, since $q$ is linear. It contains $U = q^{-1}(0)$. Since $q$ is onto, $q(q^{-1}(S)) = S$. If $W$ contains $U$, then $q^{-1}(q(W))$ is the set of $v$ with $v + U = w + U$ for some $w$ in $W$, that is, $v \in w + U \subseteq W$. So $q^{-1}(q(W)) = W$. Both maps keep inclusion, as images and preimages do.
:::

::: lean thm:quo-correspondence
:::

So the subspaces of $V/U$ are a copy of the part of the subspaces of $V$ that lies above $U$. For example, the lines of $\mathbb{R}^3/L$, for a line $L$, match the planes of $\mathbb{R}^3$ that contain $L$.

::: check chk:quo-more-isomorphisms
1. In $\mathbb{R}^4$ let $U$ be spanned by $e_1, e_2$ and $W$ by $e_2, e_3$. Find the dimensions of both sides of @eq:quo-second-iso.
2. Which subspaces of $\mathbb{R}^3$ correspond to the subspaces of $\mathbb{R}^3/W$ when $W$ is a plane?
:::
