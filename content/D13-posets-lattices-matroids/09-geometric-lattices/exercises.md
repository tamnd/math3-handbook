---
title: Exercises
---

::: exercise exr:glt-uniform {level=1}
Let $1 \le k < n$. Use the flats of $U_{k,n}$ from @exr:mtd-uniform-flats to find the Whitney numbers of $L(U_{k,n})$. Check the case $k = 1$ of @thm:glt-levels for $U_{3,6}$.
:::

::: exercise exr:glt-line {level=1}
Let $n \ge 2$. Show that $\chi(U_{2,n}, t) = (t - 1)(t - n + 1)$.
:::

::: exercise exr:glt-diamond {level=1}
Let $M$ be the matroid of @sec:mtd-opening, the cycle matroid of $K_4$ without the edge $14$, with the lines $abc$ and $cde$. Find $\mu(F)$ for each flat $F$ and the polynomial $\chi(M, t)$. Then use @prop:glt-chromatic to find the chromatic polynomial of the graph.
:::

::: exercise exr:glt-non-fano {level=1}
Find the Whitney numbers and the characteristic polynomial of the non-Fano matroid $F_7^-$ of Chapter 8. Compare them with those of $F_7$ in @ex:glt-fano-char.
:::

::: exercise exr:glt-chain {level=1}
Show that the chain $\hat{0} < a < \hat{1}$ is a semimodular lattice that is not geometric. Then add a new top element above $\hat{1}$ of $B_2$, and show that the lattice with five elements that you get is semimodular and not geometric.
:::

::: exercise exr:glt-value-one {level=2}
Let $M$ be a matroid without loops on a nonempty set $E$. Show that $\chi(M, 1) = 0$ in two ways: with @eq:mob-recursion and with @prop:glt-subsets. Deduce that $t - 1$ divides $\chi(M, t)$.
:::

::: exercise exr:glt-nbc-pure {level=2}
Fix an order of the elements of a matroid $M$ of rank $r$. Show that each subset of an NBC set is an NBC set. Show that each NBC set $A$ with $\lvert A \rvert < r$ is contained in an NBC set with $\lvert A \rvert + 1$ elements. So the maximal NBC sets all have $r$ elements.
:::

::: exercise exr:glt-rank-one {level=2}
Find all matroids of rank 1 on $\{1, 2, 3\}$, up to isomorphism. Show that they all have the same lattice of flats. Why does this not contradict @thm:glt-correspondence?
:::

::: exercise exr:glt-complete-nbc {level=2}
Order the edges $ij$ of $K_n$, with $i < j$, first by $j$ and then by $i$. Show that a set $A$ of edges is an NBC set exactly when each vertex $j$ has at most one edge $ij$ with $i < j$ in $A$. Let $e_k(1, 2, \dots, n - 1)$ be the sum of all products of $k$ different numbers among $1, \dots, n - 1$. Deduce that $\lvert w_k \rvert = e_k(1, 2, \dots, n - 1)$ for $M(K_n)$, and $\chi(M(K_n), t) = (t - 1)(t - 2) \cdots (t - n + 1)$.
:::

::: exercise exr:glt-affine-plane {level=2}
Let $M = A_2(3)$ be the matroid of @prop:glt-examples, part 4, on the nine points of $\mathbb{F}_3^2$. Show that each two points lie on exactly one line, and that each line has three points. Deduce that $W = (1, 9, 12, 1)$ and $\chi(M, t) = (t - 1)(t - 4)^2$.
:::

::: exercise exr:glt-atoms {level=2}
Show that each atom of a geometric lattice is a modular element. So in a geometric lattice of rank 2 every element is modular.
:::

::: exercise exr:glt-chordal {level=2}
Let $G$ be the graph on $\{1, 2, 3, 4, 5\}$ with the edges $12, 23, 34, 14, 13, 35, 45$. Show that $G$ is chordal, find a perfect elimination order, and find $P(G, t)$ and $\chi(M(G), t)$ with @prop:glt-chordal. Then use @ex:glt-four-cycle-bond to show that the bond lattice of the 4-cycle is not supersolvable.
:::

::: exercise exr:glt-projective-space {level=2 compute=true}
Let $N$ be the vector matroid of the 15 nonzero vectors of $\mathbb{F}_2^4$. Compute its Whitney numbers and the numbers $\lvert w_k \rvert$ with `Vectors`, `Nonzero`, `Of` and `CharPoly` of `examples/D13/flats`. Explain the numbers $W_k$ by counting subspaces, and the numbers $\lvert w_k \rvert$ with @cor:glt-supersolvable.
:::

::: exercise exr:glt-near-pencil {level=2}
Let $n \ge 3$, and take $n$ points of the real plane such that $n - 1$ of them lie on a line $\ell$ and one point $p$ does not. Show that the points give exactly $n$ lines, so that equality holds in @cor:glt-lines.
:::

::: exercise exr:glt-modular-symmetric {level=3}
Let $L$ be a geometric lattice of rank $r$.

1. Show that each element $x$ of $L$ is the meet of the coatoms above it. Let $y$ be the meet of the coatoms above $x$, and suppose that $y > x$. Take an atom $a \le y$ with $a \not\le x$, and a maximal element $c \ge x$ with $a \not\le c$.
2. Let $L$ also be modular. Show that its dual $L^{*}$ is a geometric lattice.
3. Deduce from @thm:glt-levels for $L$ and $L^{*}$ that $W_k = W_{r-k}$ for each $k$.
:::

::: exercise exr:glt-greene {level=4 source=stanley2012}
Let $L$ be a geometric lattice of rank $r \ge 3$ with $W_1 = W_{r-1}$. This exercise shows that $L$ is modular. For an atom $a$ let $c(a)$ be the number of coatoms above $a$. For a coatom $h$ let $p(h)$ be the number of atoms below $h$.

1. Let $a \not\le h$. Show that the lines $a \vee b$ for the atoms $b \le h$ are different. With @thm:glt-levels in $[a, \hat{1}]$, deduce $c(a) \ge p(h)$.
2. Count the pairs $(a, h)$ with $a \not\le h$ with the weights $1/(W_{r-1} - c(a))$ and $1/(W_1 - p(h))$. Deduce that $c(a) = p(h)$ for each such pair.
3. Deduce that $\ell \wedge h$ is an atom for each coatom $h$ and each line $\ell \not\le h$.
4. Show that $\rho(x \wedge h) = \rho(x) - 1$ for each coatom $h$ and each $x \not\le h$. So each coatom is modular.
5. Show that step 3 holds in $[\hat{0}, h]$ for each coatom $h$, and conclude by induction on $r$ with @lem:glt-transitive.
:::

::: exercise exr:glt-lean {level=2 lean=true}
In Lean, prove that the flats of the uniform matroid $U_{1,n}$ on a finite set $E$ are $\emptyset$ and $E$. The file defines the rank function and the flats directly, as in @def:mtd-flat.

```lean
import Mathlib

open Finset

/-- The rank function of the uniform matroid of rank 1: a finite set has rank 0 if it is empty and 1 otherwise. -/
def rk1 {α : Type*} (A : Finset α) : ℕ := min A.card 1

/-- A set `F ⊆ E` is a flat when each element of `E` whose addition keeps the rank is already in `F`. -/
def IsFlat1 {α : Type*} [DecidableEq α] (E F : Finset α) : Prop :=
  F ⊆ E ∧ ∀ e ∈ E, rk1 (insert e F) = rk1 F → e ∈ F

theorem isFlat1_iff {α : Type*} [DecidableEq α] (E F : Finset α) :
    IsFlat1 E F ↔ F = ∅ ∨ F = E := by
  sorry
```
:::

## Talk about it

- Explain to a friend why the partitions of a 4-set and the flats of $K_4$ come in the same numbers, rank by rank. Use @fig:glt-partitions.
- *Teach it.* Show at a blackboard how the involution of @thm:glt-broken-circuits cancels the sets that contain a broken circuit, with the triangle and the order $a < b < c$.
- The broken circuit theorem gives the same numbers for every order of the elements, but the NBC sets change. Find two orders of the edges of the 4-cycle with different NBC sets.
- Project: For each geometric lattice from a matroid with at most six elements, list the values of $k$ with $W_k = W_{r-k}$. Use `Classes` and `Of` of `examples/D13/flats`, and compare the list with the modular lattices.
