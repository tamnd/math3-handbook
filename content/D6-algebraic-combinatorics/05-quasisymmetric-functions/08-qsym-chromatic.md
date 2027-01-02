---
title: The chromatic symmetric function
---

A proper coloring of a graph uses each color some number of times. Stanley recorded these numbers in one symmetric function [@stanley1995]. In this section we expand it in the bases $p_\lambda$ and $F_\alpha$. Then we state the theorem of Stanley and Stembridge on its expansion in the basis $e_\lambda$.

## Colorings and the series $X_G$

Let $G$ be a finite simple graph with the vertex set $V$ and the edge set $E$, and let $n = \lvert V \rvert \ge 1$. A proper coloring of $G$ is a map $\kappa \colon V \to \{1, 2, 3, \dots\}$ with $\kappa(u) \ne \kappa(v)$ for each edge $uv$. Since $V$ is finite, $\kappa$ uses only finitely many colors, so it is a [[coloring]] as in @def:coloring.

::: definition def:qsym-chromatic (Chromatic symmetric function) {lean="none: Mathlib has no ring of symmetric functions in infinitely many variables"}
The **chromatic symmetric function** of $G$ is

$$ X_G = \sum_\kappa \prod_{v \in V} x_{\kappa(v)} , $$ {#eq:qsym-chromatic}

over all proper colorings $\kappa$ of $G$.
:::

A permutation of the colors maps proper colorings to proper colorings. So $X_G$ is symmetric, and it lies in $\Lambda^n$. The coefficient of $m_\lambda$ is the number of proper colorings that use the color $i$ exactly $\lambda_i$ times. The triangle has $X_G = 6 e_3$, since its three colors must differ. The path $a - b - c$ has $X_G = m_{21} + 6 m_{111} = e_{21} + 3 e_3$: the one repeated color must sit at $a$ and $c$.

The star with the center $0$ and the three leaves $1, 2, 3$ is also called the claw. @fig:qsym-star shows it with one proper coloring. Our program counts its colorings. It finds the coefficients $1$, $6$ and $24$ of $m_{31}$, $m_{211}$ and $m_{1111}$, and $0$ for $m_{22}$ and $m_4$. In the bases $e_\lambda$ and $p_\lambda$ this is

$$ X_G = e_{211} - 2 e_{22} + 5 e_{31} + 4 e_4 = p_{1111} - 3 p_{211} + 3 p_{31} - p_4 . $$ {#eq:qsym-claw}

::: figure fig:qsym-star {fig=d6-qsym-star width=0.97}
The star with three leaves. The center has the color $1$, and the leaves have the colors $2$, $2$, $3$. On the right is its chromatic symmetric function in the basis $e_\lambda$. The coefficient of $e_{22}$ is negative.
:::

## Three expansions

For $S \subseteq E$, the graph $(V, S)$ has the connected components $C_1, \dots, C_r$. Let $\lambda(S)$ be the partition of $n$ with the parts $\lvert C_1 \rvert, \dots, \lvert C_r \rvert$.

An orientation $o$ of $G$ directs each edge. It is acyclic if it has no directed cycle. Then $u <_o v$, if there is a directed path from $u$ to $v$, defines a poset $P_o$ on $V$. Here is the bijection of the next proof on one example. Color the path $a - b - c$ by $\kappa(a) = 2$, $\kappa(b) = 1$, $\kappa(c) = 3$, and direct each edge from the smaller color to the larger color. This gives $b \to a$ and $b \to c$, and $P_o$ is the poset $V$ of @fig:qsym-poset with $b$ at the bottom. The coloring increases strictly along $P_o$. Conversely, each map that increases strictly along $P_o$ is a proper coloring with this orientation.

::: theorem thm:qsym-chromatic (Expansions of the chromatic symmetric function) {lean="none: Mathlib has no ring of symmetric functions in infinitely many variables"}
Let $G$ be a finite simple graph with $n \ge 1$ vertices and the edge set $E$.

1. In the basis of power sums,
$$ X_G = \sum_{S \subseteq E} (-1)^{\lvert S \rvert} p_{\lambda(S)} . $$ {#eq:qsym-chromatic-p}
2. For each acyclic orientation $o$, choose a strict labeling $\theta_o$ of $P_o$. Then
$$ X_G = \sum_{o} K_{P_o, \theta_o} = \sum_o \sum_{w \in \mathcal{L}(P_o, \theta_o)} F_{n, \operatorname{Des}(w)} , $$ {#eq:qsym-chromatic-fund}
over the acyclic orientations $o$ of $G$. So $X_G$ has coefficients $\ge 0$ in the basis $F_\alpha$.
3. $\langle X_G, h_1^n \rangle = n!$.
:::

::: proof
The plan of the proof has four steps:

1. sum over all maps $V \to \{1, 2, \dots\}$ with signs, by inclusion and exclusion over the edges of one color;
2. match the proper colorings with pairs of an acyclic orientation and a strictly increasing map;
3. choose a strict labeling and apply the fundamental lemma;
4. read off the coefficient of $x_1 \cdots x_n$.

Step 1. For any map $\kappa \colon V \to \{1, 2, \dots\}$ let $S(\kappa)$ be the set of the edges whose ends have the same color. Then $\kappa$ is proper exactly when $S(\kappa) = \varnothing$. For a set $A$, $\sum_{S \subseteq A} (-1)^{\lvert S \rvert}$ is $1$ if $A = \varnothing$ and $0$ otherwise. So

$$ X_G = \sum_\kappa x^\kappa \sum_{S \subseteq S(\kappa)} (-1)^{\lvert S \rvert} = \sum_{S \subseteq E} (-1)^{\lvert S \rvert} \sum_{\kappa \colon S \subseteq S(\kappa)} x^\kappa , $$

with $x^\kappa = \prod_v x_{\kappa(v)}$. The condition $S \subseteq S(\kappa)$ says that $\kappa$ is constant on each component $C_i$ of $(V, S)$. Such maps choose one color for each component, so their sum is $\prod_i (x_1^{\lvert C_i \rvert} + x_2^{\lvert C_i \rvert} + \cdots) = p_{\lambda(S)}$. This proves part 1.

Step 2. Let $\kappa$ be proper, and direct each edge from the end with the smaller color to the end with the larger color. Colors increase strictly along each directed path, so this orientation $o$ is acyclic, and $u <_o v$ implies $\kappa(u) < \kappa(v)$. Conversely, let $o$ be acyclic and let $\kappa$ satisfy $\kappa(u) < \kappa(v)$ whenever $u <_o v$. The ends of each edge are comparable in $P_o$, so $\kappa$ is proper, and its orientation is $o$. Hence the proper colorings correspond one to one to the pairs $(o, \kappa)$ of this kind.

Step 3. A strict labeling of $P_o$ exists: take a linear extension $t_1, \dots, t_n$ of $P_o$ and put $\theta_o(t_j) = n + 1 - j$. For a strict labeling, the $(P_o, \theta_o)$-partitions are exactly the maps with $\kappa(u) < \kappa(v)$ whenever $u <_o v$. So step 2 gives $X_G = \sum_o K_{P_o, \theta_o}$, and @thm:qsym-fundamental-lemma expands each term. This proves part 2.

Step 4. By @def:hinn-hall-inner-product and the symmetry of the form (@cor:hinn-isometry), $\langle X_G, h_1^n \rangle$ is the coefficient of $m_{1 \cdots 1}$ in $X_G$, that is, the coefficient of $x_1 x_2 \cdots x_n$. It counts the proper colorings that use each of the colors $1, \dots, n$ once. Each bijection $V \to \{1, \dots, n\}$ is proper, so the count is $n!$.
:::

For the path $a - b - c$ there are four acyclic orientations. The two directed paths are chains with strict labelings, and each gives $F_{3, \{1, 2\}}$. The orientation with $b$ at the bottom gives the poset $V$ with a strict labeling, so $F_{3, \{1\}} + F_{3, \{1, 2\}}$. The orientation with $b$ at the top has the linear extensions $a, c, b$ and $c, a, b$. With $\theta(a), \theta(c), \theta(b) = 3, 2, 1$ they give the words $321$ and $231$. So

$$ X_G = F_{3, \{1\}} + F_{3, \{2\}} + 4 F_{3, \{1, 2\}} , $$

and the six terms agree with part 3. By @eq:qsym-shuffle-example this is $e_2 e_1 + 3 e_3$ again, since $e_2 = F_{2, \{1\}}$ and $e_3 = F_{3, \{1, 2\}}$. Part 3 also says that the numbers of linear extensions of the posets $P_o$ add up to $n!$, because each $F_{n, D}$ contains $x_1 \cdots x_n$ once. For the claw, @eq:qsym-claw gives $\langle X_G, h_1^4 \rangle = 24$. Part 1 gives its $p$-expansion from the empty set, three single edges, three pairs of edges and all three edges.

The package builds the poset of each acyclic orientation and labels it as in step 3.

```go file=examples/D6/quasi/graphs.go region=orientations
p := OrientationPoset(g.N, arcs)
ext := p.LinearExtensions()[0]
theta := make([]int, g.N)
for j, t := range ext {
    theta[t] = g.N - j
}
r = r.Add(p.ByLinearExtensions(theta), 1)
```

Its test compares this sum with a direct count of the colorings for all graphs on at most four given vertices.

## The theorem of Stanley and Stembridge

The claw shows that $X_G$ can have a negative coefficient in the basis $e_\lambda$. A class of graphs where this cannot happen comes from posets. The *incomparability graph* $\operatorname{inc}(P)$ of a finite poset $P$ has the vertex set $P$. It has an edge between $s \ne t$ when $s$ and $t$ are not comparable. Let $\mathbf{3} + \mathbf{1}$ be the poset made of a chain with three elements (@def:mob-chain) and one more element that is comparable with none of them. A poset $P$ is $(\mathbf{3} + \mathbf{1})$-free if no four elements of $P$ form a subposet isomorphic to $\mathbf{3} + \mathbf{1}$.

The claw is $\operatorname{inc}(\mathbf{3} + \mathbf{1})$. Indeed, the extra element is incomparable with the three others, and the three elements of the chain are comparable with each other. So the claw does not satisfy the condition of the next theorem, and @eq:qsym-claw does not contradict it.

::: theorem thm:qsym-stanley-stembridge (The Stanley-Stembridge theorem, stated) {lean="none: Mathlib has no ring of symmetric functions; stated without proof"}
Let $P$ be a finite $(\mathbf{3} + \mathbf{1})$-free poset. Then all coefficients of $X_{\operatorname{inc}(P)}$ in the basis $e_\lambda$ are $\ge 0$.
:::

Stanley and Stembridge stated the conjecture in a paper on immanants of Jacobi-Trudi matrices [@stanleystembridge1993, Conjecture 5.5]. Stanley gave it the form above, as a statement about $X_G$ [@stanley1995, Conjecture 5.1]. Let $\mathbf{2} + \mathbf{2}$ be the poset made of two chains with two elements each, with no relation between the chains. Guay-Paquet reduced the conjecture to the posets that are $(\mathbf{3} + \mathbf{1})$-free and $(\mathbf{2} + \mathbf{2})$-free, the unit interval orders [@guaypaquet2013]. Hikita proved it for these posets, and so in general [@hikita2026, Corollaries 1.7 and 1.8]. His proof appeared on arXiv in 2024 and in the Journal of the American Mathematical Society in 2026. We do not give the proof.

::: check chk:qsym-chromatic
1. Find $X_G$ for the graph with two vertices and one edge, in the bases $p_\lambda$, $e_\lambda$ and $F_\alpha$.
2. How many acyclic orientations does the triangle have? Check @eq:qsym-chromatic-fund for it.
3. Is the path $a - b - c$ the incomparability graph of a $(\mathbf{3} + \mathbf{1})$-free poset? Find such a poset, or show that none exists.
:::
