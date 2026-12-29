---
title: Exercises
---

::: exercise exr:dml-five-distributive {level=1}
Which of the five lattices with five elements in @fig:dml-five are distributive? Prove your answer with @thm:dml-diamond. Use the fact that a sublattice with five elements of a lattice with five elements is the whole lattice.
:::

::: exercise exr:dml-chain {level=1}
Show that each chain is a distributive lattice, in two ways: by the cases $x \le y \le z$, $y \le x \le z$ and so on in the law @eq:dml-distributive, and by @thm:dml-diamond.
:::

::: exercise exr:dml-divisors {level=1}
Prove that the divisor lattice $D_n$ is distributive for each $n \ge 1$. Write $D_n$ as a product of chains, one for each prime that divides $n$, and use @exr:dml-chain and the fact that a product of distributive lattices is distributive.
:::

::: exercise exr:dml-m3-modular {level=1}
Check by hand that the diamond $M_3$ is modular: for each pair $x \le z$ and each $y$, show that both sides of the modular law are equal. Which pairs $x \le z$ must you treat?
:::

::: exercise exr:dml-n5-complements {level=1}
Find all complements of each element of the pentagon $N_5$. Show that $N_5$ is complemented, that one element has two complements, and explain why this proves again that $N_5$ is not distributive.
:::

::: exercise exr:dml-sublattice {level=2}
1. Show that a sublattice of a distributive lattice is distributive.
2. Show that the image $f(L)$ of a distributive lattice $L$ under a lattice homomorphism $f$ is a distributive sublattice.
3. Find a subset of $B_3$ that is a lattice in the order of $B_3$ and is not distributive. Why does this not contradict part 1?
:::

::: exercise exr:dml-median {level=2}
Let $L$ be a lattice. For $x, y, z \in L$ let

$$ m = (x \wedge y) \vee (y \wedge z) \vee (z \wedge x) , \qquad m' = (x \vee y) \wedge (y \vee z) \wedge (z \vee x) . $$

1. Show that $m \le m'$ in each lattice.
2. Show that $m = m'$ for all $x, y, z$ if $L$ is distributive.
3. Compute $m$ and $m'$ for the three middle elements of $M_3$, and for $a$, $b$, $c$ in $N_5$. Deduce that $L$ is distributive if and only if $m = m'$ for all $x, y, z$.
:::

::: exercise exr:dml-affine-plane {level=2}
The plane $\mathbb{F}_2^2$ has four points. Call each set of two points a *line*. Let $L$ be the family of the sets $\emptyset$, the four points, the six lines and the whole plane, ordered by inclusion.

1. Show that $L$ is a closure system, so a lattice with 12 elements. Find its meet and its join.
2. Show that $L$ is graded, and that it is semimodular, with @thm:dml-semimodular.
3. Find two lines for which @eq:dml-rank-inequality is strict, and a pentagon $N_5$ in $L$. So $L$ is not modular.
:::

::: exercise exr:dml-n5-semimodular {level=2}
1. Find $x$, $y$ in $N_5$ with $x \wedge y \lessdot x$ and $y \not\lessdot x \vee y$.
2. Show that $N_5$ is isomorphic to its dual. Deduce that $N_5$ is not lower semimodular either.
3. Find the lattice with 7 elements that is semimodular and not modular. The program of @exr:dml-count says that there is exactly one.
:::

::: exercise exr:dml-closure-count {level=2}
1. Show that a family $\mathcal{C}$ of subsets of $\{1, 2, 3\}$ that holds $\{1, 2, 3\}$ is a closure system if and only if $C \cap D \in \mathcal{C}$ for all $C, D \in \mathcal{C}$.
2. Count the closure systems on $\{1, 2, 3\}$. Sort them by the number of sets with two elements that they hold. You should find 61.
3. Which of the 61 lattices of closed sets are isomorphic to $B_3$? Which are chains with four elements?
:::

::: exercise exr:dml-convex {level=2}
Let $E = \{1, 2, \dots, n\}$, and call a subset of $E$ *convex* if it is empty or of the form $\{i, i + 1, \dots, j\}$ with $i \le j$.

1. Show that the convex sets form a closure system with $1 + n(n + 1)/2$ members, and find the join of two convex sets.
2. Show that this lattice is atomistic and graded, with the size of a set as its rank.
3. Show that $\rho(x) + \rho(y) \le \rho(x \vee y) + \rho(x \wedge y)$ for all $x, y$, so that the dual is semimodular. Show that the lattice itself is not semimodular for $n \ge 3$.
4. Show that for $n \ge 3$ the set $\{2\}$ has no complement. Which part of @prop:dml-atomistic fails, and why does this not contradict the proposition?
:::

::: exercise exr:dml-count {level=2 compute=true}
1. Use `All` of `examples/D13/lattice` to count the lattices with $n$ elements, up to isomorphism, for $n = 1, \dots, 7$. Check that the counts are $1, 1, 1, 2, 5, 15, 53$.
2. Use `IsDistributive`, `IsModular` and `IsSemimodular` to count the distributive, the modular and the semimodular ones among them.
3. Find the 2 lattices with four elements and the 5 with five elements by hand, and check the counts of part 2 for $n \le 5$.
:::

::: exercise exr:dml-lean {level=2 lean=true}
In Lean, prove that each distributive lattice satisfies the modular law. Then apply it to the natural numbers with $\max$ and $\min$. These are the exponents of one prime $p$ in $\operatorname{lcm}$ and $\gcd$, so the result is the modular law for the divisors $p^a$, $p^b$, $p^c$ of a number. Mathlib's `sup_inf_left` is the law $a \sqcup b \sqcap c = (a \sqcup b) \sqcap (a \sqcup c)$.

```lean
import Mathlib

theorem modular_of_distrib {α : Type*} [DistribLattice α] {x z : α} (y : α) (h : x ≤ z) :
    x ⊔ (y ⊓ z) = (x ⊔ y) ⊓ z := by
  sorry

example (a b c : ℕ) (h : a ≤ c) : max a (min b c) = min (max a b) c := by
  sorry
```
:::

::: exercise exr:dml-chains-length {level=3}
This exercise proves Part 1 of @thm:dml-semimodular again, by induction on the length of one maximal chain. Let $L$ be a semimodular lattice with a least element $\hat{0}$ and a greatest element $\hat{1}$, possibly infinite, and let $\hat{0} = c_0 \lessdot c_1 \lessdot \dots \lessdot c_n = \hat{1}$ be a maximal chain of length $n$. In part 1 let $n \ge 1$.

1. Let $d_0 < d_1 < \dots < d_m$ be any finite chain of $L$. Show that the elements $d_i \vee c_1$ form a chain in $[c_1, \hat{1}]$, and that $d_i \vee c_1 = d_{i+1} \vee c_1$ holds for at most one $i$. Use the condition on covers for $c_1$ and $d_i$.
2. By induction on $n$, show that each chain of $L$ has at most $n + 1$ elements.
3. Deduce that each maximal chain of $L$ is finite and has the length $n$.
:::

::: exercise exr:dml-two-chains {level=3}
Let $L$ be a modular lattice, and let $C$ and $D$ be two chains in $L$. Prove that the sublattice generated by $C \cup D$ is distributive. The key is the identity

$$ c_0 \vee \bigvee_{s=1}^{p} (c_s \wedge \delta_s) = c_p \wedge \bigwedge_{s=1}^{p} (c_{s-1} \vee \delta_s) $$ {#eq:dml-staircase}

for elements $c_0 \le c_1 \le \dots \le c_p$ and $\delta_1 \ge \delta_2 \ge \dots \ge \delta_p$ of $L$, with $p \ge 1$.

1. Show that it is enough to treat finite chains $o = c_0 \le c_1 \le \dots \le c_p = i$ and $o = d_0 \le d_1 \le \dots \le d_q = i$ with common ends.
2. Prove @eq:dml-staircase by induction on $p$. Use the modular law twice in the step.
3. Let $H$ be the set of the functions $h \colon \{1, \dots, p\} \to \{0, \dots, q\}$ with $h(1) \ge h(2) \ge \dots \ge h(p)$, ordered by values. Show that $H$ is a distributive lattice. Let $\varphi(h)$ be the two sides of @eq:dml-staircase for $\delta_s = d_{h(s)}$. Show that $\varphi$ is a lattice homomorphism, and that its image holds each $c_s$ and each $d_t$.
4. Conclude with @exr:dml-sublattice.
:::

::: exercise exr:dml-relative {level=3}
Let $L$ be a finite semimodular lattice that is atomistic. Prove that $L$ is relatively complemented. For $x \le z \le y$, take $w \in [x, y]$ maximal with $z \wedge w = x$. If $z \vee w < y$, take an atom $p \le y$ with $p \not\le z \vee w$, and show that $w \vee p$ contradicts the choice of $w$.
:::

::: exercise exr:dml-dilworth {level=4 source=dilworth1954}
Let $L$ be a finite modular lattice, and let $M(L)$ be its set of meet-irreducible elements. By @prop:dml-irreducible-join, $\operatorname{Irr}(L)$ is the set of the elements that cover exactly one element. By its dual, $M(L)$ is the set of the elements that are covered by exactly one element. This exercise proves $|\operatorname{Irr}(L)| = |M(L)|$. R. P. Dilworth proved more in 1954: for each $k$, as many elements cover exactly $k$ elements as are covered by exactly $k$ elements [@dilworth1954].

Let $A$ be the matrix with the rows $j \in \operatorname{Irr}(L) \cup \{\hat{0}\}$ and the columns $m \in M(L) \cup \{\hat{1}\}$, with the entry 1 if $j \le m$ and 0 otherwise. You show that the rows of $A$ are linearly independent over $\mathbb{Q}$. Let $c_j \in \mathbb{Q}$ be numbers with $g(m) = 0$ for each column $m$, where $g(x) = \sum_{j \le x} c_j$ is a sum over the rows $j$.

1. Show that it is enough to prove $g(x) = 0$ for all $x \in L$. Take a minimal row $j$ with $c_j \ne 0$.
2. Let $a$ be an atom. Show that $j \mapsto j \vee a$ sends each row $j$ to $\operatorname{Irr}([a, \hat{1}]) \cup \{a\}$. Use @thm:dml-transposition. Show that $M([a, \hat{1}]) = M(L) \cap [a, \hat{1}]$.
3. Use induction on $|L|$ to show that $g(x) = 0$ for each $x \ne \hat{0}$.
4. Show that $g(\hat{0}) = c_{\hat{0}} = 0$. If $L$ has one atom, then $\hat{0} \in M(L)$. If $L$ has two atoms $a \ne b$, look at the interval $[\hat{0}, a \vee b]$ and its $t \ge 2$ atoms.
5. Deduce $|\operatorname{Irr}(L)| \le |M(L)|$, and then $|\operatorname{Irr}(L)| = |M(L)|$ from the dual lattice.
:::

## Talk about it

- Tell a friend why the divisors of 60 and the subsets of a set obey the same distributive law, and why the subspaces of a plane do not. Use three lines and the numbers 4, 6 and 10.
- The pentagon stops the modular law, and the pentagon and the diamond stop the distributive law. Is there a list of small lattices that stops the semimodular law in the same way? Recall that $\Pi_4$ is semimodular and has a sublattice $N_5$ (@ex:dml-pi-four).
- In @thm:dml-kurosh-ore the number of terms is fixed and in a distributive lattice the terms themselves are fixed. Compare this with the factorization of integers, and with a basis of a vector space.
- *Teach it.* Explain the proof of @thm:dml-pentagon at a blackboard. Start from $x \le z$ with the two sides of the law different, draw @fig:dml-pentagon, and ask your listener which of the five elements could be equal.
- Project: For each $n \le 8$, count the lattices with $n$ elements, and among them the distributive, the modular, the semimodular and the complemented ones. Extend the program of @exr:dml-count, and check your program against the counts of that exercise for $n \le 7$.
