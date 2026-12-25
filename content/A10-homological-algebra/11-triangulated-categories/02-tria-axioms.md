---
title: The axioms
---

## Triangles

Let $\mathcal{T}$ be an additive category with an additive automorphism $X \mapsto X[1]$, the *shift*. Its powers are $X \mapsto X[n]$ for $n \in \mathbb{Z}$. A *triangle* $(u, v, w)$ is a sequence
$$ X \xrightarrow{\ u\ } Y \xrightarrow{\ v\ } Z \xrightarrow{\ w\ } X[1] . $$ {#eq:tria-triangle}
We call $Z$ its *third object*. A morphism to a second triangle $(u', v', w')$ is a triple $(a, b, c)$ of morphisms $X \to X'$, $Y \to Y'$ and $Z \to Z'$ with $bu = u'a$, $cv = v'b$ and $a[1]w = w'c$.

::: definition def:tria-triangulated (Triangulated category)
A **triangulated category** is an additive category $\mathcal{T}$ with a shift and a class of triangles, the **distinguished triangles**, such that four axioms hold.

- **TR1.** A triangle that is isomorphic to a distinguished triangle is distinguished. The triangle $X \xrightarrow{1} X \to 0 \to X[1]$ is distinguished. Every morphism $u\colon X \to Y$ is the first morphism of a distinguished triangle.
- **TR2.** A triangle $(u, v, w)$ is distinguished exactly when $(v, w, -u[1])$ is distinguished.
- **TR3.** Let $(u, v, w)$ and $(u', v', w')$ be distinguished, and let $a$ and $b$ satisfy $bu = u'a$. Then there is a $c$ such that $(a, b, c)$ is a morphism of triangles.
- **TR4.** Let $u\colon X \to Y$ and $v\colon Y \to Z$ have the distinguished triangles
$$ X \xrightarrow{u} Y \xrightarrow{i} P \xrightarrow{p} X[1], \qquad Y \xrightarrow{v} Z \xrightarrow{j} Q \xrightarrow{q} Y[1], \qquad X \xrightarrow{vu} Z \xrightarrow{k} R \xrightarrow{r} X[1] . $$ {#eq:tria-three}
Then there are $f\colon P \to R$ and $g\colon R \to Q$ with
$$ fi = kv, \qquad rf = p, \qquad gk = j, \qquad qg = u[1]\,r , $$ {#eq:tria-octahedron}
such that the triangle $P \xrightarrow{f} R \xrightarrow{g} Q \xrightarrow{i[1]q} P[1]$ is distinguished.
:::

::: lean def:tria-triangulated
:::

TR4 is the **octahedral axiom**. @fig:tria-triangle shows a triangle that turns by TR2, and @fig:tria-fill shows TR3.

::: figure fig:tria-triangle {fig=a10-tria-triangle width=0.95}
A distinguished triangle and its rotations. Left: the triangle, where the marked arrow $w$ goes to $X[1]$. Right: the same objects on a helix. Three steps go once around and add $1$ to the shift. Three neighboring arrows are a distinguished triangle, up to the signs of TR2.
:::

::: figure fig:tria-fill {fig=a10-tria-fill width=0.85}
The axiom TR3. The left square commutes, and the axiom gives an arrow $c$ that makes the two other squares commute. It does not say that $c$ is unique.
:::

What does TR4 say? If $X \subseteq Y \subseteq Z$ are vector spaces, then $P = Y/X$, $Q = Z/Y$ and $R = Z/X$. The fourth triangle says $(Z/X)/(Y/X) \cong Z/Y$, which is the third isomorphism theorem (@fig:tria-quotients). In $\mathcal{T}$ the third object of a triangle replaces the quotient. The six objects are the corners of an octahedron (@fig:tria-octahedron).

::: figure fig:tria-octahedron {fig=a10-tria-octahedron width=0.9}
The octahedron of $u$ and $v$. The marked arrows go to a shift by $1$. Of the eight faces, four are distinguished triangles, and they are colored. The other four commute: the face of $u$ and $v$, the faces of $rf = p$ and $gk = j$, and the face that defines $Q \to P[1]$. The two other equations compare two paths from $Y$ to $R$ and two paths from $R$ to $Y[1]$.
:::

::: figure fig:tria-quotients {fig=a10-tria-quotients width=0.85}
Three nested subspaces of dimension $2$, $3$ and $5$. Each row marks one subquotient. The basis of $R = Z/X$ is the basis of $P = Y/X$ followed by the basis of $Q = Z/Y$.
:::

## First consequences

::: proposition prop:tria-composites (Composites are zero)
In a distinguished triangle, $vu = 0$, $wv = 0$ and $u[1]w = 0$.
:::

::: lean prop:tria-composites
:::

The proof is @exr:tria-composites.

::: proposition prop:tria-long-exact (Long exact sequences)
Let $(u, v, w)$ be a distinguished triangle and let $W$ be an object of $\mathcal{T}$. The sequences of abelian groups
$$ \cdots \to \operatorname{Hom}(W, X[n]) \to \operatorname{Hom}(W, Y[n]) \to \operatorname{Hom}(W, Z[n]) \to \operatorname{Hom}(W, X[n+1]) \to \cdots $$ {#eq:tria-hom-out}
$$ \cdots \to \operatorname{Hom}(X[n+1], W) \to \operatorname{Hom}(Z[n], W) \to \operatorname{Hom}(Y[n], W) \to \operatorname{Hom}(X[n], W) \to \cdots $$ {#eq:tria-hom-into}
are exact.
:::

::: proof
By TR2 each place of a sequence is the middle place of another distinguished triangle. The signs change neither kernels nor images. So we need exactness at $\operatorname{Hom}(W, Y)$ and at $\operatorname{Hom}(Y, W)$ only. The composites are $0$ by @prop:tria-composites.

Let $b\colon W \to Y$ satisfy $vb = 0$. By TR1 and TR2 the triangle $W \to 0 \to W[1] \xrightarrow{-1} W[1]$ is distinguished, and so is $(v, w, -u[1])$. Since $vb = 0$, TR3 gives a morphism from the first to the second that begins with $b$ and $0\colon 0 \to Z$. Its third part $c\colon W[1] \to X[1]$ satisfies $-u[1]c = -b[1]$. So $b = u\,c[-1]$.

Let $b\colon Y \to W$ satisfy $bu = 0$. By TR1 and TR2 the triangle $0 \to W \xrightarrow{1} W \to 0$ is distinguished. TR3 with $X \to 0$ and $b$ gives a $c\colon Z \to W$ with $cv = b$.
:::

::: lean prop:tria-long-exact
:::

::: proposition prop:tria-five (The third object)
1. Let $(a, b, c)$ be a morphism of distinguished triangles. If $a$ and $b$ are isomorphisms, so is $c$.
2. The third object of a distinguished triangle on $u$ is unique up to isomorphism.
3. In a distinguished triangle $u$ is an isomorphism exactly when $Z = 0$.
:::

::: proof
1. Apply $\operatorname{Hom}(W, -)$. By @prop:tria-long-exact and the five lemma (@thm:chcx-five), $\operatorname{Hom}(W, c)$ is bijective for each $W$. So $c$ is an isomorphism by @thm:yon-embedding.
2. TR3 with $a = 1$ and $b = 1$ gives a morphism between two such triangles, and part 1 applies.
3. If $Z = 0$, then $\operatorname{Hom}(W, u)$ is bijective for each $W$ by @eq:tria-hom-out. If $u$ is an isomorphism, then $(1, u)$ extends to a morphism from the triangle of $1_X$ to $(u, v, w)$, and $0 \cong Z$ by part 1.
:::

::: lean prop:tria-five
:::

The isomorphism in part 2 is not unique, because $c$ in TR3 is not unique. @sec:tria-limits shows that this is a real loss.

::: proposition prop:tria-mono-splits (Every mono splits) {lean="none: this library has not stated the retraction and the section yet"}
For a distinguished triangle $(u, v, w)$ these are equivalent: $u$ is mono; $w = 0$; there is an $r\colon Y \to X$ with $ru = 1$; there is an $s\colon Z \to Y$ with $vs = 1$.
:::

The proof is @exr:tria-mono-splits. Then $Y \cong X \oplus Z$ by @exr:tria-split. So a category that is abelian and triangulated is semisimple (@exr:tria-semisimple).

::: check chk:tria-axioms
1. Which triangle do you get from $X \to 0 \to X[1] \xrightarrow{1} X[1]$ when you turn it back by one step?
2. In TR4 let $v$ be an isomorphism. What are $Q$, $f$ and $g$?
3. Let $\operatorname{Hom}(W, X[n]) = 0$ for all $n$. What does @prop:tria-long-exact say about $Y$ and $Z$?
:::
