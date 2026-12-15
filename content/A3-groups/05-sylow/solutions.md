---
title: Solutions
---

## Check yourself

::: answer chk:syl-question
1. $40 = 8 \cdot 5$, so a Sylow 2-subgroup has order 8 and a Sylow 5-subgroup has order 5.
2. In $\mathbb{Z}/12$ it is $\{0, 4, 8\}$, of order 3. In $\mathbb{Z}/9$ it is the whole group, since $9 = 3^2$.
3. $n_2 = 5$, one subgroup $\{e, sr^i\}$ for each reflection, and $n_5 = 1$, the rotations.
4. For order 12, $n_3$ divides 4 and is 1 modulo 3, so $n_3 \in \{1, 4\}$. For order 15, $n_3$ divides 5 and is 1 modulo 3, so $n_3 = 1$.
:::

::: answer chk:syl-existence
1. $20 = 4 \cdot 5$, so $\binom{20}{4} \equiv 5 \equiv 1 \pmod 2$. And $10 = 5 \cdot 2$, so $\binom{10}{5} \equiv 2 \pmod 5$. Indeed $\binom{20}{4} = 4845$ and $\binom{10}{5} = 252$.
2. $X$ has $\binom{6}{3} = 20$ elements, and $20 \equiv 2 \pmod 3$. The stabilizer of $A_3$ is $A_3$, since $gA_3 = A_3$ exactly when $g \in A_3$.
3. It is the stabilizer of the point $A$ of $X$ for the action of $G$ on $X$, and stabilizers are subgroups by @prop:act-stabilizer-subgroup.
:::

::: answer chk:syl-conjugacy
1. A conjugate of a subgroup of order 7 is a subgroup of order 7, so the subgroup equals all its conjugates. This is also @cor:syl-normal-iff-unique, since 7 is the largest power of 7 that divides 21.
2. $48 = 16 \cdot 3$. So $n_2$ divides 3 and is odd: $n_2 \in \{1, 3\}$. And $n_3$ divides 16 and is 1 modulo 3: $n_3 \in \{1, 4, 16\}$.
3. $n_3 = [G : N_G(P)]$, so $|N_G(P)| = 24/4 = 6$.
4. Their intersection is a subgroup of each, so its order divides 5. It is not 5, since the subgroups are distinct. So it is 1.
:::

::: answer chk:syl-matrix
1. $(49 - 1)(49 - 7) = 48 \cdot 42 = 2016 = 7 \cdot 288$. The Sylow 7-subgroups have order 7, and $U_2(\mathbb{F}_7)$ is one of them.
2. The map $b \mapsto \begin{bmatrix} 1 & b \\ 0 & 1 \end{bmatrix}$ is a bijection from $\mathbb{Z}/p$ to $U_2(\mathbb{F}_p)$, and the product of the matrices for $b$ and $b'$ is the matrix for $b + b'$. So it is an isomorphism.
3. $2^{4 \cdot 3/2} = 2^6 = 64$. Indeed $|\mathrm{GL}_4(\mathbb{F}_2)| = 15 \cdot 14 \cdot 12 \cdot 8 = 20160 = 64 \cdot 315$.
:::

::: answer chk:syl-not-simple
1. $77 = 7 \cdot 11$ and $7 \nmid 10$, so @prop:syl-order-pq-cyclic applies.
2. No. The subgroup of order 7 is normal by @cor:syl-normal-iff-unique, and it is neither $\{e\}$ nor the whole group.
3. The order of an element is one number. An element of order 3 lies in a subgroup of order 3, and an element of order 5 in a subgroup of order 5.
4. 105, 108, 112, 120, 132, 144 and 150.
:::

::: answer chk:syl-frattini
1. Take $x = (1\ 2)$, which fixes 4. Then $h = (1\ 4)(1\ 2) = (1\ 2\ 4)$ is even, and $(1\ 2\ 4)(1\ 2) = (1\ 4)$.
2. $P$ is the only Sylow $p$-subgroup of $H$, by @cor:syl-normal-iff-unique. For $g \in G$ the conjugate $gPg^{-1}$ lies in $H$, since $H$ is normal, and it is a Sylow $p$-subgroup of $H$. So $gPg^{-1} = P$.
3. It says $G = G \, N_G(P)$, which is true for any subgroup. The argument has content only when $H$ is smaller than $G$.
:::

## Exercises

::: solution exr:syl-small-groups
1. As in @ex:syl-examples: $n_2 = 3$ with the subgroups $\{e, (1\ 2)\}$, $\{e, (1\ 3)\}$, $\{e, (2\ 3)\}$, and $n_3 = 1$ with $A_3$. Here 3 divides 3 and is odd, and 1 divides 2.
2. $|D_5| = 10$. The Sylow 2-subgroups are $\{e, sr^i\}$ for $i = 0, \dots, 4$, so $n_2 = 5$, which divides 5 and is odd. The Sylow 5-subgroup is $\langle r \rangle$, so $n_5 = 1$.
3. $\mathbb{Z}/12$ is cyclic, so it has one subgroup of each order. The Sylow 2-subgroup is $\{0, 3, 6, 9\}$ and the Sylow 3-subgroup is $\{0, 4, 8\}$.
:::

::: solution exr:syl-admissible-orders
1. $20 = 4 \cdot 5$: $n_2 \in \{1, 5\}$ and $n_5 = 1$. The Sylow 5-subgroup is normal.
2. $42 = 2 \cdot 3 \cdot 7$: $n_2 \in \{1, 3, 7, 21\}$, $n_3 \in \{1, 7\}$ and $n_7 = 1$. The Sylow 7-subgroup is normal.
3. $63 = 9 \cdot 7$: $n_3 \in \{1, 7\}$ and $n_7 = 1$. The Sylow 7-subgroup is normal.
4. $100 = 4 \cdot 25$: $n_2 \in \{1, 5, 25\}$ and $n_5 = 1$. The Sylow 5-subgroup is normal.
:::

::: solution exr:syl-gl2-f2
Write $A = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$, $B = \begin{bmatrix} 1 & 0 \\ 1 & 1 \end{bmatrix}$, $C = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$ and $D = \begin{bmatrix} 0 & 1 \\ 1 & 1 \end{bmatrix}$. Each of $A$, $B$, $C$ has square $I$, so the Sylow 2-subgroups are $\{I, A\}$, $\{I, B\}$ and $\{I, C\}$, and $n_2 = 3$. The matrix $D$ has $D^2 = \begin{bmatrix} 1 & 1 \\ 1 & 0 \end{bmatrix}$ and $D^3 = I$, so the Sylow 3-subgroup is $\{I, D, D^2\}$. The subgroup $U_2(\mathbb{F}_2)$ is $\{I, A\}$.
:::

::: solution exr:syl-order-45
$45 = 9 \cdot 5$. The number $n_3$ divides 5 and is 1 modulo 3; since $5 \equiv 2$, $n_3 = 1$. The number $n_5$ divides 9 and is 1 modulo 5; since $3 \equiv 3$ and $9 \equiv 4$, $n_5 = 1$. Both Sylow subgroups are normal by @cor:syl-normal-iff-unique.
:::

::: solution exr:syl-pq-examples
1. $3 \nmid 4$, $3 \nmid 10$ and $5 \nmid 6$, so @prop:syl-order-pq-cyclic applies to $15$, $33$ and $35$.
2. For $21 = 3 \cdot 7$ the count $n_7 = 1$ still holds. But $n_3$ divides 7 and $7 \equiv 1 \pmod 3$, so $n_3 = 7$ is allowed, and the proof cannot conclude that the subgroup of order 3 is normal.
3. For a prime $q > 3$ the condition is $3 \nmid q - 1$, that is, $q \equiv 2 \pmod 3$: $q = 5, 11, 17, 23, \dots$. For $q = 2$ the group $S_3$ of order 6 is not cyclic, and for $q = 3$ the group $\mathbb{Z}/3 \times \mathbb{Z}/3$ of order 9 is not cyclic.
:::

::: solution exr:syl-not-simple-orders
1. $20 = 4 \cdot 5$: $n_5$ divides 4 and is 1 modulo 5, so $n_5 = 1$, and the Sylow 5-subgroup is normal.
2. $80 = 16 \cdot 5$: $n_5 \in \{1, 16\}$. If $n_5 = 16$, there are $16 \cdot 4 = 64$ elements of order 5. A Sylow 2-subgroup has 16 elements, none of order 5, so it consists of the 16 other elements, and $n_2 = 1$. Either way some Sylow subgroup is normal.
3. $105 = 3 \cdot 5 \cdot 7$: $n_5 \in \{1, 21\}$ and $n_7 \in \{1, 15\}$. If both are greater than 1, there are $21 \cdot 4 = 84$ elements of order 5 and $15 \cdot 6 = 90$ of order 7, and $84 + 90 > 105$.
:::

::: solution exr:syl-units
$U(13)$ is the set of the 12 nonzero classes modulo 13. Its Sylow 2-subgroup is $\{1, 5, 8, 12\}$: $5^2 = 25 \equiv 12$, $5^3 \equiv 60 \equiv 8$ and $5^4 \equiv 1$, so it is cyclic, generated by 5. Its Sylow 3-subgroup is $\{1, 3, 9\}$.

$U(28) = \{1, 3, 5, 9, 11, 13, 15, 17, 19, 23, 25, 27\}$. The elements with $x^2 \equiv 1 \pmod{28}$ are $1, 13, 15, 27$: for example $13^2 = 169 = 6 \cdot 28 + 1$. They form the Sylow 2-subgroup, which is not cyclic, since it has no element of order 4. The Sylow 3-subgroup is $\{1, 9, 25\}$, since $9^2 = 81 \equiv 25$ and $9^3 \equiv 225 \equiv 1$.
:::

::: solution exr:syl-gl2-f3
1. $U_2(\mathbb{F}_3)$ consists of $\begin{bmatrix} 1 & b \\ 0 & 1 \end{bmatrix}$ for $b = 0, 1, 2$. Conjugating by the swap matrix $W$, which is its own inverse, exchanges both the rows and the columns, so the conjugate consists of $\begin{bmatrix} 1 & 0 \\ b & 1 \end{bmatrix}$ for $b = 0, 1, 2$.
2. Each of the 4 Sylow 3-subgroups has 2 elements of order 3, and two of them meet only in $I$. So $G$ has 8 elements of order 3.
3. $48 = 16 \cdot 3$, so $n_2$ divides 3 and is odd: $n_2 \in \{1, 3\}$. The value 3 is allowed.
:::

::: solution exr:syl-dihedral
1. $|D_n| = 2n$ with $n$ odd. Each element of order a power of $p$ is a rotation, since reflections have order 2. So the Sylow $p$-subgroups lie in the cyclic group $\langle r \rangle$, which has only one subgroup of each order. So $n_p = 1$. The largest power of 2 that divides $2n$ is 2, and each of the $n$ reflections gives a subgroup $\{e, sr^i\}$ of order 2.
2. $|D_6| = 12 = 4 \cdot 3$. The rotation $r^3$ commutes with every element, since $sr^3 = r^{-3}s = r^3 s$. So $\{e, r^3, sr^i, sr^{i+3}\}$ is a subgroup of order 4 for $i = 0, 1, 2$, and these are three distinct subgroups. By @thm:syl-third $n_2 \in \{1, 3\}$, so $n_2 = 3$, and each subgroup is its own normalizer, since $[D_6 : N] = 3$ gives $|N| = 4$.
:::

::: solution exr:syl-compute
1. Call `Admissible(n, p)` for each $n$ and each $p$ in `Primes(n)`. For $p = 2$ the most values, 12, occur for $n = 630 = 2 \cdot 315$ and $n = 990 = 2 \cdot 495$: the odd parts 315 and 495 have 12 divisors each, and all of them are odd, so all of them are allowed.
2. `Open(999)` returns 92 orders, from 12 to 992. The orders 60, 168, 360, 504 and 660 are among them.
:::

::: solution exr:syl-binomial-proof
1. $\binom{n}{p^k} = \frac{n (n - 1) \cdots (n - p^k + 1)}{p^k (p^k - 1) \cdots 1}$. The factor $n / p^k = m$ comes from the first terms, and the other terms pair as $(n - i)/(p^k - i)$ for $1 \leq i < p^k$.
2. Since $i < p^k$, we have $v < k$. Write $n - i = p^v (n/p^v - i/p^v)$. Here $n/p^v$ is a multiple of $p$, since $p^k$ divides $n$ and $v < k$, while $i/p^v$ is not. So $n/p^v - i/p^v$ is not a multiple of $p$. The same holds for $p^k - i$.
3. Let $a_i = (n - i)/p^v$ and $b_i = (p^k - i)/p^v$. Both are congruent to $-i/p^v$ modulo $p$, so $a_i \equiv b_i \not\equiv 0$.
4. Let $A$ and $B$ be the products of the $a_i$ and of the $b_i$. Part 1 gives $\binom{n}{p^k} B = m A$, and $A \equiv B \not\equiv 0 \pmod p$ by part 3 and Euclid's lemma. So $\binom{n}{p^k} B \equiv m B$, and we may cancel $B$, since $p \nmid B$: $\binom{n}{p^k} \equiv m \pmod p$.
:::

::: solution exr:syl-normalizer-overgroup
Let $M = N_G(H)$, so $H$ is normal in $M$. $P$ is a Sylow $p$-subgroup of $H$, since $P \subseteq N_G(P) \subseteq H$. By @prop:syl-frattini in the group $M$, $M = H \, N_M(P)$. But $N_M(P) \subseteq N_G(P) \subseteq H$, so $M \subseteq H$. Since $H \subseteq M$, $M = H$. For $H = N_G(P)$ this is @prop:syl-normalizer-self.
:::

::: solution exr:syl-p-subgroup-normalizer
1. For $q \in Q$ we have $qP = Pq$, since $q$ normalizes $P$. So $QP = PQ$, and then $(QP)(QP) = Q(PQ)P = Q(QP)P = QP$, and $(QP)^{-1} = P^{-1}Q^{-1} = PQ = QP$. So $QP$ is a subgroup. By @prop:cos-product-formula, $|QP| = |Q| \, |P| / |Q \cap P|$, a power of $p$.
2. $QP$ is a $p$-subgroup that contains $P$. Its order is a power of $p$ that divides $|G|$, so it is at most $p^k = |P|$. Hence $QP = P$, and $Q \subseteq P$.
3. A fixed point $Q$ of the action of $P$ satisfies $P \subseteq N_G(Q)$. By part 2, with the roles of $P$ and $Q$ exchanged, $P \subseteq Q$. Both have order $p^k$, so $P = Q$. So $P$ is the only fixed point, and $n_p \equiv 1 \pmod p$ by @prop:act-fixed-points-mod-p.
:::

::: solution exr:syl-p2q
1. $n_p$ divides $q$ and $n_p \equiv 1 \pmod p$. Since $1 < q < p$, the number $q$ is not 1 modulo $p$. So $n_p = 1$, and the Sylow $p$-subgroup is normal.
2. $n_q$ divides $p^2$, so $n_q \in \{1, p, p^2\}$. Since $1 < p < q$, $p \not\equiv 1 \pmod q$. So $n_q > 1$ gives $n_q = p^2$, and $q$ divides $p^2 - 1 = (p - 1)(p + 1)$. As $0 < p - 1 < q$, Euclid's lemma gives $q \mid p + 1$. Since $q > p$, $q = p + 1$. Two primes that differ by 1 are 2 and 3.
3. The order is then $2^2 \cdot 3 = 12$, and case 1 of the proof of @prop:syl-not-simple shows that $n_3 = 1$ or $n_2 = 1$.
:::

::: solution exr:syl-a5-counts
1. $n_5 \in \{1, 6\}$, and $n_5 = 1$ would give a normal subgroup of order 5. So $n_5 = 6$, with $6 \cdot 4 = 24$ elements of order 5.
2. $n_3 \in \{1, 4, 10\}$, and $n_3 \neq 1$. If $n_3 = 4$, conjugation on the four Sylow 3-subgroups gives a homomorphism $G \to S_4$. Its kernel is normal, it is not $G$ since the action is transitive, and it is not $\{e\}$ since $60 > 24$. This contradicts simplicity, so $n_3 = 10$.
3. $n_2 \in \{1, 3, 5, 15\}$. If $n_2 = 3$, the action gives $G \to S_3$, with a kernel that is neither $G$ nor $\{e\}$, since $60 > 6$. In $A_5$, @ex:syl-counts found $n_5 = 6$ and $n_3 = 10$.
:::

::: solution exr:syl-order-132
Suppose that $G$ is simple of order 132. Then $n_{11} \in \{1, 12\}$ gives $n_{11} = 12$, and so $12 \cdot 10 = 120$ elements of order 11. Next $n_3 \in \{1, 4, 22\}$ gives $n_3 \geq 4$, and so at least $8$ elements of order 3. If $n_3 = 22$, there are 44 of them, and $120 + 44 > 132$. So $n_3 = 4$, with 8 elements of order 3, and 4 elements are left. A Sylow 2-subgroup has 4 elements, none of order 3 or 11, so it consists of these 4 elements, and $n_2 = 1$. This contradicts simplicity.
:::

::: solution exr:syl-sylow-1872
1. A finite group $G$ is isomorphic to a group of permutations $G'$, by @thm:act-cayley. An isomorphism carries subgroups to subgroups of the same order and conjugates to conjugates. So each statement for $G'$ gives the same statement for $G$.
2. A Sylow $p$-subgroup of $S_p$ has order $p$, since $p$ is the largest power of $p$ that divides $p!$. The elements of order $p$ in $S_p$ are the $p$-cycles, and there are $(p - 1)!$ of them. Each subgroup of order $p$ holds $p - 1$ of them, and two such subgroups meet only in $e$. So $n_p = (p - 1)!/(p - 1) = (p - 2)!$. By @thm:syl-third, $(p - 2)! \equiv 1 \pmod p$. Multiply by $p - 1 \equiv -1$: $(p - 1)! \equiv -1 \pmod p$.
3. The multiples of $p$ in $\{1, \dots, p^2\}$ are $p, 2p, \dots, p \cdot p$. Each contributes one factor $p$, and the last, $p^2$, contributes one more. The others are prime to $p$ by Euclid's lemma. So the power is $p^{p + 1}$.
4. The $c_i$ move disjoint blocks, so they commute, and the products $c_1^{a_1} \cdots c_p^{a_p}$ with $0 \leq a_i < p$ are distinct. They form a subgroup $C$ of order $p^p$ that keeps each block. The permutation $t$ carries block $i$ to block $i + 1$, cyclically, and $t c_i t^{-1} = c_{i+1}$, so $tCt^{-1} = C$. The powers $t^j$ with $0 < j < p$ move every block, so they are not in $C$. Hence the cosets $C, tC, \dots, t^{p-1}C$ are distinct, and $C \langle t \rangle = \bigcup_j t^j C$ is a subgroup, since $t$ normalizes $C$ and $t^p = e$. Its order is $p \cdot p^p = p^{p+1}$, which by part 3 is the order of a Sylow $p$-subgroup.
:::

::: solution exr:syl-wielandt-general
1. $\binom{n}{p^j} = \frac{n}{p^j} \binom{n - 1}{p^j - 1}$, and $n/p^j = p^{k-j} m$. In $\binom{n - 1}{p^j - 1} = \prod_{i=1}^{p^j - 1} \frac{n - i}{i}$, part 2 of @exr:syl-binomial-proof shows that $n - i$ and $i$ have the same largest power of $p$, since $i < p^j \leq p^k$. So the product of the numerators and the product of the denominators have the same largest power of $p$, and $p$ does not divide their quotient.
2. By part 1, $p^{k-j}$ divides $|X|$ but $p^{k-j+1}$ does not. If $p^{k-j+1}$ divided the size of every orbit, it would divide $|X|$.
3. Let $A$ lie in such an orbit and let $H$ be its stabilizer. Then $|G| = |G \cdot A| \, |H|$, and the power of $p$ in $|G \cdot A|$ is at most $p^{k-j}$, so $p^j$ divides $|H|$. As in the proof of @thm:syl-first, $|H| \leq |A| = p^j$. So $|H| = p^j$.
4. Induction on $k$; for $k = 0$ there is nothing to prove. Let $|P| = p^k$ with $k \geq 1$. Its center is not $\{e\}$ (@prop:act-p-group-center), so by Cauchy's theorem it has an element $z$ of order $p$, and $Z = \langle z \rangle$ is normal in $P$. For $1 \leq j \leq k$, the group $P/Z$ of order $p^{k-1}$ has a subgroup of order $p^{j-1}$ by induction, and its preimage under $P \to P/Z$ is a subgroup of order $p^j$ by @thm:hom-correspondence.
:::
