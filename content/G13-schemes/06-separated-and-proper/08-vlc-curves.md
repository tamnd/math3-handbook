---
title: Curves have no holes
---

## From a local ring to a neighbourhood

Let $C$ be a normal curve without one point, and let $X$ be proper. A morphism from the curve to $X$ is a moving point. The missing point has a discrete valuation ring as its local ring. So the criterion gives a limit there (@fig:vlc-extend).

::: figure fig:vlc-extend {fig=g13-vlc-extend width=0.95}
A morphism $u$ from a curve $C$ without the point $c$ to a proper scheme $X$. The valuative criterion gives the image of $c$ as a lift on $\operatorname{Spec}\mathcal{O}_{C,c}$. By @lem:vlc-spread the lift is defined on a neighbourhood $V$ of $c$. The picture shows real curves. It does not show the generic point, where $u$ and the lift agree.
:::

The criterion gives a morphism from $\operatorname{Spec}\mathcal{O}_{C,c}$ only. This scheme is smaller than each neighbourhood of $c$. Finite type is the condition that lets us leave it.

::: lemma lem:vlc-spread (Spreading out from a local ring) {lean="none: the proof is long and is left to a later pass"}
Let $C$ and $X$ be schemes over $S$, where $C$ is integral and $X$ is locally of finite type over $S$. Let $c \in C$, and let $h : \operatorname{Spec}\mathcal{O}_{C,c} \to X$ be an $S$-morphism. Then there are an open neighbourhood $V$ of $c$ and an $S$-morphism $v : V \to X$ that gives $h$ after composition with $\operatorname{Spec}\mathcal{O}_{C,c} \to V$.
:::

::: proof
Let $x$ be the image of the closed point under $h$, and let $s$ be the common image of $c$ and $x$ in $S$. Choose affine open neighbourhoods $\operatorname{Spec} D$ of $s$, $\operatorname{Spec} B$ of $x$ and $\operatorname{Spec} A$ of $c$, the last two over $\operatorname{Spec} D$. An open subset of $\operatorname{Spec}\mathcal{O}_{C,c}$ that contains the closed point is the whole space. So $h$ is given by a homomorphism $\varphi : B \to \mathcal{O}_{C,c}$ of $D$-algebras. By @def:mph-finite-type we can write $B = D[b_1, \dots, b_m]$. The ring $A$ is a domain, and $\mathcal{O}_{C,c}$ is its localization at a prime $\mathfrak{p}$. So there are $a_1, \dots, a_m \in A$ and $g \in A \setminus \mathfrak{p}$ with $\varphi(b_i) = a_i/g$. Then
$$ \varphi(B) \subseteq A_g \subseteq \mathcal{O}_{C,c} . $$ {#eq:vlc-spread}
Let $V = \operatorname{Spec} A_g$, and let $v$ be the morphism of $\varphi : B \to A_g$.
:::

## Extension over a missing point

A *normal curve* over a field $k$ is here an integral, normal and separated scheme of finite type and dimension $1$ over $k$.

::: theorem thm:vlc-extend (Morphisms from normal curves extend) {lean="none: the proof is long and is left to a later pass"}
Let $C$ be a normal curve over a field $k$, let $U$ be a nonempty open subscheme of $C$, and let $X$ be proper over $k$. Then each $k$-morphism $u : U \to X$ extends to exactly one $k$-morphism $C \to X$.
:::

::: proof
*Uniqueness.* The open set $U$ is dense in $C$, the scheme $C$ is reduced, and $X$ is separated. So part 1 of @prop:vlc-agree applies.

*A lift at each missing point.* Let $K$ be the function field of $C$, and let $c \in C \setminus U$. Then $c$ is not the generic point. The ring $O = \mathcal{O}_{C,c}$ is a Noetherian integrally closed domain with the fraction field $K$, and it is not a field. By @prop:mph-dimension its dimension is at most $1$, so it is $1$. By @thm:dede-dvr $O$ is a discrete valuation ring. The restriction of $u$ to the generic point is a morphism $a : \operatorname{Spec} K \to X$. With $\operatorname{Spec} O \to C \to \operatorname{Spec} k$ it is a valuative diagram for $X \to \operatorname{Spec} k$. Let $h_c : \operatorname{Spec} O \to X$ be its lift from @thm:vlc-proper. By @lem:vlc-spread it extends to a $k$-morphism $v_c : V_c \to X$ on a neighbourhood $V_c$ of $c$.

*Gluing.* The morphisms $u$ and $v_c$ all give $a$ at the generic point. Each intersection $U \cap V_c$ or $V_c \cap V_{c'}$ is an integral scheme with the same generic point. By part 2 of @prop:vlc-agree the morphisms agree there. So they glue to a morphism $C \to X$.
:::

The proof does not use that $C$ is separated. For the affine line with two origins, both origins are missing points of the line without them, and both get an image. It is the same image. By the uniqueness in the criterion, a morphism to a separated scheme cannot tell the origins apart.

The theorem extends @prop:cdiv-extend. There $k$ is algebraically closed, the curve is smooth and quasi-projective, and the target is projective. The proof there divides by the least power of a uniformizer. We did the same in @ex:vlc-projective-space, and the criterion now replaces the coordinates.

::: example ex:vlc-extend-fails (Each hypothesis is needed)
1. *The target is not proper.* The morphism $1/t$ from $\mathbb{A}^1_k \setminus \{0\}$ to $\mathbb{A}^1_k$ does not extend to $\mathbb{A}^1_k$. As a morphism to $\mathbb{P}^1_k$ it extends, with the value $\infty$ at $0$.
2. *The curve is not normal.* Let $2 \ne 0$ in $k$, and let $C$ be the curve $y^2 = x^2(x + 1)$ with the node $o = (0, 0)$. On $U = C \setminus \{o\}$ take $u = y/x$, as a morphism to $\mathbb{P}^1_k$. The morphism $n : \mathbb{A}^1_k \to C$, $s \mapsto (s^2 - 1, s(s^2 - 1))$, satisfies $u(n(s)) = s$ for $s \ne \pm 1$. If $u$ extends to $w : C \to \mathbb{P}^1_k$, then $w \circ n$ is the inclusion of $\mathbb{A}^1_k$, by @prop:vlc-agree. But $n(1) = n(-1) = o$, a contradiction. The two branches at the node have two limits.
3. *The dimension is $2$.* The morphism $(x : y)$ from the plane without the origin to $\mathbb{P}^1_k$ does not extend (@exr:vlc-plane). The local ring at the origin is normal, but it is not a valuation ring.
:::

## Integral points and rational points

In the proof of the theorem we used the field $k$ only to find discrete valuation rings. The primes of a Dedekind domain give them too.

::: proposition prop:vlc-dedekind (Rational points are integral points) {lean="none: the proof is long and is left to a later pass"}
Let $A$ be a [[dedekind-domain|Dedekind domain]] with the fraction field $K$, and let $X$ be proper over $\operatorname{Spec} A$. Then each point of $X$ with values in $K$ over $\operatorname{Spec} A$ extends to exactly one point with values in $A$:
$$ X(A) = X(K) . $$ {#eq:vlc-dedekind}
:::

::: proof
If $A = K$, there is nothing to prove. Let $A \ne K$ and $C = \operatorname{Spec} A$. The scheme $C$ is integral. Its local rings at the nonzero primes are discrete valuation rings by @prop:dede-local. So for each closed point the criterion gives a lift, and @lem:vlc-spread with $S = \operatorname{Spec} A$ extends the lift to a neighbourhood. These neighbourhoods cover $C$. The morphisms agree at the generic point, so they glue, and the result is unique, all by @prop:vlc-agree.
:::

For $A = \mathbb{Z}$ this says $X(\mathbb{Z}) = X(\mathbb{Q})$. So each rational point of a proper scheme over $\mathbb{Z}$ has a reduction modulo every prime $p$, by $X(\mathbb{Q}) = X(\mathbb{Z}) \to X(\mathbb{F}_p)$. @fig:vlc-reduction shows a rational point of $\mathbb{P}^1$ as a path through the fibres. For $\mathbb{A}^1_{\mathbb{Z}}$ the two sets are $\mathbb{Z}$ and $\mathbb{Q}$. A prime in the denominator is a hole, where the path leaves the affine line.

::: figure fig:vlc-reduction {fig=g13-vlc-reduction width=0.95}
The point $(2/3 : 4/5) = (5 : 6)$ of $\mathbb{P}^1(\mathbb{Q})$ over the primes to $13$. Each column shows the $p + 1$ points of $\mathbb{P}^1(\mathbb{F}_p)$, with the coordinate $u = b/a$ of $(a : b)$ and $\infty$ at the top. The marked points are the reductions. The path is at $\infty$ over $p = 5$ only. The line between the columns is a help for the eye, since $\operatorname{Spec}\mathbb{Z}$ has no points between the primes.
:::

## Adding the missing points

A scheme that is not proper may be a proper one with missing points. The affine line is $\mathbb{P}^1_k$ without $\infty$. An open subscheme of a proper scheme over $k$ is separated and of finite type over $k$. Nagata proved that nothing else is needed.

::: theorem thm:vlc-nagata (Compactification) {lean="none: the proof needs Nagata's compactification theorem, which Mathlib does not have"}
Let $S$ be a quasi-compact and quasi-separated scheme, and let $X \to S$ be separated and of finite type. Then there are a scheme $\overline{X}$ that is proper over $S$ and an open immersion $X \to \overline{X}$ over $S$.
:::

This is **Nagata's compactification theorem**. We do not prove it. The statement is [@stacksproject2026, Tag 0F41]. Nagata proved it first for varieties [@nagata1962b]. The scheme $\overline{X}$ is not unique: the plane is an open subscheme of $\mathbb{P}^2_k$ and of $\mathbb{P}^1_k \times_k \mathbb{P}^1_k$. For normal curves over $k$ there is at most one normal choice, up to isomorphism (@exr:vlc-curves-isomorphic).

::: check chk:vlc-curves
1. Extend the morphism $t \mapsto (t^2 : t^3 : t)$ from $\mathbb{A}^1_k \setminus \{0\}$ to $\mathbb{P}^2_k$ over $0$, and over $\infty$ in $\mathbb{P}^1_k$.
2. Let $C$ be a normal curve over $k$. Show that each element of the function field of $C$ gives a morphism $C \to \mathbb{P}^1_k$. Which morphism does not come from a function?
3. Why does @lem:vlc-spread need finite type? Look at $h = \mathrm{id}$ with $C = \mathbb{A}^1_k$ and $X = \operatorname{Spec} k[t]_{(t)}$.
4. Is $X(\mathbb{Z}) = X(\mathbb{Q})$ for $X = \operatorname{Spec}\mathbb{Z}[x]/(2x - 1)$? Which hypothesis fails?
:::
