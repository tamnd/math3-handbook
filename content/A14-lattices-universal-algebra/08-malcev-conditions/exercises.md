---
title: Exercises
---

::: exercise exr:mlc-ideals {level=1}
Let $I$ and $J$ be ideals of a ring $R$, with the congruences $\theta_I$ and $\theta_J$ of @prop:alc-rings-ideals. Show that $\theta_I \circ \theta_J = \theta_{I + J} = \theta_J \circ \theta_I$. Deduce that $\theta_I \vee \theta_J = \theta_{I+J}$.
:::

::: exercise exr:mlc-unary {level=1}
Let $n \geq 2$ and $A = (\mathbb{Z}/n, \lambda)$ with $\lambda(a) = a + 1$. Show that the congruences of $A$ are the congruences of the group $\mathbb{Z}/n$, so that $A$ is congruence permutable. Show that each ternary term operation of $A$ is $\lambda^k(x)$, $\lambda^k(y)$ or $\lambda^k(z)$ for some $k \geq 0$. Deduce that $\mathsf{V}(A)$ is not congruence permutable.
:::

::: exercise exr:mlc-n5 {level=1}
Show that two comparable congruences of an algebra permute. Use @ex:alc-n5-congruences to show that all congruences of $N_5$ permute. Find a sublattice of $N_5$ whose congruences do not all permute, and deduce that $\mathsf{V}(N_5)$ is not congruence permutable.
:::

::: exercise exr:mlc-partitions {level=1}
By @chk:mdi-dedekind (2), the equivalence relations on $\{1, 2, 3\}$ form a lattice isomorphic to $M_3$, which is modular. Show that $\{1, 2\}\{3\}$ and $\{1, 3\}\{2\}$ do not permute. Deduce that the variety of sets, with no operations, is not congruence permutable.
:::

::: exercise exr:mlc-semilattice {level=2 source=kearneskiss2013}
Let $C = (\{0, 1, 2\}, \min)$. Find two congruences of $C$ that do not permute. Then show that the variety of semilattices (@exr:hsp-semilattice) is not $n$-permutable for any $n \geq 2$. Use @thm:mlc-hagemann-mitschke, and show that $p_i(1, 1, 0) = 1$ in $(\{0, 1\}, \min)$ for each $i$.
:::

::: exercise exr:mlc-finite-quasigroup {level=2 source=freesemckenzie1987}
Let $(Q, \cdot, \backslash, /)$ be a quasigroup with $|Q| = N$. Show that $a \backslash b = a \cdot (a \cdot ( \cdots (a \cdot b)))$, with $N! - 1$ copies of $a$, and find a similar term for $b / a$. Deduce that the algebra $(Q, \cdot)$ has a Mal'cev term operation.
:::

::: exercise exr:mlc-compatible {level=2}
Let $A$ be an algebra with a Mal'cev term operation, and let $R$ be a subuniverse of $A^2$ that contains $(a, a)$ for each $a \in A$. Show that $R$ is a congruence of $A$.
:::

::: exercise exr:mlc-boolean-four {level=2}
Show that there are exactly four Mal'cev operations on $\{0, 1\}$, and that they differ only at $(0, 1, 0)$ and $(1, 0, 1)$. Write each of them as a Boolean term. Which of them is the term of @ex:mlc-boolean?
:::

::: exercise exr:mlc-latin-squares {level=2 compute=true}
Write a program that lists the $3^9$ binary operation tables on $\{0, 1, 2\}$ and keeps the Latin squares. Check that there are $12$. For each, list the ternary term operations and find a Mal'cev operation among them.
:::

::: exercise exr:mlc-n-plus-one {level=2}
Let $A$ be an $n$-permutable algebra and $\theta, \varphi \in \operatorname{Con} A$. Show that $\theta \circ_{n+1} \varphi = \theta \circ_n \varphi$. Deduce that $A$ is $(n+1)$-permutable and that $\theta \vee \varphi = \theta \circ_n \varphi$. Find terms for @eq:mlc-hm with $n + 1$ from terms for $n$.
:::

::: exercise exr:mlc-implication {level=2}
Check the identities of @ex:mlc-implication on $\{0, 1\}$ with a table. Let $a_1 = (1, 0)$, $a_2 = (0, 1)$ and $a_3 = (1, 1)$ in $(\mathbf{2}_\to)^2$. Show that $\{a_1, a_2, a_3\}$ is a subuniverse, and find two congruences of the subalgebra that do not permute.
:::

::: exercise exr:mlc-reflexive {level=3}
Let $\mathcal{V}$ be a variety. Show that $\mathcal{V}$ is congruence permutable exactly when, for each $A \in \mathcal{V}$, each subuniverse of $A^2$ that contains all $(a, a)$ is symmetric. For one direction, work in $F^2$ with $F = F_{\mathcal{V}}(\{x, y\})$.
:::

::: exercise exr:mlc-goursat {level=3}
Let $\mathcal{V}$ be congruence permutable, $A, B \in \mathcal{V}$, and $R$ a subuniverse of $A \times B$ whose projections to $A$ and to $B$ are onto. Show:

1. If $(a, b), (a, c), (a', c) \in R$, then $(a', b) \in R$.
2. Let $a \mathrel{\alpha} a'$ when $(a, b), (a', b) \in R$ for some $b$, and define $\beta$ on $B$ in the same way. Then $\alpha \in \operatorname{Con} A$ and $\beta \in \operatorname{Con} B$.
3. There is an isomorphism $h \colon A/\alpha \to B/\beta$ with $R = \{ (a, b) : h(a/\alpha) = b/\beta \}$.

This is Goursat's lemma for congruence permutable varieties.
:::

::: exercise exr:mlc-one-step {level=3}
Let $A$ have a Mal'cev term operation, and let $a, b \in A$. Show that $\operatorname{Cg}(a, b)$ is the set of the pairs $(f(a), f(b))$ with $f$ a unary polynomial of $A$ (@def:alc-polynomial). So with a Mal'cev term, the chains of @prop:alc-principal and @exr:alc-malcev-x need only one step. Show that this fails for $(\{0, 1, 2\}, \min)$ with $a = 1$ and $b = 2$. Here $f$ names the polynomial, since $p$ names the Mal'cev term.
:::

::: exercise exr:mlc-lean {level=2 lean=true}
In Lean, the term $xy^{-1}z$ of groups is the function `malcev` below. Prove the two identities of @eq:mlc-malcev-identities.

```lean
import Mathlib.Tactic.Group

/-- The Mal'cev term of groups. -/
def malcev {α : Type*} [Group α] (x y z : α) : α := x * y⁻¹ * z

example {α : Type*} [Group α] (x y : α) : malcev x x y = y := by
  sorry

example {α : Type*} [Group α] (x y : α) : malcev x y y = x := by
  sorry
```
:::

## Talk about it

- The group argument of @sec:mlc-opening uses only the term $ab^{-1}c$. Which other algebras of earlier volumes carry such a term?
- @exr:mlc-unary gives an algebra with permuting congruences whose variety lacks them. Why does @thm:mlc-malcev speak of varieties and not of single algebras?
- *Teach it.* Draw the two paths of @fig:mlc-malcev-proof, and explain how each step becomes one identity of a Mal'cev term.
- Project: Extend the package to search for the terms of @eq:mlc-hm with $n = 3$ on a finite algebra. Run it on $\mathbf{2}_\to$ and on the lattice $\mathbf{2}$.
