---
title: Solutions
---

## Check yourself

::: answer chk:pshf-opening
1. Use the chain $[3]$ with the stage $2$ as the first day. The sets are the four names, then the three entries, then the same three entries, and the second map is the identity. The members are Ann and Bo, then the entries of Ann and Bo and of Cy, then all three entries. Asked on the first day, there are four answers: now, from the second day on, from the third day on, and never. Ann gets "now", Cy gets "from the second day on", and Dee gets "from the third day on".
2. The entries of Ann and Bo are equal on the second day and different on the first day. So the answer is "not now, but tomorrow".
3. The members form a part of each set, and the map takes members to members. So a member stays a member. If people can leave, the members of two days are only two subsets with no condition. Then the days on which a name is a member need not include the later days. The three answers no longer describe all cases.
:::

::: answer chk:pshf-varying-sets
1. $P(1) = \{\mathrm{Ann}, \mathrm{Bo}, \mathrm{Cy}, \mathrm{Dee}\}$ and $P(0) = \{\mathrm{AB}, \mathrm{Cy}, \mathrm{Dee}\}$, where $\mathrm{AB}$ is the entry of the one person with two names. The restriction along $f \colon 0 \to 1$ sends Ann and Bo to $\mathrm{AB}$, Cy to Cy and Dee to Dee. The members are $\{\mathrm{Ann}, \mathrm{Bo}\} \subseteq P(1)$ and $\{\mathrm{AB}, \mathrm{Cy}\} \subseteq P(0)$.
2. $(sr)(tr) = s(rt)r = s 1_V r = sr$, and $(tr)(sr) = t(rs)r = tr$.
3. $\mathsf{y}(\ast)$ is the set $\{1, e\}$ with $x \cdot m = xm$. So $1 \cdot e = e$ and $e \cdot e = e$: the element $e$ sends both elements to $e$.
4. By the Yoneda lemma, the maps $\mathsf{y}(E) \to X$ are the edges of $X$, and the maps $\mathsf{y}(V) \to X$ are its vertices. So there is exactly one map of each kind. The first sends $1_E$ to the loop and $s$ and $t$ to the vertex.
:::

::: answer chk:pshf-by-stages
1. The vertices are the four pairs of $s$ and $t$. The edges are the pairs of edges, so there is the one edge $(1_E, 1_E)$ from $(s, s)$ to $(t, t)$. The vertices $(s, t)$ and $(t, s)$ have no edge.
2. A global element is a vertex with a loop at it. The graph has two loops, so it has two global elements.
3. The subgraphs are $\varnothing$, $\{s\}$, $\{t\}$, $\{s, t\}$ and all of $\mathsf{y}(E)$. Only $\varnothing$ and $\mathsf{y}(E)$ have a complement that is a subgraph. For example, the complement of $\{s\}$ holds the edge but not its source $s$.
4. No. By part 1 of @prop:pshf-mono-epi a mono is injective at each stage, also at the stage $V$.
:::

::: answer chk:pshf-sieves
1. On $0$: $\varnothing$ and $\{0\}$. On $1$: $\varnothing$, $\{0\}$ and $\{0, 1\}$. On $2$: $\varnothing$, $\{0\}$, $\{0, 1\}$ and $\{0, 1, 2\}$.
2. The sieves are the right ideals $\varnothing$, $\{e\}$ and $M$. Then $e^* \varnothing = \varnothing$, $e^* \{e\} = \{m : em = e\} = M$ and $e^* M = M$.
3. Only the value of $a$ changes. It becomes the sieve of all three arrows. The edges $b$ and $c$ still have only one end in $A$.
4. $f^* \varnothing = \{ g : fg \in \varnothing \}$, and no arrow is in the empty set.
:::

::: answer chk:pshf-omega-examples
1. A sieve $S$ on $2$ restricts to the stage $d$ as $S \cap \{0, \dots, d\}$. To the stage $1$: $\{0, 1, 2\}$ and $\{0, 1\}$ go to $\{0, 1\}$, while $\{0\}$ and $\varnothing$ stay. To the stage $0$: the three nonempty sieves go to $\{0\}$, and $\varnothing$ stays.
2. For $x \ne 1$ we have $xm = x$ for each $m$. So each subset of $\{a, b\}$ is a right ideal, and a right ideal with $1$ is $M$. The sieves are $\varnothing$, $\{a\}$, $\{b\}$, $\{a, b\}$ and $M$, five in all.
3. The vertex goes to $\top$. Both ends of the loop are in $A$, but the loop is not. So $\chi_A$ sends the loop to the loop $\{s, t\}$ of $\Omega$.
:::

::: answer chk:pshf-exponentials
1. If $P$ has one element at each stage, then $P = 1$ and $P^P = 1$: one element at each stage. In the second case, a map $P \to P$ must send $p_0 = p \cdot f$ to $p_0$, and it can send $p_0'$ to either element. So $P^P(1)$ has two elements. $P^P(0)$ is the set of all four functions $P(0) \to P(0)$.
2. Here $\mathsf{y}(\ast) = G$. Naturality of $\theta \colon G \times P \to Q$ says $\theta(gh, x \cdot h) = \theta(g, x) \cdot h$. So $\theta(g, x) = \theta(1, x \cdot g^{-1}) \cdot g$, and $\theta$ is determined by the function $\varphi(x) = \theta(1, x)$. Conversely, each $\varphi$ gives a natural $\theta$ by this formula. Restriction is $(\theta \cdot g)(h, x) = \theta(gh, x)$, so $(\varphi \cdot g)(x) = \theta(g, x) = \varphi(x \cdot g^{-1}) \cdot g$.
3. The source of an edge $\theta$ is the function $j \mapsto \theta(0, j)$. It sends $0$ to $\theta(0, 0) = 0$. So it is never $c_1$ or $w$.
:::

::: answer chk:pshf-heyting
1. The subpresheaves form the chain $\varnothing < \{0\} < \{0, 1\} < \{0, 1, 2\}$. Each nonempty one contains the stage $0$, and each element restricts to the stage $0$. So $\neg A = \varnothing$ for $A \ne \varnothing$, and $\neg \varnothing = P$. Thus $\neg\neg A = P$ for $A \ne \varnothing$, and $\neg\neg \varnothing = \varnothing$.
2. $\neg b \wedge a \le \neg b \wedge b = 0$. So $\neg b \le (a \Rightarrow 0) = \neg a$.
3. Take $A = \{s\}$. Then $\neg A = \{t\}$, since the edge restricts to $s$. Also $\neg\neg A = \{s\}$, but $A \vee \neg A = \{s, t\}$ has no edge.
:::

::: answer chk:pshf-slices
1. The objects of $\operatorname{el}(1)$ are the pairs $(c, \ast)$, and each arrow $f \colon d \to c$ is an arrow $(d, \ast) \to (c, \ast)$. So $\operatorname{el}(1) \cong \mathcal{C}$. Each presheaf has exactly one map to $1$, and its only fiber over $\ast$ at $c$ is $X(c)$. So the equivalence is $\mathsf{PSh}(\mathcal{C})/1 \simeq \mathsf{PSh}(\mathcal{C})$.
2. The objects are the elements $g \in G$. An arrow $h \colon g' \to g$ is an $h$ with $gh = g'$, so $h = g^{-1}g'$ is the only one. So $\operatorname{el}(P)$ is equivalent to the category with one object and one arrow, and $\mathsf{PSh}(\mathcal{C})/P \simeq \mathsf{Set}$. A $G$-set over $G$ is $F \times G$, with $G$ acting on the second factor, where $F$ is the fiber over $1$.
3. Let the vertices be $u$ and $v$, with the edges $e \colon u \to v$ and $e' \colon v \to u$. Then $s$ and $t$ give arrows from $(V, u)$ to $(E, e)$ and $(E, e')$, and the same from $(V, v)$. A graph over it has two kinds of vertices. Each edge goes from one kind to the other, in either direction. It is a graph with a chosen 2-coloring of its vertices, so a bipartite graph with its two parts.
:::

::: answer chk:pshf-change-of-base
1. $i^* X = X(E)$ is the set of edges. $i^* \mathsf{y}(V) = \varnothing$ and $i^* \mathsf{y}(E) = \{1_E\}$. So $i_* S$ has one vertex, the one map $\varnothing \to S$, and one loop for each element of $S$.
2. $\Delta S$ is $S$ on both days with the identity. $\Gamma(P) = P(1)$ is the set of the four names of today, and $\pi_0(P) = P(0)$ is the set of the three entries of tomorrow.
3. $\Gamma$ is a right adjoint, and right adjoints keep all limits by @thm:adj-preserves-limits, so products too. $\pi_0$ is a left adjoint, so by the dual statement it keeps colimits and coproducts.
:::

## Exercises

::: solution exr:pshf-chain-four
The stage $c$ has the $c + 2$ sieves $\{0, \dots, k - 1\}$ with $0 \le k \le c + 1$.

1. On $0$: $\varnothing$, $\{0\}$.
2. On $1$: $\varnothing$, $\{0\}$, $\{0, 1\}$.
3. On $2$: $\varnothing$, $\{0\}$, $\{0, 1\}$, $\{0, 1, 2\}$.
4. On $3$: $\varnothing$, $\{0\}$, $\{0, 1\}$, $\{0, 1, 2\}$, $\{0, 1, 2, 3\}$.

The stages $3, 2, 1, 0$ are the days one to four. At the stage $3$ the sieve $\{0, 1, 2, 3\}$ means "now", and $\{0, 1, 2\}$ means "from the second day on". Then $\{0, 1\}$ means "from the third day on", $\{0\}$ means "on the last day", and $\varnothing$ means "never". Restriction to the stage $1$ intersects with $\{0, 1\}$. The first three values become $\{0, 1\}$, that is "now". The value $\{0\}$ stays, and it now means "tomorrow". The value $\varnothing$ stays.
:::

::: solution exr:pshf-triangle-regular
By the text after @fig:pshf-negation, $\neg\neg A$ has the vertices of $A$ and all edges with both ends in $A$. So $\neg\neg A = A$ exactly when $A$ holds each edge between two of its vertices. For each set $W$ of vertices there is exactly one such subgraph, with all edges between vertices of $W$. The triangle has $2^3 = 8$ sets of vertices.

For the count 18: a subgraph is a set $W$ of vertices with some of the edges between them. One set has no vertex, and three have one vertex and no edge between. Three have two vertices with one edge between, and one has all three vertices with three edges. This gives $1 + 3 + 3 \cdot 2 + 2^3 = 18$. The test `TestTriangle` of the package checks the number 8.
:::

::: solution exr:pshf-endomap
A presheaf $X$ on $\mathbb{N}$ gives the map $\sigma(x) = x \cdot 1$. The rule $x \cdot (m + n) = (x \cdot m) \cdot n$ gives $x \cdot n = \sigma^n(x)$ by induction. Conversely, each map $\sigma$ gives the action $x \cdot n = \sigma^n(x)$, and it obeys both rules. A map of presheaves is a map $\alpha$ with $\alpha \sigma = \sigma \alpha$.

The presheaf $\mathsf{y}(\ast)$ is $\mathbb{N}$ with $n \cdot m = n + m$, so $\sigma(n) = n + 1$. Its picture is the ray $0 \to 1 \to 2 \to 3 \to \cdots$, with an arrow from $n$ to $\sigma(n)$.
:::

::: solution exr:pshf-omega-global
By @thm:pshf-classifier the maps $1 \to \Omega$ correspond to the subgraphs of $1$. The graph $1$ has one vertex $v$ and one loop $\ell$. Its subgraphs are $\varnothing$, $\{v\}$ and $\{v, \ell\}$. Directly, a global element of $\Omega$ is a vertex of $\Omega$ with a loop at it. These are the loops $\varnothing$ at $\bot$, and $\{s, t\}$ and the sieve of all arrows at $\top$. They are the classifying maps of $\varnothing$, $\{v\}$ and $1$, in this order. So $\Omega$ has three global elements.
:::

::: solution exr:pshf-omega-endomap
A sieve on $\ast$ is a set $S \subseteq \mathbb{N}$ with $s + m \in S$ for $s \in S$. If $S$ is not empty, let $n$ be its least element. Then $S = \{k : k \ge n\}$. So the sieves are these sets, which we call $n$, and $\varnothing$, which we call $\infty$. The action of $1$ is the pullback
$$ 1^* \{k : k \ge n\} = \{ g : 1 + g \ge n \} = \{ g : g \ge n - 1 \} . $$
So $1$ sends $n$ to $\max(n - 1, 0)$ and fixes $\infty$. For $A$ with $\sigma(A) \subseteq A$, the value $\chi_A(x) = \{ m : \sigma^m(x) \in A \}$ is the number of steps that $x$ needs to reach $A$, or $\infty$ if $x$ never reaches $A$. One step later, one step less is needed.
:::

::: solution exr:pshf-opens
Write $0 = U \cap V$, $1 = U$, $2 = V$ and $3 = U \cup V$. These are four different open sets, and $0 \le 1, 2 \le 3$, while $1$ and $2$ are not comparable. A sieve on $c$ is a down-set inside $\{d : d \le c\}$, and each nonempty down-set contains $0$.

1. On $0$: $\varnothing$, $\{0\}$. Two sieves.
2. On $1$: $\varnothing$, $\{0\}$, $\{0, 1\}$. Three sieves, and three on $2$ in the same way.
3. On $3$: $\varnothing$, $\{0\}$, $\{0, 1\}$, $\{0, 2\}$, $\{0, 1, 2\}$, $\{0, 1, 2, 3\}$. Six sieves.

The test `TestSquare` of the package checks these numbers.
:::

::: solution exr:pshf-no-complement
1. The subgraphs of $\mathsf{y}(E)$ are $\varnothing$, $\{s\}$, $\{t\}$, $\{s, t\}$ and $\mathsf{y}(E)$. Let $B$ be a complement of $A = \{s\}$. The join $A \vee B$ is the union at each stage, so $B$ contains the edge $1_E$. As a subgraph, $B$ then contains $s$, so $A \wedge B \ne \varnothing$.
2. Let $a \wedge b = 0$ and $a \vee b = 1$. Then $b \le \neg a$. By the law of distribution, $\neg a = \neg a \wedge (a \vee b) = (\neg a \wedge a) \vee (\neg a \wedge b) = \neg a \wedge b \le b$. So $b = \neg a$.
:::

::: solution exr:pshf-peirce
The presheaf $\mathsf{y}(1)$ has the element $1_1$ at the stage $1$ and the element $f \colon 0 \to 1$ at the stage $0$, with $1_1 \cdot f = f$. Its subpresheaves are $\varnothing < A < P$, where $A$ holds only $f$. Take $B = \varnothing$. Both elements of $P$ have the restriction $f \in A$, so $A \Rightarrow \varnothing = \neg A = \varnothing$ by @prop:pshf-implication. Then $\varnothing \Rightarrow A = P$, and $P \Rightarrow A = A$. So $((A \Rightarrow B) \Rightarrow A) \Rightarrow A = A \ne P$. The test `TestPeirce` of the package checks this.
:::

::: solution exr:pshf-power-vertex
By Section 1.6, $P\mathsf{y}(V)(c) \cong \operatorname{Sub}(\mathsf{y}(c) \times \mathsf{y}(V))$. The graph $\mathsf{y}(V) \times \mathsf{y}(V)$ is one vertex, with the two subgraphs $\varnothing$ and all. Call them $0$ and $1$. These are the vertices. The graph $\mathsf{y}(E) \times \mathsf{y}(V)$ has the two vertices $(s, 1_V)$ and $(t, 1_V)$ and no edge, since $\mathsf{y}(V)$ has no edge. So it has four subgraphs $W$, one for each set of vertices. These are the edges.

The source of $W$ is its pullback along $\mathsf{y}(s) \times 1$, which sends the one vertex to $(s, 1_V)$. So the source is $1$ if $(s, 1_V) \in W$, and $0$ if not. The target is found with $t$ in the same way. So each pair $(a, b)$ in $\{0, 1\}^2$ is the source and the target of exactly one edge. This is $K(\{0, 1\})$, with two vertices, four edges and a loop at each vertex. The test `TestExponential` checks the sizes $2$ and $4$.
:::

::: solution exr:pshf-groupoid-sum
For $x \in P(c)$ and $y \in P(d)$ write $x \sim y$ if $y = x \cdot f$ for some $f \colon d \to c$. This is an equivalence relation: $x = x \cdot 1_c$; if $y = x \cdot f$, then $x = y \cdot f^{-1}$; and $y = x \cdot f$, $z = y \cdot g$ give $z = x \cdot (fg)$. For a class $K$, let $P_K(c) = K \cap P(c)$. Since $x \cdot f \sim x$, each $P_K$ is a subpresheaf.

At each stage, $P(c)$ is the disjoint union of the sets $P_K(c)$. Coproducts are computed by stages (@ex:pshf-limits), so $P \cong \coprod_K P_K$. Now fix $x \in K \cap P(c)$ and let $\hat{x} \colon \mathsf{y}(c) \to P$ be $f \mapsto x \cdot f$. Its image is the set of all $x \cdot f$, which is $P_K$ by the definition of $\sim$. By @prop:pshf-mono-epi, $\mathsf{y}(c) \to P_K$ is an epimorphism. For a group, the $P_K$ are the orbits, and each orbit is a quotient of $G$.
:::

::: solution exr:pshf-triple-negation
By @chk:pshf-heyting, $a \le b$ gives $\neg b \le \neg a$. From $a \le \neg\neg a$ we get $\neg\neg\neg a \le \neg a$. The rule $b \le \neg\neg b$ for $b = \neg a$ gives $\neg a \le \neg\neg\neg a$.
:::

::: solution exr:pshf-exp-gsets
The test `TestGroupExponential` of the package computes these numbers.

| exponential | elements | global elements |
| --- | --- | --- |
| $2^{\mathsf{y}}$ | 8 | 2 |
| $\mathsf{y}^2$ | 9 | 0 |
| $\mathsf{y}^1$ | 3 | 0 |
| $\mathsf{y}^{\mathsf{y}}$ | 27 | 3 |

By hand: for a group, $Q^P$ is the set of all functions $P \to Q$ (@chk:pshf-exponentials). So it has $|Q|^{|P|}$ elements: $2^3$, $3^2$, $3^1$ and $3^3$. The global elements are the maps of $G$-sets $P \to Q$. A map $\mathsf{y} \to 2$ is constant, since each element of $G$ fixes each point of $2$ and $G$ moves $\mathsf{y}$ in one orbit: two maps. A map from $2$ or $1$ to $\mathsf{y}$ sends a fixed point to a fixed point, and $\mathsf{y}$ has none. The maps $\mathsf{y} \to \mathsf{y}$ are the three elements of $\mathsf{y}$, by the Yoneda lemma.
:::

::: solution exr:pshf-lean-sieves
```lean
import Mathlib.CategoryTheory.Sites.Sieves.Basic

open CategoryTheory

variable {α : Type*} [Preorder α]

/-- The elements `y ≤ x` whose arrow `y ⟶ x` lies in the sieve `S`. -/
def sieveSet {x : α} (S : Sieve x) : Set α :=
  {y | ∃ h : y ≤ x, S.arrows (homOfLE h)}

theorem sieveSet_subset_Iic {x : α} (S : Sieve x) : sieveSet S ⊆ Set.Iic x :=
  fun _ ⟨h, _⟩ => h

theorem sieveSet_lower {x : α} (S : Sieve x) {y z : α} (hyz : y ≤ z)
    (hz : z ∈ sieveSet S) : y ∈ sieveSet S := by
  obtain ⟨h, hS⟩ := hz
  refine ⟨hyz.trans h, ?_⟩
  have h' := S.downward_closed hS (homOfLE hyz)
  rwa [Subsingleton.elim (homOfLE hyz ≫ homOfLE h) (homOfLE (hyz.trans h))] at h'

theorem sieveSet_injective {x : α} : Function.Injective (sieveSet (x := x)) := by
  intro S R hSR
  apply Sieve.ext
  intro y f
  have key : ∀ T : Sieve x, T.arrows f ↔ y ∈ sieveSet T := fun T =>
    ⟨fun hT => ⟨leOfHom f, by rwa [Subsingleton.elim (homOfLE (leOfHom f)) f]⟩,
     fun ⟨h, hT⟩ => by rwa [Subsingleton.elim f (homOfLE h)]⟩
  rw [key S, key R, hSR]

/-- The sieve on `x` of the arrows from the elements of a lower set `D`. -/
def sieveOfSet (x : α) (D : Set α) (hD : ∀ ⦃y z : α⦄, y ≤ z → z ∈ D → y ∈ D) :
    Sieve x where
  arrows := fun y _ => y ∈ D
  downward_closed := fun hy g => hD (leOfHom g) hy

theorem sieveSet_sieveOfSet (x : α) (D : Set α)
    (hD : ∀ ⦃y z : α⦄, y ≤ z → z ∈ D → y ∈ D) (hDx : D ⊆ Set.Iic x) :
    sieveSet (sieveOfSet x D hD) = D := by
  ext y
  exact ⟨fun ⟨_, hy⟩ => hy, fun hy => ⟨hDx hy, hy⟩⟩
```

The file was checked with Lean and Mathlib v4.36.0. In a preorder there is at most one arrow from $y$ to $x$, so all arrows $y \to x$ are equal to `homOfLE h`. The tactic steps use this with `Subsingleton.elim`. The lemma `sieveSet_lower` is the closure of a sieve under composition, and `sieveSet_injective` says that $D(S)$ determines $S$. The lemma `sieveSet_sieveOfSet` builds the sieve of a given down-set. This is part 1 of @ex:pshf-sieves.
:::

::: solution exr:pshf-finite-distributive
1. $L$ is finite, so each family has a finite join and a finite meet, and $L$ is complete. Each join is a finite join, so the law of distribution for finite joins gives it for all joins. By @prop:pshf-complete-heyting, $L$ is a Heyting algebra.
2. Write $\varphi(a) = \{ j \in J : j \le a \}$. It is a down-set of $J$, and $a \le b$ gives $\varphi(a) \subseteq \varphi(b)$.

   First, each $a$ is the join of $\varphi(a)$. We use induction on the number of elements below $a$. If $a = 0$, it is the empty join. If $a \in J$, it is clear. Otherwise $a = b \vee c$ with $b < a$ and $c < a$. By induction $b$ and $c$ are joins of elements of $J$ below them, and these are below $a$. So $a = b \vee c \le \bigvee \varphi(a) \le a$. Hence $\varphi(a) \subseteq \varphi(b)$ gives $a \le b$.

   Next, let $D$ be a down-set of $J$ and $a = \bigvee D$. Each $d \in D$ satisfies $d \le a$, so $D \subseteq \varphi(a)$. Let $j \in \varphi(a)$. Then $j = j \wedge \bigvee D = \bigvee_{d \in D} (j \wedge d)$. An element of $J$ that is a finite join is one of the terms, by induction on the number of terms. The empty join is excluded, since $j \ne 0$. So $j = j \wedge d \le d$ for some $d \in D$, and $j \in D$. Thus $\varphi(a) = D$. So $\varphi$ is a bijection that keeps and reflects the order, and so it keeps meets and joins.
3. View the poset $J$ as a category. A subpresheaf $A$ of $1$ chooses the set of the $c$ with $A(c) \ne \varnothing$, and closure under restriction says that this set is a down-set. The order of $\operatorname{Sub}(1)$ is inclusion. So $\operatorname{Sub}(1)$ is the lattice of down-sets of $J$, and $L \cong \operatorname{Sub}(1)$ by part 2.
:::

::: solution exr:pshf-de-morgan
Call the condition (O). First let (O) hold, and let $A \subseteq P$ and $x \in P(c)$ with $x \notin \neg A$. By @prop:pshf-implication there is $f \colon d \to c$ with $x \cdot f \in A$. Let $f' \colon d' \to c$ be any arrow. By (O) there are $g$ and $g'$ with $fg = f'g'$. Then $(x \cdot f') \cdot g' = (x \cdot f) \cdot g \in A$, so $x \cdot f' \notin \neg A$. This holds for each $f'$, so $x \in \neg\neg A$. So at each stage each element is in $\neg A$ or in $\neg\neg A$, and the union is $P$.

Conversely, let the law hold. Take $f \colon d \to c$, the presheaf $\mathsf{y}(c)$ and the sieve $A = \langle f \rangle$ of all $fg$. The element $1_c$ is not in $\neg A$, since $1_c \cdot f = f \in A$. So $1_c \in \neg\neg A$. For each $f' \colon d' \to c$ this says $f' \notin \neg A$. So some $f'g'$ is in $A$, that is, $f'g' = fg$ for some $g$.

Chains, posets with a least element such as the open sets of a space, groups and commutative monoids satisfy (O). Graphs do not: $s$ and $t$ have only the composites $s$ and $t$ with arrows into $V$. Reflexive graphs fail in the same way. The left zero monoid $\{1, a, b\}$ fails, since $ag = a$ and $bg' = b$.
:::

::: solution exr:pshf-slice-exponential
In $\operatorname{el}(P)$, the arrows $(d, z) \to (c, x)$ are the $f \colon d \to c$ with $x \cdot f = z$. So $\mathsf{y}(c, x)(d, z)$ is this set of arrows, and $(\pi^* X)(d, z) = X(d)$. A map $\theta \colon \mathsf{y}(c, x) \times \pi^* X \to \pi^* Y$ gives for each $f \colon d \to c$ and each $w \in X(d)$ an element $\theta(f, w) \in Y(d)$. The object $(d, x \cdot f)$ is fixed by $f$, so this is a function on the set of pairs $(f, w)$ in $(\mathsf{y}(c) \times X)(d)$. Naturality along $g \colon (e, z \cdot g) \to (d, z)$ reads $\theta(f, w) \cdot g = \theta(fg, w \cdot g)$, which is the naturality of a map $\mathsf{y}(c) \times X \to Y$. So
$$ (\pi^* Y)^{\pi^* X}(c, x) \cong \operatorname{Nat}(\mathsf{y}(c) \times X, Y) = Y^X(c) = \pi^*(Y^X)(c, x) . $$
On both sides, restriction along $h \colon (d, x \cdot h) \to (c, x)$ sends $\theta$ to $(f, w) \mapsto \theta(hf, w)$. So the bijections form an isomorphism of presheaves. Last, the projection $X \times P \to P$ has the fiber $X(c) \times \{x\}$ over $x \in P(c)$, and this is $(\pi^* X)(c, x)$.
:::

::: solution exr:pshf-monoid-truth
The terminal presheaf has one element $\ast$. A subpresheaf holds it or not, and both choices are closed under the action. So there are two subpresheaves.

The truth values at the stage are the right ideals. Let $M_k = \{0, 1, \dots, k\}$ with the product $\max(a, b)$. It is a monoid with the unit $0$. A right ideal $S$ has $\max(s, m) \in S$ for $s \in S$, so it is a set that contains each number above its elements. These are $\varnothing$ and the sets $\{j, \dots, k\}$ for $0 \le j \le k$, so there are $k + 2$. For $n \ge 2$ take $k = n - 2$. The tests of the package check the counts for $k \le 5$.

So the number of truth values at a stage can be large, while the global truth values, the subpresheaves of $1$, are only two. Only $\varnothing$ and $M_k$ are fixed by each $m^*$.
:::

::: solution exr:pshf-cauchy
This is the argument of [@moerdijkvanoosten2007, Section 1.1].

1. Let $p \colon Y \to Z$ be an epimorphism and $\zeta \colon \mathsf{y}(c) \to Z$. By the Yoneda lemma $\zeta$ is an element $z \in Z(c)$. By @prop:pshf-mono-epi, $z = p_c(y)$ for some $y \in Y(c)$, and $\hat{y}$ has $p \hat{y} = \zeta$. The element $1_c$ shows that $\mathsf{y}(c)$ is not initial. Coproducts are disjoint unions at each stage (@ex:pshf-limits). If $\mathsf{y}(c) \cong U + V$, then $1_c$ lies in $U$, say. Each $f = 1_c \cdot f$ is then in $U$, so $V$ is empty.
2. Let $i \colon X \to Y$ and $r \colon Y \to X$ with $ri = 1$, where $Y$ is projective and indecomposable. For $p$ and $\zeta \colon X \to Z$ as above, lift $\zeta r$ to $u$ with $pu = \zeta r$. Then $p(ui) = \zeta$. If $X$ is initial, then the map $r$ forces $Y$ to be empty, which is false. Let $X = U + V$. The preimages $r^{-1}(U)$ and $r^{-1}(V)$ are subpresheaves, and $Y$ is their disjoint union at each stage. So one of them, say $r^{-1}(V)$, is empty. For $v \in V$ we have $r(i(v)) = v$, so $i(v) \in r^{-1}(V)$. Hence $V$ is empty.
3. Let $q \colon \coprod_k \mathsf{y}(c_k) \to X$ be the map that is $\hat{x}_k$ on the summand of the element $x_k \in X(c_k)$, where $k$ runs over all elements. It is onto at each stage, since $x_k = \hat{x}_k(1)$. So it is an epimorphism, and since $X$ is projective, $q \sigma = 1$ for some $\sigma$. The subpresheaves $X_k = \sigma^{-1}(\mathsf{y}(c_k))$ give $X$ as their disjoint union. If two of them were not empty, $X = X_k + \coprod_{l \ne k} X_l$ would show that $X$ is not indecomposable. $X$ is not initial, so exactly one $X_k$ is not empty. Then $\sigma$ factors as $\iota_k i$ with $i \colon X \to \mathsf{y}(c_k)$. With $r = q \iota_k$ we get $ri = q \sigma = 1$.
4. The map $ir \colon \mathsf{y}(c) \to \mathsf{y}(c)$ has $(ir)(ir) = i(ri)r = ir$. By @thm:yon-embedding, $ir = \mathsf{y}(e)$ for an arrow $e \colon c \to c$ with $ee = e$. Split it as $e = jp$ with $p \colon c \to d$, $j \colon d \to c$ and $pj = 1_d$. Put $u = r \, \mathsf{y}(j) \colon \mathsf{y}(d) \to X$ and $v = \mathsf{y}(p) \, i \colon X \to \mathsf{y}(d)$. Then $uv = r \, \mathsf{y}(jp) \, i = r i r i = 1$ and $vu = \mathsf{y}(p) \, \mathsf{y}(jp) \, \mathsf{y}(j) = \mathsf{y}(pj \, pj) = 1$. So $X \cong \mathsf{y}(d)$.
5. Let $\mathcal{C}'$ be the full subcategory of the projective indecomposable presheaves. By parts 1 to 4, its objects are the presheaves isomorphic to some $\mathsf{y}(c)$. So $\mathsf{y} \colon \mathcal{C} \to \mathcal{C}'$ is fully faithful (@thm:yon-embedding) and essentially surjective, and it is an equivalence by @thm:eqv-criterion. An equivalence $F \colon \mathsf{PSh}(\mathcal{C}) \to \mathsf{PSh}(\mathcal{D})$ keeps each property that is defined by maps only. These include epimorphisms, coproducts and initial objects, so also projective and indecomposable objects. So $F$ restricts to a fully faithful and essentially surjective functor $\mathcal{C}' \to \mathcal{D}'$. Hence $\mathcal{C} \simeq \mathcal{C}' \simeq \mathcal{D}' \simeq \mathcal{D}$.

Without the condition on idempotents, parts 1 to 3 still show that the objects of $\mathcal{C}'$ are the retracts of the representable presheaves. So in general the category of presheaves determines $\mathcal{C}$ only up to retracts.
:::
