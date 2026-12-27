---
title: Exercises
---

::: exercise exr:schz-dihedral-hall {level=1}
Find the Hall subgroups of $D_{15}$ for every set of primes, and count them. Show that every subgroup of $D_{15}$ is a Hall subgroup. How many subgroups has $D_{15}$?
:::

::: exercise exr:schz-order-fifteen {level=1}
Show that every group of order 15 is cyclic. Conclude again that $A_5$ has no subgroup of order 15. What is the smallest $n$ such that $S_n$ has a subgroup of order 15?
:::

::: exercise exr:schz-dihedral-complement {level=1}
Let $n \ge 3$ be odd. Find all complements of the group of rotations in $D_n$, and show by a direct computation that they are conjugate. What changes for even $n$?
:::

::: exercise exr:schz-chief-factors {level=1}
Show that $S_4$ has exactly one chief series, and find its factors. How many composition series has $S_4$? Then find all chief series of $D_6$, the group of order 12.
:::

::: exercise exr:schz-normal-hall {level=2}
Let $H$ be a normal Hall subgroup of a finite group $G$. Show that $H$ is characteristic in $G$. Conclude: if $N \trianglelefteq G$ and $H$ is a normal Hall subgroup of $N$, then $H \trianglelefteq G$.
:::

::: exercise exr:schz-hall-normal {level=2}
Let $G$ be a finite solvable group with a normal subgroup $N$. Write $\nu(G)$ for the number of Hall $\pi$-subgroups of $G$.

1. Show that every Hall $\pi$-subgroup of $G/N$ has the form $HN/N$, and every one of $N$ has the form $H \cap N$, with a Hall $\pi$-subgroup $H$ of $G$.
2. Show that $\nu(G/N)$ and $\nu(N)$ divide $\nu(G)$.
3. Find a subgroup $U$ of $S_3$ and a Hall subgroup $H$ of $S_3$ such that $H \cap U$ is not a Hall subgroup of $U$ for the same primes.
:::

::: exercise exr:schz-s5-hall {level=2}
Show that $S_5$ has a Hall subgroup for $\{2, 3\}$, but none for $\{2, 5\}$ and none for $\{3, 5\}$.
:::

::: exercise exr:schz-minimal-normal-solvable {level=2}
Let $N$ be a minimal normal subgroup of a finite solvable group $G$. Show that $N$ is an elementary abelian $p$-group for a prime $p$. Use the derived subgroup of $N$, and do not use @thm:prim-minimal-normal.
:::

::: exercise exr:schz-sylow-tower {level=2}
Let $G$ be a finite group in which each maximal subgroup has prime index, and let $p_1 > p_2 > \dots > p_k$ be the primes that divide $|G|$. Step 1 in the proof of @thm:schz-huppert shows that the Sylow $p_1$-subgroup is normal. Show that there are normal subgroups $1 = T_0 < T_1 < \dots < T_k = G$ such that $T_i/T_{i-1}$ is a Sylow $p_i$-subgroup of $G/T_{i-1}$. Conclude that the elements of odd order in a supersolvable group form a normal subgroup. Then find a group with such a series that is not supersolvable.
:::

::: exercise exr:schz-transitive-automorphisms {level=2}
Let $G \ne 1$ be a finite group such that for all $x, y \in G$ other than 1 there is an automorphism $\alpha$ of $G$ with $\alpha(x) = y$. Show that $G$ is an elementary abelian $p$-group. Show that all elementary abelian $p$-groups have this property.
:::

::: exercise exr:schz-commutator-group {level=2}
Let $A$ act on a finite group $G$ by automorphisms. The orders need not be prime to each other.

1. Show that $[G, A]$ is normal in $G$, and that it is the smallest $A$-invariant normal subgroup $N$ of $G$ such that $A$ fixes every element of $G/N$.
2. What is $[G, A]$ if $A = G$ acts by conjugation?
3. Find a group $G \ne 1$ with a group $A$ of automorphisms such that $[[G, A], A] = 1$ and $[G, A] \ne 1$.
:::

::: exercise exr:schz-self-centralizing {level=2}
Let $N$ be a normal subgroup of a finite group $G$ with $C_G(N) \le N$. Let $\alpha$ be an automorphism of $G$ whose order is prime to $|G|$, and let $\alpha(x) = x$ for all $x \in N$. Show that $\alpha = 1$. Find an automorphism of $D_4$ which shows that the assumption on the order is necessary.
:::

::: exercise exr:schz-supersolvable-closure {level=2}
Show that subgroups, quotients and direct products of supersolvable groups are supersolvable. Show that $G$ is supersolvable if $G/N$ is supersolvable for a cyclic normal subgroup $N$. Is it enough that $N$ and $G/N$ are supersolvable?
:::

::: exercise exr:schz-hall-number {level=3 source=hall1928}
Let $G$ be a finite solvable group. Show that the number of its Hall $\pi$-subgroups is a product of prime powers, each of them 1 modulo some prime in $\pi$. Hint: compare $G$ with $G/M$ for a minimal normal subgroup $M$. The quotient of the two numbers is the number of complements of $M$ in a subgroup.
:::

::: exercise exr:schz-order-sixty {level=2}
Let $|G| = 60$, and let a Sylow 5-subgroup of $G$ be normal. Show without Burnside's theorem that $G$ is solvable. How many subgroups of order 15 can $G$ have?
:::

::: exercise exr:schz-permuting {level=3}
Let $p_1, \dots, p_k$ be the primes that divide $|G|$. Suppose that $G$ has a Sylow $p_i$-subgroup $P_i$ for each $i$ such that $P_iP_j = P_jP_i$ for all $i$ and $j$. Show that $G$ is solvable. For which pairs of primes has $A_5$ two Sylow subgroups $P$ and $Q$ with $PQ = QP$?
:::

::: exercise exr:schz-nilpotent-numbers {level=4 source=pazderski1959 compute=true}
Call $n$ a *nilpotent number* if every group of order $n$ is nilpotent. Pazderski proved this criterion: $n$ is a nilpotent number if and only if no prime divisor of $n$ divides $p^k - 1$ for a prime power $p^k > 1$ that divides $n$.

1. Prove that the condition is necessary. Hint: $p^k - 1$ divides the order of $\mathrm{GL}_k(p)$.
2. Find all nilpotent numbers below 1000 with a program. How many are there, and how many of them are not prime powers? Which even numbers occur?
3. For which of these numbers is every group of order $n$ abelian?
:::

::: exercise exr:schz-lean-complement {level=2 lean=true}
Let $N$ be a normal subgroup of order 4 and index 3 in a group $G$. Prove in Lean that $G$ has a subgroup $H$ of order 3 with $N \cap H = 1$ such that $N$ and $H$ generate $G$. Mathlib has the existence part of the Schur-Zassenhaus theorem as `Subgroup.exists_right_complement'_of_coprime`.
:::

## Talk about it

- *Teach it.* Draw the table of @fig:schz-averaging, and let somebody choose one map in each column. Compute the average of the three rows and show the complement that comes out. Which choices give the same complement?
- For one prime every group has a Sylow subgroup. For two primes a group can miss a Hall subgroup. Where does a proof of Sylow's theorem break down if you replace $p$ by a set of two primes?
- The conjugacy of complements holds in all cases, but one case needs the odd order theorem. Would you state the theorem with or without the solvability assumption? What does a reader need to know?
- Project: The program of @sec:schz-computing finds one complement. Extend it so that it lists all complements and sorts them into classes under conjugation. Which normal subgroup of a small group has the most classes of complements? What do the sizes of the classes have in common?
