---
title: Solutions
---

## Check yourself

::: answer chk:tnsf-opening
1. The numbers are 62, 66, 70, 74, 78, 82, 86, 90, 94 and 98. None of them is the order of a simple group. The Sylow 2-subgroup has order 2, so it is cyclic, and by @prop:tnsf-regular-sign there is a normal subgroup of index 2.
2. The order of the element must be divisible by 4. The elements 3 and 9 have order 4, and 1, 5, 7 and 11 have order 12. So the odd permutations are the six odd numbers.
3. For 1 the sums are $1 = 1 + 0$, $2 = 2 + 0$ and $3 = 0 + 3$. The corrections are 0, 0 and 3, with sum 3. For 2 the sums are $2 = 2 + 0$, $3 = 0 + 3$ and $4 = 1 + 3$. The corrections are 0, 3 and 3, with sum 0.
:::

::: answer chk:tnsf-transfer
1. Take the representatives $t_1 = 1$ and $t_2 = (1\ 2)$, and let $g = (1\ 2)$. Then $gt_1 = t_2$ and $gt_2 = t_1$. Both corrections are 1, and the value is 1.
2. For $H = G$ there is one coset, with the representative 1 and the correction $g$. So $V_{G \to G}$ is the projection $G \to G/G'$. For $H = 1$ the target is trivial, and so is the transfer.
3. The cycles of $g$ on the cosets have length 1 or $p$, and length 1 does not occur. So each factor in @eq:tnsf-evaluation is $s_j^{-1}g^ps_j = 1$, and the value is trivial.
:::

::: answer chk:tnsf-center
1. The index of the center is 4, so we get $g \mapsto g^4$. This is the trivial homomorphism, because all orders in $D_4$ divide 4. The map $g \mapsto g^2$ is not a homomorphism. For the rotation $r$ of order 4 and a reflection $s$ we have $(rs)^2 = 1$, but $r^2s^2 = r^2 \ne 1$.
2. Here $S = \{1, 2, 3, 4, 5\}$. The multiples of 5 have the remainders 5, 10, 4, 9 and 3. Two of them are larger than 5. So $m = 2$, and 5 is a square. Indeed $4^2 = 16 = 5$ modulo 11.
3. The groups $Q_8$ and $D_4$ are examples. The theorem gives $x^4 = 1$ for all $x \in G'$. In both examples $G'$ has order 2, so the only orders are 1 and 2.
:::

::: answer chk:tnsf-burnside
1. The group $S_3 \times S_3$ has the normal 2-complement $A_3 \times A_3$, and $D_5$ has the group of rotations. In $A_4 \times \mathbb{Z}/2$ the elements of order 3 generate $A_4 \times 1$, a group of even order. So there is no normal 2-complement.
2. Yes. The index $|N_G(P) : C_G(P)|$ divides $m$. It also divides $|\operatorname{Aut}(P)| = p^{e-1}(p-1)$, where $|P| = p^e$. So it is 1, and @thm:tnsf-burnside applies.
3. Here $P = V_4$ and $N_G(P) = A_4$. The elements of order 3 of $A_4$ permute the three elements of order 2 of $P$. So $s_j^{-1}x^{r_j}s_j$ is conjugate to $x^{r_j}$ in $N_G(P)$, but it need not be equal to it. In fact $V$ is trivial, because $A_5$ is equal to its derived subgroup.
:::

::: answer chk:tnsf-cyclic-sylow
1. For $D_{15}$ we have $m = 15$, $n = 2$ and $r = 14$. For the cyclic group $m = 1$ and $n = 12$, and we can take $r = 1$, since all numbers are equal modulo 1. For the last group $m = 3$, $n = 4$ and $r = 2$.
2. There are 6. The terms other than 0 are 1 for $d = 42$, $(2^2 - 1)/(2 - 1) = 3$ for $d = 21$, 1 for $d = 14$, and 1 for $d = 7$.
3. Only for 15, 33 and 35. If $n$ is even and not prime, then $D_{n/2}$ is a second group. The other odd squarefree numbers below 40 that are not prime are 21 and 39. For them 3 divides $7 - 1$ and $13 - 1$, so there is a second group.
:::

::: answer chk:tnsf-abelian-sylow
1. The group $S_5$ has six Sylow 5-subgroups, so $|N| = 20$. An element of order 4 in $N$ acts on $P$ as a generator of $\operatorname{Aut}(P)$. So $N' = P$ and $Z(N) = 1$. Hence $P \cap G' = P$ and $P \cap Z(N) = 1$.
2. Let $u \in N$ act on $P$ as an element of order 2. Then $P \cap G'$ consists of the elements $y$ with $uyu^{-1} = y^{-1}$. Indeed, for such $y$ the commutator $uyu^{-1}y^{-1} = y^{-2}$ lies in $N'$, and $y$ is a power of it, as $p$ is odd. So $y \in P \cap G'$. Conversely let $x \in P \cap G'$. The element $x \cdot uxu^{-1}$ lies in $P \cap G'$, and it commutes with $u$ and with $C_G(P)$, so it lies in $Z(N)$. By part 3 of @thm:tnsf-abelian-sylow it is 1.
3. No. By @cor:tnsf-cyclic-either and its proof $P \cap G'$ is 1 or $P$.
:::

::: answer chk:tnsf-sieve
1. For 495 the transfer test does it. The Sylow test leaves for each prime a candidate other than 1. For $p = 11$ the only one is 45, and $495/(45 \cdot 11) = 1$. The number $1001 = 7 \cdot 11 \cdot 13$ is removed by the Sylow test. For $p = 13$ the divisors of 77 are 1, 7, 11 and 77, and only 1 is 1 modulo 13.
2. The prime 7. The only candidate is $d = 8$, and $56/(8 \cdot 7) = 1$.
3. The image of $G$ in $S_d$ lies in $A_d$, because $G$ has no subgroup of index 2. For $n = 112$ the number $d = 7$ gives $7! = 5040 = 45 \cdot 112$. But $7!/2 = 2520$ is not a multiple of 112.
:::

::: answer chk:tnsf-multiplier
1. No, it has the quotient $\mathbb{Z}/3$. The homomorphism is $x \mapsto (x, 1)$. It is not onto, and this does not contradict @thm:tnsf-universal, because the larger group is not perfect.
2. No. The Sylow $p$-subgroups of $G$ have order 1 or $p$, so they are cyclic. By part 3 of @thm:tnsf-universal $p$ does not divide $|M(G)|$.
3. Only $-1$. A matrix $M$ with $M^2 = 1$ and determinant 1 over $\mathbb{F}_5$ is diagonalizable with the eigenvalues 1 and $-1$, and the determinant leaves only $1$ and $-1$. A matrix over a double transposition has $M^2 = \pm 1$. It is not 1 or $-1$, so $M^2 = -1$, and $M$ has order 4.
:::

::: answer chk:tnsf-computing
1. It lists $720/9 = 80$ cosets. The group $S_6/S_6'$ has order 2, so $S_6$ has no quotient of order 3. By @prop:tnsf-largest-quotient the image is trivial.
2. There is no normal subgroup of index 3. More generally, no quotient other than 1 is a 3-group, because every 3-group other than 1 has a quotient of order 3.
3. To find the cycles, one needs for each $t_i$ the index of the coset of $gt_i$. These are $n$ searches in the list, as before. The elements $s_j^{-1}g^{r_j}s_j$ are then cheap, since they need no search.
:::

## Exercises

::: solution exr:tnsf-cyclic
Let $t_i = g^i$ for $0 \le i < k$. For $i < k - 1$ we have $gt_i = t_{i+1}$, with correction 1. For $i = k - 1$ we have $gt_{k-1} = g^k = t_0g^k$, with correction $g^k$. So $V_{G \to H}(g) = g^k$, and $V_{G \to H}(x) = x^k$ for all $x \in G$. This agrees with @thm:tnsf-center. The image is $\langle g^k \rangle = H$. The kernel consists of the $x$ with $x^k = 1$. It is the subgroup of order $k$, generated by $g^{n/k}$.
:::

::: solution exr:tnsf-twice-odd
The Sylow 2-subgroup has order 2, so it is cyclic. By @cor:tnsf-smallest-prime there is a normal 2-complement $K$, of order $m$. Since $m > 1$ and $m < 2m$, the group $G$ is not simple.

An element of odd order has the image 1 in the group $G/K$ of order 2, so it lies in $K$. Conversely all elements of $K$ have odd order. So $K$ is the set of the elements of odd order, and the elements of order 2 lie outside $K$.
:::

::: solution exr:tnsf-84
We have $84 = 12 \cdot 7$. The number of Sylow 7-subgroups divides 12 and is 1 modulo 7. So it is 1, and the Sylow 7-subgroup $P$ is normal. Thus $G$ is not simple.

The quotient $G/P$ has order $12 = 2^2 \cdot 3$. It is solvable by @cor:solv-pq, and $P$ is cyclic. By @thm:solv-closure $G$ is solvable.
:::

::: solution exr:tnsf-normal-abelian
Let $a \in A$. As $A$ is normal, $at_iA = t_i(t_i^{-1}at_i)A = t_iA$. So $a$ fixes every coset. All cycles have length 1, and @lem:tnsf-evaluation gives the formula.

Let $u \in G$ and $V = V_{G \to A}$. If $gt_i = t_{i'}h_i$, then $ugu^{-1} \cdot ut_iu^{-1} = ut_{i'}u^{-1} \cdot uh_iu^{-1}$. The elements $ut_iu^{-1}$ are again representatives of the cosets of $A = uAu^{-1}$. So $V(ugu^{-1}) = uV(g)u^{-1}$. But $V$ is a homomorphism to an abelian group, so $V(ugu^{-1}) = V(g)$. Hence $V(g)$ commutes with every $u \in G$.

Let $G = D_n$, let $A$ be the group of rotations, and take the representatives 1 and $s$ with a reflection $s$. For a rotation $a$ we get $V(a) = a \cdot s^{-1}as = aa^{-1} = 1$. A reflection $t$ exchanges the two cosets. So there is one cycle of length 2, and $V(t) = t^2 = 1$. The transfer is trivial.
:::

::: solution exr:tnsf-steps
Let $t_1, \dots, t_n$ be representatives of the cosets of $H$ in $G$, and let $u_1, \dots, u_l$ be representatives of the cosets of $K$ in $H$. Then the products $t_iu_j$ are representatives of the cosets of $K$ in $G$.

Let $g \in G$ and $gt_i = t_{i'}h_i$ with $h_i \in H$. For each $h \in H$ write $hu_j = u_{j'}k_j(h)$ with $k_j(h) \in K$, where $j'$ depends on $j$ and $h$. Then
$$
gt_iu_j = t_{i'}h_iu_j = t_{i'}u_{j'}\,k_j(h_i) .
$$
So the corrections of $g$ for $K$ are the elements $k_j(h_i)$. For a fixed $i$ their product over all $j$ is $V_{H \to K}(h_i)$. Hence
$$
V_{G \to K}(g) = \prod_i V_{H \to K}(h_i) = \bar V\Bigl(\prod_i h_iH'\Bigr) = \bar V(V_{G \to H}(g)) .
$$
:::

::: solution exr:tnsf-kernel
1. Conjugation permutes the elements whose order is prime to $p$. So $O = O^p(G)$ is normal. For a prime $q \ne p$ the Sylow $q$-subgroups of $G$ lie in $O$. So $|G : O|$ is not divisible by $q$, and $G/O$ is a $p$-group. If $M$ is a normal subgroup and $G/M$ is a $p$-group, then an element of an order prime to $p$ has the image 1 in $G/M$. So $M$ contains all generators of $O$, and $O \le M$.
2. Let $M = G'O$. The quotient $G/M$ is abelian, and it is a $p$-group by part 1. So $\ker V \le M$ by @prop:tnsf-largest-quotient. Conversely $G/\ker V$ is isomorphic to a subgroup of $P/P'$, so it is an abelian $p$-group. Hence $G' \le \ker V$, and $O \le \ker V$ by part 1. So $\ker V = M$.
3. Since $G/O$ is a $p$-group, the image of the Sylow subgroup $P$ in it is the whole group. So $G/O \cong P/(P \cap O)$ is abelian if $P$ is abelian. Then $G' \le O$, and the kernel is $O$. In $D_4$ only 1 has odd order, so $O^2(D_4) = 1$. The kernel is $D_4'$, a group of order 2.
:::

::: solution exr:tnsf-pqr
Let $p$ be the smallest of the three primes. The Sylow $p$-subgroups have order $p$ and are cyclic. By @cor:tnsf-smallest-prime there is a normal subgroup $K$ of order $qr$. It is solvable by @cor:solv-pq, and $G/K$ has order $p$. By @thm:solv-closure $G$ is solvable. (The solvability also follows from @thm:tnsf-metacyclic, since all Sylow subgroups are cyclic.)
:::

::: solution exr:tnsf-torsion-free
Let $n = |G : Z|$. By @thm:tnsf-center the map $g \mapsto g^n$ is a homomorphism $G \to Z$. Its kernel consists of elements of finite order, so it is 1. Hence $G$ is isomorphic to a subgroup of $Z \cong \mathbb{Z}$. This subgroup is not 1, because $G$ is infinite. Every subgroup of $\mathbb{Z}$ other than 0 is isomorphic to $\mathbb{Z}$.
:::

::: solution exr:tnsf-396
Suppose that $G$ is simple of order 396. The divisors of 36 are 1, 2, 3, 4, 6, 9, 12, 18 and 36. Only 1 and 12 are 1 modulo 11. So there are 12 Sylow 11-subgroups. For one of them, $P$, we have $|N_G(P)| = 396/12 = 33$. The index $|N_G(P) : C_G(P)|$ divides $33/11 = 3$ and $|\operatorname{Aut}(P)| = 10$. So it is 1. By @thm:tnsf-burnside $G$ has a normal subgroup of order 36, a contradiction.
:::

::: solution exr:tnsf-420
Suppose that $G$ is simple of order 420. The divisors of 60 that are 1 modulo 7 are 1 and 15. So there are 15 Sylow 7-subgroups. Let $P$ be one of them. Then $|N_G(P)| = 28$. The index $|N_G(P) : C_G(P)|$ divides 4 and $|\operatorname{Aut}(P)| = 6$, so it is 1 or 2. By @thm:tnsf-burnside it is not 1. So $|C_G(P)| = 14$, and there is an element $u$ of order 2 that commutes with $P$.

Let $G$ act on the 15 Sylow 7-subgroups by conjugation. The action is faithful, because $G$ is simple. The group $P$ fixes the point $P$ and no other point $Q$, since $Q$ is the only Sylow 7-subgroup of $N_G(Q)$. So $P$ has two orbits of length 7 on the other points.

The element $u$ fixes the point $P$, and it permutes the orbits of $P$. Suppose that $u$ sends an orbit $B$ to itself. For $y \in B$ there is $x \in P$ with $uy = xy$. For $z \in P$ we get $u(zy) = zuy = x(zy)$, so $u$ acts on $B$ as $x$. From $u^2 = 1$ we get $x^2 = 1$ on $B$, and so $x = 1$. Hence $u$ fixes every point of $B$. If this happens for one orbit, then $u$ sends the other orbit to itself too, and it fixes all 15 points. This is impossible.

So $u$ exchanges the two orbits. It is a product of 7 transpositions, an odd permutation. The even elements form a normal subgroup of index 2 in $G$, a contradiction.
:::

::: solution exr:tnsf-order-four
If $P$ were cyclic, then $G$ would have a normal 2-complement by @cor:tnsf-smallest-prime. This would be a normal subgroup other than 1 and $G$, because a nonabelian group does not have order 4. So $P \cong V_4$, and $\operatorname{Aut}(P)$ has order 6. The group $P$ is abelian, so $P \le C_G(P)$, and $|N_G(P) : C_G(P)|$ is odd. It divides 6, so it is 1 or 3. By @thm:tnsf-burnside it is not 1.

So 3 divides $|G|$, and 4 does too. An element of $N_G(P)$ whose image in $\operatorname{Aut}(P)$ has order 3 permutes the three elements of order 2 of $P$ in a cycle. So these are conjugate in $G$. Every element of order 2 of $G$ lies in a Sylow 2-subgroup, and by @thm:syl-second it is conjugate to an element of $P$. Hence all elements of order 2 are conjugate.
:::

::: solution exr:tnsf-cyclic-numbers
Let $n$ and $\varphi(n)$ have no common prime divisor. If $p^2$ divided $n$, then $p$ would divide $\varphi(n)$. So $n$ is squarefree. Let $|G| = n$. All Sylow subgroups are cyclic, and @thm:tnsf-metacyclic gives $a$ and $b$ of orders $m$ and $k$ with $n = mk$ and $bab^{-1} = a^r$. The order of $r$ in the group of units modulo $m$ divides $k$, since $r^k$ is 1 modulo $m$. It also divides $\varphi(m)$, and $\varphi(m)$ divides $\varphi(n)$. So it is a common divisor of $n$ and $\varphi(n)$, and it is 1. Hence $m$ divides $r - 1$. But $m$ is prime to $r - 1$, so $m = 1$, and $G = \langle b \rangle$ is cyclic.

Conversely let the prime $p$ divide $n$ and $\varphi(n)$. Then $p^2$ divides $n$, or $p$ divides $q - 1$ for a prime divisor $q$ of $n$. In the first case the group $\mathbb{Z}/p \times \mathbb{Z}/(n/p)$ has order $n$. It is not cyclic, because it contains two subgroups of order $p$. In the second case $\operatorname{Aut}(\mathbb{Z}/q)$ has an element of order $p$. So there is a nonabelian group $\mathbb{Z}/q \rtimes \mathbb{Z}/p$. Its product with $\mathbb{Z}/(n/(pq))$ has order $n$ and is not cyclic.
:::

::: solution exr:tnsf-perfect-quotients
1. Let $\pi : G \to G/N$ be the projection. The images of the commutators of $G$ are the commutators of $G/N$. So $(G/N)' = \pi(G') = \pi(G) = G/N$. The group $\mathrm{SL}_2(5)$ is perfect by @prop:tnsf-a5-cover. Its normal subgroup $\{1, -1\}$ is abelian and not 1, so it is not perfect.
2. The image of $G'$ in $G/N$ is $(G/N)' = G/N$. So $G = G'N$. But $N = N' \le G'$, and so $G = G'$.
3. The answer is 60. The group $A_5$ is simple and not abelian, so it is perfect. Let $G \ne 1$ be a finite perfect group, and let $M$ be a normal subgroup of $G$, not equal to $G$, of largest possible order. Then $G/M$ is simple, and by part 1 it is perfect, so it is not abelian. By @prop:syl-not-simple its order is at least 60.
:::

::: solution exr:tnsf-264
Suppose that $G$ is simple of order 264. The divisors of 24 that are 1 modulo 11 are 1 and 12. So there are 12 Sylow 11-subgroups. Let $P$ be one of them. Then $|N_G(P)| = 22$. The index $|N_G(P) : C_G(P)|$ divides 2, and it is not 1 by @thm:tnsf-burnside. So $C_G(P) = P$, and $N_G(P)$ contains an element $u$ of order 2 that does not commute with $P$. The only automorphism of order 2 of a cyclic group of order 11 is $x \mapsto x^{-1}$. So $uxu^{-1} = x^{-1}$ for $x \in P$.

Let $G$ act on the 12 Sylow 11-subgroups by conjugation. The group $P$ fixes the point $P$ and no other point, so the other 11 points are one orbit $B$ of $P$. Since $u$ normalizes $P$, it fixes the point $P$ and maps $B$ to itself. The number of points of $B$ is odd, so $u$ fixes a point $y \in B$. Every point of $B$ is $xy$ for exactly one $x \in P$, and
$$
u(xy) = uxu^{-1}\,uy = x^{-1}y .
$$
This is $xy$ only for $x = 1$. So $u$ has two fixed points and 5 transpositions, and it is an odd permutation. Then $G$ has a subgroup of index 2, a contradiction.
:::

::: solution exr:tnsf-756
Suppose that $G$ is simple of order 756. The plan is to show that any two different Sylow 3-subgroups have a small intersection, and that each such intersection produces enough elements of order 6. Then there are too many elements. As in Section 4.7, $|G|$ divides $d!/2$ if $G$ has a subgroup of index $d > 1$. So there are no subgroups of index 2, 4 or 7, because $2!/2 = 1$, $4!/2 = 12$ and $7!/2 = 2520$.

*Elements of order 7.* The divisors of 108 that are 1 modulo 7 are 1 and 36. So there are 36 Sylow 7-subgroups, and they contain $36 \cdot 6 = 216$ elements of order 7. For one of them, $S$, we have $|N_G(S)| = 21$. By @thm:tnsf-burnside $N_G(S) \ne C_G(S)$, so $C_G(S) = S$. In particular no element of order 3 commutes with an element of order 7.

*Sylow 3-subgroups.* Their number divides 28 and is 1 modulo 3, so it is 4, 7 or 28. It is the index of a normalizer, so it is 28. Let $P$ and $Q$ be two different Sylow 3-subgroups, and let $D = P \cap Q$.

*$D$ does not have order 9.* Suppose it does. Then $D$ has index 3 in $P$ and in $Q$, so it is normal in both by @prop:solv-normalizers-grow. The group $H = N_G(D)$ contains $P$ and $Q$. Its order is $27j$ with $j \mid 28$. The number of its Sylow 3-subgroups is 4, 7 or 28, and it divides $j$. So $j$ is 4, 7, 14 or 28, and the index of $H$ is 7, 4, 2 or 1. The first three are impossible. In the last case $D$ is normal in $G$, and this is impossible too.

*The normalizer of $D$ for $|D| = 3$.* Let $H = N_G(D)$. By @prop:solv-normalizers-grow the groups $N_P(D)$ and $N_Q(D)$ have at least order 9. If $H$ had only one Sylow 3-subgroup $R$, then $R$ would contain both. If $|R| = 27$, then $R$ meets $P$ and $Q$ in at least 9 elements, and so $P = R = Q$ by the last step. If $|R| = 9$, then $R = N_P(D) = N_Q(D)$ lies in $P \cap Q$. Both cases are impossible.

An element of order 7 in $H$ would commute with $D$, because $\operatorname{Aut}(D)$ has order 2. So 7 does not divide $|H|$. Hence $H$ has exactly 4 Sylow 3-subgroups, and $|H|$ is $4 \cdot 9$ or $4 \cdot 27$. The second number gives the index 7. So $|H| = 36$.

*Elements of order 6.* The group $H$ acts on its 4 Sylow 3-subgroups by conjugation. Each of them has order 9 and is its own normalizer in $H$. So the kernel of $H \to S_4$ is the intersection of the four groups. It contains the normal subgroup $D$ and has an order less than 9, so it is $D$. The image has order 12, and it is $A_4$. The centralizer $C_H(D)$ contains $D$ and has index 1 or 2 in $H$. But $A_4$ has no subgroup of index 2, so $C_H(D) = H$.

Let $W$ be the preimage of $V_4$ in $H$. The subgroup $D$ is central in $W$ with $|D| = 3$ and $W/D \cong V_4$. By @cor:tnsf-central-factor $W = D \times T$ with $T \cong V_4$. For a generator $z$ of $D$ and an element $u$ of order 2 in $T$ the product $zu$ has order 6. There are $2 \cdot 3 = 6$ such products. From $x = zu$ we get back $z = x^4$ and $u = x^3$, and so $D$. Thus different groups $D$ give different elements of order 6.

*Counting.* Let $\mathcal{D}$ be the set of all intersections of order 3 of two Sylow 3-subgroups. Let $D \in \mathcal{D}$. If $D$ lies in a Sylow 3-subgroup $P$, then $N_P(D)$ is one of the 4 Sylow 3-subgroups of $N_G(D)$. Different $P$ give different groups, since two of them never have 9 elements in common. So $D$ lies in at most 4 Sylow 3-subgroups.

The 28 Sylow 3-subgroups have $28 \cdot 26 = 728$ elements other than 1, if we count each element once for each group. An element that lies in more than one group generates some $D \in \mathcal{D}$, and it is counted at most 4 times. There are $2\,|\mathcal{D}|$ such elements. So the number of elements $x \ne 1$ whose order is a power of 3 is at least $728 - 3 \cdot 2\,|\mathcal{D}|$. There are at least $6\,|\mathcal{D}|$ elements of order 6. With the elements of order 7 we get at least
$$
728 - 6\,|\mathcal{D}| + 6\,|\mathcal{D}| + 216 = 944
$$
elements. But $G$ has only 756, a contradiction.
:::

::: solution exr:tnsf-stem-cyclic
Let $Z = \ker \pi$. It is central in $E$, and its index is $|G|$. So the center of $E$ has finite index, and $E'$ is finite by @thm:tnsf-schur. As $Z \le E'$, the group $Z$ is finite, and so is $E$.

Let $p$ be a prime and $\hat P$ a Sylow $p$-subgroup of $E$. Its image in $G$ is a Sylow $p$-subgroup of $G$, and this is cyclic. So $\hat P/(\hat P \cap Z)$ is cyclic, and $\hat P \cap Z$ is central in $\hat P$. Hence $\hat P$ is abelian. By @thm:tnsf-stem $p$ does not divide $|Z|$. This holds for each prime $p$, so $Z = 1$. As $\pi$ is surjective, it is an isomorphism.
:::

::: solution exr:tnsf-squarefree-count
1. There are 608 squarefree numbers below 1000, if we count 1. The table shows how often each value occurs, and the smallest order with this value.

| Value of $f$ | How often | Smallest order |
| --- | --- | --- |
| 1 | 325 | 1 |
| 2 | 165 | 6 |
| 3 | 1 | 609 |
| 4 | 68 | 30 |
| 5 | 5 | 273 |
| 6 | 27 | 42 |
| 7 | 1 | 903 |
| 8 | 4 | 510 |
| 12 | 9 | 210 |
| 18 | 1 | 930 |
| 24 | 2 | 546 |

2. The largest value is 24, for the orders $546 = 2 \cdot 3 \cdot 7 \cdot 13$ and $798 = 2 \cdot 3 \cdot 7 \cdot 19$.
3. The values 3 and 7 occur once. For $609 = 3 \cdot 7 \cdot 29$ the prime 3 can act on 7, and 7 can act on 29, but 3 cannot act on 29. The terms are 1 for $d = 609$, 1 for $d = 203$ and 1 for $d = 87$. For $903 = 3 \cdot 7 \cdot 43$ the prime 3 can also act on 43. The terms are 1 for $d = 903$, $(3^2 - 1)/(3 - 1) = 4$ for $d = 301$, 1 for $d = 129$ and 1 for $d = 43$.

The program adds one term for each divisor $d$ of $n$. The call `Factors(n)` gives the primes `P` with their exponents. The term is computed as follows.

```go file=examples/A15/transfer/holder.go region=holder
term := 1
for _, x := range Factors(n / d) {
    pc := 1 // p^c with the number c of the primes q = 1 mod p in d
    for _, y := range Factors(d) {
        if y.P%x.P == 1 {
            pc *= x.P
        }
    }
    term *= (pc - 1) / (x.P - 1)
}
sum += term
```
:::

::: solution exr:tnsf-lean-transfer
In an abelian group conjugation does nothing. So each factor $s_j^{-1}g^{r_j}s_j$ is $g^{r_j}$, and the theorem in Mathlib gives $g^{|G : H|}$. The index is $6/2 = 3$. If $g$ has order 6, then $g^3 \ne 1$.

```lean
import Mathlib

variable {G : Type*} [CommGroup G] [Finite G] (H : Subgroup G)

theorem transfer_pow (g : G) :
    ((MonoidHom.transfer (MonoidHom.id H) g : H) : G) = g ^ H.index := by
  -- every conjugate of a power of g is this power
  have key : ∀ (k : ℕ) (s : G), s⁻¹ * g ^ k * s ∈ H → s⁻¹ * g ^ k * s = g ^ k := by
    intro k s _
    rw [mul_comm s⁻¹, inv_mul_cancel_right]
  rw [MonoidHom.transfer_eq_pow (MonoidHom.id H) g key]
  rfl

theorem transfer_cube (hG : Nat.card G = 6) (hH : Nat.card H = 2) (g : G) :
    ((MonoidHom.transfer (MonoidHom.id H) g : H) : G) = g ^ 3 := by
  have h := H.card_mul_index
  have hi : H.index = 3 := by rw [hG, hH] at h; omega
  rw [transfer_pow, hi]

theorem transfer_ne_one (hG : Nat.card G = 6) (hH : Nat.card H = 2) (g : G)
    (hg : orderOf g = 6) : MonoidHom.transfer (MonoidHom.id H) g ≠ 1 := by
  intro h
  have h3 : g ^ 3 = 1 := by rw [← transfer_cube H hG hH g, h]; rfl
  have := orderOf_dvd_of_pow_eq_one h3
  rw [hg] at this
  omega
```
:::
