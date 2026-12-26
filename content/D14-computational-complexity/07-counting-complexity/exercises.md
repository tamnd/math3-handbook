---
title: Exercises
---

::: exercise exr:shrp-three-rows {level=1}
Compute the permanent and the determinant of
$$ \begin{pmatrix} 1 & 2 & 0 \\ 3 & 1 & 1 \\ 0 & 2 & 1 \end{pmatrix} . $$
Draw the directed graph and list its cycle covers with their weights.
:::

::: exercise exr:shrp-board {level=1}
Let $a_n$ be the number of all ways to put dominoes on a $2 \times n$ board such that no two overlap. Squares may stay free. Let $b_n$ be the same number for the board with one more square in the upper row, so $a_0 = b_0 = 1$. Show that $b_n = a_n + b_{n-1}$ for $n \geq 1$ and $a_n = 2 a_{n-1} + a_{n-2} + 2 b_{n-2}$ for $n \geq 2$. Compute $a_4$.
:::

::: exercise exr:shrp-sums {level=1}
Let $f, g \in \mathrm{\#P}$. Show that $f + g$ and $f \cdot g$ are in $\mathrm{\#P}$.
:::

::: exercise exr:shrp-fp {level=1}
A machine computes $f \colon \{0, 1\}^* \to \{0, 1, 2, \dots\}$ in polynomial time, with values in binary. Show that $f \in \mathrm{\#P}$.
:::

::: exercise exr:shrp-pp-oracle {level=2}
Show that $\mathrm{P}^{\mathrm{PP}} = \mathrm{P}^{\mathrm{\#P}}$, where $\mathrm{P}^{\mathrm{PP}}$ is the union of the classes $\mathrm{P}^A$ with $A \in \mathrm{PP}$. Hint: for $g \in \mathrm{\#P}$ the set of all $\langle z, k \rangle$ with $g(z) > k$ is in $\mathrm{PP}$.
:::

::: exercise exr:shrp-mod-two {level=2}
(a) Show that $\operatorname{perm} M \equiv \det M \pmod 2$ for each integer matrix, and that a machine finds this remainder in polynomial time. (b) Conclude that one can decide in polynomial time if a bipartite graph has an odd number of perfect matchings.
:::

::: exercise exr:shrp-clause-table {level=2}
Complete the proof of @lem:shrp-clause: for each set $F$ of at most two outer arcs find the cycle cover, and show that it is the only one.
:::

::: exercise exr:shrp-ryser {level=2}
Prove Ryser's formula @eq:shrp-ryser. Hint: expand the product into a sum over all functions from the rows to the columns.
:::

::: exercise exr:shrp-parity-oracle {level=2}
Let $A \in \mathrm{\oplus P}$. A set $D$ is in $\mathrm{\oplus P}^A$ if there are a polynomial $q$ and a set $B \in \mathrm{P}^A$ such that $x \in D$ exactly if the number of the $y \in \{0,1\}^{q(|x|)}$ with $\langle x, y \rangle \in B$ is odd. Show that $\mathrm{\oplus P}^A \subseteq \mathrm{\oplus P}$. Hint: guess the answers of the oracle.
:::

::: exercise exr:shrp-two-sat {level=2}
Use @exr:shrp-independent-sets to show that the number of satisfying assignments of a formula with two literals in each clause is #P-complete, also if all literals are negated variables.
:::

::: exercise exr:shrp-naive {level=2}
Let $\varphi = (x_1 \wedge \dots \wedge x_{40}) \vee (x_{41} \wedge \dots \wedge x_{80})$. (a) Compute the number $s$ of its satisfying assignments. (b) We draw a million uniform assignments of the $80$ variables. Bound the probability that one of them satisfies $\varphi$. (c) How many samples does @thm:shrp-karp-luby need for an error of $10$ percent?
:::

::: exercise exr:shrp-boxes {level=2}
A *box* is a product of $d$ intervals $[a_j, b_j]$ with integers $a_j < b_j$. Describe a fully polynomial randomized approximation scheme for the volume of the union of $m$ boxes, where the numbers are given in binary. Why does a random point of a large box around all of them not work?
:::

::: exercise exr:shrp-sampling {level=2}
A machine with an oracle for $\mathrm{\#SAT}$ and fair coins gets a satisfiable formula $\varphi$ and $1^k$. Show that it can in polynomial time either give a uniformly random satisfying assignment or say "no result", the latter with probability at most $2^{-k}$.
:::

::: exercise exr:shrp-independent-sets {level=3}
Show that the number of all independent sets of a graph is #P-complete.

1. Let $\Gamma$ be a bipartite graph with $n$ vertices on each side. Join each vertex of the first side to $k$ new vertices of degree $1$. Express the number of all matchings of the new graph by the numbers $m_i$ of the matchings of $\Gamma$ with $i$ edges.
2. Use several values of $k$ to find $m_n$.
3. Go from matchings to independent sets.
:::

::: exercise exr:shrp-mod-four {level=3}
Show that a machine finds the permanent of an integer matrix modulo $4$ in polynomial time. Hint: what happens to the permanent if we add a multiple of one row to another?
:::

::: exercise exr:shrp-average {level=3}
Prove @cor:shrp-average. Use @lem:spcx-primes for the number of primes.
:::

::: exercise exr:shrp-third-level {level=3}
Let $T \subseteq \{0, 1\}^M$ be a set with $M \geq 1$ and $|T| \geq 1$. For a list $h$ of $k$ equations $a \cdot y = b$ let $h(y)$ be the word of the $k$ bits $a \cdot y + b$. Let $I(k)$ be the statement: there are $M$ lists of $k$ equations such that for each $y \in T$ one of the lists has $h(z) \neq h(y)$ for all $z \in T$ with $z \neq y$.

1. Show: if $|T| \leq 2^{k-1}$, then $I(k)$ is true. If $I(k)$ is true, then $|T| \leq M \cdot 2^k$.
2. Let $f \in \mathrm{\#P}$, and let $p \geq 1$ be a polynomial. Show that a deterministic machine in polynomial time with an oracle in $\Sigma_2^p$ computes a number $F$ with @eq:shrp-stockmeyer for each $x$.
:::

::: exercise exr:shrp-lipton-half {level=4}
Let $0 < \varepsilon \leq \frac12$ and $N \geq \frac{2n+1}{\varepsilon} + \frac{3}{\varepsilon^2}$, and let $p > N$ be a prime. Let $\beta$ agree with the permanent on at least the fraction $\frac12 + \varepsilon$ of all $n \times n$ matrices over $\mathbb{F}_p$. Show that a probabilistic machine with $\beta$ as an oracle, in time polynomial in $N$ and $\log p$, finds $\operatorname{perm} A$ for each $A$ with probability at least $\frac23$. The machine may draw uniform elements of $\mathbb{F}_p$. Hint: take the points $A + tR + t^2 Q$ and @thm:bwd-welch.
:::

::: exercise exr:shrp-compute {level=2 compute=true}
(a) The entries of an $n \times n$ matrix are independent fair coins. What is the mean of its permanent? (b) Let $m_{ij} = 1$ if the remainder of $i j$ modulo $19$ is at most $9$, and $m_{ij} = 0$ otherwise, for $1 \leq i, j \leq 18$. Compute the permanent with `Permanent` of the package `examples/D14/counting` and compare it with the mean. (c) What is the determinant of this matrix?
:::

::: exercise exr:shrp-lean-ryser {level=3 lean=true}
Prove Ryser's formula in Lean. Here `#Sᶜ` is $n - |S|$.

```lean
import Mathlib.LinearAlgebra.Matrix.Permanent
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Combinatorics.Enumerative.InclusionExclusion
import Mathlib.Data.Fintype.Perm

open Finset Equiv

theorem ryser {n : ℕ} {R : Type*} [CommRing R] (M : Matrix (Fin n) (Fin n) R) :
    M.permanent = ∑ S : Finset (Fin n), (-1) ^ #Sᶜ * ∏ i, ∑ j ∈ S, M i j := by
  sorry
```
:::
