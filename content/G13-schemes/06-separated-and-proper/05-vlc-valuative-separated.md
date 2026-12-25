---
title: The criterion of separatedness
---

## Diagrams and lifts

We now replace $k[t]_{(t)}$ by any valuation ring, and the field $k$ by any base. Let $f : X \to S$ be a morphism. Let $R$ be a valuation ring with the fraction field $K$, and let $j : \operatorname{Spec} K \to \operatorname{Spec} R$ be the canonical morphism. A *valuative diagram* for $f$ consists of $R$ and two morphisms $a$ and $b$ with
$$ a : \operatorname{Spec} K \to X , \qquad b : \operatorname{Spec} R \to S , \qquad f \circ a = b \circ j . $$ {#eq:vlc-square}
A *lift* is a morphism $c : \operatorname{Spec} R \to X$ with $c \circ j = a$ and $f \circ c = b$ (@fig:vlc-square). So $a$ is a moving point of $X$, and $b$ is its shadow in $S$, which has a limit already. A lift is a limit in $X$ over the limit in $S$.

::: figure fig:vlc-square {fig=g13-vlc-square width=0.95}
A valuative diagram as a square, and its meaning. Left: the morphisms $a$, $b$, $f$ and $j$, with a lift $c$ as a dashed arrow. Right: the moving point $a$ in $X$ over the path $b$ in $S$. The path $b$ has an end point. The lift adds an end point in $X$ above it.
:::

If $R = K$, then $j$ is the identity, and $c = a$ is the only lift. In general we count lifts. The next lemma says that the count does not change when we change the base.

::: lemma lem:vlc-lifts (Lifts and base change) {lean="none: the proof is long and is left to a later pass"}
Let $f' : X' \to S'$ be the base change of $f : X \to S$ along $g : S' \to S$, and let $p : X' \to X$ be the projection. Let $(a', b')$ be a valuative diagram for $f'$. Then $(p \circ a', g \circ b')$ is a valuative diagram for $f$, and $c' \mapsto p \circ c'$ is a bijection from the lifts of the first diagram to the lifts of the second.
:::

::: proof
We have $f \circ p \circ a' = g \circ f' \circ a' = g \circ b' \circ j$, so the second pair is a diagram. If $c'$ is a lift of the first one, then $p \circ c'$ is a lift of the second one. Conversely let $c$ be a lift of the second diagram. By the universal property there is exactly one $c' : \operatorname{Spec} R \to X'$ with $p \circ c' = c$ and $f' \circ c' = b'$. The morphisms $c' \circ j$ and $a'$ have the same composites with $p$ and with $f'$, so they are equal. So $c'$ is a lift, and it is the only one over $c$.
:::

So the conditions "every diagram has at most one lift" and "every diagram has at least one lift" are kept under base change. By the lemma for $S' = \operatorname{Spec} R$ and $g = b$, the lifts of a diagram are the sections of $X_R = X \times_S \operatorname{Spec} R \to \operatorname{Spec} R$ that extend a given section over $\operatorname{Spec} K$.

## The criterion

::: theorem thm:vlc-separated (Valuative criterion of separatedness)
Let $f : X \to S$ be a quasi-separated morphism. Then $f$ is separated if and only if every valuative diagram for $f$ has at most one lift.
:::

::: proof
*Separated gives at most one lift.* Let $c$ and $c'$ be lifts of $(a, b)$. Both are $S$-morphisms from $\operatorname{Spec} R$, and they agree after composition with $j$. The scheme $\operatorname{Spec} R$ is integral, and $\operatorname{Spec} K$ is the spectrum of the residue field at its generic point. By part 2 of @prop:vlc-agree $c = c'$.

*At most one lift gives separated.* By part 3 of @prop:vlc-diagonal we have to show that $\Delta_X(X)$ is closed. Since $f$ is quasi-separated, the morphism $\Delta_X$ is quasi-compact (@prop:vlc-quasi-separated). By @thm:vlc-closed-image it is enough that $\Delta_X(X)$ is stable under specialization.

Let $x \in X$, and let $z \in X \times_S X$ be a specialization of $z_0 = \Delta_X(x)$. By @prop:vlc-valuation with $K = \kappa(z_0)$ there are a valuation ring $R$ of $K$ and a morphism $h : \operatorname{Spec} R \to X \times_S X$. It maps the closed point to $z$, and $h \circ j$ is the canonical morphism $i_{z_0}$ of $z_0$. Let $c = p \circ h$ and $c' = q \circ h$, and let $b$ be the composite of $h$ with $X \times_S X \to S$. The point $z_0$ is the image of $x$, and $p \circ \Delta_X = \mathrm{id}_X$. So $\kappa(z_0) \to \kappa(x)$ is an isomorphism, and $i_{z_0}$ factors through $\Delta_X$. Therefore $c \circ j = c' \circ j$. Call this morphism $a$. Then $c$ and $c'$ are two lifts of the diagram $(a, b)$. By assumption $c = c'$, so $h = \Delta_X \circ c$. In particular $z = \Delta_X(x')$, where $x'$ is the image of the closed point under $c$.
:::

::: lean thm:vlc-separated
:::

We call this theorem the **valuative criterion of separatedness**. The first half of the proof does not use that $f$ is quasi-separated. In the second half the condition is needed only to make $\Delta_X$ quasi-compact. Every morphism from a locally Noetherian scheme is quasi-separated, so there you can forget the condition.

::: example ex:vlc-two-origins-again (The two origins again)
Let $X$ be the line with two origins over $k$, and $R = k[t]_{(t)}$. The point $a$ with the coordinate $t$ has the two lifts of @ex:vlc-three-schemes. So $X$ is not separated, and we did not compute a closure. In the proof $x$ is the generic point of $X$, and $z = (o_1, o_2)$. The closure of $z_0$ is the line $t = u$, and its local ring at $z$ is already the valuation ring $R$.
:::

::: example ex:vlc-not-quasi-separated (Without quasi-separated the criterion fails)
Let $A$ be the ring of the sequences $\mathbb{N} \to k$ that are constant from some place on. For each $n \in \mathbb{N}$ the sequences with $a_n = 0$ form a prime ideal, and so do the sequences with the final value $0$. We call these points $n$ and $\infty$.

*These are all points, and each local ring is $k$.* Let $\mathfrak{p}$ be a prime that is not a point $n$. The sequence $e_n$ with the entry $1$ at $n$ and $0$ elsewhere satisfies $e_n(1 - e_n) = 0$. If $1 - e_n \in \mathfrak{p}$, then $\mathfrak{p}$ contains the maximal ideal of $n$, since $a = a(1 - e_n)$ for $a_n = 0$. So $e_n \in \mathfrak{p}$ for all $n$. These elements generate the ideal of $\infty$, and it is maximal. If $a$ has the value $0$ at a point, then $a$ is killed by an idempotent with the value $1$ there. So $a$ is $0$ in the local ring, and the local ring is $k$.

Glue two copies of $\operatorname{Spec} A$ along the complement of $\infty$ by the identity, and call the result $X$. Its local rings are $k$, and it has no specializations except the trivial ones. Let $c : \operatorname{Spec} R \to X$ be a lift of a diagram over $\operatorname{Spec} k$, and let $x$ be the image of the closed point. Then the generic point has the image $x$ too, so $x$ is given by $a$. By @exr:schm-local-maps $c$ comes from a homomorphism $\mathcal{O}_{X,x} = k \to R$, and this is given by $b$. So there is at most one lift. But the two affine pieces meet in the infinite discrete set $\mathbb{N}$. It is not quasi-compact, so it is not affine. By @prop:vlc-affine-intersection $X$ is not separated over $k$.
:::

Valuation rings such as $k[t]_{(t)}$ are easier to handle than all valuation rings. For a locally Noetherian base they are enough. Let $S$ be locally Noetherian and $f : X \to S$ locally of finite type. If every valuative diagram with a *discrete* valuation ring $R$ has at most one lift, then $f$ is separated. We do not prove this here [@stacksproject2026, Tag 0207]. The proof is the same, with the sharper form of @thm:dede-existence for Noetherian rings.

::: check chk:vlc-valuative-separated
1. Why does a morphism $X \to S$ of affine schemes have at most one lift for each diagram? Argue with rings.
2. In the proof of @thm:vlc-separated, why can we not take for $R$ the local ring of $z$ on the closure of $z_0$?
3. Let every valuative diagram for $f : X \to S$ have at most one lift, and let $U$ be an open subscheme of $X$. Show that diagrams for $U \to S$ have at most one lift.
4. In @ex:vlc-not-quasi-separated find the closure of the diagonal in the product of the two pieces.
:::
