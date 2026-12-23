---
title: The construction of Thom
---

A framed submanifold gives a map to a sphere. Without a frame there is still a normal bundle, and we need a target that accepts each normal space, whatever its direction. Thom found this target. It turns the classification of all closed manifolds up to cobordism into a problem of homotopy theory.

## Thom spaces

::: definition def:cobd-thom-space (Thom space) {lean="none: Mathlib has the one-point compactification and vector bundles, but no Thom space"}
Let $E \to B$ be a vector bundle over a compact space, with a length $|v|$ on the fibres. Let $D(E)$ and $S(E)$ be the parts with $|v| \leq 1$ and $|v| = 1$. The **Thom space** of $E$ is $\mathrm{Th}(E) = D(E)/S(E)$. The point that comes from $S(E)$ is written $\infty$. For rank $0$ the set $S(E)$ is empty, and $\mathrm{Th}(E)$ is $B$ with one more isolated point $\infty$.
:::

The map $v \mapsto v/(1 - |v|^2)$ is a homeomorphism from the open disc bundle onto $E$. So $\mathrm{Th}(E)$ is also the [[one-point-compactification|one-point compactification]] $E \cup \{\infty\}$, and we use it in this form. The zero section $B \subset E$ lies in $\mathrm{Th}(E)$. Outside of $\infty$ the Thom space of a smooth bundle is a manifold.

If $B$ is a point, then $\mathrm{Th}(\mathbb{R}^k) = S^k$. More generally $\mathrm{Th}(B \times \mathbb{R}^k)$ is $B \times S^k$ with $B \times \{\infty\}$ shrunk to a point. If $E$ is the [[tautological-bundle|tautological bundle]] $\gamma^1_n$ over $\mathbb{R}P^n$, then $D(E)$ is a tube of $\mathbb{R}P^n$ in $\mathbb{R}P^{n+1}$. The complement of the tube is a ball, so $\mathrm{Th}(\gamma^1_n) = \mathbb{R}P^{n+1}$.

Let $\mathrm{Gr} = \mathrm{Gr}(k, \mathbb{R}^N)$ be the [[grassmannian|Grassmannian]] and $\gamma$ its tautological bundle. A point of $\gamma$ is a pair $(P, v)$ of a $k$-plane $P \subseteq \mathbb{R}^N$ and a vector $v \in P$. We write
$$ T_{k,N} = \mathrm{Th}(\gamma) = \gamma \cup \{\infty\} . $$ {#eq:cobd-universal}

*From a manifold to a map.* Let $M \subset \mathbb{R}^{n+k} \subset S^{n+k}$ be a closed $n$-manifold and let $N \geq n + k$. At each $x \in M$ the normal space $\nu_x$ is a $k$-plane in $\mathbb{R}^{n+k} \subseteq \mathbb{R}^N$. Let $e$ be a tube of $M$, scaled so that it is a diffeomorphism from the vectors with $|v| < 1$ onto a neighbourhood, and from those with $|v| \leq 1$ onto a compact set. Let
$$ c_M \colon S^{n+k} \to T_{k,N} , \qquad c_M(e(x, v)) = \Bigl( \nu_x , \ \frac{v}{1 - |v|^2} \Bigr) , \qquad c_M = \infty \ \text{ outside the tube} . $$ {#eq:cobd-thom-map}
This map is the **Pontryagin-Thom construction** of $M$. It is continuous, and $M$ is the preimage of the zero section. The base point $\nu_x$ of the value says how $M$ is directed at $x$, see @fig:cobd-collapse. If the normal bundle has a frame, we can send $\nu_x$ to $\mathbb{R}^k$ with the frame. This gives @eq:cobd-collapse-map again, with the target $S^k = \mathrm{Th}(\mathbb{R}^k)$.

::: figure fig:cobd-collapse {fig=g9-cobd-collapse width=0.95}
The construction for a circle $M$ in the sphere $S^2$. The tube of $M$ goes to the Thom space, each normal segment to one line $\nu_x$. All points outside the tube go to $\infty$. On the right we see the lines over the image of $M$ only, and the one point $\infty$ is drawn twice. The manifold comes back as the preimage of the zero section $\mathrm{Gr}$.
:::

## The theorem

We call a map $F \colon X \to T_{k,N}$ from a compact manifold *good* if it is smooth near $F^{-1}(\mathrm{Gr})$, and there $F$ and $\partial F$ are transverse to the zero section $\mathrm{Gr}$. Then $F^{-1}(\mathrm{Gr})$ is a compact submanifold $W$ of codimension $k$ with $\partial W = W \cap \partial X$. The point $\infty$ has a neighbourhood that is no manifold. The next lemma says that it does not disturb.

::: lemma lem:cobd-good (Good maps) {lean="none: Mathlib has no Thom space and no transversality"}
Let $X$ be a compact manifold, let $C \subseteq X$ be closed, and let $F \colon X \to T_{k,N}$ be continuous, and good on a neighbourhood of $C$. Then $F$ is homotopic to a good map by a homotopy that is constant near $C$.
:::

::: proof
Let $C'$ be a closed neighbourhood of $C$ on which $F$ is good. Since $C'$ is compact, there is a number $r > 0$ such that $F$ is smooth and transverse to $\mathrm{Gr}$ at the points of $C'$ with $|F| < r$. The set $X' = \{ |F| < r \}$ is open in $X$, and $F$ maps it to the manifold $\gamma$. By @thm:trnv-whitney-approximation and @thm:trnv-extension there is a homotopy $H_t \colon X' \to \gamma$, $0 \leq t \leq 1$, that starts at $F$, is constant near $C \cap X'$, stays as close to $F$ as we want, and ends at a smooth map transverse to $\mathrm{Gr}$. Take it so close that $|H_t(x)| \geq r/8$ where $r/4 \leq |F(x)| \leq r/2$. Let $\mu \colon X \to [0, 1]$ be continuous, with $\mu = 1$ where $|F| \leq r/4$ and $\mu = 0$ where $|F| \geq r/2$. The homotopy $(x, s) \mapsto H_{s\mu(x)}(x)$ on $X'$, continued by $F(x)$ on the rest, is continuous. For $s = 1$ the result is $H_1$ where $|F| \leq r/4$. Elsewhere it has a length of at least $r/8$, so it is not on $\mathrm{Gr}$. So it is good.
:::

::: theorem thm:cobd-thom (Thom's theorem) {lean="none: Mathlib has no cobordism groups and no Thom space"}
Let $n \geq 0$, $k \geq n + 2$ and $N \geq n + k + 1$. For a continuous map $S^{n+k} \to T_{k,N}$ choose a good map $f$ in its homotopy class. The class $[f^{-1}(\mathrm{Gr})] \in \mathfrak{N}_n$ does not depend on the choice, and this gives a bijection between the homotopy classes of maps $S^{n+k} \to T_{k,N}$ and $\mathfrak{N}_n$.
:::

The proof has the three steps of @thm:cobd-pontryagin. The conditions on $k$ and $N$ are dimension counts: $k \geq n + 2$ gives room for an embedding of $W$, and $N \geq n + k + 1$ gives room for its normal spaces.

::: proof (Steps 1 and 2. Well defined and onto)
Let $f_0$ and $f_1$ be good and homotopic. Take a homotopy that is constant in $t$ near $t = 0$ and near $t = 1$. It is good there. By @lem:cobd-good we can make it a good map $F$ on $[0, 1] \times S^{n+k}$ without a change near the ends. Then $F^{-1}(\mathrm{Gr})$ is a compact manifold with the boundary $f_0^{-1}(\mathrm{Gr}) \sqcup f_1^{-1}(\mathrm{Gr})$, so the two classes are equal.

Let $M$ be a closed $n$-manifold. Since $n + k \geq 2n + 2$, by @thm:msrd-whitney we can embed it in $\mathbb{R}^{n+k}$. The map $c_M$ is good, and it gives the class $[M]$.
:::

::: lemma lem:cobd-same-normal (The fibre and its normal map determine the map) {lean="none: Mathlib has no Thom space"}
Let $f, g \colon X \to T_{k,N}$ be good maps on a closed manifold with $f^{-1}(\mathrm{Gr}) = g^{-1}(\mathrm{Gr}) = M$. Suppose that $f = g$ on $M$, and that $df$ and $dg$ induce the same isomorphism from the normal space $T_xX/T_xM$ to the plane $P_x = f(x)$ for each $x \in M$. Then $f$ and $g$ are homotopic.
:::

::: proof
For $s > 0$ let $\theta_s \colon T_{k,N} \to T_{k,N}$ be the multiplication of all vectors by $s$, with $\theta_s(\infty) = \infty$. Call the common isomorphism $\ell_x \colon \nu_x \to P_x$, and let $e$ be a tube of $M$. As in @eq:cobd-blow-up, for $v \in \nu_x$ with $|v| \leq \varepsilon$ the points
$$ f_t(e(v)) = \theta_{1/t} \, f(e(tv)) \quad (0 < t \leq 1) , \qquad f_0(e(v)) = (P_x, \ell_x(v)) $$
depend continuously on $t$ and $v$, and they are on $\mathrm{Gr}$ for $v = 0$ only. As in the proof of @lem:cobd-same-frame we change $f$ inside the tube by a homotopy to a map $f'$ that is $(P_x, \ell_x(v))$ for $|v| \leq \varepsilon/2$, with $f'^{-1}(\mathrm{Gr}) = M$. We do the same with $g$. Now $f' = g'$ for $|v| \leq \varepsilon/2$.

Outside of $\mathrm{Gr}$ all vectors can be stretched to $\infty$. For $z \in T_{k,N} \setminus \mathrm{Gr}$ let $\kappa_r(z) = \theta_{1/(1-r)}(z)$ for $0 \leq r < 1$ and $\kappa_1(z) = \infty$. This is continuous in $(r, z)$. Let $\mu \colon X \to [0, 1]$ be continuous, $0$ near $M$, and $1$ outside of the tube $|v| < \varepsilon/2$. The maps $x \mapsto \kappa_{r\mu(x)}(f'(x))$, $0 \leq r \leq 1$, with the value $f'(x)$ near $M$, are a homotopy that starts at $f'$. For $r = 1$ the result is $\infty$ where $\mu = 1$, and it depends only on $f' = g'$ in the rest. So $f'$ and $g'$ are homotopic to the same map.
:::

::: proof (Step 3. One to one)
Let $f_0$ and $f_1$ be good, and let $W$ be a cobordism from $M_0 = f_0^{-1}(\mathrm{Gr})$ to $M_1 = f_1^{-1}(\mathrm{Gr})$. We look for a homotopy from $f_0$ to $f_1$.

*Place $W$.* There is a map $W \to [0, 1] \times S^{n+k}$ that is $(t, x)$ on collars $[0, \varepsilon) \times M_0$ and $(1 - \varepsilon, 1] \times M_1$. Indeed, $M_0 \cup M_1$ misses a point of the sphere, and a map to $\mathbb{R}^{n+k}$ extends. The function to $[0, 1]$ can have values in $(0, 1)$ away from $\partial W$. The dimension is $n + k + 1 \geq 2(n + 1) + 1$. So by @prop:trnv-discs, whose proof works for a compact manifold of any dimension under this condition, we can take the map to be an embedding, without a change near the ends. As in the proof of @lem:cobd-one-circle we use it for $W$ without two thin collars, which goes to the manifold $(0, 1) \times S^{n+k}$ without boundary.

*Place its normal spaces.* Let $\nu$ be the normal bundle of $W$, with fibres of dimension $k$. Over the two collars $df_0$ and $df_1$ give linear maps $\nu_x \to P_x \subset \mathbb{R}^N$, and they are one to one. We need linear maps $L_x \colon \nu_x \to \mathbb{R}^N$ for all $x \in W$ that are one to one, depend smoothly on $x$, and agree with the given ones near the ends. With a partition of unity we get maps $L_x$ that are possibly not one to one in the middle. Let $\iota_x \colon \nu_x \to \mathbb{R}^q$ be linear, one to one, and smooth in $x$, and let $\beta \colon W \to [0, 1]$ be smooth, $0$ near the ends and positive where $L_x$ is not one to one. For an $N \times q$ matrix $A$ consider
$$ (x, u) \mapsto L_x(u) + \beta(x) A \iota_x(u) \in \mathbb{R}^N , \qquad |u| = 1 , \ \beta(x) > 0 . $$ {#eq:cobd-general-planes}
The derivative with respect to $A$ is onto, since $\iota_x(u) \neq 0$. By @thm:trnv-parametric for almost every $A$ the map is transverse to $0$. The pairs $(x, u)$ form a manifold of dimension $(n + 1) + (k - 1) = n + k < N$. So the map has no zero. For such an $A$ the maps $L_x + \beta(x) A \iota_x$ are one to one for all $x$. We call them $L_x$ again.

*Collapse.* Add the products over both ends to $W$, as in Step 3 of the proof of @thm:cobd-pontryagin, and let $L_x$ be constant in $t$ there. The result $W^+ \subset \mathbb{R} \times S^{n+k}$ is a closed subset without boundary. Let $e$ be a tube of $W^+$ with the two properties of @thm:tubn-tubular. By property 2 it maps $\{ |v| \leq 1 \}$ onto a closed set. So the map $G$ on $\mathbb{R} \times S^{n+k}$ with $G(e(x, v)) = \bigl( L_x(\nu_x), \ L_x(v)/(1 - |v|^2) \bigr)$ for $|v| < 1$, and $G = \infty$ elsewhere, is continuous. For $0 \leq t \leq 1$ it is a homotopy from $G_0$ to $G_1$. By property 1 the normal map of $G_0$ at $x \in M_0$ is $L_x$. So $f_0$ and $G_0$ have the same preimage $M_0$ of $\mathrm{Gr}$ with the same normal map. By @lem:cobd-same-normal $f_0 \simeq G_0$. In the same way $f_1 \simeq G_1$, so $f_0 \simeq f_1$.
:::

The bijection respects sums. Two manifolds in disjoint balls of $S^{n+k}$ give the sum $[M] + [M']$, and in G10 such a union is the sum in the homotopy group $\pi_{n+k}(T_{k,N})$. The base point plays no role there, since $T_{k,N}$ is simply connected. Indeed, a good loop, as also a good point, misses $\mathrm{Gr}$, which has codimension $k \geq 2$, and the maps $\kappa_r$ move it to $\infty$. With oriented $k$-planes in the place of $k$-planes the same proof describes $\Omega_n$. If the target is $\mathrm{Th}(\mathbb{R}^k) = S^k$, we are back at Pontryagin's theorem for the sphere.

## What Thom found

By the theorem $\mathfrak{N}_n$ and $\Omega_n$ are homotopy groups of explicit spaces. Homotopy groups are hard to compute, and for spheres nobody knows all of them. For these Thom spaces the computation succeeds, but it needs the cohomology of the Grassmannians with the operations of Steenrod. We state the result and do not prove it.

::: theorem thm:cobd-ring (The cobordism rings: Thom, stated without proof) {lean="none: Mathlib has no cobordism ring"}
1. $\mathfrak{N}_*$ is a polynomial ring $\mathbb{F}_2[x_2, x_4, x_5, x_6, x_8, \dots]$ with one generator $x_i \in \mathfrak{N}_i$ for each $i \geq 1$ that is not of the form $2^j - 1$. For even $i$ we can take $x_i = [\mathbb{R}P^i]$.
2. The groups $\Omega_n$ are finitely generated, and finite if $4$ does not divide $n$. The ring $\Omega_* \otimes \mathbb{Q}$ is the polynomial ring over $\mathbb{Q}$ on the classes of $\mathbb{C}P^2, \mathbb{C}P^4, \mathbb{C}P^6, \dots$
3. $\Omega_3 = 0$, and $\Omega_4 \cong \mathbb{Z}$ with the generator $[\mathbb{C}P^2]$.
:::

All three parts are in [@thom1954]. The equation $\Omega_3 = 0$ is older and comes from Rokhlin [@rohlin1951], and [@milnorstasheff1974, Sections 17 and 18] has a proof of part 2. So each closed 3-manifold bounds, with an orientation if it has one. For a connected oriented 3-manifold this 4-manifold can even be a ball with handles of index $2$, by @thm:hndl-lickorish-wallace. The first number where $\mathfrak{N}_n$ is not zero for odd $n$ is $5$. Dold gave a manifold for $x_i$ for each odd $i$ in the list [@dold1956].

::: example ex:cobd-dim-four (Dimension 4)
By part 1 $\mathfrak{N}_4$ has the basis $x_4 = [\mathbb{R}P^4]$ and $x_2^2 = [\mathbb{R}P^2 \times \mathbb{R}P^2]$. So it has four elements. By part 3 each closed oriented 4-manifold is oriented cobordant to a disjoint union of copies of $\mathbb{C}P^2$ or of $-\mathbb{C}P^2$. How many? The next section finds the number: it is the signature.
:::

::: check chk:cobd-thom
1. What is the Thom space of the trivial line bundle over a circle, and of the Möbius bundle?
2. In @eq:cobd-thom-map the manifold is a sphere $S^n \subset \mathbb{R}^{n+1} \subset \mathbb{R}^{n+k}$. Is $c_M$ homotopic to a constant map if $k \geq n + 2$?
3. Where does the proof of @thm:cobd-thom use $k \geq n + 2$, and where $N \geq n + k + 1$?
:::
