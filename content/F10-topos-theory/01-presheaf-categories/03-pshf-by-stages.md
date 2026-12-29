---
title: Limits, unions and images by stages
---

The first good news about varying sets is that the constructions of set theory work one stage at a time. A product of two presheaves has at each stage the product of the two sets. A subset of a presheaf has at each stage a subset. This section proves the facts of this kind that the later sections use, and it finds one fact of set theory that fails.

## Limits and colimits

Let $J$ be a small category and let $D \colon J \to \mathsf{PSh}(\mathcal{C})$ be a diagram. By @thm:lim-pointwise, a limit of $D$ is computed at each stage. Its set at $c$ is the limit of the sets $D(i)(c)$. An arrow $f \colon d \to c$ acts on it in the one way that makes the projections maps of presheaves. The same theorem for functors $\mathcal{C} \to \mathsf{Set}^{\mathrm{op}}$ gives colimits by stages, since $\mathsf{Set}$ has all small colimits (@prop:lim-set).

::: example ex:pshf-limits (Limits by stages)
1. The terminal presheaf $1$ has one element at each stage. For graphs it is one vertex with one loop. For an action of a monoid it is one point.
2. The product $P \times Q$ has $(P \times Q)(c) = P(c) \times Q(c)$ and $(x, y) \cdot f = (x \cdot f, y \cdot f)$. For graphs, an edge of $X \times Y$ is a pair of edges, from the pair of the sources to the pair of the targets.
3. The initial presheaf $0$ is empty at each stage. A coproduct $P + Q$ has the disjoint union $P(c) + Q(c)$ at each stage. For graphs it is the two graphs side by side.
4. A pullback of $\alpha \colon P \to R$ and $\beta \colon Q \to R$ has at $c$ the pairs $(x, y)$ with $\alpha_c(x) = \beta_c(y)$.
:::

The elements of $1$ deserve a name, since they are the elements that exist at all stages at once.

::: definition def:pshf-global-element (Global element) {lean="none: a global element is only a name for a map from the terminal object, and this chapter has no Lean ties"}
A **global element** of a presheaf $P$ is a map $1 \to P$.
:::

A map $1 \to P$ chooses an element $x_c \in P(c)$ at each stage, with $x_c \cdot f = x_d$ for each $f \colon d \to c$. A global element of a graph is a vertex with a loop at it, the image of the vertex and the loop of $1$. A global element of a $G$-set is a point that each $g \in G$ fixes. So a presheaf with many elements can have no global element at all: the graph $\mathsf{y}(E)$ has three elements and no global element.

## Subpresheaves

::: definition def:pshf-subpresheaf (Subpresheaf) {lean="none: Mathlib has subpresheaves as CategoryTheory.Subfunctor, and this chapter has no Lean ties"}
Let $P$ be a presheaf on $\mathcal{C}$. A **subpresheaf** $A$ of $P$ is a family of subsets $A(c) \subseteq P(c)$ that is closed under restriction: $x \in A(c)$ and $f \colon d \to c$ give $x \cdot f \in A(d)$. We write $A \subseteq P$, and $A \le B$ when $A(c) \subseteq B(c)$ at each stage.
:::

A subpresheaf is again a presheaf, with the restriction of $P$, and its inclusion is a map of presheaves. A subpresheaf of a graph is a subgraph: some vertices and some edges, with both ends of each of these edges. A subpresheaf of a $G$-set is a subset that $G$ maps into itself. In the book of names, the members form a subpresheaf, since a member stays a member.

## Monos, epis and images

The next result says that monos, epis and images are what they seem. Monos and epis are defined by maps into and out of them, so this needs a proof.

::: proposition prop:pshf-mono-epi (Monos, epis and images by stages) {lean="none: Mathlib has parts 1 and 2 as NatTrans.mono_iff_mono_app and NatTrans.epi_iff_epi_app, and this chapter has no Lean ties"}
Let $\alpha \colon P \to Q$ be a map of presheaves on $\mathcal{C}$.

1. $\alpha$ is a monomorphism if and only if each $\alpha_c$ is injective.
2. $\alpha$ is an epimorphism if and only if each $\alpha_c$ is surjective.
3. The sets $(\operatorname{im} \alpha)(c) = \alpha_c(P(c))$ form a subpresheaf of $Q$. The map $\alpha$ is the composite of an epimorphism $P \to \operatorname{im} \alpha$ and the inclusion $\operatorname{im} \alpha \to Q$.
4. Each subobject of $Q$ (@def:aft-subobject) contains exactly one inclusion of a subpresheaf. So the subobjects of $Q$ correspond to the subpresheaves of $Q$, and the order of subobjects is the order $\le$.
:::

::: proof
Part 1. Let each $\alpha_c$ be injective, and let $\beta, \gamma \colon R \to P$ with $\alpha \beta = \alpha \gamma$. At each stage $\alpha_c \beta_c = \alpha_c \gamma_c$, so $\beta_c = \gamma_c$, and $\beta = \gamma$. Conversely, let $\alpha$ be a monomorphism, and let $x, x' \in P(c)$ with $\alpha_c(x) = \alpha_c(x')$. Let $\hat{x}, \hat{x}' \colon \mathsf{y}(c) \to P$ be the maps $f \mapsto x \cdot f$ and $f \mapsto x' \cdot f$. Then $\alpha \hat{x}$ sends $f$ to $\alpha_c(x) \cdot f$, and so does $\alpha \hat{x}'$. So $\alpha \hat{x} = \alpha \hat{x}'$, hence $\hat{x} = \hat{x}'$, and $x = \hat{x}_c(1_c) = x'$.

Part 2. Let each $\alpha_c$ be surjective, and let $\beta, \gamma \colon Q \to R$ with $\beta \alpha = \gamma \alpha$. Each $y \in Q(c)$ is $\alpha_c(x)$ for some $x$, so $\beta_c(y) = \gamma_c(y)$. Hence $\beta = \gamma$. Conversely, let $\alpha$ be an epimorphism, and write $I(c) = \alpha_c(P(c))$. Build a presheaf $Z$ with two copies of $Q$ glued along $I$:
$$ Z(c) = \bigl(Q(c) \times \{0, 1\}\bigr) / \sim , \qquad (y, 0) \sim (y, 1) \text{ for } y \in I(c) . $$
Let $[y, i] \cdot f = [y \cdot f, i]$. This is well defined, since $y = \alpha_c(x)$ gives $y \cdot f = \alpha_d(x \cdot f) \in I(d)$, and it obeys the two rules of restriction. The maps $\beta_c(y) = [y, 0]$ and $\gamma_c(y) = [y, 1]$ commute with restriction, and $\beta \alpha = \gamma \alpha$, since each $\alpha_c(x)$ is in $I(c)$. So $\beta = \gamma$. Thus $[y, 0] = [y, 1]$ for each $y \in Q(c)$, and this says $y \in I(c)$. So $\alpha_c$ is surjective.

Part 3. For $x \in P(c)$ and $f \colon d \to c$ we have $\alpha_c(x) \cdot f = \alpha_d(x \cdot f)$, so $\operatorname{im} \alpha$ is closed under restriction. The map $x \mapsto \alpha_c(x)$ from $P$ to $\operatorname{im} \alpha$ is surjective at each stage, so it is an epimorphism by part 2. Its composite with the inclusion is $\alpha$.

Part 4. The inclusion of a subpresheaf is injective at each stage, so it is a mono by part 1. Let $m \colon A \to Q$ be a mono. Each $m_c$ is injective by part 1, so $m$ is a bijection from $A$ onto $\operatorname{im} m$ at each stage. The inverse bijections commute with restriction, so $m$ is an isomorphism onto $\operatorname{im} m$ (@thm:fnt-componentwise-iso). So $[m]$ contains the inclusion of $\operatorname{im} m$. If $m' = m u$ with $u$ an isomorphism, then $\operatorname{im} m' = \operatorname{im} m$. So the subobject contains only one inclusion. Last, $m = m' u$ for some map $u$ if and only if $\operatorname{im} m \le \operatorname{im} m'$. The direction from left to right is clear. For the other direction, $u_c = (m'_c)^{-1} m_c$ is a map that commutes with restriction.
:::

So from now on a subobject of $P$ is a subpresheaf, and $\operatorname{Sub}(P)$ is the set of the subpresheaves of $P$.

## The lattice of subpresheaves

::: proposition prop:pshf-sub-lattice (Subpresheaves form a complete lattice) {lean="none: Mathlib has the complete lattice of subpresheaves as an instance on CategoryTheory.Subfunctor, and this chapter has no Lean ties"}
Let $P$ be a presheaf on $\mathcal{C}$. The subpresheaves of $P$, ordered by $\le$, form a complete lattice. The meet and the join of a family $(A_i)_{i \in I}$ are the intersection and the union at each stage:
$$ \Bigl(\bigwedge_i A_i\Bigr)(c) = \bigcap_i A_i(c) , \qquad \Bigl(\bigvee_i A_i\Bigr)(c) = \bigcup_i A_i(c) . $$
For the empty family, the meet is $P$ and the join is the empty subpresheaf. Finite meets distribute over all joins: $A \wedge \bigvee_i B_i = \bigvee_i (A \wedge B_i)$.
:::

::: proof
Let $x \in \bigcap_i A_i(c)$ and $f \colon d \to c$. Then $x \cdot f \in A_i(d)$ for each $i$, so the intersections form a subpresheaf. Let $x \in \bigcup_i A_i(c)$. Then $x \in A_j(c)$ for some $j$, so $x \cdot f \in A_j(d)$, and the unions form a subpresheaf. The order is inclusion at each stage. So the intersection is the greatest lower bound and the union is the least upper bound, also for the empty family. The law of distribution holds at each stage, since $A(c) \cap \bigcup_i B_i(c) = \bigcup_i (A(c) \cap B_i(c))$ for sets.
:::

For sets, the lattice of subsets has one more property: each subset has a complement. For presheaves the complement at each stage need not be closed under restriction. In the book of names, the non-members of today are Cy and Dee. Tomorrow Cy is a member, so the non-members do not form a subpresheaf. Section 1.7 studies what replaces the complement.

## An epimorphism with no section

In the category of sets, each surjection has a section, by the axiom of choice. For presheaves this fails, and the reason is not a lack of choice. A section has to respect the restriction at all stages at once, and the stages can disagree.

::: example ex:pshf-epi-graph (A graph epimorphism with no section)
Let $P$ be the graph with two separate edges $u \colon 0 \to 1$ and $v \colon 2 \to 3$. Let $Q$ be the path $x \to y \to z$ with the edges $a$ and $b$. Let $p \colon P \to Q$ send $u$ to $a$ and $v$ to $b$, and so the vertices $0, 1, 2, 3$ to $x, y, y, z$. Then $p$ is surjective on the vertices and on the edges, so it is an epimorphism by @prop:pshf-mono-epi. A section $q$ would send $a$ to $u$ and $b$ to $v$. Then $q(y)$ would be the target of $u$ and the source of $v$, so $q(y) = 1$ and $q(y) = 2$. So $p$ has no section. In fact $Q$ has no map of graphs to $P$ at all, since $P$ has no path of length two. The map $p$ is drawn in @fig:pshf-epi-graph.
:::

::: figure fig:pshf-epi-graph {fig=f10-pshf-epi-graph width=0.7}
An epimorphism of graphs that has no section. The map $p$ glues the target $1$ of $u$ to the source $2$ of $v$. At each stage it is onto, but a section would have to cut the vertex $y$ into two. The program checks that $p$ is a map of graphs and onto at both stages, and that no map of graphs $Q \to P$ exists.
:::

::: check chk:pshf-by-stages
1. Draw the product $\mathsf{y}(E) \times \mathsf{y}(E)$ of graphs. How many vertices and edges does it have?
2. Find all global elements of the graph with one vertex and two loops.
3. List the subgraphs of $\mathsf{y}(E)$. Which of them have a complement that is a subgraph?
4. A map of graphs is injective on the edges but not on the vertices. Is it a monomorphism?
:::
