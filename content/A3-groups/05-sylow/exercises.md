---
title: Exercises
---

::: exercise exr:syl-small-groups {level=1}
For each group, find all its Sylow subgroups for each prime that divides its order, and check @thm:syl-third.

1. $S_3$.
2. $D_5$.
3. $\mathbb{Z}/12$.
:::

::: exercise exr:syl-admissible-orders {level=1}
List the values of $n_p$ that @thm:syl-third allows, for each prime $p$ that divides the order. Say which Sylow subgroups must be normal.

1. A group of order 20.
2. A group of order 42.
3. A group of order 63.
4. A group of order 100.
:::

::: exercise exr:syl-gl2-f2 {level=1}
The group $\mathrm{GL}_2(\mathbb{F}_2)$ has order 6. Find its Sylow 2-subgroups and its Sylow 3-subgroup, as sets of matrices. Which of them is $U_2(\mathbb{F}_2)$?
:::

::: exercise exr:syl-order-45 {level=1}
Let $G$ be a group of order 45. Show that $n_3 = n_5 = 1$, so that both Sylow subgroups are normal.
:::

::: exercise exr:syl-pq-examples {level=2}
1. Show that every group of order 15, 33 or 35 is cyclic.
2. Find the place where the proof of @prop:syl-order-pq-cyclic fails for order 21.
3. For which primes $q$ is every group of order $3q$ cyclic?
:::

::: exercise exr:syl-not-simple-orders {level=2}
Show that no group of order 20, 80 or 105 is simple. For order 80, count the elements of order 5 when $n_5 > 1$. For order 105, count the elements of order 5 and of order 7.
:::

::: exercise exr:syl-units {level=2}
Find the Sylow subgroups of $U(13)$ and of $U(28)$, both of order 12. Show that the Sylow 2-subgroup of one of them is cyclic and that of the other is not.
:::

::: exercise exr:syl-gl2-f3 {level=2}
Let $G = \mathrm{GL}_2(\mathbb{F}_3)$, of order 48.

1. List the elements of the Sylow 3-subgroup $U_2(\mathbb{F}_3)$ and of its conjugate by $\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$.
2. Use $n_3 = 4$ to count the elements of order 3 in $G$.
3. Which values of $n_2$ does @thm:syl-third allow? The value is 3; check that it is allowed.
:::

::: exercise exr:syl-dihedral {level=2}
1. Let $n$ be odd and $p$ an odd prime that divides $n$. Show that the Sylow $p$-subgroup of $D_n$ is normal, and that $D_n$ has $n$ Sylow 2-subgroups.
2. Find the Sylow 2-subgroups of $D_6$, of order 12. Show that there are three, and give the normalizer of one of them.
:::

::: exercise exr:syl-compute {level=2 compute=true}
Use the package `examples/A3/sylow/`.

1. For each order $n < 1000$ and each prime $p$ that divides $n$, list the values of $n_p$ that @thm:syl-third allows. Which orders below 1000 have the most allowed values of $n_2$?
2. Run @alg:syl-sieve with the bound 999. How many orders does it leave open? Check that the orders 60, 168, 360, 504 and 660 are among them. These are the orders of the simple groups below 1000 that are not cyclic.
:::

::: exercise exr:syl-binomial-proof {level=3}
This exercise gives a second proof of @lem:syl-binomial-mod-p, with $n = p^k m$ and $p \nmid m$.

1. Show that $\binom{n}{p^k} = m \prod_{i=1}^{p^k - 1} \frac{n - i}{p^k - i}$.
2. Let $1 \leq i < p^k$, and let $p^v$ be the largest power of $p$ that divides $i$. Show that $p^v$ is also the largest power of $p$ that divides $n - i$ and $p^k - i$.
3. Show that after cancelling $p^v$, the numerator and denominator of the factor for $i$ are congruent modulo $p$ and are not multiples of $p$.
4. Conclude that $\binom{n}{p^k} \equiv m \pmod p$.
:::

::: exercise exr:syl-normalizer-overgroup {level=3}
Let $P$ be a Sylow $p$-subgroup of a finite group $G$, and let $H$ be a subgroup with $N_G(P) \subseteq H$. Show that $N_G(H) = H$. Use the Frattini argument for $H$ inside $N_G(H)$. Deduce @prop:syl-normalizer-self as a special case.
:::

::: exercise exr:syl-p-subgroup-normalizer {level=3}
Let $P$ be a Sylow $p$-subgroup of $G$ and $Q$ a $p$-subgroup with $Q \subseteq N_G(P)$.

1. Show that $QP$ is a subgroup of $G$, and that its order is a power of $p$. Use @prop:cos-product-formula.
2. Conclude that $Q \subseteq P$.
3. Use part 2 to give another proof of $n_p \equiv 1 \pmod p$: in the action of $P$ on $\operatorname{Syl}_p(G)$ by conjugation, show that $P$ is the only fixed point without using @thm:syl-second.
:::

::: exercise exr:syl-p2q {level=3}
Let $p$ and $q$ be distinct primes. Show that no group of order $p^2 q$ is simple.

1. If $p > q$, show that $n_p = 1$.
2. If $p < q$ and $n_q > 1$, show that $n_q = p^2$, and that $q$ divides $p + 1$. Conclude that $p = 2$ and $q = 3$.
3. Finish with case 1 of the proof of @prop:syl-not-simple.
:::

::: exercise exr:syl-a5-counts {level=3}
Let $G$ be a simple group of order 60.

1. Show that $n_5 = 6$, and count the elements of order 5.
2. Show that $n_3 = 10$. Rule out $n_3 = 4$ with the action on the Sylow 3-subgroups, as in case 3 of the proof of @prop:syl-not-simple.
3. Show that $n_2 \neq 3$ in the same way. Check that $A_5$ has $n_5 = 6$ and $n_3 = 10$.
:::

::: exercise exr:syl-order-132 {level=3}
Show that no group of order $132 = 4 \cdot 3 \cdot 11$ is simple. Suppose that it is, and count the elements of order 11 and of order 3.
:::

::: exercise exr:syl-sylow-1872 {level=4 source=sylow1872}
Sylow stated his theorems for groups of substitutions, that is, groups of permutations of a finite set. He proved that such a group of order $p^k m$, with $p \nmid m$, has a subgroup of order $p^k$, that there are $1 + jp$ of them for some $j \geq 0$, and that they are conjugate.

1. Use Cayley's theorem (@thm:act-cayley) to show that the three statements for groups of permutations give them for every finite group.
2. Let $p$ be a prime. Find the number of Sylow $p$-subgroups of $S_p$. Use @thm:syl-third to prove Wilson's theorem, $(p - 1)! \equiv -1 \pmod p$.
3. Show that the largest power of $p$ that divides $(p^2)!$ is $p^{p+1}$.
4. Split $\{1, \dots, p^2\}$ into $p$ blocks of $p$ consecutive numbers. Let $c_i$ be the $p$-cycle that turns block $i$, and let $t$ be the permutation $x \mapsto x + p$, with the numbers taken modulo $p^2$ in $\{1, \dots, p^2\}$. Show that the group generated by $c_1, \dots, c_p$ and $t$ is a Sylow $p$-subgroup of $S_{p^2}$.
:::

::: exercise exr:syl-wielandt-general {level=4 source=wielandt1959}
The proof of @thm:syl-first is due to Wielandt. This exercise extends it. Let $|G| = p^k m$ with $p \nmid m$, and let $0 \leq j \leq k$.

1. Let $n = p^k m$. Show that $\binom{n}{p^j} = p^{k-j} m \binom{n - 1}{p^j - 1}$, and that $p$ does not divide $\binom{n - 1}{p^j - 1}$. Use part 2 of @exr:syl-binomial-proof for $\binom{n-1}{p^j - 1} = \prod_{i=1}^{p^j - 1} \frac{n - i}{i}$.
2. Let $G$ act on its subsets of size $p^j$ by left multiplication. Show that some orbit has a size that $p^{k-j+1}$ does not divide.
3. Show that the stabilizer of a subset in such an orbit has order $p^j$. So $G$ has a subgroup of order $p^j$ for each $j \leq k$.
4. Show in another way that a group of order $p^k$ has a subgroup of each order $p^j$, by induction with @prop:act-p-group-center and Cauchy's theorem.
:::
