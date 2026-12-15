---
title: Solutions
---

## Check yourself

::: answer chk:solv-solvable
1. In $D_4$ the commutator subgroup is $\{e, r^2\}$, which is abelian, so the derived series is $D_4 \supseteq \{e, r^2\} \supseteq \{e\}$. In $\mathbb{Z}/2 \times S_3$ commutators are computed in each coordinate, so the commutator subgroup is $\{0\} \times A_3$, and the derived series has the orders $12, 3, 1$.
2. $A_4$ is solvable with the derived series $12, 4, 1$, and $\mathbb{Z}/5$ is abelian, so $A_4 \times \mathbb{Z}/5$ is solvable (@cor:solv-product). The group $A_5 \times \mathbb{Z}/2$ is not solvable, since it contains a copy of $A_5$ and $A_5' = A_5$.
3. This is @prop:solv-derived-criterion. If $G^{(i)} \subseteq G_i$, then $G^{(i+1)} \subseteq G_i'$, and $G_i' \subseteq G_{i+1}$ since $G_i/G_{i+1}$ is abelian.
:::

::: answer chk:solv-closure
1. $S_4$ is solvable, so each of its subgroups is solvable by part 1 of @thm:solv-closure.
2. For $n \geq 5$ the even permutations of $1, \dots, 5$ form a copy of $A_5$ inside $S_n$. If $S_n$ were solvable, this copy would be solvable by part 1.
3. $75 = 5^2 \cdot 3$ is of the form $p^2 q$, so @cor:solv-pq applies.
:::

::: answer chk:solv-galois
1. Take $p = 3$. It divides $-6$ and $3$, it does not divide the leading coefficient 1, and $9$ does not divide $3$.
2. The derivative $5x^4 - 6$ vanishes at $x = \pm (6/5)^{1/4} \approx \pm 1.0466$. The values there are about $8.02 > 0$ and $-2.02 < 0$. As for $x^5 - 4x + 2$, the polynomial has three real roots.
3. The Galois group is a subgroup of $S_4$. Since $S_4$ is solvable, so is each of its subgroups (@thm:solv-closure).
:::

::: answer chk:solv-nilpotent
1. The lower central series is $D_4 \supseteq \{e, r^2\} \supseteq \{e\}$. The upper central series is $\{e\} \subseteq \{e, r^2\} \subseteq D_4$, since $D_4/\{e, r^2\}$ has order 4 and is abelian.
2. $\gamma_2 = S_4' = A_4$. The subgroup $\gamma_3 = [S_4, A_4]$ is normal in $S_4$ and lies in $A_4$. It contains the 3-cycle $[(1\ 2), (1\ 2\ 3)]$, so it contains all 3-cycles, which are conjugate in $S_4$, and $\gamma_3 = A_4$. The series never reaches $\{e\}$, so $S_4$ is not nilpotent.
3. $16 = 2^4$, so $D_{16}$ has class 4 by @ex:solv-dihedral.
:::

::: answer chk:solv-finite-nilpotent
1. No. The subgroups $\mathbb{Z}/4 \times \langle \tau \rangle$ for the three transpositions $\tau$ of $S_3$ are three different Sylow 2-subgroups, so they are not normal.
2. By @thm:solv-finite-nilpotent, $G \cong P_3 \times P_5$ with $|P_3| = 9$ and $|P_5| = 5$. Both are abelian (@cor:act-order-p-squared), so $G$ is abelian.
3. $(1\ 2)$ of order 2 and $(1\ 2\ 3)$ of order 3. Their two products in $S_4$ are the different transpositions $(1\ 3)$ and $(2\ 3)$.
:::

::: answer chk:solv-outlook
1. $100 = 2^2 \cdot 5^2$ by Burnside, $105 = 3 \cdot 5 \cdot 7$ by Feit-Thompson, and $225 = 3^2 \cdot 5^2$ by both. The order $120 = 2^3 \cdot 3 \cdot 5$ is not covered, and $S_5$ has this order and is not solvable.
2. A nonabelian simple group is not solvable (@lem:solv-simple). By Feit-Thompson its order is even, and by Burnside it has at least three distinct prime factors.
3. $60 = 2^2 \cdot 3 \cdot 5$ is even and has three distinct prime factors, so neither theorem applies.
:::

## Exercises

::: solution exr:solv-derived-small
$S_3' = A_3$, since $S_3/A_3$ is abelian and $S_3$ is not, and $A_3' = \{e\}$: orders $6, 3, 1$. For $D_4$ and $Q_8$ the commutator subgroup is the center, of order 2: orders $8, 2, 1$. All three have derived length 2.
:::

::: solution exr:solv-which-solvable
1. Solvable, as a product of solvable groups (@cor:solv-product).
2. Not solvable: it contains $\{e\} \times A_5$, and $A_5$ is not solvable.
3. Solvable, as is every dihedral group.
4. Solvable: $\mathrm{GL}_2(\mathbb{F}_2)$ has order 6 and is isomorphic to $S_3$.
5. Not solvable: $A_6$ is simple and not abelian, so $A_6' = A_6$ (@thm:solv-sn).
:::

::: solution exr:solv-central-d4
See @chk:solv-nilpotent. The lower series $D_4 \supseteq \{e, r^2\} \supseteq \{e\}$ and the upper series $\{e\} \subseteq \{e, r^2\} \subseteq D_4$ use the same three subgroups, and the class is 2.
:::

::: solution exr:solv-abelian-class
The class is at most 1 exactly when $\gamma_2 = G' = \{e\}$, that is, when $G$ is abelian. The class is 0 exactly when $\gamma_1 = G = \{e\}$, so only the trivial group has class 0.
:::

::: solution exr:solv-dihedral
By the computations before @ex:solv-dihedral, every commutator of $D_n$ is a power of $r^2$, and $[r, s] = r^2$. So $D_n' = \langle r^2 \rangle$. For $n$ odd, $r^2$ generates $\langle r \rangle$, and $|D_n'| = n$. For $n$ even, $|D_n'| = n/2$. The group $D_n'$ is cyclic, so $D_n'' = \{e\}$. Since $D_n$ is not abelian for $n \geq 3$, $D_n' \neq \{e\}$, and the derived length is 2.
:::

::: solution exr:solv-p2q
1. $12 = 2^2 \cdot 3$, $18 = 3^2 \cdot 2$, $20 = 2^2 \cdot 5$ and $45 = 3^2 \cdot 5$ all have the form $p^2 q$.
2. In $\mathbb{Z}/12$ every subgroup is normal. In $D_6$ the Sylow 3-subgroup $\langle r^2 \rangle$ is normal, and there are three Sylow 2-subgroups. In $A_4$ the Sylow 2-subgroup $V$ is normal, and there are four Sylow 3-subgroups.
:::

::: solution exr:solv-s4-series
1. A transposition is its own inverse, so $[(1\ 2), (1\ 3)] = ((1\ 2)(1\ 3))^2$. The product $(1\ 2)(1\ 3)$ is a 3-cycle, and so is its square. A conjugate of a commutator is a commutator, and all 3-cycles are conjugate in $S_4$, so $S_4'$ contains all 3-cycles. They generate $A_4$ (@prop:alt-three-cycles-generate), so $A_4 \subseteq S_4'$. Since $S_4/A_4$ is abelian, $S_4' \subseteq A_4$.
2. The commutator of two even permutations is even, and a short computation shows that $[(1\ 2\ 3), (1\ 2\ 4)]$ is a product of two disjoint transpositions. Since $A_4/V$ has order 3 and is abelian, $A_4' \subseteq V$. By @lem:solv-derived-normal applied to conjugation by elements of $S_4$, $A_4'$ is normal in $S_4$, so it contains all three products of two disjoint transpositions. Hence $A_4' = V$.
:::

::: solution exr:solv-heisenberg-class
1. By induction: $(na, nb + \binom{n}{2} ac, nc)(a, b, c) = ((n+1)a, (n+1)b + (\binom{n}{2} + n) ac, (n+1)c)$, and $\binom{n}{2} + n = \binom{n+1}{2}$.
2. For $n = p$ odd, $p$ divides $\binom{p}{2} = p(p-1)/2$, so $x^p = e$ for every $x$.
3. In $H_2$, $(1, 0, 1)^2 = (0, 1, 0) \neq e$, so $(1, 0, 1)$ has order 4. The elements of order 4 are $(1, b, 1)$, two of them. A group of order 8 that is not abelian and has exactly two elements of order 4 is $D_4$, since $Q_8$ has six.
:::

::: solution exr:solv-upper-d8
1. $r^j$ commutes with $s$ exactly when $r^{2j} = e$, so when $j = 0$ or $j = 4$. No reflection is central, since $r \, r^j s = r^{j+1} s$ and $r^j s \, r = r^{j-1} s$ differ.
2. $D_8/\{e, r^4\}$ is a dihedral group of order 8 with center generated by the image of $r^2$, so $Z_2 = \langle r^2 \rangle$, of order 4. The quotient $D_8/\langle r^2 \rangle$ has order 4, so it is abelian, and $Z_3 = D_8$.
3. The lower series is $D_8 \supseteq \langle r^2 \rangle \supseteq \langle r^4 \rangle \supseteq \{e\}$. The two series use the same subgroups in the opposite order.
:::

::: solution exr:solv-generate-s5
1. Let $\tau = (a\ b)$. Some power $\sigma^k$ with $1 \leq k \leq 4$ sends $a$ to $b$. Since 5 is prime, $\sigma^k$ is again a 5-cycle. Number the points so that $\sigma^k = (1\ 2\ 3\ 4\ 5)$ and $a = 1$, $b = 2$.
2. By @exr:alt-two-generators, $(1\ 2)$ and $(1\ 2\ 3\ 4\ 5)$ generate $S_5$, and both are in $\langle \sigma, \tau \rangle$.
3. The only power of $(1\ 2\ 3\ 4)$ that sends 1 to 3 is $(1\ 3)(2\ 4)$, which is not a 4-cycle. Step 1 fails because 4 is not prime. The two permutations generate the dihedral group of the square with vertices $1, 2, 3, 4$, of order 8.
:::

::: solution exr:solv-compute
1. The group has order 20, the derived series $20, 5, 1$ and the lower central series $20, 5$, after which it stays at order 5. It is solvable and not nilpotent.
2. The group has order 21, the derived series $21, 7, 1$ and the lower central series $21, 7$. It is solvable and not nilpotent.
3. The program gives the order 60 and the derived series $60$ with $G' = G$. The group is $A_5$, since it consists of even permutations of five points and has order 60.
:::

::: solution exr:solv-series-proof
1. $H \cap G_{i+1} = (H \cap G_i) \cap G_{i+1}$, and $G_{i+1}$ is normal in $G_i$, so it is normal in $H \cap G_i$. The map $H \cap G_i \to G_i/G_{i+1}$, $x \mapsto x G_{i+1}$, is a homomorphism with kernel $H \cap G_{i+1}$. By the first isomorphism theorem, $(H \cap G_i)/(H \cap G_{i+1})$ is isomorphic to its image, a subgroup of an abelian group.
2. $G_i N$ is a subgroup since $N$ is normal. For $g \in G_i$, $g G_{i+1} N g^{-1} = G_{i+1} N$, and elements of $N$ lie in $G_{i+1}N$, so $G_{i+1}N$ is normal in $G_i N$. By the correspondence and third isomorphism theorems, $(G_i N/N)/(G_{i+1}N/N) \cong G_i N / G_{i+1} N$. The map $G_i \to G_i N/G_{i+1} N$, $g \mapsto g G_{i+1} N$, is onto and contains $G_{i+1}$ in its kernel, so the factor is a quotient of $G_i/G_{i+1}$ and is abelian.
:::

::: solution exr:solv-order-p-cubed
1. $Z(G) \neq \{e\}$ by @prop:act-p-group-center, and $Z(G) \neq G$. If $|Z(G)| = p^2$, then $G/Z(G)$ has order $p$ and is cyclic, and $G$ would be abelian (@exr:hom-center-cyclic-quotient). So $|Z(G)| = p$.
2. $G/Z(G)$ has order $p^2$, so it is abelian (@cor:act-order-p-squared), and $G' \subseteq Z(G)$. Since $G$ is not abelian, $G' \neq \{e\}$, so $G' = Z(G)$. Then $\gamma_2 = Z(G)$ and $\gamma_3 = [G, Z(G)] = \{e\}$, and the class is 2.
3. In $D_4$ and $Q_8$ the center and the commutator subgroup are the same subgroup of order 2. In $H_p$ both are $\{(0, b, 0)\}$, of order $p$.
:::

::: solution exr:solv-maximal-normal
1. $M \subsetneq N_G(M)$, and no subgroup lies strictly between $M$ and $G$, so $N_G(M) = G$.
2. By the correspondence theorem, the subgroups of $G/M$ are the images of the subgroups between $M$ and $G$, so $G/M$ has only two subgroups. Any element other than the identity generates $G/M$, so it is cyclic, and a cyclic group with exactly two subgroups has prime order (@thm:cos-cyclic-subgroups).
3. $\langle (1\ 2) \rangle$ has index 3 in $S_3$, so it is maximal, and it is not normal.
:::

::: solution exr:solv-every-order
Write $|G| = p_1^{a_1} \cdots p_k^{a_k}$ and $d = p_1^{e_1} \cdots p_k^{e_k}$ with $e_j \leq a_j$. By @prop:jh-p-group-series, the Sylow subgroup $P_j$ has a subgroup $Q_j$ of order $p_j^{e_j}$. Under the isomorphism $G \cong P_1 \times \dots \times P_k$ of @thm:solv-finite-nilpotent, $Q_1 \times \dots \times Q_k$ is a subgroup of order $d$. The group $A_4$ has no subgroup of order 6 (@prop:cos-a4-no-six).
:::

::: solution exr:solv-below-sixty
1. The products of three distinct primes are $30 = 2 \cdot 3 \cdot 5$, $42 = 2 \cdot 3 \cdot 7$, then $66$ and larger, and $2^2 \cdot 3 \cdot 5 = 60$. So the orders are 30 and 42.
2. $n_3$ divides 10 and is $1 \bmod 3$, so $n_3 \in \{1, 10\}$, and $n_5 \in \{1, 6\}$. If $n_3 = 10$ and $n_5 = 6$, then $G$ has $20$ elements of order 3 and $24$ of order 5, more than 30. So some Sylow subgroup $N$ is normal, of order 3 or 5. Then $G/N$ has order 10 or 6, so it is solvable (@cor:solv-pq), and $G$ is solvable (@thm:solv-closure).
3. $n_7$ divides 6 and is $1 \bmod 7$, so $n_7 = 1$. The normal subgroup of order 7 has a quotient of order 6, and $G$ is solvable.
4. An order below 60 is 1, a prime power, a product $p^a q^b$, 30 or 42. Groups of prime power order are nilpotent, so solvable. Burnside covers $p^a q^b$, and parts 2 and 3 cover 30 and 42.
:::

::: solution exr:solv-burnside-proof
1. The centralizer of $z$ contains $Q$, so the size $[G : C_G(z)]$ of the class of $z$ divides $[G : Q] = p^a$.
2. If the class has one element, $z \in Z(G)$, so $Z(G) \neq \{e\}$. Either $Z(G) \neq G$, a normal subgroup other than $\{e\}$ and $G$, or $G$ is abelian of an order that is not prime. In both cases $G$ is not simple. If the class has $p^k > 1$ elements, the lemma applies.
3. Induction on $|G|$. If $a = 0$ or $b = 0$, $G$ is a $p$-group or a $q$-group and is nilpotent, hence solvable. Otherwise $G$ is not simple by part 2, so it has a normal subgroup $N$ other than $\{e\}$ and $G$. Both $N$ and $G/N$ have smaller orders of the form $p^{a'} q^{b'}$, so they are solvable by induction, and $G$ is solvable by part 3 of @thm:solv-closure.
:::

::: solution exr:solv-hall
1. $A_4 \times \{0\}$ has order 12, $\langle (1\ 2\ 3) \rangle \times \mathbb{Z}/5$ has order 15, and $V \times \mathbb{Z}/5$ has order 20.
2. The action on the three cosets gives a homomorphism $A_5 \to S_3$. Its kernel is normal. The image has at most 6 elements, so the kernel is not $\{e\}$. The action is transitive, so the image is not trivial, and the kernel is not $A_5$. This contradicts @thm:alt-a5-simple.
3. A subgroup of order 15 has index 4, and the action on its cosets gives $A_5 \to S_4$ with a kernel of order at least $60/24 > 1$ and image not trivial. Hall's theorem needs a solvable group, and $A_5$ is not solvable.
:::

::: solution exr:solv-twice-odd
1. By Cauchy's theorem (@thm:act-cauchy) $G$ has an element $t$ of order 2. Left multiplication by $t$ has no fixed point, since $tx = x$ gives $t = e$, and it has order 2. So it splits the $2m$ elements into $m$ pairs $\{x, tx\}$, and it is a product of $m$ disjoint transpositions.
2. Since $m$ is odd, $t$ acts as an odd permutation. The sign of the action is a homomorphism $G \to \{\pm 1\}$ that is onto, and its kernel is a normal subgroup of index 2, of order $m$.
3. The kernel has odd order $m$, so it is solvable by @thm:solv-feit-thompson. The quotient has order 2. By part 3 of @thm:solv-closure, $G$ is solvable.
:::
