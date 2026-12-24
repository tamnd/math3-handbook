---
title: From numbers to points
---

The entries of the matrix $D_{\lambda+1}$ are intersection numbers. If such a number is $\pm 1$, the trick of Whitney can make the number of points equal to $1$, and then the two handles cancel. For this the level between the handles must be simply connected. The handles of index $1$ need a different method, because loops go through them.

## Simply connected levels

::: lemma lem:hcob-levels (Handles in the middle keep the level simply connected) {lean="none: Mathlib has no gluing of manifolds along a boundary"}
Let $Y$ be an $n$-manifold with compact boundary, and attach a $\lambda$-handle $h$ to $Y$ along a simply connected component $N$ of $\partial Y$. Let $2 \leq \lambda \leq n - 3$. Let $N'$ be the new boundary component and $B \subset N'$ the belt sphere. Then $N' \setminus B$ and $N'$ are simply connected.
:::

::: proof
Let $S = \varphi(S^{\lambda-1} \times 0)$ be the attaching sphere. With the embedding $c$ of @eq:hcob-new-boundary the map
$$ \varphi(u, \rho w) \mapsto c(\rho u, w) \qquad (0 < \rho < 1 + 2\beta , \ u \in S^{\lambda-1} , \ w \in S^{n-\lambda-1}) $$ {#eq:hcob-complements}
is the identity for $\rho \geq 1$. So it extends by the identity to a diffeomorphism from $N \setminus S$ to $N' \setminus B$. The sphere $S$ has the codimension $n - \lambda \geq 3$ in $N$. So $N \setminus S$ is simply connected by part 2 of @prop:trnv-complement, and hence $N' \setminus B$ too. The sphere $B$ has the codimension $\lambda \geq 2$ in $N'$. So $N' \setminus B$ is dense in $N'$, and $N'$ is connected too. By part 1 of the same proposition $\pi_1(N' \setminus B) \to \pi_1(N')$ is onto. So $N'$ is simply connected.
:::

The equation @eq:hcob-complements is worth a second look. Outside of the two spheres, a surgery changes nothing.

## The second cancellation theorem

::: theorem thm:hcob-second-cancellation (Second cancellation theorem) {lean="none: Mathlib has no handle decompositions"}
Let $W$ be a compact manifold of dimension $n \geq 6$ with $\partial W = V \sqcup V'$, and let $V$ be simply connected. Take an ordered handle decomposition of $W$ relative to $V$ without handles of index $0$ and $1$. Let $2 \leq \lambda$ and $\lambda + 1 \leq n - 3$, and let $h_\alpha$ and $h_\beta$ be handles of the indices $\lambda$ and $\lambda + 1$ with
$$ S_\beta \cdot B_\alpha = \pm 1 . $$ {#eq:hcob-number-one}
Then the pair cancels: $W$ has an ordered decomposition relative to $V$ with one $\lambda$-handle and one $(\lambda+1)$-handle less, and with the same number of handles of each other index.
:::

::: proof
The two spheres lie in the level $P = N_\lambda$ of dimension $n - 1 \geq 5$. Put $M = S_\beta$ and $N = B_\alpha$, with
$$ r = \dim S_\beta = \lambda \geq 2 , \qquad s = \dim B_\alpha = n - \lambda - 1 \geq 3 . $$ {#eq:hcob-second-dimensions}
We may assume that they are transverse. Since there are no handles of index $0$ and $1$, we have $N_1 \cong V$. Attach the handles of the indices $2$ to $\lambda$ one after the other, and $h_\alpha$ as the last one. By @lem:hcob-levels all levels are simply connected, and $P \setminus B_\alpha$ is simply connected. In particular $P$ is orientable. So condition 2 of @thm:hcob-whitney-trick holds.

By @cor:hcob-whitney-count an ambient isotopy $\Phi$ of $P$ moves $S_\beta$ to a sphere that meets $B_\alpha$ in exactly one point, transversally. We compose the attaching maps of all $(\lambda+1)$-handles with $\Phi_1$. Their images stay disjoint, and by @prop:hndl-isotopy we get the same manifold. Now @cor:hcob-remove-pair removes the pair.
:::

The upper bound on $\lambda$ comes from the belt sphere. For $\lambda = n - 3$ it is a surface, and the complement of the attaching sphere would have to be simply connected. Then we look at the cobordism from the other side.

## Handles of index 0 and 1

By @prop:hndl-one-zero-handle a connected $W$ with $V \neq \emptyset \neq V'$ needs no handles of index $0$ and $n$. A 1-handle $h$ is harder. To cancel it we need a 2-handle that runs over $h$ exactly once, and perhaps there is none. So we bring one: a standard pair of the indices $2$ and $3$ costs nothing. Its 2-handle hangs on a small trivial circle. If this circle can move to a circle over $h$, then the 2-handle cancels $h$, and the 3-handle is left, as in @fig:hcob-trade. We say that $h$ is *traded* for a 3-handle.

::: figure fig:hcob-trade {fig=g9-hcob-trade width=1.0}
The trade, in a picture of dimension $3$. (a) A 1-handle $h$ on $V$ and a circle $C$ that runs over it once. (b) Beside it comes a standard pair, a 2-handle $k$ on a small circle $C_0$ and a 3-handle $k'$. (c) The circle $C_0$ has moved to $C$. Now $h$ and $k$ cancel, and $k'$ is left.
:::

We need that two circles that are homotopic are also isotopic. In dimension $3$ this is false, since there are knots.

::: lemma lem:hcob-circles (Homotopic circles are isotopic) {lean="none: Mathlib has no isotopies between smooth embeddings"}
Let $P$ be a manifold without boundary of dimension $m \geq 4$, and let $f_0, f_1 \colon S^1 \to P$ be embeddings that are homotopic. Then they are isotopic.
:::

::: proof
*Plan.* We push the homotopy with a family of small motions and count dimensions, as in the proof of @prop:trnv-discs. The triples (point, point, time) have the dimension $3$, which is less than $m$.

Let $P \subseteq \mathbb{R}^K$ with a retraction $\rho$ as in @lem:trnv-retraction. By @thm:trnv-whitney-approximation there is a smooth homotopy $f(z, t)$ that is equal to $f_0$ for $t \leq \varepsilon$ and equal to $f_1$ for $t \geq 1 - \varepsilon$. Let $\chi(t)$ be smooth, positive on $(\frac\varepsilon2, 1 - \frac\varepsilon2)$ and $0$ elsewhere. For small $\mathbf{a}, \mathbf{b}, \mathbf{c} \in \mathbb{R}^K$ put
$$ F(z, t) = \rho\bigl( f(z, t) + \chi(t) A(z) \bigr) , \qquad A(z) = \mathbf{a} + \mathbf{b} \cos z + \mathbf{c} \sin z , $$ {#eq:hcob-circle-family}
with $z$ as an angle. Consider the times with $\chi(t) > 0$. For $z \neq z'$ the two vectors $A(z)$ and $A(z')$ can take any two values. So the map $(z, z', t, A) \mapsto (F(z, t), F(z', t))$ is a submersion at the points with $z \neq z'$. By @prop:pou-parametric it is transverse to the diagonal of $P \times P$ for almost every fixed $A$. The diagonal has the codimension $m > 3$, so no such pair has $F(z, t) = F(z', t)$. In the same way $A(z)$ and $A'(z)$ can take any two values. So for almost every $A$ the map $(z, t) \mapsto \partial F/\partial z$ to $TP$ is transverse to the zero section, whose codimension is $m > 2$, and it is never $0$. Choose an $A$ that is good for both. Then $F(\cdot, t)$ is an injective immersion of the circle for each $t$. For the times with $\chi(t) = 0$ it is $f_0$ or $f_1$. So $F$ is an isotopy.
:::

::: proposition prop:hcob-index-0-1 (Low and high handles) {lean="none: Mathlib has no handle decompositions"}
Let $W$ be a compact simply connected manifold of dimension $n \geq 5$ with $\partial W = V \sqcup V'$, where $V$ and $V'$ are connected and not empty. Then $W$ has an ordered handle decomposition relative to $V$ in which all indices lie between $2$ and $n - 2$.
:::

::: proof
*Plan.* First we remove the handles of index $0$ and $n$. Then each 1-handle is traded for a 3-handle. The cobordism, turned upside down, gives the same for the handles of index $n - 1$.

*Step 1. The circle.* By @prop:hndl-one-zero-handle there is an ordered decomposition without 0-handles and $n$-handles. Let $h$ be a 1-handle with the belt sphere $B \cong S^{n-2}$ in $N_1$. We look for an embedded circle $C$ in $N_1$ that meets $B$ in exactly one point, transversally, and that does not meet the attaching circles of the 2-handles.

Take the curves $x \mapsto c(x, w)$, $|x| \leq 1 + \beta$, of @eq:hcob-new-boundary for $\lambda = 1$. They run across $h$, meet $B$ once, and end in $V$. The attaching circles of the 2-handles project to sets of measure $0$ in $S^{n-2}$, since $n - 2 \geq 3$ (@thm:pou-sard). So we can choose $w$ such that the curve does not meet them. Then join its two ends by a path in $V$ that avoids the feet of all 1-handles. The feet are finitely many disjoint discs, and $V$ stays connected without them, since $\dim V \geq 2$. We have a closed curve that is a smooth embedding over $h$. As the remark after the proof of @prop:trnv-discs says, a small homotopy of the path in $V$ makes the whole curve an embedded circle $C$ that does not meet the attaching circles. For this we use $n - 1 \geq 3$ and the codimension $n - 2 > 1$ of these circles. Finally we make the attaching maps of the 2-handles so thin that their images do not meet $C$. So $C$ lies in $N_2$ too.

*Step 2. The circle is contractible in $N_2$.* Look at $W_{(2)}$ from above. Relative to $N_2$ it has a decomposition with handles of the indices $n - 2$ and $n - 1$, which are at least $3$ (@prop:hndl-dual). By @lem:hndl-core it is, up to homotopy, $N_2$ with cells of dimension at least $3$. So $N_2$ is connected, and $\pi_1(N_2) \cong \pi_1(W_{(2)})$ by @prop:svk-higher-cells. Also $W$ is, up to homotopy, $W_{(2)}$ with cells of dimension at least $3$. So $\pi_1(W_{(2)}) \cong \pi_1(W) = 1$. Hence $N_2$ is simply connected.

*Step 3. The trade.* By @prop:hndl-standard-pair we can attach a 2-handle $k$ and a 3-handle $k'$ to $W_{(2)}$ without a change of $W_{(2)}$, up to a diffeomorphism that is the identity near $V$. The attaching circle $C_0$ of $k$ is homotopic to $C$ in $N_2$. By @lem:hcob-circles it is isotopic to $C$. So after an isotopy the attaching sphere of $k$ is $C$. Make the attaching map of $k$ thin. Then its image does not touch the 2-handles, and $k$ is attached to $W_{(1)}$, at the same time as the old 2-handles.

Attach $k$ first. Its attaching sphere $C$ meets the belt sphere of $h$ in one point, transversally. By @thm:hcob-first-cancellation both handles go. The other handles are attached with new maps: the 2-handles, then $k'$, then the old handles of index $3$ and more. By @thm:hndl-rearrangement we can order them. So
$$ c_1 \to c_1 - 1 , \qquad c_2 \to c_2 , \qquad c_3 \to c_3 + 1 . $$ {#eq:hcob-trade-numbers}
After $c_1$ trades there are no 1-handles.

*Step 4. From above.* Turn the decomposition upside down. Its handles of index $1$ relative to $V'$ are the old ones of index $n - 1$, and there are none of index $0$ and $n$. The Steps 1 to 3 trade them for handles that have the index $3$ relative to $V'$, that is, $n - 3$ relative to $V$. Since $n - 3 \geq 2$, no new handle of index $1$ or $0$ comes in.
:::

The hypothesis $\pi_1(W) = 1$ enters in Step 2 only. It makes $C$ contractible, and this is what a chain complex cannot see.

::: pitfall pit:hcob-framing-of-trade (No framing to worry about)
The 2-handle $k$ comes to $C$ with some framing, and we do not know which one. In dimension $4$ such a framing is an integer, and it decides about the manifold. For the cancellation it does not matter: @thm:hcob-first-cancellation has no condition on it. The framing shows up in the attaching sphere of $k'$, which can look complicated after the trade.
:::

::: check chk:hcob-second
1. Let $n = 6$. For which $\lambda$ does @thm:hcob-second-cancellation apply?
2. Which part of @lem:hcob-levels fails for $\lambda = n - 2$? Give an example with $n = 4$.
3. In dimension $n = 4$ two steps of the proof of @prop:hcob-index-0-1 fail. Which ones?
4. How do the numbers of handles change in a trade, and what happens to $\sum (-1)^\lambda c_\lambda$?
:::
