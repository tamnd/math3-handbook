---
title: Exercises
---

::: exercise exr:fusn-sylow-three {level=1}
Let $G$ be $A_4$, $S_4$ or $A_5$, and let $P$ be a Sylow 3-subgroup. Find the fused classes of $P$ and the group $\operatorname{Foc}_G(P)$ in each case.
:::

::: exercise exr:fusn-focal-symmetric {level=1}
Let $P = \langle (1\ 2\ 3\ 4), (1\ 3) \rangle \le S_5$.

1. Find $P \cap (S_5)'$ directly, and compare it with $\operatorname{Foc}_{S_5}(P)$ in @ex:fusn-focal-five.
2. The group $P_1 = P \times \langle (5\ 6) \rangle$ is a Sylow 2-subgroup of $S_6$. Show that $\operatorname{Foc}_{S_6}(P_1)$ is isomorphic to $D_4$.
:::

::: exercise exr:fusn-normal-sylow {level=1}
Let the Sylow $p$-subgroup $P$ be normal in $G$. Show that $N_G(P)$ controls fusion in $P$. Show also that a subgroup $W \le P$ is weakly closed in $P$ if and only if $W \trianglelefteq G$.
:::

::: exercise exr:fusn-semidihedral {level=1}
Let $P = \langle r, s : r^8 = s^2 = 1,\ srs = r^3 \rangle$ be the semidihedral group of order 16.

1. Find the elements of order 2 of $P$ and their conjugacy classes in $P$.
2. Let $P$ be a Sylow 2-subgroup of $G$. How many classes of elements of order 2 can $G$ have?
3. Show that the group $\mathrm{GL}_2(3)$ of order 48 has two such classes. Its Sylow 2-subgroup is semidihedral.
:::

::: exercise exr:fusn-index-p {level=2}
Let $P$ be a Sylow $p$-subgroup of $G$, and let $R = P \cap O^p(G)$.

1. Show that these statements are equivalent: $G$ has a normal subgroup of index $p$, $O^p(G) \ne G$, $\operatorname{Foc}_G(P) \ne P$.
2. Show that $\operatorname{Foc}_G(P) = P'R$.
3. Find the three groups $R$, $P'$ and $\operatorname{Foc}_G(P)$ for $p = 2$ and $G = D_4$, $S_4$, $\mathrm{GL}_3(2)$.
:::

::: exercise exr:fusn-dihedral {level=2}
Let the Sylow 2-subgroup $P$ of $G$ be dihedral of order $2^n \ge 8$, and let $G$ have no subgroup of index 2. Show that all elements of order 2 in $G$ are conjugate.
:::

::: exercise exr:fusn-trivial-intersection {level=2}
Let $P \cap gPg^{-1} = 1$ for each $g \in G$ with $gPg^{-1} \ne P$. Show that $N_G(P)$ controls fusion in $P$. Find a group $G$ with this property and a prime $p$ such that $P$ is not cyclic and not normal in $G$.
:::

::: exercise exr:fusn-extensions {level=2}
We know from @lem:fusn-inherit that subgroups and quotients of a $p$-nilpotent group are $p$-nilpotent.

1. Show that $G \times H$ is $p$-nilpotent if $G$ and $H$ are.
2. Find a group $G$ with a normal subgroup $N$ such that $N$ and $G/N$ are 3-nilpotent and $G$ is not.
3. Show that $G$ is $p$-nilpotent if $G/Z(G)$ is.
:::

::: exercise exr:fusn-residual {level=2}
Show that $G$ is $p$-nilpotent if and only if the order of $O^p(G)$ is prime to $p$. Show that $O^p(G)$ is then the normal $p$-complement.
:::

::: exercise exr:fusn-nilpotent {level=2}
Show that a finite group is nilpotent if and only if it is $p$-nilpotent for each prime $p$.
:::

::: exercise exr:fusn-cyclic-two {level=2}
Let the Sylow 2-subgroups of $G$ be cyclic. Deduce from @thm:fusn-frobenius that $G$ is 2-nilpotent. Why does the argument fail for $p = 3$?
:::

::: exercise exr:fusn-embedded-normalizers {level=2}
Let $M$ be a strongly $p$-embedded subgroup of $H$.

1. Show that $N_H(Q) \le M$ for each $p$-subgroup $Q \ne 1$ of $M$.
2. Show that $M$ contains the centralizer in $H$ of each element of order $p$ of $M$.
3. Show that $O_p(H) = 1$.
:::

::: exercise exr:fusn-minimal {level=3}
Let $G$ be a finite group that is not $p$-nilpotent, and let all proper subgroups of $G$ be $p$-nilpotent. Show that $G$ has a normal Sylow $p$-subgroup $P$, and that there is a prime $q \ne p$ such that $G = PQ$ with a cyclic Sylow $q$-subgroup $Q$. Give an example with $p = 2$ and one with $p = 3$.
:::

::: exercise exr:fusn-essential-s6 {level=3}
Let $G = S_6$, $p = 2$ and $P = \langle (1\ 2\ 3\ 4), (1\ 3), (5\ 6) \rangle$. Find all essential subgroups of $P$ and their normalizers in $G$.
:::

::: exercise exr:fusn-psl {level=1}
Let $p$ be a prime and $G = \mathrm{PSL}_2(p)$. Show that a Sylow $p$-subgroup $P$ of $G$ has no essential subgroup. Find the number of fused classes of $P$ for odd $p$.
:::

::: exercise exr:fusn-burnside {level=3}
Let $P$ be an abelian Sylow $p$-subgroup of $G$.

1. Deduce from @thm:fusn-frobenius: if $N_G(P) = C_G(P)$, then $G$ is $p$-nilpotent. This is @thm:tnsf-burnside.
2. Let $p$ be odd and the smallest prime divisor of $|G|$, and let $P \cong \mathbb{Z}/p \times \mathbb{Z}/p$. Show that $G$ is $p$-nilpotent. Show that this is false for $p = 2$.
:::

::: exercise exr:fusn-patterns {level=4 compute=true}
Let $P$ be a $p$-group. For each subgroup $Q \le P$ with $C_P(Q) \le Q$ choose a group $B_Q$ with $\operatorname{Aut}_P(Q) \le B_Q \le \operatorname{Aut}(Q)$ such that $\operatorname{Aut}_P(Q)$ is a Sylow $p$-subgroup of $B_Q$. The restrictions of all maps in the groups $B_Q$ generate a pattern of fusion on $P$. Write a program that finds all choices for $P = D_4$ and for $P = Q_8$, and the classes of fused elements for each. Find a finite group for each pattern. Which patterns differ only by an automorphism of $P$?
:::

::: exercise exr:fusn-lean {level=2 lean=true}
Let $P$ be an abelian normal Sylow $p$-subgroup of $G$.

1. Let $x, y \in P$ be fused. Show that $y = hxh^{-1}$ for some $h \in G$ whose order is prime to $p$.
2. State and prove in Lean the fact behind it: if $g$ and $h$ lie in the same coset of an abelian subgroup $P$, then $gxg^{-1} = hxh^{-1}$ for all $x \in P$.
:::

## Talk about it

- *Teach it.* Explain to a friend why the half turn of a square becomes conjugate to a reflection in $S_4$ but not in $D_4$. Use cards with the numbers 1 to 4.
- Alperin's theorem is an induction that goes from large subgroups to small ones. What would go wrong if the induction started with $A = 1$?
- The fusion system of $S_4$ and that of $S_5$ at the prime 2 are equal. Which properties of a group can one read from its fusion systems at all primes, and which not?
- Project: use the program of Section 5.9 to list the fused classes of involutions for the groups $\mathrm{PSL}_2(q)$ with odd $q \le 17$. For which $q$ is the Sylow 2-subgroup of order 4, 8 and 16? Compare with @exr:fusn-dihedral.
