---
title: Exercises
---

::: exercise exr:pslq-psl33 {level=1}
Compute the order of $\mathrm{PSL}_3(3)$. Show that this group is not isomorphic to an alternating group or to a group $\mathrm{PSL}_2(q)$.
:::

::: exercise exr:pslq-center-sl45 {level=1}
Find the center of $\mathrm{SL}_4(5)$. To which group is it isomorphic? Compare the orders of $\mathrm{SL}_4(5)$ and $\mathrm{PSL}_4(5)$.
:::

::: exercise exr:pslq-transvection-inverse {level=1}
Let $t_{a,f}$ be a transvection of $\mathbb{F}_q^n$, and let $q$ be a power of $p$.

1. Show that the inverse of $t_{a,f}$ is $t_{a,-f}$, and that $t_{a,f}$ has order $p$.
2. When is $t_{a,f} = t_{b,g}$?
:::

::: exercise exr:pslq-lines {level=1}
A line of $\mathbb{F}_q^3$ is a set $v + L$ with a subspace $L$ of dimension 1. How many lines go through 0? How many lines are there in all? Give the numbers for $q = 2$ and $q = 3$.
:::

::: exercise exr:pslq-sl23 {level=2}
Let $G = \mathrm{SL}_2(3)$.

1. Show that $-1$ is the only element of order 2 in $G$.
2. Show that the preimage of the normal subgroup of order 4 of $\mathrm{PSL}_2(3) \cong A_4$ is a quaternion group $Q_8$.
3. Show that $G' = Q_8$, and that $G/G'$ has order 3.
:::

::: exercise exr:pslq-transvection-classes {level=2}
Show that $\mathrm{SL}_2(q)$ contains $q^2 - 1$ transvections. Show that they form one conjugacy class if $q$ is even, and two classes with $(q^2 - 1)/2$ elements each if $q$ is odd.
:::

::: exercise exr:pslq-two-transitive {level=2}
Let $n \ge 2$, and let $X$ be the set of points of $\mathbb{F}_q^n$.

1. Show that $\mathrm{PGL}_n(q)$ is 2-transitive on $X$, and 3-transitive for $n = 2$.
2. Let $n \ge 3$. Show that $\mathrm{PGL}_n(q)$ has exactly two orbits on the triples of three different points. What distinguishes them?
:::

::: exercise exr:pslq-two-point {level=2}
Let $G = \mathrm{PSL}_2(q)$ and $d = \gcd(2, q - 1)$.

1. Show that the stabilizer of two points is cyclic of order $(q - 1)/d$.
2. Show that $G$ has $d$ orbits on the triples of three different points of the projective line. For which $q$ is $G$ 3-transitive?
:::

::: exercise exr:pslq-sylow-count {level=2}
Let $q$ be a power of $p$, and let $U$ and $B$ be the groups of @def:pslq-flag.

1. Show that the standard flag is the only complete flag that $U$ fixes.
2. Show that $B$ is the normalizer of $U$ in $\mathrm{GL}_n(q)$, and find the number of Sylow $p$-subgroups of $\mathrm{GL}_n(q)$.
:::

::: exercise exr:pslq-unipotent {level=2}
A matrix $g$ is called unipotent if $g - 1$ is nilpotent.

1. Show that $\mathrm{GL}_3(2)$ has 64 unipotent elements.
2. Show that an element of order 4 lies in exactly one Sylow 2-subgroup, and an element of order 2 in exactly five. Check the numbers by counting the pairs $(g, P)$, where $P$ is a Sylow 2-subgroup and $g \in P$.
:::

::: exercise exr:pslq-a5-iwasawa {level=2}
Use @lem:pslq-iwasawa with a point stabilizer $A_4$ and its normal subgroup $V_4$ to prove that $A_5$ is simple. What goes wrong if you try the same with $A_4$ on four points, and with $A_6$ on six points?
:::

::: exercise exr:pslq-involutions {level=2}
Show that all involutions of $\mathrm{PSL}_2(q)$ are conjugate. How many are there? Give a formula for even $q$, and for odd $q$ with the remainders 1 and 3 modulo 4.
:::

::: exercise exr:pslq-sylow-dihedral {level=3}
Let $q$ be odd. Show that the Sylow 2-subgroups of $\mathrm{PSL}_2(q)$ are dihedral groups of order at least 4, where $V_4$ counts as the dihedral group of order 4. *Hint:* write $q - \varepsilon$ with $\varepsilon = \pm 1$ for the multiple of 4, and find a dihedral subgroup of order $q - \varepsilon$.
:::

::: exercise exr:pslq-inverse-transpose {level=3}
Let $\alpha$ be the automorphism of $\mathrm{PSL}_n(q)$ that comes from $g \mapsto (g^T)^{-1}$.

1. Prove @eq:pslq-inverse-transpose.
2. Let $n \ge 3$. Show that there is no permutation $\tau$ of the points with $\alpha(g) = \tau g\tau^{-1}$ for all $g$. So $\alpha$ is not a product of inner, diagonal and field automorphisms.
:::

::: exercise exr:pslq-m10 {level=3}
Consider the three groups of order 720 in @ex:pslq-ten-points.

1. Show that $\mathrm{PGL}_2(9)$ has elements of order 10.
2. Show that $M_{10}$ has no element of order 2 outside $\mathrm{PSL}_2(9)$.
3. Show that no two of the three groups are isomorphic.
:::

::: exercise exr:pslq-subgroups-seven {level=3}
Find all subgroups of the simple group $G$ of order 168 up to conjugacy, and the number of subgroups in each class. *Hint:* use $G = \mathrm{GL}_3(2)$. Show that a subgroup whose order is not divisible by 7 fixes a nonzero vector or a plane.
:::

::: exercise exr:pslq-generating {level=4 compute=true}
Write a program that finds the number $m(p)$ of pairs $(g, h)$ that generate $\mathrm{PSL}_2(p)$.

1. Compute $m(p)$ and the share $\pi(p) = m(p)/|G|^2$ for all primes $p \le 31$. How can you use conjugacy to make the program faster?
2. Show that $m(p)$ is divisible by $p(p^2 - 1)$ for each prime $p$. Use this as a test of the program.
3. Two pairs are equivalent if an automorphism of the group maps one to the other. How many classes of generating pairs has $A_5$?
:::

::: exercise exr:pslq-lean-card {level=2 lean=true}
Prove in Lean that $\mathrm{SL}_2(3)$ has 24 elements. In Mathlib this group is `Matrix.SpecialLinearGroup (Fin 2) (ZMod 3)`. It is a finite type with decidable equality, so a decision procedure can count the elements.
:::

## Talk about it

- *Teach it.* Draw the points of the plane over $\mathbb{F}_5$ as a $5 \times 5$ square. Let somebody move the row at height $y$ by $y$ steps to the right, and then each column in the same way upwards. Which matrix is the product? Where do the points go if you repeat this?
- Iwasawa's lemma needs three conditions. For each of them name a group that satisfies the other two and is not simple modulo the kernel. Are your examples small?
- The formula for the number of complete flags makes sense for $q = 1$ and gives $n!$. What could a flag be in a "space over a field with one element"? Which other formulas of this chapter have a meaning for $q = 1$?
- Project: Draw the 12 points of the projective line over $\mathbb{F}_{11}$ as the corners of an icosahedron, as in @ex:pslq-eleven. Which rotations are $r$ and $t$? Find a second subgroup $A_5$ that is not conjugate to the first one in $\mathrm{PSL}_2(11)$.
