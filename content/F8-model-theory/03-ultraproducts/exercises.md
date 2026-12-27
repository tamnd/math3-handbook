---
title: Exercises
---

::: exercise exr:ulpr-principal {level=1}
Let $U$ be the principal ultrafilter of $i_0 \in I$. Show that $[a] \mapsto a(i_0)$ is well defined, and that it is an isomorphism from $\prod_{i \in I} \mathfrak{M}_i / U$ to $\mathfrak{M}_{i_0}$.
:::

::: exercise exr:ulpr-characteristic {level=1}
Let $U$ be an ultrafilter on the set $P$ of the primes.

1. Find the characteristic of $\prod_p \mathbb{F}_p / U$ for each $U$, also for a principal one.
2. Let $U$ be nonprincipal. Find a function $a$ with $[a] = 1/10$ in $\mathbb{K}$, and give its values at the primes 2, 3, 5, 7, 11 and 13.
:::

::: exercise exr:ulpr-groups {level=1}
Let $n \geq 1$, and let $G_i$ be a group with exactly $n$ elements for each $i \in I$. Show that $\prod_{i \in I} G_i / U$ is a group with exactly $n$ elements. When is it cyclic?
:::

::: exercise exr:ulpr-infinitely-small {level=1}
Let $\delta$ and $\delta'$ be infinitely small, and let $x \in {}^*\mathbb{R}$ be finite.

1. Show that $\delta + \delta'$, $\delta \delta'$ and $x \delta$ are infinitely small.
2. Show that $1/x$ is finite if $x$ is not infinitely small.
3. Show with three examples that $\delta / \delta'$ can be infinitely small, can have the standard part $2$, and can be not finite.
:::

::: exercise exr:ulpr-few-factors {level=2}
Let $\mathfrak{N}_1, \dots, \mathfrak{N}_k$ be structures such that each factor $\mathfrak{M}_i$ is isomorphic to one of them.

1. Show that $\prod_{i \in I} \mathfrak{M}_i / U$ is isomorphic to an ultrapower $\mathfrak{N}_j^I / U$.
2. Let $\mathcal{L}$ be finite, and let all $\mathfrak{M}_i$ have at most $n$ elements. Show that the ultraproduct is isomorphic to one of its factors.
:::

::: exercise exr:ulpr-torsion {level=2}
Let $H = \prod_{n \geq 1} (\mathbb{Z}/n) / U$ with a nonprincipal $U$. By @ex:ulpr-no-axioms, $H$ has an element of infinite order.

1. When does $H$ have an element of order 2?
2. Find a $U$ for which $H$ has an element of each finite order, and a $U$ for which $0$ is the only element of finite order.
:::

::: exercise exr:ulpr-natural-numbers {level=2}
Let $\mathfrak{M}$ be the ultrapower of $(\mathbb{N}, <)$ over a nonprincipal ultrafilter on $\mathbb{N}$.

1. Show that each element of $M \setminus \mathbb{N}$ lies above all of $\mathbb{N}$, and that $M \setminus \mathbb{N}$ has no least element. So $\mathfrak{M}$ is not well-ordered.
2. Each nonempty subset of $\mathbb{N}$ has a least element. Why does the theorem of Łoś not carry this over to $\mathfrak{M}$?
:::

::: exercise exr:ulpr-connected {level=2}
1. Let $P_n$ be the path with the vertices $0, 1, \dots, n$. Show that an ultraproduct of the graphs $P_n$ over a nonprincipal ultrafilter on $\mathbb{N}$ is not connected.
2. Show that the class of the graphs that are not connected is closed under ultraproducts, and that it has no axioms either.
:::

::: exercise exr:ulpr-squares {level=2}
Let $U$ be nonprincipal. Show that the nonzero squares form a subgroup of index 2 in $\mathbb{K}^\times$. Conclude that either one or all three of the elements $-1$, $2$ and $-2$ are squares in $\mathbb{K}$.
:::

::: exercise exr:ulpr-cubes {level=2}
Let $S$ be the set of the primes $p$ for which $2$ is a cube in $\mathbb{F}_p$.

1. Show that $2$ is a cube in $\mathbb{K}$ if and only if $S \in U$. Which of the primes 3, 5, 7 and 31 are in $S$?
2. Find a nonprincipal $U$ for which each element of $\mathbb{K}$ is a cube.
:::

::: exercise exr:ulpr-limits {level=2}
Let $a \colon \mathbb{N} \to \mathbb{R}$ be a sequence and $L \in \mathbb{R}$. An element $N \in {}^*\mathbb{N}$ is called *infinite* if $N \notin \mathbb{N}$.

1. Show that $a_n \to L$ if and only if ${}^*a(N) \approx L$ for each infinite $N$.
2. Let $a_n \to L$ and $b_n \to M$. Prove $a_n b_n \to LM$ with part 1.
:::

::: exercise exr:ulpr-countably-incomplete {level=2}
1. Show that each nonprincipal ultrafilter on a countable set is countably incomplete.
2. Let $U$ be an ultrafilter on any set $I$. Show that $U$ is countably incomplete if and only if there is a map $h \colon I \to \mathbb{N}$ such that $h^{-1}(n) \notin U$ for each $n$.
:::

::: exercise exr:ulpr-finite-order {level=2}
Let $A$ be an infinite linear order with a first and a last element. Suppose that each element except the last one has a next element, and that each element except the first one has a previous one. For example, let $A$ be a copy of $\mathbb{N}$ with a reversed copy of $\mathbb{N}$ above it.

1. Let $m \geq 2^n + 1$. Find a strategy with which Duplicator wins the game of $n$ rounds on $A$ and $L_m$ (@thm:dfn-ef).
2. Conclude that $A$ is pseudofinite, and show that $(\mathbb{N}, <)$ and $(\mathbb{Q}, <)$ are not.
:::

::: exercise exr:ulpr-no-countable-ultrapower {level=2}
Let $\mathfrak{M}$ be a countably infinite structure in a countable language, and let $U$ be an ultrafilter on $\mathbb{N}$. Show that the diagonal map is onto or $\mathfrak{M}^{\mathbb{N}} / U$ is uncountable. Then find an elementary extension of $\mathfrak{M}$ that is countable and different from $\mathfrak{M}$.
:::

::: exercise exr:ulpr-not-aleph-zero {level=3}
In the language without symbols, let $\mathcal{C}$ be the class of the nonempty sets $X$ with $\lvert X \rvert \neq \aleph_0$. Show that $\mathcal{C}$ is closed under ultraproducts and isomorphisms, and not under elementary equivalence. Treat all index sets and all ultrafilters.
:::

::: exercise exr:ulpr-frobenius {level=3}
Let $L = \prod_p \overline{\mathbb{F}_p} / U$ with a nonprincipal $U$.

1. Show that the maps $x \mapsto x^p$ on $\overline{\mathbb{F}_p}$ give an automorphism $\Phi$ of $L$ that is not the identity.
2. Let $\sigma$ be an automorphism of the field $L$ whose graph is definable with parameters. Show that $\sigma$ is the identity. So $\Phi$ is not definable in the field $L$, although $x \mapsto x^p$ is definable in each factor.

*Hint.* Let $k$ be the algebraic closure in $L$ of the field that the parameters generate. For $t \in L \setminus k$, use automorphisms of $L$ over $k(t)$ to show that $\sigma(t) = r(t)$ for a rational function $r$ over $k$. Then show that the same $r$ serves for all $t \in L \setminus k$, and that $r(X) = X$.
:::

::: exercise exr:ulpr-ax-isomorphic {level=4}
For a field $K$ of characteristic 0 let $\operatorname{Abs}(K)$ be the field of the elements of $K$ that are algebraic over $\mathbb{Q}$. Use without proof this form of the theorem of Ax [@chatzidakis2009, (4.5)]: *two pseudofinite fields $K$ and $K'$ of characteristic 0 are elementarily equivalent if $\operatorname{Abs}(K) \cong \operatorname{Abs}(K')$.* Assume $2^{\aleph_0} = \aleph_1$. Let $U$ and $V$ be nonprincipal ultrafilters on $P$, with $\mathbb{K}_U = \prod_p \mathbb{F}_p / U$ and $\mathbb{K}_V = \prod_p \mathbb{F}_p / V$.

1. Show that $\mathbb{K}_U \cong \mathbb{K}_V$ if and only if $\operatorname{Abs}(\mathbb{K}_U) \cong \operatorname{Abs}(\mathbb{K}_V)$. Where does the proof of @thm:ulpr-isomorphic-ch use that the structures are ultrapowers?
2. For $f \in \mathbb{Z}[x]$ let $S_f$ be the set of the primes $p$ for which $f$ has a root in $\mathbb{F}_p$. Show that $\mathbb{K}_U \cong \mathbb{K}_V$ if and only if $S_f \in U \iff S_f \in V$ for each $f \in \mathbb{Z}[x]$.

*Hint.* For part 2, let $A$ and $B$ be algebraic extensions of $\mathbb{Q}$ such that the same polynomials have roots in both. First embed each finite extension of $\mathbb{Q}$ in $A$ into $B$, then all of $A$. Why is an embedding of $A$ into itself onto?
:::

::: exercise exr:ulpr-lean-infinite {level=2 lean=true}
Prove in Lean that an ultraproduct of finite sets of growing sizes is infinite. Start from this statement.

```lean
theorem ultraproduct_infinite {ι : Type*} (U : Ultrafilter ι) (M : ι → Type*)
    [∀ i, Finite (M i)] [∀ i, Nonempty (M i)]
    (h : ∀ n : ℕ, ∀ᶠ i in (U : Filter ι), n ≤ Nat.card (M i)) :
    Infinite ((U : Filter ι).Product M)
```

*Hint.* Regard each $M_i$ as a structure for `Language.empty`. In Mathlib the theorem of Łoś for sentences is `Ultraproduct.sentence_realize`, and `Sentence.realize_cardGe` treats the sentence "there are at least $n$ elements".
:::

## Talk about it

- Two students take different ultrafilters $U$ on the primes. On which sentences about $\mathbb{K}$ do they agree?
- Explain to a friend how longer and longer cycles lead to a graph without any cycle.
- *Teach it.* Show with a table of five rows how two lists of numbers can be equal in an ultraproduct and different in the table.
- Project: Choose a theorem on finite graphs or finite groups. Which part of it survives in an ultraproduct, and what does the infinite statement say?
