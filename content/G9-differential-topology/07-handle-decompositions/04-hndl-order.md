---
title: Order and duality
---

A Morse function may have a saddle point below a local minimum. So in the list of handles a 1-handle may come before a 0-handle. This section puts the list in order, reads it from the top, and removes the handles of index $0$ and $n$ that are not needed.

## Handles in the order of their indices

Suppose that $h$ is attached to $W$ and then $h'$ to $W \cup h$. If the attaching region of $h'$ does not touch $h$, then $h'$ is attached to $W$ itself, and the order does not matter. A handle $h'$ that runs over $h$ must first be moved away from $h$. The obstacle is the belt sphere of $h$.

::: theorem thm:hndl-rearrangement (Rearrangement) {lean="none: Mathlib has no gluing of manifolds along a boundary"}
Let $W$ be a compact $n$-manifold with $\partial W = V \sqcup V'$.

1. Let $W \cup h$ come from $W$ by a $\lambda$-handle on $V'$, and $W \cup h \cup h'$ from $W \cup h$ by a $\mu$-handle on the upper boundary, with $\mu \leq \lambda$. Then the attaching map of $h'$ is isotopic in the upper boundary of $W \cup h$ to one whose image lies in $V' \setminus \varphi(S^{\lambda-1} \times D^{n-\lambda})$, where $\varphi$ is the attaching map of $h$. So $W \cup h \cup h'$ is diffeomorphic to $W$ with both handles attached at the same time.
2. $W$ has a handle decomposition relative to $V$ in which the indices do not decrease and all handles of one index are attached at the same time. From a given decomposition we get such a one with the same number of handles of each index.
3. There is a Morse function $f \colon W \to [-\frac12, n + \frac12]$ with $f^{-1}(-\frac12) = V$ and $f^{-1}(n + \frac12) = V'$ and with $f(p) = \lambda$ at each critical point $p$ of index $\lambda$.
:::

::: proof
*Part 1.* Let $N$ be the upper boundary of $W \cup h$, a manifold of dimension $n - 1$. It contains the belt sphere $B = 0 \times S^{n-\lambda-1}$ of $h$ and the attaching sphere $S$ of $h'$, and
$$ \dim S + \dim B = (\mu - 1) + (n - \lambda - 1) = (n - 1) + (\mu - \lambda) - 1 < \dim N . $$ {#eq:hndl-dimension-count}
@fig:hndl-order shows the three steps.

*Away from the belt sphere.* Let $j \colon S^{\mu-1} \to N$ be the embedding of the attaching sphere. By @cor:trnv-open-dense there are maps near $j$ that are transverse to $B$, and by @eq:hndl-dimension-count such a map misses $B$. If it is near enough to $j$, it is isotopic to $j$ through embeddings. For by @thm:trnv-stability all maps near $j$ are embeddings. A retraction onto $N$ makes a family of maps from the segments between $j$ and the new map, and all these maps are near $j$. By @thm:tubn-isotopy-extension the isotopy extends to $N$. So the attaching map $\psi$ of $h'$ is isotopic to a $\psi_1$ with $\psi_1(S^{\mu-1} \times 0) \cap B = \emptyset$.

*Make it thin.* For small $r > 0$ the map $\psi_1(u, ry)$ has an image that does not meet the tube $\{ |x| \leq r \} \times S^{n-\lambda-1}$ of $B$. It is isotopic to $\psi_1$.

*Push it off the handle.* On the part $D^\lambda \times S^{n-\lambda-1}$ of $N$ the radial field $x \, \partial/\partial x$ points away from $B$. Extend it to a field on $N$ with its support near this part. Under its flow the sets $\{ |x| \leq r \} \times S^{n-\lambda-1}$ grow, and after some time $T$ the image of this set contains a neighbourhood of $D^\lambda \times S^{n-\lambda-1}$. The flow is a diffeomorphism, so after the time $T$ the image of $\psi_1(\cdot, r \cdot)$ lies outside of this neighbourhood. This is an attaching map in $V' \setminus \varphi(S^{\lambda-1} \times D^{n-\lambda})$, and by @prop:hndl-isotopy it gives the same manifold.

*Part 2.* Take any decomposition (@cor:hndl-existence). If a handle of index $\mu$ follows directly on a handle of index $\lambda > \mu$, part 1 lets us exchange them. The later handles keep their attaching maps, composed with a diffeomorphism. After finitely many exchanges the indices do not decrease. Part 1 and its proof hold also if several handles $h_1, \dots, h_k$ of index $\lambda$ with disjoint attaching regions take the place of $h$. The perturbed sphere misses all belt spheres $B_1, \dots, B_k$, and the radial fields push it off all these handles at once. So for $\mu = \lambda$ we can attach the $\lambda$-handles to the same manifold with disjoint attaching regions, by induction on their number.

*Part 3.* Apply @prop:hndl-function, with all $\lambda$-handles in one step. The proof for several handles on one collar is the same. This gives the values $\lambda$ after a change of the function by an increasing diffeomorphism.
:::

::: figure fig:hndl-order {fig=g9-hndl-order width=1.0}
A strip $h'$ that is glued with one end to a strip $h$. (a) The end of $h'$ lies on the edge of $h$, on one side of the belt sphere, which consists of two points. (b) The end slides along the edge, away from the belt sphere. (c) Both strips are glued to the disc, and the order does not matter.
:::

A function as in part 3 is called *self-indexing*. We write $W_{(\lambda)}$ for the union of a collar of $V$ and all handles of index at most $\lambda$, and $N_\lambda$ for the upper boundary of $W_{(\lambda)}$. So $W_{(-1)}$ is the collar and $W_{(n)} = W$. For $\mu = \lambda + 1$ the dimensions in @eq:hndl-dimension-count add up to exactly $\dim N$. Then the two spheres meet in points in general, and these points carry the information. @sec:hndl-complex counts them.

## Upside down

::: proposition prop:hndl-dual (The dual decomposition) {lean="none: Mathlib has no Morse functions"}
A handle decomposition of $W$ relative to $V$ with $c_\lambda$ handles of index $\lambda$ gives one relative to $V'$ with $c_\lambda$ handles of index $n - \lambda$, in the opposite order. The core of the dual handle $h^*$ is the cocore of $h$, the attaching sphere of $h^*$ is the belt sphere of $h$, and the belt sphere of $h^*$ is the attaching sphere of $h$.
:::

::: proof
Take $f$ and $\xi$ from @prop:hndl-function. Then $m + 1 - f$ is a Morse function with the gradient-like field $-\xi$ and with the lower boundary $V'$. A critical point of index $\lambda$ of $f$ has the index $n - \lambda$ for the new function, and its descending and ascending discs are exchanged. For a small $a > 0$ the part of $W$ below the level $a$ of $m + 1 - f$ is a collar of $V'$ (@thm:mrse-regular-interval), and this level does not meet $\partial W$. So the claim is @thm:hndl-morse, applied to one critical level after the other, from the level $a$ on.
:::

## Superfluous balls

::: proposition prop:hndl-one-zero-handle (How many balls we need) {lean="none: Mathlib has no gluing of manifolds along a boundary"}
Let $W$ be a compact $n$-manifold with $\partial W = V \sqcup V'$, $n \geq 1$. Then $W$ has a handle decomposition relative to $V$, ordered by the index, in which

- the number of 0-handles is the number of components of $W$ that do not meet $V$, and
- the number of $n$-handles is the number of components of $W$ that do not meet $V'$.

So a connected closed manifold has a decomposition with one 0-handle and one $n$-handle. If $W$ is connected and $V \neq \emptyset \neq V'$, it has one without 0-handles and $n$-handles.
:::

::: proof
*The 0-handles.* Take an ordered decomposition. The set $W_{(0)}$ consists of $V \times [0, 1]$ and balls $B_1, \dots, B_k$. For $\lambda \geq 2$ the attaching region of a $\lambda$-handle is connected and not empty. So these handles change nothing in the set of components, and the components of $W$ correspond to those of $W_{(1)}$. Suppose that a component of $W_{(1)}$ contains a ball $B_i$ and another component of $W_{(0)}$. Then some 1-handle $h$ joins a ball $B_i$ of this component to another component of $W_{(0)}$, since $W_{(1)}$ would otherwise fall apart. The 1-handles are attached at the same time, so we may attach $h$ first. By @ex:hndl-ball-pair, $W_{(0)} \cup h$ is diffeomorphic to $W_{(0)}$ without $B_i$, by a map that is the identity on $V$: we add the outer collar of that example only along the upper boundary. All other handles are attached with the same maps, composed with this diffeomorphism. So we have one 0-handle and one 1-handle less. After finitely many steps each component of $W_{(1)}$ contains either parts of $V \times [0, 1]$ and no ball, or one ball and nothing of $V \times [0, 1]$.

*The $n$-handles.* For $n \geq 2$ turn the decomposition upside down with @prop:hndl-dual. Its 0-handles are the $n$-handles of the first one. The same procedure removes pairs of dual 0-handles and dual 1-handles, that is, $n$-handles and $(n-1)$-handles. The number of 0-handles does not grow. Turn it back.

*Dimension $1$.* The components of $W$ are intervals and circles (@prop:pou-one-manifolds). An interval without an end in $V$ is a 0-handle. An interval with one end in $V$ is a collar. An interval with both ends in $V$ is a collar with one 1-handle. A circle is a 0-handle with one 1-handle. The numbers are the claimed ones.
:::

The operation of @ex:hndl-ball-pair with a general manifold in the place of the ball has a name. If $W_1$ and $W_2$ are connected $n$-manifolds with connected boundary, a 1-handle that joins $\partial W_1$ to $\partial W_2$ gives the *boundary connected sum* $W_1 \natural W_2$. For oriented manifolds the 1-handle is attached such that the result is oriented. By @thm:tubn-disc for $\partial W_1$ and $\partial W_2$ it does not depend on the places, and $\partial(W_1 \natural W_2) = \partial W_1 \# \partial W_2$ for $n \geq 3$. The example says that $W \natural D^n \cong W$.

::: example ex:hndl-solid (A ball with $g$ tubes)
Let $W$ be a connected compact 3-manifold with a decomposition into one 0-handle and $g$ handles of index $1$, and let $W$ be orientable. Then $W$ is determined by $g$. The attaching regions are $2g$ disjoint discs in $S^2$. Let $\varphi$ and $\varphi'$ be two such sets of attaching maps for oriented manifolds. By @thm:tubn-disc we move the first disc of $\varphi$ to the first disc of $\varphi'$. A surface stays connected if we take away a closed disc, since up to a diffeomorphism the disc is a small round disc in a chart (@cor:tubn-disc-complement). So in the complement of the first disc we move the second disc to its place without moving the first one, and so on. The disc theorem also has a condition on the orientations. By part 5 of @lem:hndl-side one of the two feet of each 1-handle preserves the orientation, and the other one reverses it. A reflection of $D^2$ at both feet does not change the result. So we may assume that the first foot of each handle preserves the orientation, for $\varphi$ and for $\varphi'$. Then the condition is satisfied. So $W$ is the *handlebody* $V_g$, the bounded region in $\mathbb{R}^3$ whose boundary is the standard, unknotted surface of genus $g$, and $\partial V_g$ is this surface. For $g = 1$ it is the solid torus $D^2 \times S^1$.
:::

::: check chk:hndl-order
1. Where does the proof of part 1 of @thm:hndl-rearrangement fail for $\mu = \lambda + 1$?
2. Turn the decomposition of $\mathbb{R}P^2$ with three handles upside down. What do you get?
3. A cobordism from $V$ to $V'$ has one 0-handle and one 1-handle. What can it be if $W$ is connected and $V$ is not empty?
4. Can a closed connected 3-manifold have a handle decomposition with exactly one 0-handle and one 1-handle and no others?
:::
