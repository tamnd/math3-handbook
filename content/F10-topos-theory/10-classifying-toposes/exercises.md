---
title: Exercises
---

::: exercise exr:clto-graph {level=1}
A graph has two sorts $V$ and $E$ and two function symbols $s, t \colon E \to V$. Write a geometric theory whose models in $\mathsf{Set}$ are the graphs in which each vertex is an end of some edge. Which fragment of @fig:clto-fragments does it use? Show that the product of two such graphs, with $(G \times H)V = GV \times HV$ and $(G \times H)E = GE \times HE$, need not be one.
:::

::: exercise exr:clto-injective {level=1}
The sentences $\forall x \, \forall y \, (f(x) = f(y) \to x = y)$ and $\forall x \, \exists y \, (R(x, y) \wedge \forall z \, (R(x, z) \to z = y))$ are not geometric formulas. For each one, give geometric sequents with the same models in $\mathsf{Set}$.
:::

::: exercise exr:clto-empty-sort {level=1}
Let $\mathbb{T}$ have one sort, no symbols, and the axiom $\top \vdash_{x} \bot$. Find $\mathsf{Mod}_{\mathbb{T}}(\mathcal{E})$ for each topos $\mathcal{E}$, and show that $\mathsf{Set}$ classifies $\mathbb{T}$. Compare with the axiom $\top \vdash_{()} \bot$.
:::

::: exercise exr:clto-sierpinski {level=1 source=butzjohnstone1997}
Let $\mathbb{T}$ have no sorts, one proposition letter $p$ and no axioms. Find its syntactic site, and show that $\mathsf{Set}[\mathbb{T}]$ is the *Sierpiński topos* $\mathsf{Set}^{\to}$, whose objects are maps $X_1 \to X_0$ of sets and whose arrows are commutative squares. What are its points?
:::

::: exercise exr:clto-fields {level=2}
The theory of fields has the axioms of commutative rings, $0 = 1 \vdash_{()} \bot$ and $\top \vdash_{x} x = 0 \vee \exists y \, (x y = 1)$. Let $X$ be a space.

1. Show that a ring $R$ in $\mathsf{Sh}(X)$ is a model if and only if it has two properties. First, $R(V) \ne 0$ for each nonempty open $V$. Second, for each section $s \in R(V)$, the opens $W \subseteq V$ on which $s$ is $0$ or a unit cover $V$.
2. Let $X$ be connected and nonempty. Show that $R(X)$ is a field for each model $R$.
3. Show that the local ring $\mathcal{C}_{\mathbb{R}}$ of @ex:clto-continuous-functions is not a model.
:::

::: exercise exr:clto-groups {level=2}
By @thm:clto-algebraic, $[\mathsf{Grp}_{\mathrm{fp}}, \mathsf{Set}]$ classifies groups. Find the subobject $[\![ x . x x = e ]\!]$ of the generic group $U$, and show that it is a representable functor. Show that $\top \vdash_{x, y} x y = y x$ and $\top \vdash_{x} \bigvee_{n \ge 1} x^n = e$ are not valid in $U$.
:::

::: exercise exr:clto-orders {level=2}
Let $\mathbb{T}_{\le}$ be the theory of linear orders of Section 10.2. Let $\mathbb{T}_{<}$ have one relation $<$ and the axioms $x < x \vdash_{x} \bot$, $x < y \wedge y < z \vdash_{x, y, z} x < z$ and $\top \vdash_{x, y} x < y \vee x = y \vee y < x$.

1. Show that on each set, the models of the two theories correspond one to one.
2. Show that $\mathbb{T}_{\le}$ and $\mathbb{T}_{<}$ are not Morita equivalent.
3. Add to $\mathbb{T}_{\le}$ a relation $\#$ with $x \# x \vdash_{x} \bot$ and $\top \vdash_{x, y} x = y \vee x \# y$. Show that the new theory is Morita equivalent to $\mathbb{T}_{<}$.
:::

::: exercise exr:clto-torsion {level=2}
Let $X$ be the set $\mathbb{N}$ with the discrete topology, and let $G$ be the sheaf of groups with $G(V) = \prod_{n \in V} \mathbb{Z}/(n + 1)$. Show that $G$ is a model of the theory of torsion groups, and that the group $G(X)$ has an element of infinite order.
:::

::: exercise exr:clto-not-provable {level=2}
Add a proposition letter $q$ to the theory of @ex:clto-onto-reals, and replace each axiom $\varphi \vdash \psi$ by $q \wedge \varphi \vdash \psi$. Show that the new theory has models in $\mathsf{Set}$, that $q \vdash \bot$ is valid in each of them, and that the theory does not prove $q \vdash \bot$. Deduce that its classifying topos does not have enough points.
:::

::: exercise exr:clto-germs {level=2}
Let $X$ be a space and $x \in X$. Use the point $x$ of $\mathsf{Sh}(X)$ to show that the ring of germs at $x$ of continuous real functions is local, and find its non-units. Show that the ring $\mathcal{C}(\mathbb{R})$ of continuous functions on the line is not local.
:::

::: exercise exr:clto-lean-frame {level=2 lean=true}
In a frame $L$, each letter $p$ of a set $P$ has a value $w(p) \in L$, and each geometric formula of propositional logic has a value. In Lean with Mathlib, prove that each formula has a family $(S_i)_{i \in I}$ of finite sets of letters with the value $\bigvee_i \bigwedge_{p \in S_i} w(p)$, for each frame and each $w$. This is @lem:clto-normal-form without sorts.
:::

::: exercise exr:clto-pairs {level=3}
Let $\mathbb{T}$ have one sort, one unary relation $U$ and no axioms, so a model is an object with a subobject. Let $\mathsf{Pair}$ be the category of the pairs $([n], S)$ with $S \subseteq [n]$, and of the maps $f$ with $f(S) \subseteq S'$.

1. Show that $[\mathsf{Pair}, \mathsf{Set}]$ classifies $\mathbb{T}$, with the generic model $([n], S) \mapsto S \subseteq [n]$.
2. Show that the generic subobject has no complement, although each model in $\mathsf{Set}$ has one.
:::

::: exercise exr:clto-compactness {level=3}
Let $\mathbb{T}$ be a coherent theory.

1. Show that if each finite subset of $\mathbb{T}$ has a model in $\mathsf{Set}$, then $\mathbb{T}$ has one.
2. Let $\mathbb{T}$ have one sort, and let it have a model in $\mathsf{Set}$ with at least $n$ elements for each $n$. Show that it has an infinite model in $\mathsf{Set}$.
:::

::: exercise exr:clto-dlo {level=3}
Let $\mathsf{O}$ be the category of the finite orders $[n] = \{1 < \dots < n\}$, $n \ge 0$, with the strictly increasing maps. The theory of dense orders without ends has one relation $<$, the three axioms of $\mathbb{T}_{<}$ in @exr:clto-orders, and the axioms $\top \vdash_{()} \exists x \, \top$, $\top \vdash_{x} \exists y \, (y < x)$, $\top \vdash_{x} \exists y \, (x < y)$ and $x < y \vdash_{x, y} \exists z \, (x < z \wedge z < y)$.

1. Show that $\mathsf{O}^{\mathrm{op}}$ satisfies the condition on squares, so that it has the atomic topology.
2. Show that the points of $\mathsf{Sh}(\mathsf{O}^{\mathrm{op}}, J_{\mathrm{at}})$ are the models of this theory in $\mathsf{Set}$.
3. Show that any two points whose models are countable are isomorphic.
:::

::: exercise exr:clto-add-letter {level=4 source=breiner2014}
Let $\mathbb{T}$ be a geometric theory over $\Sigma$, and let $\mathbb{T}[p]$ add one proposition letter $p$ with no new axioms. Let $\mathcal{E} = \mathsf{Set}[\mathbb{T}]$, and let $\mathcal{E}^{\to}$ be the category of the arrows $X_1 \to X_0$ of $\mathcal{E}$. Prove that $\mathcal{E}^{\to}$ classifies $\mathbb{T}[p]$, in four steps.

1. Show that $\mathsf{Mod}_{\mathbb{T}[p]}(\mathcal{F}) \simeq \mathsf{Mod}_{\mathbb{T}}(\mathcal{F}) \times \operatorname{Sub}_{\mathcal{F}}(1)$.
2. Let $\mathsf{2}$ be the poset $\{0 < 1\}$ and $\mathcal{D} = \mathcal{C}_{\mathbb{T}} \times \mathsf{2}$. A sieve $S$ on $(c, k)$ covers if the arrows $g$ with $(g, 1_k) \in S$ form a sieve of $J_{\mathbb{T}}(c)$. Show that this is a topology $K$, and that $\mathsf{Sh}(\mathcal{D}, K) \simeq \mathcal{E}^{\to}$.
3. Show that $\mathcal{D}$ has finite limits. Let $A \colon \mathcal{D} \to \mathcal{F}$ be a functor that preserves them, and let $t$ be the terminal object of $\mathcal{C}_{\mathbb{T}}$. Show that $A$ is given by the functor $c \mapsto A(c, 1)$ and the subobject $A(t, 0)$ of $1$.
4. Conclude with @thm:gmor-continuous, and show that $\mathcal{E}^{\to}$ is the product of $\mathcal{E}$ with the Sierpiński topos: geometric morphisms into it are pairs of geometric morphisms into the two.
:::
