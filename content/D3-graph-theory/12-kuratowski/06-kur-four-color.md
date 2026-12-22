---
title: The four color theorem
---

D1 proved that planar graphs are 5-colorable (@thm:five-color) and stated that four colors are enough (@thm:four-color). This section explains how the proof of the four color theorem is built: a list of configurations that every triangulation must contain, and a proof that a smallest counterexample contains none of them. The first part uses a counting method called discharging. The second part uses Kempe chains (@def:col-kempe-chain) and a computer.

## A smallest counterexample

Suppose that the four color theorem fails, and let $G$ be a planar graph that is not 4-colorable, with as few vertices as possible. Add edges to $G$ until it is maximal planar. A 4-coloring of the larger graph would color $G$, so the larger graph is again a smallest counterexample. Hence we may take $G$ to be a plane triangulation, with $n \ge 5$ vertices. It is 3-connected by @prop:kur-triangulation-edges, and its least degree $\delta$ satisfies $3 \le \delta \le 5$ by @cor:col-degree-five.

A vertex $v$ of degree 3 cannot occur: color $G - v$ by the choice of $G$, and one of the four colors is free at $v$. A vertex of degree 4 cannot occur either. The proof is the Kempe chain argument of @thm:five-color with four neighbours in place of five. If the neighbours $v_1, v_2, v_3, v_4$ in their order around $v$ use four colors, swap the colors on the chain from $v_1$ or on the chain from $v_2$. So $\delta = 5$. A. B. Kempe stopped at degree 5 in 1879 [@kempe1879], and P. J. Heawood found the gap in his argument in 1890 [@heawood1890].

Separating triangles are also excluded. The argument is a first example of a reduction.

::: proposition prop:kur-separating-triangle (No separating triangle) {lean="none: needs the faces of plane triangulations"}
In a smallest counterexample $G$, every triangle bounds a face.
:::

::: proof
Let $xyz$ be a triangle that does not bound a face. Then both sides of the triangle contain vertices, since a side without vertices has no edges either and so is a face. Let $G_1$ be the triangle with everything inside it, and $G_2$ the triangle with everything outside it. Both have fewer vertices than $G$, so both have 4-colorings. The triangle gets three different colors in each. Rename the colors of $G_2$ so that $x$, $y$ and $z$ get the same colors as in $G_1$. Together the two colorings color $G$, a contradiction.
:::

G. D. Birkhoff extended this in 1913 to separating cycles of length 4, and to separating cycles of length 5 that do not surround a single vertex [@birkhoff1913].

## Configurations

::: definition def:kur-configuration (Reducible configurations and unavoidable sets) {lean="none: needs the faces of plane triangulations"}
A **configuration** in a plane triangulation $T$ is a cycle $R$ of $T$, the ring, together with the vertices and edges inside $R$ and the degrees in $T$ of these inner vertices. A configuration is a **reducible configuration** if no smallest counterexample to the four color theorem contains it. A set of configurations is an **unavoidable set** if every plane triangulation with least degree 5 contains one of them.
:::

A vertex of degree 4 with its four neighbours as the ring is a reducible configuration, as we saw. An unavoidable set of reducible configurations proves the four color theorem: a smallest counterexample would contain one of the configurations, and it cannot. So the proof has two halves. One finds an unavoidable set, and the other checks that each of its configurations is reducible.

To check reducibility, one takes the 4-colorings of the ring $R$, up to a renaming of the colors. Each coloring that the outside of $R$ can force must extend to the inside, perhaps after Kempe chain swaps outside $R$. A ring of length $k$ has $3^k + 3(-1)^k$ colorings, so a computer does this half.

## Discharging

The other half rests on a count. Give each vertex $v$ of a plane triangulation the [charge]{.idx} $\deg(v) - 6$.

::: proposition prop:kur-charge-sum (The total charge) {lean="none: needs Euler's formula for plane triangulations"}
In a plane triangulation with $n$ vertices,
$$ \sum_{v} \bigl(\deg(v) - 6\bigr) = -12 . $$ {#eq:kur-charge}
:::

::: proof
The sum of the degrees is $2m = 2(3n - 6)$ by @prop:kur-triangulation-edges, so the sum is $6n - 12 - 6n = -12$.
:::

**Discharging** moves charge between vertices by fixed local rules, so that the total stays $-12$. If the rules leave every vertex with a charge at least 0 unless a configuration of a given set is present, then this set is unavoidable. Here is the simplest example, due to P. Wernicke [@wernicke1904].

::: theorem thm:kur-wernicke (Wernicke's theorem) {lean="none: needs Euler's formula and a discharging argument on plane triangulations"}
A plane triangulation with least degree 5 has an edge that joins a vertex of degree 5 to a vertex of degree 5 or 6.
:::

::: proof
Suppose that no such edge exists. Use one rule: each vertex of degree at least 7 sends $1/5$ to each neighbour of degree 5. @fig:kur-discharging shows the rule. A vertex of degree 5 has charge $-1$, and all its five neighbours have degree at least 7, so it receives $5 \cdot 1/5$ and ends with charge 0. A vertex of degree 6 keeps the charge 0.

Let $v$ have degree $d \ge 7$. Its neighbours lie on its link, a cycle of length $d$, as in the proof of @prop:kur-triangulation-edges. Two neighbours of degree 5 are never consecutive on this cycle, since they would be joined by an edge. So $v$ has at most $d/2$ neighbours of degree 5, and it ends with charge at least
$$ d - 6 - \frac{d}{10} = \frac{9d}{10} - 6 \ge \frac{63}{10} - 6 > 0 . $$
All final charges are at least 0, but their sum is $-12$, a contradiction.
:::

::: figure fig:kur-discharging {fig=d3-kur-discharging width=0.8}
Wernicke's rule. (a) A vertex of degree 5, with charge $-1$, receives $1/5$ from each of its five neighbours of degree at least 7. (b) A vertex of degree 7, with charge 1, sends $1/5$ to each of its three neighbours of degree 5, which are not consecutive on its link, and keeps $2/5$.
:::

So the vertex of degree 4, an edge between two vertices of degree 5, and an edge between vertices of degree 5 and 6 form an unavoidable set. The real proofs need larger configurations and many more rules.

## The proofs

K. Appel and W. Haken completed the proof in 1976 [@appel1977]. They used several hundred discharging rules and an unavoidable set of 1936 configurations, and a computer checked the reducibility of each. N. Robertson, D. Sanders, P. Seymour and R. Thomas gave a shorter proof in the same frame [@robertson1997].

::: theorem thm:kur-rsst (An unavoidable set of reducible configurations) {lean="none: a part of the proof of the four color theorem; its computer check is far too large for this library"}
There is an unavoidable set of 633 reducible configurations, each with a ring of at most 14 vertices. It is found with 32 discharging rules.
:::

Both halves of this proof are checked by computer programs that the authors published. The next sections turn to colorings on other surfaces, where the answer has a short proof, and then to the formal proof of the four color theorem.

By Tait's theorem (@thm:ecol-tait), the four color theorem also says that every cubic plane graph without bridges has a Tait coloring. The dual of a smallest counterexample is such a cubic graph, since its faces are triangles.

::: check chk:kur-four-color
1. Why may a smallest counterexample have no vertex of degree 3?
2. Give the final charge of a vertex of degree 8 with four neighbours of degree 5 under Wernicke's rule.
3. The icosahedron has least degree 5. Which edge of @thm:kur-wernicke does it have?
:::
