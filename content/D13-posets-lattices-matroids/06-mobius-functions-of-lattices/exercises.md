---
title: Exercises
---

::: exercise exr:mfl-small {level=1}
Compute $\mu(\hat{0}, \hat{1})$ for the diamond $M_3$, with three atoms, and for the hexagon $H$, with $\hat{0} < a < c < \hat{1}$ and $\hat{0} < b < d < \hat{1}$ and no other relations. Show that $H$ is graded of rank $3$ but not semimodular, and that the sign rule of @thm:mfl-sign fails for $H$.
:::

::: exercise exr:mfl-weisner-three {level=1}
In $B_3$ let $a = \{1\}$. For each $z \in B_3$, list the sets $x$ with $x \cup a = z$, and check @eq:mfl-weisner. Then let $a = \{1, 2\}$, and check @eq:mfl-weisner-dual for each $w$.
:::

::: exercise exr:mfl-crosscut-chain {level=1}
Let $L$ be a chain with $n \ge 1$ elements. Find the numbers $N_k$ of @thm:mfl-crosscut. For $n \ge 3$, find all crosscuts of $L$, and check @eq:mfl-crosscut-general for each of them.
:::

::: exercise exr:mfl-divisors-complement {level=1}
Find the elements of $D_{12}$ that have no complement. Explain $\mu(1, 12) = 0$ once with @cor:mfl-no-complement and once with @cor:mfl-atoms.
:::

::: exercise exr:mfl-chain-algebra {level=1}
Let $L$ be the chain $0 < 1 < 2$. Write $e_0$, $e_1$ and $e_2$ of @prop:mfl-idempotents in the basis $0, 1, 2$ of $A(L)$. Check $e_1 e_1 = e_1$ and $e_1 e_2 = 0$ with the product $x \cdot y = x \wedge y$.
:::

::: exercise exr:mfl-diamonds {level=2}
For $n \ge 1$ let $M_n$ be the lattice with $\hat{0}$, $n$ atoms and $\hat{1}$. Show that $\mu(\hat{0}, \hat{1}) = n - 1$ in three ways: with @thm:mfl-weisner, with @thm:mfl-crosscut and with @thm:mfl-crapo. Which elements of $M_n$ have comparable complements?
:::

::: exercise exr:mfl-partitions {level=2}
Let $\mu_n = \mu(\hat{0}, \hat{1})$ in $\Pi_n$. Use Part 2 of @thm:mfl-weisner with the coatom $a = \{1, \dots, n - 1\} | \{n\}$ to show $\mu_n = -(n - 1) \mu_{n-1}$ for $n \ge 2$. Deduce $\mu_n = (-1)^{n-1} (n - 1)!$, the value of @thm:mob-partition-lattice. Use @prop:mob-partition-intervals for the intervals $[x, \hat{1}]$.
:::

::: exercise exr:mfl-subspaces {level=2}
Let $\mu_n = \mu(\hat{0}, \hat{1})$ in the lattice of subspaces of $\mathbb{F}_p^n$. Use Part 2 of @thm:mfl-weisner with a hyperplane $a$ to show $\mu_n = -p^{n-1} \mu_{n-1}$ for $n \ge 1$. Deduce the value $(-1)^n p^{\binom{n}{2}}$ of @thm:mob-subspace.
:::

::: exercise exr:mfl-coatoms {level=2 source=stanley2012}
Let $L$ be a finite lattice, and let $X \subseteq L \setminus \{\hat{1}\}$ contain all coatoms. Let $M_k$ be the number of sets $S \subseteq X$ with $\lvert S \rvert = k$ and $\bigwedge S = \hat{0}$. Prove $\mu(\hat{0}, \hat{1}) = \sum_{k \ge 0} (-1)^k M_k$ in two ways: from the form of @thm:mfl-crosscut with a set $X$ in the place of $A$, for the dual lattice, and directly. Use it for $B_3$ and its coatoms.
:::

::: exercise exr:mfl-lcm {level=2}
Use @prop:mfl-determinant with $f(k) = 1/k$ to prove

$$ \det \bigl[ \operatorname{lcm}(i, j) \bigr]_{i, j = 1}^{n} = \prod_{k=1}^{n} \Bigl( k \prod_{p \mid k} (1 - p) \Bigr) , $$

where $p$ runs over the primes that divide $k$. Check the value for $n = 3$ directly.
:::

::: exercise exr:mfl-strict-chain {level=2}
Let $P$ be a chain with $n$ elements. Find $\Omega^{\circ}(P, m)$, and check @eq:mfl-reciprocity with the value of $\Omega(P, m)$ from @sec:lnx-order-polynomial.
:::

::: exercise exr:mfl-intervals {level=2 compute=true}
For $n \ge 1$ let $I_n$ be the set of the intervals $\{i, i + 1, \dots, j\}$ with $1 \le i \le j \le n$, together with $\varnothing$, ordered by inclusion.

1. Show that $I_n$ is a lattice.
2. Build $I_n$ with `FromRelation` of `examples/D13/lattice`, and use `FromLattice` and `MuFrom` of `examples/D13/mobiuslat` to compute $\mu(\varnothing, \{1, \dots, n\})$ for $n = 1, \dots, 8$. Check that the values are $-1, 1, 0, 0, 0, 0, 0, 0$.
3. Prove these values with @thm:mfl-crosscut.
:::

::: exercise exr:mfl-complemented {level=3 compute=true}
The converse of @cor:mfl-no-complement is false.

1. Use `All` and `IsComplemented` of `examples/D13/lattice` and `MuFrom` of `examples/D13/mobiuslat` to show that each complemented lattice with at most 7 elements has $\mu(\hat{0}, \hat{1}) \ne 0$.
2. Find a complemented lattice with 8 elements and $\mu(\hat{0}, \hat{1}) = 0$. Take three atoms, and let one atom lie below exactly one element other than itself and $\hat{1}$.
:::

::: exercise exr:mfl-gcd-power {level=3}
Let $k \ge 1$. For $m \ge 1$ let $J_k(m)$ be the number of $k$-tuples $(i_1, \dots, i_k) \in [m]^k$ with $\gcd(i_1, \dots, i_k, m) = 1$. Prove $\sum_{d \mid m} J_k(d) = m^k$, and deduce

$$ \det \bigl[ \gcd(i, j)^k \bigr]_{i, j = 1}^{n} = J_k(1) \, J_k(2) \cdots J_k(n) . $$

Show that $J_1 = \varphi$, so that $k = 1$ is @eq:mfl-smith.
:::

::: exercise exr:mfl-nbb {level=4 source=blasssagan1997}
Let $L$ be a finite lattice with the set $A$ of atoms, and fix a total order $\lhd$ on $A$. A nonempty set $D \subseteq A$ is *bounded below* if some atom $a$ has $a \lhd d$ for each $d \in D$ and $a \le \bigvee D$. A set $S \subseteq A$ is *NBB* if no subset of $S$ is bounded below. A. Blass and B. Sagan proved

$$ \mu(\hat{0}, x) = \sum_{S \text{ NBB}, \; \bigvee S = x} (-1)^{\lvert S \rvert} . $$

1. Show that the sum of $(-1)^{\lvert S \rvert}$ over all $S \subseteq A$ with $\bigvee S = x$ is $\mu(\hat{0}, x)$.
2. For a set $S$ that is not NBB, let $a_0(S)$ be the $\lhd$-least atom that bounds some subset of $S$ below. Let $S^{*} = S \mathbin{\triangle} \{a_0(S)\}$. Show that $\bigvee S^{*} = \bigvee S$.
3. Show that $S^{*}$ is not NBB and that $a_0(S^{*}) = a_0(S)$. For $a_0 \notin S$, a subset $D^{\prime}$ of $S \cup \{a_0\}$ that contains $a_0$ can be replaced by $(D^{\prime} \setminus \{a_0\}) \cup D$, where $D \subseteq S$ is a set that $a_0$ bounds below.
4. Conclude the theorem. Then find the NBB sets of $\Pi_3$ for the order $12 \lhd 13 \lhd 23$.
:::

::: exercise exr:mfl-lean {level=2 lean=true}
In Lean, prove @eq:mfl-determinant for the chain $0 < 1 < 2$, where $x \wedge y = \min(x, y)$. Mathlib has `Matrix.det_fin_three`.

```lean
import Mathlib

open Matrix

theorem chain_three_det (f : Fin 3 → ℚ) :
    (Matrix.of fun i j : Fin 3 => f (min i j)).det = f 0 * (f 1 - f 0) * (f 2 - f 1) := by
  sorry
```
:::

## Talk about it

- Weisner, the crosscut theorem and Crapo all cut the recursion for $\mu$ down to fewer elements. Explain to a friend which elements each one keeps, with $\Pi_4$ as the example.
- *Teach it.* Explain the four steps of the proof of @thm:mfl-crapo at a blackboard. Draw $N_5$ and ask your listener which pairs survive each step.
- Why does reciprocity need the strict order polynomial? Try $m = 1$ with the poset $2 + 1$, and say what $\Omega(P, -1) = 0$ means.
- Project: For each lattice with at most 7 elements, find the largest number of terms that @thm:mfl-crapo needs over all choices of $a$, and the smallest. Use `Complements` of `examples/D13/mobiuslat`.
