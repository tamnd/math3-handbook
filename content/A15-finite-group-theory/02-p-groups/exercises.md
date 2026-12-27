---
title: Exercises
---

::: exercise exr:pgrp-frattini-cyclic {level=1}
Find $\Phi(\mathbb{Z}/m)$ and its order for every $m \ge 1$. Compute it for $m = 72$. For which $m$ is it trivial?
:::

::: exercise exr:pgrp-center-semidihedral {level=1}
Find the conjugacy classes of $SD_{16}$ and read off the center.
:::

::: exercise exr:pgrp-quaternion-involutions {level=1}
Count the elements of each order in $Q_{16}$. Show that every subgroup of $Q_{16}$ other than 1 contains the same element of order 2.
:::

::: exercise exr:pgrp-sylow-hundred {level=1}
Find the largest power of 2 that divides $100!$. Write a Sylow 2-subgroup of $S_{100}$ as a product of iterated wreath products.
:::

::: exercise exr:pgrp-frattini-product {level=2}
Let $N \trianglelefteq G$. Show that $\Phi(N) \le \Phi(G)$. Conclude that $\Phi(G \times H) = \Phi(G) \times \Phi(H)$ for all finite groups $G$ and $H$.
:::

::: exercise exr:pgrp-frattini-derived {level=2}
Show that a finite group $G$ is nilpotent if and only if $G' \le \Phi(G)$.
:::

::: exercise exr:pgrp-automorphism-order {level=2}
Let $|P| = p^n$ and $d = d(P)$. Show that $|\operatorname{Aut}(P)|$ divides $p^{d(n-d)}\,|\mathrm{GL}_d(p)|$. Compare the two numbers for $D_4$ and $Q_8$.
:::

::: exercise exr:pgrp-abelian-index-p {level=2}
Let $P$ be a nonabelian $p$-group with an abelian subgroup $A$ of index $p$. Show that $|P| = p\,|P'|\,|Z(P)|$. Check the formula for $M_{p^n}$ and for $D_{2^{n-1}}$.
:::

::: exercise exr:pgrp-unitriangular {level=2}
Let $U = U_n(\mathbb{F}_p)$ with $n \ge 2$. For $k \ge 1$ let $N_k$ be the set of the matrices $(a_{ij})$ in $U$ with $a_{ij} = 0$ for $0 < j - i < k$. Show that $\gamma_k(U) = N_k$. Conclude that $U$ has class $n - 1$.
:::

::: exercise exr:pgrp-omega-class-two {level=2}
Let $p$ be odd, and let $P$ be a $p$-group with $P' \le Z(P)$. Show that the elements $x$ with $x^p = 1$ form a subgroup. Find a counterexample for $p = 2$.
:::

::: exercise exr:pgrp-order-p-cubed {level=2}
Show that every nonabelian group of order $p^3$ is extraspecial. How many are there for each $p$? Which of the groups for $p = 2$ is $2_+^{1+2}$?
:::

::: exercise exr:pgrp-outer-quaternion {level=2}
Show that $\operatorname{Aut}(Q_8)$ has order 24, and that its quotient by the inner automorphisms is isomorphic to $S_3$.
:::

::: exercise exr:pgrp-extraspecial-characters {level=3}
Let $P$ be an extraspecial group of order $p^{1+2n}$. Show that each irreducible complex character of $P$ has degree 1 or $p^n$, and find the number of characters of each degree. Show that a character of degree $p^n$ is 0 outside $Z(P)$.
:::

::: exercise exr:pgrp-abelian-maximal {level=3}
Let $P$ be a nonabelian $p$-group. Show that the number of abelian subgroups of index $p$ is $0$, $1$ or $p + 1$. Give an example for each case.
:::

::: exercise exr:pgrp-baer {level=3 source=baer1938}
Let $p$ be odd. A *Baer pair* $(V, b)$ is a finite vector space $V$ over $\mathbb{F}_p$ with a bilinear map $b : V \times V \to V$ such that $b(v, v) = 0$ and $b(b(u, v), w) = 0$ for all $u, v, w$. For an element $c$ of order dividing $p$ write $c^{1/2} = c^{(p+1)/2}$, so that $(c^{1/2})^2 = c$.

1. Let $(V, b)$ be a Baer pair. Show that $xy = x + y + \frac12 b(x, y)$ defines a group on the set $V$ of class at most 2 and with $x^p = 1$ for all $x$. Show that its commutator is $[x, y] = b(x, y)$.
2. Let $P$ be a finite group of class at most 2 with $x^p = 1$ for all $x$. Show that $x + y = xy\,([x, y]^{1/2})^{-1}$ and $b(x, y) = [x, y]$ define a Baer pair on the set $P$.
3. Show that the two constructions are inverse to each other.
:::

::: exercise exr:pgrp-sylow-p-squared {level=3}
Show that the Sylow $p$-subgroup $P = \mathbb{Z}/p \wr \mathbb{Z}/p$ of $S_{p^2}$ has class $p$. Conclude that it is a $p$-group of maximal class. Hint: let a generator of the upper $\mathbb{Z}/p$ act on the ring $\mathbb{F}_p[t]/(t^p - 1)$ by multiplication by $t$.
:::

::: exercise exr:pgrp-higman-numbers {level=4 source=higman1960 compute=true}
For $p = 2$, each $n \le 12$ and each $r \le n$, compute the number $N$ of subspaces of codimension $s = n - r$ in the space $W$ of @lem:pgrp-free-frattini, and the integer $\lceil N/|\mathrm{GL}_r(2)| \rceil$. Add these integers for all $r$. Compare the sum with the number of groups of order $2^n$ in @sec:pgrp-opening. Which $r$ gives the largest part? What does the method say about order $2^{11}$?
:::

::: exercise exr:pgrp-lean-frattini {level=2 lean=true}
Let $G$ be a finite group and $H \ne G$ a subgroup. Prove in Lean that $H$ and the Frattini subgroup do not generate $G$. Do not use the lemma `frattini_nongenerating` of Mathlib. Use that every subgroup other than $G$ lies in a maximal one.
:::

## Talk about it

- *Teach it.* Draw the seven points and seven lines of @fig:pgrp-basis for $P = (\mathbb{Z}/2)^3$. Let somebody choose three points, and explain how you see at once if they generate the group.
- The groups of order 1024 are counted but not listed. What does it mean to know how many objects there are if nobody can write the objects down? Would you call the groups classified?
- For $p = 2$ the form $q$ has more information than $\beta$. What does it see that the commutators do not see? What takes its place for odd $p$?
- Project: Write a program that builds $D_8$, $SD_{16}$ and $Q_{16}$ from the rules @eq:pgrp-rules, and that decides which one it has, given only a function that multiplies two hidden elements. How many multiplications does it need?
