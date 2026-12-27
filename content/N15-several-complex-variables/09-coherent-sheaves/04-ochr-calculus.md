---
title: Calculus with coherent sheaves
---

By Oka's theorem the sheaves $\mathcal{O}_X^p$ are coherent. The next theorem produces many more coherent sheaves from them. It holds for each sheaf of commutative rings, and its proof only moves finite lists.

::: theorem thm:ochr-serre (Two of three) {lean="none: rests on def:ochr-coherent"}
Let $\mathcal{A}$ be a sheaf of commutative rings on a topological space $X$, and let
$$ 0 \longrightarrow \mathcal{F} \longrightarrow \mathcal{G} \xrightarrow{\ \beta\ } \mathcal{H} \longrightarrow 0 $$ {#eq:ochr-exact}
be an exact sequence of sheaves of $\mathcal{A}$-modules. If two of the three sheaves are coherent, then the third is coherent too.
:::

::: proof
We regard $\mathcal{F}$ as the kernel of $\beta$. Let $a \in X$. We work on open neighborhoods of $a$ and shrink them finitely many times.

*(a) Let $\mathcal{G}$ and $\mathcal{H}$ be coherent.* Let $g_1, \dots, g_p$ generate $\mathcal{G}$ near $a$. Since $\mathcal{H}$ is coherent, there are generators $c_1, \dots, c_s$ of $\mathcal{R}(\beta g_1, \dots, \beta g_p)$ near $a$. We write $c_l = (c_{l1}, \dots, c_{lp})$ and put

$$ f_l = \sum_i c_{li}g_i \qquad (l = 1, \dots, s) . $$ {#eq:ochr-transfer}

Then $\beta f_l = 0$, so $f_l$ is a section of $\mathcal{F}$. An element of $\mathcal{F}_x$ is a sum $\sum_i a_ig_i$ with $\sum_i a_i \, \beta g_i = 0$. So $a = \sum_l b_lc_l$ with $b_l \in \mathcal{A}_x$, and the element is $\sum_l b_lf_l$. Hence $\mathcal{F}$ is of finite type. Sections of $\mathcal{F}$ over $U$ are also sections of $\mathcal{G}$, with the same relations. So their sheaf of relations is of finite type.

*(b) Let $\mathcal{F}$ and $\mathcal{G}$ be coherent.* The images of generators of $\mathcal{G}$ generate $\mathcal{H}$. Let $h_1, \dots, h_p$ be sections of $\mathcal{H}$ near $a$. On a smaller neighborhood $h_i = \beta g_i$ with sections $g_i$ of $\mathcal{G}$. Let $f_1, \dots, f_q$ generate $\mathcal{F}$ near $a$. For $a_i \in \mathcal{A}_x$ we have $\sum_i a_ih_i = 0$ exactly if $\sum_i a_ig_i \in \mathcal{F}_x$, that is, exactly if there are $b_j \in \mathcal{A}_x$ with

$$ \sum_i a_ig_i + \sum_j b_jf_j = 0 . $$ {#eq:ochr-lift}

So $\mathcal{R}(h_1, \dots, h_p)$ is the image of $\mathcal{R}(g_1, \dots, g_p, f_1, \dots, f_q)$ under the projection to the first $p$ components. The second sheaf is of finite type, and so is its image.

*(c) Let $\mathcal{F}$ and $\mathcal{H}$ be coherent.* Near $a$ take generators of $\mathcal{F}$, and sections of $\mathcal{G}$ whose images generate $\mathcal{H}$. Together they generate $\mathcal{G}$. Now let $g_1, \dots, g_p$ be any sections of $\mathcal{G}$ near $a$. Let $c_1, \dots, c_s$ generate $\mathcal{R}(\beta g_1, \dots, \beta g_p)$ near $a$, and let $f_l \in \mathcal{F}$ be as in @eq:ochr-transfer. Let $d_1, \dots, d_t$ generate $\mathcal{R}(f_1, \dots, f_s)$ near $a$. If $\sum_i a_ig_i = 0$ at $x$, then $a = \sum_l b_lc_l$ as in (a), and $0 = \sum_l b_lf_l$. So $b$ is a combination of $d_1, \dots, d_t$. Hence the $t$ vectors $\sum_l d_{ml}c_l$ generate $\mathcal{R}(g_1, \dots, g_p)$ near $a$.
:::

::: figure fig:ochr-three {fig=n15-ochr-three width=1.0}
The three cases of @thm:ochr-serre. A full box is a sheaf known to be coherent. The arrows show how the finite lists move to the third sheaf.
:::

@fig:ochr-three shows the three cases. In (a) the relations of $\mathcal{H}$ become generators of $\mathcal{F}$. In (b) the generators of $\mathcal{F}$ become relations of $\mathcal{H}$.

From now on $X$ is a complex manifold and $\mathcal{A} = \mathcal{O} = \mathcal{O}_X$. Let $\mathcal{F}$ and $\mathcal{G}$ be sheaves of $\mathcal{O}$-modules. The *sheaf tensor product* $\mathcal{F} \otimes \mathcal{G}$ is the sheaf associated with $U \mapsto \mathcal{F}(U) \otimes_{\mathcal{O}(U)} \mathcal{G}(U)$. Its stalks are $\mathcal{F}_x \otimes_{\mathcal{O}_x} \mathcal{G}_x$. The *sheaf Hom* $\mathcal{H}om(\mathcal{F}, \mathcal{G})$ has over $U$ the homomorphisms $\mathcal{F}|_U \to \mathcal{G}|_U$. The *annihilator* $\operatorname{Ann} \mathcal{F} \subseteq \mathcal{O}$ consists of the functions $h$ with $h\mathcal{F} = 0$. For a subsheaf $\mathcal{F} \subseteq \mathcal{G}$ and $g \in \mathcal{O}(X)$ let $(\mathcal{F} : g) \subseteq \mathcal{G}$ be the sheaf of the sections $s$ of $\mathcal{G}$ with $gs \in \mathcal{F}$.

::: corollary cor:ochr-calculus (Rules for coherent sheaves) {lean="none: rests on thm:ochr-serre and thm:ochr-oka"}
Let $\mathcal{F}$ and $\mathcal{G}$ be coherent sheaves on $X$.

1. Each subsheaf of finite type of $\mathcal{G}$ is coherent.
2. The kernel, the image and the cokernel of each homomorphism $\mathcal{F} \to \mathcal{G}$ are coherent.
3. $\mathcal{F} \oplus \mathcal{G}$ is coherent. If $\mathcal{F}$ and $\mathcal{F}'$ are coherent subsheaves of $\mathcal{G}$, then $\mathcal{F} + \mathcal{F}'$ and $\mathcal{F} \cap \mathcal{F}'$ are coherent.
4. A sheaf of $\mathcal{O}$-modules is coherent exactly if near each point there is an exact sequence $\mathcal{O}^q \to \mathcal{O}^p \to \mathcal{F} \to 0$.
5. $\mathcal{F} \otimes \mathcal{G}$ and $\mathcal{H}om(\mathcal{F}, \mathcal{G})$ are coherent. The stalk of $\mathcal{H}om(\mathcal{F}, \mathcal{G})$ at $x$ is $\operatorname{Hom}(\mathcal{F}_x, \mathcal{G}_x)$.
6. $\operatorname{Ann} \mathcal{F}$ is coherent, with the stalk $\operatorname{Ann} \mathcal{F}_x$ at $x$. For a coherent subsheaf $\mathcal{F} \subseteq \mathcal{G}$ and $g \in \mathcal{O}(X)$ the sheaf $(\mathcal{F} : g)$ is coherent.
7. In the situation of part 6 each point $a \in X$ has a neighborhood $U$ and a number $N_0$ with $(\mathcal{F} : g^N) = (\mathcal{F} : g^{N_0})$ on $U$ for all $N \ge N_0$.
:::

::: proof
1. Sections of the subsheaf are sections of $\mathcal{G}$ with the same relations.
2. The image of $\mathcal{F}$ is a subsheaf of finite type of $\mathcal{G}$, so it is coherent by part 1. Now use @thm:ochr-serre for $0 \to \ker \to \mathcal{F} \to \operatorname{im} \to 0$ and for $0 \to \operatorname{im} \to \mathcal{G} \to \operatorname{coker} \to 0$.
3. Use $0 \to \mathcal{F} \to \mathcal{F} \oplus \mathcal{G} \to \mathcal{G} \to 0$ and @thm:ochr-serre. The sum $\mathcal{F} + \mathcal{F}'$ is the image of $\mathcal{F} \oplus \mathcal{F}' \to \mathcal{G}$, and $\mathcal{F} \cap \mathcal{F}'$ is the kernel of $\mathcal{F} \to \mathcal{G}/\mathcal{F}'$.
4. A coherent sheaf has such sequences by @eq:ochr-presentation. Conversely $\mathcal{O}^q$ and $\mathcal{O}^p$ are coherent by @thm:ochr-oka, and part 2 applies to the cokernel.
5. Near a given point let $\mathcal{F}$ be the cokernel of $M = (M_{ij}) : \mathcal{O}^q \to \mathcal{O}^p$, with generators $s_1, \dots, s_p$. The tensor product of modules is right exact, so $\mathcal{F} \otimes \mathcal{G}$ is the cokernel of $M : \mathcal{G}^q \to \mathcal{G}^p$. Let $V$ be open. A homomorphism $\mathcal{F}|_V \to \mathcal{G}|_V$ is determined by the images $g_i \in \mathcal{G}(V)$ of the $s_i$. A tuple $(g_i)$ belongs to a homomorphism exactly if $\sum_i M_{ij}g_i = 0$ for all $j$. So $\mathcal{H}om(\mathcal{F}, \mathcal{G})$ is the kernel of the transpose $M^T : \mathcal{G}^p \to \mathcal{G}^q$. The same argument for modules shows that the kernel of $M^T : \mathcal{G}_x^p \to \mathcal{G}_x^q$ is $\operatorname{Hom}(\mathcal{F}_x, \mathcal{G}_x)$.
6. With generators $s_1, \dots, s_p$ near a point, $\operatorname{Ann} \mathcal{F}$ is the kernel of $\mathcal{O} \to \mathcal{F}^p$, $h \mapsto (hs_1, \dots, hs_p)$. Its stalk consists of the germs that annihilate the generators of $\mathcal{F}_x$. The sheaf $(\mathcal{F} : g)$ is the kernel of $\mathcal{G} \to \mathcal{G}/\mathcal{F}$, $s \mapsto gs$.
7. The sheaves $(\mathcal{F} : g^N)$ increase with $N$. The module $\mathcal{G}_a$ is finitely generated over the Noetherian ring $\mathcal{O}_a$, so the chain of the stalks at $a$ becomes constant, say from $N_0$ on. By part 3 of @lem:ochr-near $(\mathcal{F} : g^{N_0}) = (\mathcal{F} : g^{N_0 + 1})$ on a neighborhood $U$ of $a$. Since $(\mathcal{F} : g^{N + 1}) = \bigl((\mathcal{F} : g^N) : g\bigr)$, the chain is constant on $U$ from $N_0$ on.
:::

Part 7 contains a finiteness that the stalks do not give: one number $N_0$ serves for all points of $U$.

A coherent sheaf has a number at each point. The *fiber* of $\mathcal{F}$ at $x$ is the vector space $\mathcal{F}(x) = \mathcal{F}_x/\mathfrak{m}_x\mathcal{F}_x$. By Nakayama's lemma (@thm:jrad-nakayama, @cor:jrad-lift-generators) its dimension is the least number of generators of $\mathcal{F}_x$. The *support* of $\mathcal{F}$ is the set of the points $x$ with $\mathcal{F}_x \ne 0$.

::: proposition prop:ochr-support (The support is analytic) {lean="none: rests on cor:ochr-calculus"}
Let $\mathcal{F}$ be a coherent sheaf on $X$. Near a given point let it be the cokernel of a matrix $M : \mathcal{O}^q \to \mathcal{O}^p$.

1. Near this point $\dim \mathcal{F}(x) = p - \operatorname{rank} M(x)$. For each $s$ the set $\{x \in X : \dim \mathcal{F}(x) \ge s\}$ is an analytic set in $X$.
2. The support of $\mathcal{F}$ is the set $\{x : \dim \mathcal{F}(x) \ge 1\}$. It is also the set of the common zeros of the functions in $\operatorname{Ann} \mathcal{F}$. For $p = q$ it is near the point the set $\{\det M = 0\}$.
:::

::: proof
1. The columns of $M$ generate the image of $M$ at $x$. So $\mathcal{F}(x)$ is the quotient of $\mathbb{C}^p = \mathcal{O}_x^p/\mathfrak{m}_x\mathcal{O}_x^p$ by the space of the columns of $M(x)$. Its dimension is $p - \operatorname{rank} M(x)$. It is at least $s$ exactly if $\operatorname{rank} M(x) \le p - s$. For $1 \le s \le p$ this means that all minors of $M$ of size $p - s + 1$ vanish at $x$. For $s \le 0$ the set is everything, and for $s > p$ it is empty. So near each point the set is given by finitely many holomorphic equations.
2. By Nakayama's lemma $\mathcal{F}_x = 0$ exactly if $\mathcal{F}(x) = 0$. All functions in $(\operatorname{Ann} \mathcal{F})_x = \operatorname{Ann} \mathcal{F}_x$ vanish at $x$ exactly if this ideal is not $\mathcal{O}_x$, that is, exactly if $\mathcal{F}_x \ne 0$. For $p = q$ we have $\operatorname{rank} M(x) < p$ exactly if $\det M(x) = 0$.
:::

::: example ex:ochr-support (A sheaf on the cusp)
Let $\mathcal{F}$ be the cokernel of
$$ M = \begin{pmatrix} w & z^2 \\ z & w \end{pmatrix} : \mathcal{O}^2 \to \mathcal{O}^2 , \qquad \det M = w^2 - z^3 . $$ {#eq:ochr-cusp-matrix}
So the support is the cusp $w^2 = z^3$. The rank of $M(x)$ is 2 off the cusp. On the cusp it is 1, except at $(0, 0)$, where $M(0, 0) = 0$. So $\dim \mathcal{F}(x)$ is $0$, $1$ or $2$ in the three cases, as in @fig:ochr-support.

The sheaf has another description. Let $t \mapsto (t^2, t^3)$ be the parametrization of the cusp. We send $e_1$ to $1$ and $e_2$ to $-t$. The columns of $M$ go to $t^3 - t^2 \cdot t = 0$ and to $(t^2)^2 - t^3 \cdot t = 0$. So $\mathcal{F}$ describes the functions of $t$ as a module over the functions of $z = t^2$ and $w = t^3$. At the corner two generators are necessary, $1$ and $t$. An exercise shows that this is an isomorphism (@exr:ochr-normalization).
:::

::: figure fig:ochr-support {fig=n15-ochr-support width=0.7}
The real points of the cusp $w^2 = z^3$ with the numbers $\dim \mathcal{F}(x)$ of the sheaf in @ex:ochr-support.
:::

The number $\dim \mathcal{F}(x)$ can only go up at special points: near $a$ it is at most $\dim \mathcal{F}(a)$. The sheaf is *locally free* at $x$ if $\mathcal{F}|_U \cong \mathcal{O}_U^r$ on a neighborhood $U$ of $x$, for some $r \ge 0$.

::: proposition prop:ochr-free (The points where a sheaf is locally free) {lean="none: rests on prop:ochr-support"}
Let $X$ be connected, let $\mathcal{F}$ be a coherent sheaf on $X$, and let $r$ be the least value of $\dim \mathcal{F}(x)$ for $x \in X$. For a point $x$ the following conditions are equivalent:

1. $\mathcal{F}$ is locally free at $x$;
2. the module $\mathcal{F}_x$ is free over $\mathcal{O}_x$;
3. $\dim \mathcal{F}(x) = r$.

The other points form an analytic set in $X$ without interior points.
:::

::: proof
*The set $B = \{x : \dim \mathcal{F}(x) \ge r + 1\}$.* It is analytic by @prop:ochr-support, and $B \ne X$. Suppose that $B$ has interior points. Let $x$ be in the closure of the set $B^{\circ}$ of the interior points, and let $V$ be a neighborhood of $x$ that is a ball in a chart. Then $B$ contains a non-empty open subset of $V$. By @lem:aset-identity $V \subseteq B$, so $x \in B^{\circ}$. Hence $B^{\circ}$ is open and closed. Since $X$ is connected, $B = X$, and this is a contradiction.

*From 1 to 2.* The stalk of $\mathcal{O}_U^r$ at $x$ is $\mathcal{O}_x^r$.

*From 2 to 3.* Let $\mathcal{F}_x \cong \mathcal{O}_x^m$. The images of the $e_i$ are sections near $x$. They give a homomorphism $\mathcal{O}^m \to \mathcal{F}$ near $x$, whose kernel and cokernel are coherent with stalk $0$ at $x$. By part 2 of @lem:ochr-near both are $0$ near $x$, so $\mathcal{F} \cong \mathcal{O}^m$ near $x$. Hence $\dim \mathcal{F}(y) = m$ for all $y$ near $x$. Since $B$ has no interior points, some of these $y$ are not in $B$. So $m = r$.

*From 3 to 1.* Let $s_1, \dots, s_r$ be sections near $x$ whose germs generate $\mathcal{F}_x$. They generate $\mathcal{F}$ on a neighborhood $U$ of $x$ by @lem:ochr-near. Let $(a_1, \dots, a_r)$ be a relation between them at a point $y \in U$, and suppose $a_i \ne 0$. Then there is a point $y' \in U$ near $y$ with $a_i(y') \ne 0$. There $a_i$ is a unit, so the germ of $s_i$ is a combination of the others, and $\dim \mathcal{F}(y') \le r - 1$. This contradicts the choice of $r$. So there are no relations but $0$, and $\mathcal{O}_U^r \cong \mathcal{F}|_U$.
:::

In @ex:ochr-support we have $r = 0$, and $\mathcal{F}$ is locally free off the cusp. The ideal sheaf $\mathcal{I}$ of the functions on $\mathbb{C}^2$ with $f(0) = 0$ is generated by $z$ and $w$ with the one relation $(w, -z)$. So $\dim \mathcal{I}(x) = 2 - \operatorname{rank}(w, -z)$, and this is $1$ for $x \ne 0$ and $2$ at $0$. The sheaf is free off the origin and not at the origin.

::: check chk:ochr-calculus
1. Let $\mathcal{F} = (z^2w) \subseteq \mathcal{O}$ on $\mathbb{C}^2$ and $g = w$. Find $(\mathcal{F} : g^N)$ for all $N \ge 0$, and the smallest $N_0$ in part 7 of @cor:ochr-calculus near $0$ and near $(0, 1)$.
2. Let $\mathcal{F}$ be the cokernel of the diagonal matrix with the entries $z$ and $w$ on $\mathbb{C}^2$. Find $\dim \mathcal{F}(x)$ at each point, the support and the annihilator.
:::
