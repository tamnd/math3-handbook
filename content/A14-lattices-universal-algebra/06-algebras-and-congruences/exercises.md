---
title: Exercises
---

::: exercise exr:alc-kernel {level=1}
Let $h \colon A \to B$ be a homomorphism and $\psi \in \operatorname{Con} B$. Show that $\{ (a, a') : (h(a), h(a')) \in \psi \}$ is a congruence of $A$, and deduce again that $\ker h$ is one. Then let $A = \{1, 2, 3, 4\}$ and $B = \{x, y, z\}$ be algebras of the empty language, and $h(1) = x$, $h(2) = h(3) = y$, $h(4) = z$. Let $\theta$ have the classes $\{1, 2\}$ and $\{3, 4\}$. Show that $\{ (h(a), h(a')) : (a, a') \in \theta \}$ is not transitive.
:::

::: exercise exr:alc-group-class {level=1}
Let $G$ be a group, an algebra $(G, \cdot, {}^{-1}, 1)$. Show that $1/\theta$ is a normal subgroup for each $\theta \in \operatorname{Con} G$. Show that for each normal subgroup $N$ the relation $a^{-1} b \in N$ is a congruence with class $N$ at $1$. Deduce that $\theta \mapsto 1/\theta$ is a lattice isomorphism of $\operatorname{Con} G$ onto the lattice of the normal subgroups.
:::

::: exercise exr:alc-two-simple {level=1}
Let $n \ge 2$, and let $s(x) = x + 1$ on $\mathbb{Z}/n$. Show that the congruences of the unary algebra $(\mathbb{Z}/n, s)$ are the relations $a - b \in H$ for the subgroups $H$ of $\mathbb{Z}/n$. Deduce that $(\mathbb{Z}/n, s)$ is simple exactly when $n$ is prime. Show that the group $\mathbb{Z}/p$ is simple for each prime $p$.
:::

::: exercise exr:alc-z6 {level=1}
In the group $\mathbb{Z}/6$, let $\theta$ and $\varphi$ have as classes the cosets of $\{0, 2, 4\}$ and of $\{0, 3\}$. Show that $\theta, \varphi$ is a pair of factor congruences, and deduce $\mathbb{Z}/6 \cong \mathbb{Z}/2 \times \mathbb{Z}/3$ from @prop:alc-factor.
:::

::: exercise exr:alc-m3 {level=2}
Show that $\operatorname{Con} M_3 = \{\Delta, \nabla\}$. Then list the homomorphic images of $M_3$ and of $N_5$, up to isomorphism.
:::

::: exercise exr:alc-2x2 {level=2}
Show that the lattice $\mathbf{2} \times \mathbf{2}$ has exactly four congruences and that $\operatorname{Con}(\mathbf{2} \times \mathbf{2}) \cong \mathbf{2} \times \mathbf{2}$. Show that its two atoms form a pair of factor congruences.
:::

::: exercise exr:alc-second-n5 {level=2}
In $N_5$ let $B = \{0, c, 1\}$, and let $\beta$ be the congruence with the classes $\{0, a, b\}$ and $\{c, 1\}$. Find $B^\beta$, $\beta \cap B^2$ and $\beta \cap (B^\beta)^2$. Check @eq:alc-second for them, and give the isomorphism.
:::

::: exercise exr:alc-finite-si-abelian {level=2}
Let $G$ be a finite abelian group, as an algebra $(G, +, -, 0)$. Show that $G$ is subdirectly irreducible exactly when $G \cong \mathbb{Z}/p^n$ for a prime $p$ and some $n \ge 1$. Use @thm:fab-structure.
:::

::: exercise exr:alc-prufer {level=2}
Let $p$ be a prime, and let $C_n$ be the group of the complex numbers $z$ with $z^{p^n} = 1$. Show that the subgroups of $\mathbb{Z}(p^\infty) = \bigcup_n C_n$ other than $\mathbb{Z}(p^\infty)$ are the $C_n$. Deduce that $\mathbb{Z}(p^\infty)$ is subdirectly irreducible and not simple, and find its monolith.
:::

::: exercise exr:alc-finite-sd {level=2}
Let $A$ be a finite algebra. Show that $A$ is isomorphic to a subdirect product of finitely many subdirectly irreducible quotients of $A$. Do not use Zorn's lemma or the axiom of choice.
:::

::: exercise exr:alc-compute {level=2 compute=true}
Use the package `examples/A14/algebra` to compute the number of congruences of each lattice with at most $6$ elements. Which of these lattices are simple?
:::

::: exercise exr:alc-compact {level=2}
Let $A$ be a set, an algebra of the empty language, so that $\operatorname{Con} A = \operatorname{Eq}(A)$. Show that $\theta$ is compact in $\operatorname{Eq}(A)$ exactly when only finitely many elements of $A$ lie in classes of $\theta$ with more than one element. Deduce that $\nabla_{\mathbb{N}}$ is not compact, and write it as the union of a chain of compact elements.
:::

::: exercise exr:alc-con-distributive {level=3}
Let $L$ be a finite distributive lattice, and let $J$ be the set of its join-irreducible elements. For $Q \subseteq J$ let $x \mathrel{\theta_Q} y$ when $\{ j \in Q : j \le x \} = \{ j \in Q : j \le y \}$. Show that each $\theta_Q$ is a congruence, and that $Q \mapsto \theta_Q$ is an isomorphism of $\mathcal{P}(J)$, ordered by $\supseteq$, onto $\operatorname{Con} L$. Deduce that $\operatorname{Con} L$ is a Boolean lattice with $2^{|J|}$ elements.
:::

::: exercise exr:alc-malcev-x {level=3}
Let $A$ be an algebra and $X \subseteq A^2$. Show that $(c, d) \in \operatorname{Cg}^A(X)$ exactly when there are elements $c = z_0, \dots, z_m = d$, pairs $(a_i, b_i) \in X$ and unary polynomials $p_i$ with $\{z_{i-1}, z_i\} = \{p_i(a_i), p_i(b_i)\}$ for $1 \le i \le m$.
:::

::: exercise exr:alc-si-distributive {level=3}
Let $L$ be a distributive lattice and $a \in L$.

1. Show that the kernels of $x \mapsto x \wedge a$ and $x \mapsto x \vee a$ are congruences whose intersection is $\Delta_L$.
2. Deduce that each subdirectly irreducible distributive lattice is isomorphic to $\mathbf{2}$.
3. Deduce from @thm:alc-birkhoff-subdirect that each distributive lattice is isomorphic to a sublattice of a power set.
:::

::: exercise exr:alc-malcev-term {level=3}
Let $A$ be an algebra with a term $p(x, y, z)$ such that $p(x, x, y) = y$ and $p(x, y, y) = x$ for all $x, y \in A$.

1. Show that $\theta \circ \varphi = \varphi \circ \theta = \theta \vee \varphi$ for all $\theta, \varphi \in \operatorname{Con} A$.
2. Check that $x y^{-1} z$ is such a term for groups and $x - y + z$ for rings.
3. The congruences of the lattice $\mathbf{2}$ permute, since it is simple. Show that no lattice term $p$ satisfies both laws in $\mathbf{2}$.
:::

::: exercise exr:alc-lean {level=2 lean=true}
In Lean, show that `Con M` is a complete lattice for a monoid `M`, by the instance of Mathlib. Then show that the kernel of a monoid homomorphism is a congruence. Use `Con.ker`, and then build the congruence by hand.

```lean
import Mathlib.GroupTheory.Congruence.Hom

example (M : Type*) [Monoid M] : CompleteLattice (Con M) := by
  sorry

example {M P : Type*} [Monoid M] [Monoid P] (f : M →* P) :
    ∃ c : Con M, ∀ x y, c x y ↔ f x = f y := by
  sorry
```
:::

## Talk about it

- For groups and rings one class fixes a congruence, and for lattices it does not. Which law of groups makes the difference?
- The proof of @thm:alc-birkhoff-subdirect uses Zorn's lemma. Can you find an infinite algebra where you can name the congruences $\theta_{a, b}$ without it?
- *Teach it.* Compute $\operatorname{Con} N_5$ at a blackboard, with Mal'cev's chains. Then explain why $N_5$ is subdirectly irreducible.
- Project: Extend the package to list the subdirectly irreducible quotients of a finite algebra. Run it on the lattices with at most $6$ elements.
