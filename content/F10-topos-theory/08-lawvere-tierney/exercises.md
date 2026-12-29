---
title: Exercises
---

::: exercise exr:lawt-implies {level=1}
Let $u$ be a subobject of $1$. Show that $A \mapsto (u_X \Rightarrow A)$ is a universal closure operator, and so $u \Rightarrow {-}$ is an operator.
:::

::: exercise exr:lawt-or-empty {level=1}
For the operator $u \vee {-}$, find the closure of $0$ in $X$. When is $0$ closed in $X$?
:::

::: exercise exr:lawt-two-values {level=1}
In $\mathsf{Set}$, $\Omega = \{0, 1\}$. Find all maps $j \colon \Omega \to \Omega$ that satisfy the three rules, and name the subtopos of each.
:::

::: exercise exr:lawt-dense-graphs {level=1}
For $\neg\neg$ on graphs, show that a subgraph $A$ of $X$ is dense exactly when it contains all vertices of $X$.
:::

::: exercise exr:lawt-implication {level=2}
For an operator $j$ and subobjects $A, B$ of $X$, show that $\overline{A \Rightarrow B} \le (\overline{A} \Rightarrow \overline{B})$. For $u \vee {-}$ on $\mathsf{Sh}(\mathbb{R})$ with $u = (0, \infty)$, find $A$ and $B$ where the two sides differ.
:::

::: exercise exr:lawt-closed-union {level=2}
Show that the meet of two closed subobjects is closed. For $\neg\neg$ on $\mathsf{Sh}(\mathbb{R})$, show that $(0, 1)$ and $(1, 2)$ are closed in $1$ but their union is not.
:::

::: exercise exr:lawt-separated-graph {level=2}
Describe the separated graphs for $\neg\neg$. Give a separated graph that is not a sheaf, and compute its associated sheaf.
:::

::: exercise exr:lawt-omega-graphs {level=2}
Compute $\Omega_{\neg\neg}$ for graphs as a graph. Check that it is the complete graph on two vertices, which matches $\Omega = \{0, 1\}$ of $\mathsf{Set}$.
:::

::: exercise exr:lawt-boolean {level=2}
Let $j \ge \neg\neg$. Show that each $j$-closed subobject is $\neg\neg$-closed, and that $\mathsf{Sh}_j(\mathcal{E})$ is Boolean.
:::

::: exercise exr:lawt-point {level=2}
Let $x$ be a point of a space $X$, with the stalk point $p \colon \mathsf{Set} \to \mathsf{Sh}(X)$. Show that the closure of an open $U$ in $1$ for the operator of $p$ is $X$ if $x \in U$, and $X \setminus \overline{\{x\}}$ if $x \notin U$. If $\{x\}$ is closed, show that this is the closure for $u \vee {-}$ with $u = X \setminus \{x\}$.
:::

::: exercise exr:lawt-discrete {level=2}
Let $X$ be a space, and let $X_d$ be its set with the discrete topology. Show that the identity map $X_d \to X$ gives a geometric surjection $\mathsf{Sh}(X_d) \to \mathsf{Sh}(X)$.
:::

::: exercise exr:lawt-constant {level=2}
Let $\mathcal{E}$ be a Grothendieck topos that is not trivial, with $\gamma \colon \mathcal{E} \to \mathsf{Set}$ and $\gamma^\ast S = \coprod_S 1$. Show that $\gamma^\ast$ is faithful, so $\gamma$ is a surjection.
:::

::: exercise exr:lawt-set-operators {level=2}
Let $I$ be a set, viewed as a discrete category. Show that the operators on $\mathsf{PSh}(I) \simeq \mathsf{Set}^I$ correspond to the subsets of $I$, and describe each subtopos.
:::

::: exercise exr:lawt-join {level=3}
Let $\mathcal{C}$ be a small category. Show that each intersection of topologies on $\mathcal{C}$ is a topology, so that two topologies $J$ and $K$ have a join $J \vee K$. Show that a presheaf is a $(J \vee K)$-sheaf exactly when it is a $J$-sheaf and a $K$-sheaf.
:::

::: exercise exr:lawt-glue {level=3}
Let $u$ be a subobject of $1$. Let $\mathbf{o}$ and $\mathbf{c}$ be the associated sheaf functors for $u \Rightarrow {-}$ and $u \vee {-}$, with the units $\eta^{\mathbf{o}}$ and $\eta^{\mathbf{c}}$.

1. Show that each subobject $A$ of $X$ is the meet of its two closures. Compute both closures for $X = 1$ in $\mathsf{Sh}(\mathbb{R})$, $u = (0, \infty)$ and $A = (-1, 1)$.
2. Let $g \colon X \to Y$ be a map such that $\mathbf{o} g$ and $\mathbf{c} g$ are isomorphisms. Show that $g$ is an isomorphism.
3. Show that $X$ is the pullback of $\eta^{\mathbf{c}}_{\mathbf{o} X} \colon \mathbf{o} X \to \mathbf{c} \mathbf{o} X$ and $\mathbf{c} \eta^{\mathbf{o}}_X \colon \mathbf{c} X \to \mathbf{c} \mathbf{o} X$, with the projections $\eta^{\mathbf{o}}_X$ and $\eta^{\mathbf{c}}_X$.
:::

::: exercise exr:lawt-no-map {level=3}
Let $B$ be the regular open sets of $\mathbb{R}$. Show that $\mathsf{Sh}_{\neg\neg}(\mathsf{Sh}(\mathbb{R})) \simeq \mathsf{Sh}(B)$, and use @prop:gmor-no-points to show again that it has no point.
:::

::: exercise exr:lawt-orthogonal {level=4}
Let $s \colon \mathcal{F} \to \mathcal{G}$ be a surjection and $e \colon \mathcal{H} \to \mathcal{E}$ an embedding, and let $a \colon \mathcal{F} \to \mathcal{H}$ and $b \colon \mathcal{G} \to \mathcal{E}$ satisfy $e a \cong b s$. Show that there is $d \colon \mathcal{G} \to \mathcal{H}$ with $d s \cong a$ and $e d \cong b$. Steps: (a) show $j_{bs} = j_b$; (b) show $j_e \le j_{ea}$; (c) conclude that $b_\ast$ takes values in the $j_e$-sheaves, and define $d$.
:::

::: exercise exr:lawt-lean {level=2 lean=true}
In Lean with Mathlib, a `Nucleus` is a map $j$ that keeps binary meets, is idempotent and has $a \le j a$ for each $a$. Inside a topos the last rule follows from the three rules of @def:lawt-topology, because these hold at all stages. For one Heyting algebra it must be asked. Prove that $a \mapsto \neg\neg a$ is a nucleus on each Heyting algebra. Its fixed points are `Heyting.Regular`.
:::
