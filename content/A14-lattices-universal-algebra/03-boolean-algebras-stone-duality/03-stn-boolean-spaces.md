---
title: Boolean spaces
---

A set is *clopen* in a space $X$ when it is open and closed. The clopen sets of $X$ contain $\varnothing$ and $X$, and they are closed under finite unions, finite intersections and complements. So they form a Boolean algebra of sets, the **algebra of clopen sets** $\operatorname{Clop} X$. If $X$ is connected, then $\operatorname{Clop} X = \{\varnothing, X\}$ (@prop:tcon-clopen). If $X = \varnothing$, it is the one-element algebra. The spaces of this chapter have many clopen sets.

::: definition def:stn-zero-dimensional (Zero-dimensional space) {lean="none: Mathlib has ZeroDimensionalSpace and TopologicalSpace.Clopens at commit fc4f59e577f; the tie waits for Math3/A14/Ch03Stone.lean"}
A **zero-dimensional space** is a topological space in which the clopen sets form a basis of the topology. A *Boolean space* is a compact Hausdorff space that is zero-dimensional.
:::

The clopen sets always satisfy the second condition of a basis (@def:tsp-basis), since they are closed under intersection. So $X$ is zero-dimensional exactly when each open set is a union of clopen sets. In each [[hausdorff-space|Hausdorff space]] $X$ with a basis of clopen sets, two points $x \ne y$ lie in complementary clopen sets $K \ni x$ and $X \setminus K \ni y$. A connected set that contains $x$ lies in $K$, so the component of $x$ is $\{x\}$. In other words, $X$ is [[totally-disconnected|totally disconnected]]: each component is a single point. N3 gives these words for metric spaces (@def:mcon-totally-disconnected), and G1 uses them for all spaces. For compact Hausdorff spaces the converse holds too. Part 3 of @exr:tcon-sura-bura in G1 asks for it, and here is a full proof.

::: proposition prop:stn-boolean-space (Boolean spaces) {lean="none: Mathlib at commit fc4f59e577f has zeroDimensionalSpace_iff_isTopologicalBasis_isClopen for all spaces, and an instance that makes each Hausdorff, weakly locally compact and totally disconnected space zero-dimensional; the tie waits for Math3/A14/Ch03Stone.lean"}
A compact Hausdorff space is zero-dimensional exactly when it is totally disconnected.
:::

::: proof
The paragraph above proves that a zero-dimensional Hausdorff space is totally disconnected. Conversely, let $X$ be compact, Hausdorff and totally disconnected, and let $x \in X$. Let $Q$ be the quasi-component of $x$, the intersection of all clopen sets that contain $x$ (@def:tcon-quasi-component).

First, $Q$ is connected, as @exr:tcon-compact-quasi of G1 asks you to show. @fig:stn-quasi shows the argument. Suppose that $Q = A \cup B$ with $A$ and $B$ disjoint, closed and nonempty, and $x \in A$. Since $Q$ is closed (@prop:tcon-quasi), so are $A$ and $B$ in $X$. A compact Hausdorff space is normal (@thm:sax-compact-normal), so there are disjoint open sets $U \supseteq A$ and $V \supseteq B$. The closed sets $W \setminus (U \cup V)$, for $W$ clopen with $x \in W$, have an empty intersection, since $Q \subseteq U \cup V$. By compactness (@thm:tcpt-fip) finitely many of them have an empty intersection. So the intersection $W$ of finitely many clopen sets about $x$ satisfies $W \subseteq U \cup V$. Here $W$ is clopen. The set $W \cap U$ is open, and it is closed, since it is equal to $W \setminus V$. So $W \cap U$ is a clopen set about $x$, and $Q \subseteq W \cap U \subseteq U$. Thus $B \subseteq U \cap V = \varnothing$, which is false.

So $Q$ lies in the component of $x$, which is $\{x\}$. Now let $O$ be an open set with $x \in O$. The closed sets $W \setminus O$, for $W$ clopen with $x \in W$, have the intersection $Q \setminus O = \varnothing$. By compactness again, finitely many clopen sets about $x$ have an intersection $W$ with $x \in W \subseteq O$. So the clopen sets form a basis.
:::

::: figure fig:stn-quasi {fig=a14-stn-quasi width=0.6}
The proof of @prop:stn-boolean-space. If the quasi-component $Q$ of $x$ splits into closed parts $A \ni x$ and $B$, they lie in disjoint open sets $U$ and $V$. Some clopen $W$ about $x$ lies in $U \cup V$. Then $W \cap U$ is a clopen set about $x$ that misses $B$.
:::

Here are the main examples.

- A finite discrete space, and the empty space.
- The Cantor set $C$ of N3, which is compact (@thm:cpt-cantor-set). The example below shows that it is zero-dimensional.
- A Cantor cube $2^J = \{0, 1\}^J$ (@def:tych-cantor-cube) is compact and Hausdorff (@thm:tych-cantor-cube). For a finite set $H \subseteq J$ and $s \colon H \to \{0, 1\}$, the *cylinder* $[s]$ is the set of the $x$ with $x_j = s(j)$ for all $j \in H$. By @def:spq-product the cylinders form a basis. A cylinder is closed, since its complement is the union of the cylinders $[t]$ with $t \colon H \to \{0, 1\}$ and $t \ne s$.
- Let $D$ be a discrete space and $D^*$ its one-point compactification. It is compact and Hausdorff (@thm:tcpt-one-point). Each point $d \in D$ is clopen, since $\{d\}$ is compact. A neighbourhood $D^* \setminus K$ of $\infty$, with $K \subseteq D$ finite, is clopen, since $K$ is open.
- The space $\beta \mathbb{N}$ of the ultrafilters on $\mathbb{N}$, with the basis of clopen sets of @thm:tych-beta-n.

The interval $[0, 1]$ is compact and connected, so it is no Boolean space. The rationals are zero-dimensional and not compact.

::: example ex:stn-cantor-clopen (The clopen sets of the Cantor set)
At step $n$ the construction of $C$ leaves $2^n$ closed intervals of length $3^{-n}$. Let $C_n$ be their union, so $C = \bigcap_n C_n$. Call a set $C \cap I$, with $I$ one of these intervals, a *piece* of level $n$. A piece is closed in $C$, since $I$ is closed. Two intervals of $C_n$ are at distance at least $3^{-n}$. So an open interval that contains $I$ and reaches less than $3^{-n}$ beyond each end of $I$ meets no other interval of $C_n$, and its intersection with $C$ is the piece. Thus a piece is also open in $C$. Pieces about a point have diameters $3^{-n} \to 0$, so the pieces form a basis, and $C$ is zero-dimensional.

Conversely, let $K$ be clopen in $C$. Each point of $K$ lies in a piece inside $K$. The set $K$ is compact, so finitely many pieces cover it. A piece of level $m$ is the union of the two pieces of level $m + 1$ inside it. So $K$ is a finite union of pieces of one level $n$. @fig:stn-cantor shows the clopen set $(C \cap [0, \frac{1}{9}]) \cup (C \cap [\frac{2}{3}, 1])$. Thus $\operatorname{Clop} C$ is countable.
:::

::: figure fig:stn-cantor {fig=a14-stn-cantor width=0.85}
The first four steps of the construction of the Cantor set. The marked intervals give the clopen set $(C \cap [0, \frac{1}{9}]) \cup (C \cap [\frac{2}{3}, 1])$, a union of one piece of level $2$ and one of level $1$. Each clopen subset of $C$ is a finite union of pieces.
:::

::: check chk:stn-boolean-spaces

1. Is the subspace $\{0\} \cup \{1/n : n \ge 1\}$ of $\mathbb{R}$ a Boolean space?
2. Show that a finite Hausdorff space is discrete.
:::
