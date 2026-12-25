---
title: Stalks and germs
---

This section takes the filtered colimit of a presheaf over the open sets around a point. The result, the stalk, sees only what happens near the point, and stalks detect the isomorphisms of sheaves.

## The stalk at a point

Let $x$ be a point of $X$. The open sets that contain $x$, with the reversed inclusions, form a filtered category (@def:lim-filtered). Two of them, $U$ and $V$, both contain $U \cap V$, and there is at most one morphism between two objects.

::: definition def:shv-stalk (Stalk and germ)
Let $F$ be a presheaf on $X$ and $x \in X$. The **stalk** of $F$ at $x$ is the filtered colimit $F_x = \operatorname{colim}_{U \ni x} F(U)$ over the open sets $U$ that contain $x$. The image of a section $s \in F(U)$ in $F_x$ is the **germ** $[s]_x$ of $s$ at $x$.
:::

::: lean def:shv-stalk
:::

By @prop:lim-filtered-set, the stalk is the set of the sections over open sets around $x$, up to agreement near $x$:
$$ [s]_x = [t]_x \iff s|_W = t|_W \text{ for some open set } W \text{ with } x \in W \subseteq U \cap V , \qquad s \in F(U), \ t \in F(V) . $$ {#eq:shv-germ}
Each element of $F_x$ is a germ, and $[s|_W]_x = [s]_x$ for $x \in W \subseteq U$. A morphism $\varphi \colon F \to G$ gives the map $\varphi_x \colon F_x \to G_x$ with $\varphi_x([s]_x) = [\varphi_U(s)]_x$, which is well defined by naturality. So the stalk at $x$ is a functor $\mathsf{PSh}(X) \to \mathsf{Set}$. For a presheaf of abelian groups, the stalk is an abelian group, since filtered colimits of abelian groups are computed on the underlying sets.

::: example ex:shv-stalks (Three kinds of stalk)
1. *Germs of functions.* For the sheaf $C$ on $\mathbb{R}$, two functions have the same germ at $0$ when they agree on an open interval around $0$. The value $[f]_0 \mapsto f(0)$ is a well-defined map $C_0 \to \mathbb{R}$. It is onto but not injective, as @fig:shv-stalk shows.
2. *Constants.* For the constant presheaf $P_A$, each open set around $x$ is nonempty and all the maps between them are identities. So $(P_A)_x = A$ for each $x$, on every space.
3. *Finite spaces.* In a finite space, the open set $U_x$ lies inside every open set around $x$, so it is a terminal object of the index category. A colimit over a category with a terminal object is the value there, so $F_x = F(U_x)$ and $[s]_x = s|_{U_x}$. For the presheaf $O$ on the span space, the stalks at $a$, $b$ and $c$ have $2$, $2$ and $5$ elements.
:::

::: figure fig:shv-stalk {fig=f6-shv-stalk width=0.95}
Germs of continuous functions at $0$. Left: the functions $|x|$ and $h(x) = \max(|x|, 2|x| - 1/2)$ agree on the open interval $(-1/2, 1/2)$, so they have the same germ at $0$, although they differ outside it. Right: the functions $|x|$ and $x^2$ both take the value $0$ at $0$, but $|x| > x^2$ for $0 < |x| < 1$. So they agree on no open interval around $0$, and their germs at $0$ differ.
:::

On a finite space the program computes stalks and germs by the third instance, with the functions `Stalk` and `Germ`.

::: algorithm alg:shv-stalks (Stalks and germs on a finite space)
1. for a point $x$, let $U_x$ be the smallest open set that contains $x$
2. return the stalk $F_x = F(U_x)$
3. for a section $s \in F(U)$ with $x \in U$, return the germ $[s]_x = s|_{U_x}$
:::

::: lean alg:shv-stalks
:::

## Sections are determined by germs

In a sheaf, a section is determined by its germs. In a presheaf it need not be.

::: proposition prop:shv-germs-equal (Germs determine sections)
Let $F$ be a sheaf on $X$, and let $s, t \in F(U)$ with $[s]_x = [t]_x$ for each $x \in U$. Then $s = t$.
:::

::: proof
For each $x \in U$, @eq:shv-germ gives an open set $W_x$ with $x \in W_x \subseteq U$ and $s|_{W_x} = t|_{W_x}$. The sets $W_x$ cover $U$, so locality gives $s = t$.
:::

::: lean prop:shv-germs-equal
:::

For the presheaf $F$ on the discrete space $\{p, q\}$ in @ex:shv-non-sheaves, with $F(\{p, q\}) = \{0, 1\}$, the stalks are points. So the two global sections have the same germs everywhere and are still different.

::: theorem thm:shv-stalks-iso (Stalks detect isomorphisms)
Let $\varphi \colon F \to G$ be a morphism of sheaves on $X$. Each $\varphi_U$ is injective exactly when each $\varphi_x$ is injective. The morphism $\varphi$ is an isomorphism exactly when each $\varphi_x$ is a bijection.
:::

::: proof
Let each $\varphi_U$ be injective. If $\varphi_x([s]_x) = \varphi_x([t]_x)$, then $\varphi_W(s|_W) = \varphi_W(t|_W)$ for an open set $W$ around $x$, so $s|_W = t|_W$ and $[s]_x = [t]_x$. Conversely, let each $\varphi_x$ be injective, and let $\varphi_U(s) = \varphi_U(t)$. Then $\varphi_x([s]_x) = \varphi_x([t]_x)$, so $[s]_x = [t]_x$ for each $x \in U$, and $s = t$ by @prop:shv-germs-equal.

An isomorphism gives bijections on stalks, since the stalk is a functor. Conversely, let each $\varphi_x$ be a bijection. Then each $\varphi_U$ is injective, and we show that it is onto. Let $t \in G(U)$. For each $x \in U$, $[t]_x = \varphi_x([s]_x)$ for some section $s$ near $x$. By @eq:shv-germ there are an open set $W_x$ around $x$ and $s^x \in F(W_x)$ with $\varphi_{W_x}(s^x) = t|_{W_x}$. On $W_x \cap W_y$ both $s^x$ and $s^y$ map to the restriction of $t$, so they agree there by injectivity. Gluing in $F$ gives $s \in F(U)$ with $s|_{W_x} = s^x$. Then $\varphi_U(s)$ and $t$ agree on each $W_x$, so they are equal by locality in $G$. The inverse maps form a natural transformation by @thm:fnt-componentwise-iso.
:::

::: lean thm:shv-stalks-iso
:::

::: example ex:shv-stalks-iso (Testing morphisms on stalks)
1. The inclusion $D \to C$ of the differentiable into the continuous functions on $\mathbb{R}$ is injective on stalks, and each $D(U) \to C(U)$ is injective. It is not onto on the stalk at $0$, since the germ of $|x|$ contains no differentiable function.
2. On the span space, the constant presheaf $P$ with the value $\{0, 1\}$ maps to the sheaf $Q$ of @prop:shv-finite with $Q(U_x) = \{0, 1\}$ for each $x$. The map is the identity on each $U_x$, so it is a bijection on stalks. Yet $P(\{a, b\})$ has $2$ elements and $Q(\{a, b\})$ has $4$, so the theorem needs $P$ to be a sheaf.
3. For the presheaf $F$ on $\{p, q\}$ above, the morphism from $F$ to the sheaf with a point over each open set is a bijection on stalks, but not on global sections.
:::

A morphism of sheaves that is onto on stalks need not be onto on sections. @prop:shv-exponential gives the standard instance, the exponential of complex functions.

::: check chk:shv-stalks
1. What is the stalk at $0$ of the presheaf $B$ of bounded continuous functions on $\mathbb{R}$, compared with the stalk of $C$?
2. On the Sierpiński space, what are the stalks of a sheaf $F$ at $0$ and at $1$?
3. Do the functions $0$ and $x \mapsto \max(0, x)$ have the same germ at $0$? At $-1$?
:::
