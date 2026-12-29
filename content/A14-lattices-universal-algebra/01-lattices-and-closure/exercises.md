---
title: Exercises
---

::: exercise exr:ltc-divisors-join {level=1}
In the lattice of the divisors of $60$, ordered by divisibility, compute $6 \vee 10$, $6 \wedge 10$, $4 \vee 6$ and $15 \wedge 20$. Then find all pairs $\{a, b\}$ of divisors with $a \vee b = 60$ and $a \wedge b = 1$.
:::

::: exercise exr:ltc-union-subgroups {level=1}
Let $H$ and $K$ be subgroups of a group $G$. Show that $H \cup K$ is a subgroup if and only if $H \subseteq K$ or $K \subseteq H$. Deduce that $H \vee K = H \cup K$ in $\operatorname{Sub}(G)$ only when $H$ and $K$ are comparable.
:::

::: exercise exr:ltc-finite-complete {level=1}
Show that each finite lattice is complete.
:::

::: exercise exr:ltc-order-bijection {level=1}
Let $\mathbf{2} \times \mathbf{2}$ be the set $\{0, 1\}^2$ with the order by coordinates, and let $\mathbf{4}$ be the chain $0 < 1 < 2 < 3$. Find all order-preserving bijections from $\mathbf{2} \times \mathbf{2}$ onto $\mathbf{4}$, and show that none of them is a lattice isomorphism.
:::

::: exercise exr:ltc-closed-sets {level=2}
Let $T$ be a topological space. Show that its closed sets, ordered by inclusion, form a complete lattice, with $\bigwedge \mathcal{S} = \bigcap \mathcal{S}$ and $\bigvee \mathcal{S} = \overline{\bigcup \mathcal{S}}$. Show that the join of finitely many closed sets is their union. In $\mathbb{R}$, find the join of the closed sets $[1/n, 1]$ for $n \ge 1$.
:::

::: exercise exr:ltc-equivalence-relations {level=2}
Let $X$ be a set. Show that the equivalence relations on $X$, as subsets of $X \times X$, form a closure system on $X \times X$. So they form a complete lattice. Let $\theta$ and $\varphi$ be equivalence relations. Show that their join is the set of the pairs $(x, y)$ for which there is a chain $x = z_0, z_1, \dots, z_n = y$ in which each pair $(z_{i-1}, z_i)$ lies in $\theta \cup \varphi$.
:::

::: exercise exr:ltc-fixed-not-sublattice {level=2}
On $\mathcal{P}(\{1, 2, 3\})$ let $f(A) = A$ if $A$ has at least two elements, and $f(A) = \varnothing$ otherwise. Show that $f$ is order-preserving, find $\operatorname{Fix} f$, and show that $\operatorname{Fix} f$ is not a sublattice. Then let $g$ be an order-preserving map of a lattice $L$ with $x \le g(x)$ for each $x$. Show that $a \wedge b$ is a fixed point of $g$ when $a$ and $b$ are.
:::

::: exercise exr:ltc-compact-subgroups {level=2}
Let $G$ be a group. Show that the compact elements of $\operatorname{Sub}(G)$ are the finitely generated subgroups. Then show that each finitely generated subgroup of the additive group $\mathbb{Q}$ is cyclic, so that the compact elements of $\operatorname{Sub}(\mathbb{Q})$ are the subgroups $\langle \{q\} \rangle$.
:::

::: exercise exr:ltc-unit-interval {level=2}
Show that the chain $[0, 1]$ is a complete lattice, that $0$ is its only compact element, and that it is not algebraic.
:::

::: exercise exr:ltc-count-closure {level=2 compute=true}
Write a program that lists the families of subsets of $\{1, \dots, n\}$ and keeps the closure systems. Check that it finds $1$, $2$, $7$ and $61$ closure systems for $n = 0, 1, 2, 3$. For $n \le 3$, count the closure operators on $\{1, \dots, n\}$ directly from the three conditions of @def:ltc-closure-operator, and compare. How long does $n = 4$ take?
:::

::: exercise exr:ltc-antichain-completion {level=2}
Let $P$ be an antichain with $n$ elements. Show that $\operatorname{DM}(P)$ has $n + 2$ elements when $n \ge 2$. How many elements does it have when $n = 0$ and when $n = 1$?
:::

::: exercise exr:ltc-schroder-bernstein {level=3}
Let $f : A \to B$ and $g : B \to A$ be injective, and let $\Phi(X) = A \setminus g(B \setminus f(X))$ as in @eq:ltc-sb-map. Let $C_0 = A \setminus g(B)$ and $C_{n+1} = g(f(C_n))$. Show that $\Phi(X) = C_0 \cup g(f(X))$ for each $X \subseteq A$. Show that the least fixed point of $\Phi$ is $C = \bigcup_{n \ge 0} C_n$, the set that F1 uses in its proof (@thm:schroeder-bernstein).
:::

::: exercise exr:ltc-finite-algebraic {level=3}
Show that each closure operator on a finite set is algebraic. Then let $L$ be a complete lattice. Show that each element of $L$ is compact if and only if $L$ has no infinite sequence $a_1 < a_2 < a_3 < \cdots$. You may use the axiom of dependent choice (@def:cho-dependent-choice).
:::

::: exercise exr:ltc-transfinite {level=3}
Let $L$ be a complete lattice, and let $f : L \to L$ be order-preserving. By transfinite recursion (@thm:tfr-recursion) define $x_0 = 0$, $x_{\alpha + 1} = f(x_\alpha)$, and $x_\lambda = \bigvee_{\alpha < \lambda} x_\alpha$ for a limit ordinal $\lambda$.

1. Show that $x_\alpha \le x_\beta$ for $\alpha \le \beta$, and that $x_\alpha \le a$ for each fixed point $a$ of $f$.
2. Use the Hartogs number of $L$ (@def:crd-hartogs) to show that $x_{\alpha + 1} = x_\alpha$ for some ordinal $\alpha$.
3. Deduce that $x_\alpha$ is the least fixed point of $f$.
:::

::: exercise exr:ltc-davis {level=4 source=davis1955}
This exercise proves the converse of @thm:ltc-knaster-tarski, due to Anne C. Davis: a lattice in which each order-preserving map has a fixed point is complete [@davis1955, Theorem 2]. The steps follow the plan of Davis's proof; the details here are ours. Use the axiom of choice.

1. Let $L$ be a lattice in which each well-ordered chain has a join; the empty chain counts, so $L$ has a least element. Show that $L$ is complete. Well-order a subset $S$ as $\{s_\xi : \xi < \alpha\}$ (@thm:cho-well-ordering), and prove by transfinite induction (@thm:tfr-induction) that each set $\{s_\eta : \eta < \xi\}$ has a join.
2. Now let $L$ be a lattice that is not complete, and take a well-ordered chain $W$ with no join. Let $U$ be the set of the upper bounds of $W$. Show that $U$ is an up-set, that $a \wedge b \in U$ for $a, b \in U$, and that $U$ has no least element.
3. Call a chain $V \subseteq U$ dually well-ordered when each nonempty subset of $V$ has a largest element. Use Zorn's lemma (@thm:cho-zorn) to find a dually well-ordered chain $V \subseteq U$ such that no $u \in U$ is below every element of $V$.
4. For $x \notin U$ let $f(x)$ be the least $w \in W$ with $w \not\le x$. For $x \in U$ let $f(x)$ be the largest $v \in V$ with $x \not\le v$. Show that $f$ is well defined and order-preserving, and that it has no fixed point.
5. Conclude that a lattice is complete if and only if each order-preserving map of it to itself has a fixed point.
:::

::: exercise exr:ltc-lean-lfp {level=2 lean=true}
In Lean, state and prove the least fixed point property of @thm:ltc-knaster-tarski for Mathlib's `OrderHom.lfp`: it is a fixed point, and it lies below each $a$ with $f(a) \le a$. Use `OrderHom.isFixedPt_lfp` and `OrderHom.lfp_le`.

```lean
example {α : Type*} [CompleteLattice α] (f : α →o α) :
    f (OrderHom.lfp f) = OrderHom.lfp f ∧ ∀ a, f a ≤ a → OrderHom.lfp f ≤ a := by
  sorry
```
:::

## Talk about it

- In three of the four families of @sec:ltc-opening, the join of two members is often not their union. Explain to a friend why the union fails in these three families, and what the join is instead. Why does it not fail for two closed sets?
- The proof of @thm:ltc-knaster-tarski takes the meet of a set that contains the fixed point that it looks for. Some readers find this circular. Is it? Compare with the proof by iteration of @eq:ltc-kleene.
- A closure operator is determined by its closed sets, and a polarity is determined by its relation. Which closure operators that you know come from a polarity? Try the subgroup operator and the topological closure.
- *Teach it.* Explain at a blackboard why the fixed points of the map of @ex:ltc-not-sublattice form a complete lattice that is not a sublattice. Ask your listener to find another map on the same lattice with the same property.
- Project: Count the closure systems on a set with four elements by a program, and count them again up to a permutation of the four points. Compare the lattices of closed sets that you find with the lattices of Chapter 2.
