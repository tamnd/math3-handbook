---
title: Solutions
---

## Check yourself

::: answer chk:alt-cycles
1. $1 \mapsto 4 \mapsto 1$, $2 \mapsto 8 \mapsto 2$ and $3 \mapsto 6 \mapsto 5 \mapsto 3$, and 7 is fixed. So the permutation is $(1\ 4)(2\ 8)(3\ 6\ 5)$, of order $\operatorname{lcm}(2, 2, 3) = 6$.
2. $(1\ 3\ 5\ 7)^2 = (1\ 5)(3\ 7)$, and $(1\ 2\ 3\ 4\ 5\ 6\ 7\ 8)^6 = (1\ 7\ 5\ 3)(2\ 8\ 6\ 4)$, which moves each point six steps forward, or two steps back.
3. Four orbits: $\{1, 2\}$, $\{3, 4, 5\}$, $\{6\}$ and $\{7\}$.
:::

::: answer chk:alt-conjugacy
1. Yes, both have the cycle type $3 + 2$. Writing $(3\ 4\ 5)(1\ 2)$ above $(1\ 4\ 2)(3\ 5)$ gives $\sigma = (1\ 3)(2\ 5)$.
2. The type $4 + 1 + 1$ gives $720/(4 \cdot 2!) = 90$ four-cycles.
3. The class of $(1\ 2)(3\ 4)$ has 3 elements, so the centralizer has $24/3 = 8$: $e$, $(1\ 2)$, $(3\ 4)$, $(1\ 2)(3\ 4)$, $(1\ 3)(2\ 4)$, $(1\ 4)(2\ 3)$, $(1\ 3\ 2\ 4)$ and $(1\ 4\ 2\ 3)$.
:::

::: answer chk:alt-sign
1. $(1\ 2\ 3\ 4)$ has sign $(-1)^3 = -1$. $(1\ 2)(3\ 4\ 5)$ has sign $(-1)(+1) = -1$. $(1\ 2\ 3)(4\ 5\ 6\ 7\ 8)$ has sign $(+1)(+1) = 1$.
2. $(1\ 4) = (1\ 2)(2\ 3)(3\ 4)(2\ 3)(1\ 2)$, by the rule of @prop:alt-transpositions-generate applied twice.
3. It is $(1\ 2)(3\ 4)(5\ 6)(7\ 8)$, a product of four transpositions, so it is even.
:::

::: answer chk:alt-puzzles
1. The blank moves 3 rows and 3 columns, so $d = 6$ and the permutation is even.
2. A half turn is $U^2$, and a square is always even, since $\operatorname{sgn}(g^2) = (\operatorname{sgn} g)^2 = 1$. Indeed each 4-cycle squares to two transpositions, so $U^2$ is a product of ten transpositions.
3. The 3-cycle of corner cubes has $\operatorname{sgn}_c = \operatorname{sgn}_e = 1$, and the sums of twists and flips are 0. So the three invariants allow the position, and by the count of @sec:alt-schreier-sims it can be reached.
:::

::: answer chk:alt-alternating
1. $(1\ 2)(3\ 4) = (1\ 2\ 3)(2\ 3\ 4)$ and $(1\ 5)(2\ 3) = (1\ 5\ 2)(5\ 2\ 3)$. So the product is $(1\ 2\ 3)(2\ 3\ 4)(1\ 5\ 2)(5\ 2\ 3)$, which equals $(1\ 5\ 2\ 4\ 3)$.
2. No. It has two cycles of the same odd length 3, so the product $(1\ 4)(2\ 5)(3\ 6)$, which is odd, commutes with it.
3. Yes. It has one cycle of odd length, so its centralizer is $\langle (1\ 2\ 3\ 4\ 5\ 6\ 7) \rangle \subseteq A_7$. The class has $7!/7 = 720$ elements and splits into two classes of 360.
:::

::: answer chk:alt-simplicity
1. A normal subgroup is a union of classes that contains $e$, so its order is in the list $1, 13, 16, 21, \dots$ of @thm:alt-a5-simple, and 20 is not in it.
2. With $\rho = (1\ 2\ 3)$ the commutator is $(1\ 3)(2\ 4)$, and with $\eta = (1\ 3\ 5)$ the next commutator is $(1\ 5\ 3)$.
3. No, since the corollary needs $n \geq 5$. The group $V = \{e, (1\ 2)(3\ 4), (1\ 3)(2\ 4), (1\ 4)(2\ 3)\}$ is normal in $S_4$.
:::

::: answer chk:alt-schreier-sims
1. The order is $5 \cdot 4 \cdot 3 = 60$. A subgroup of order 60 of $S_5$ has index 2, so it is normal, and by @cor:alt-normal-sn it is $A_5$.
2. A rotation that fixes vertex 1 takes the neighbours of vertex 1 to neighbours of vertex 1. So the orbit of 2 lies in $\{2, 4, 5\}$.
3. All three are $e$: $u_2^{-1} s\, u_1 = (1\ 3\ 2)(1\ 2\ 3) = e$, $u_3^{-1} s\, u_2 = (1\ 2\ 3)^3 = e$ and $u_1^{-1} s\, u_3 = (1\ 2\ 3)(1\ 3\ 2) = e$. The stabilizer of 1 is trivial.
:::

## Exercises

::: solution exr:alt-decompose
1. $1 \mapsto 3 \mapsto 1$, $2 \mapsto 5 \mapsto 2$ and $4 \mapsto 6 \mapsto 4$. So it is $(1\ 3)(2\ 5)(4\ 6)$, of order 2 and sign $(-1)^3 = -1$.
2. Following each point from right to left gives $(1\ 2)(4\ 5)$, with 3 fixed. Its order is 2 and its sign is 1, as the product of three 3-cycles must be.
3. By @eq:alt-cycle-transpositions read backwards, it is $(1\ 5\ 4\ 3\ 2)$, of order 5 and sign 1.
:::

::: solution exr:alt-classes-s4
1. The types $1+1+1+1$, $2+1+1$, $2+2$, $3+1$ and $4$ give $1$, $24/(2 \cdot 2!) = 6$, $24/(2^2 \cdot 2!) = 3$, $24/3 = 8$ and $24/4 = 6$, and $1 + 6 + 3 + 8 + 6 = 24$.
2. The centralizer has $24/6 = 4$ elements. The four powers of $(1\ 2\ 3\ 4)$ commute with it, so the centralizer is $\{ e, (1\ 2\ 3\ 4), (1\ 3)(2\ 4), (1\ 4\ 3\ 2) \}$.
:::

::: solution exr:alt-sign-cycle-type
1. Let $c$ be the number of cycles. The types of $S_6$ and their signs $(-1)^{6 - c}$ are: $1^6$ even, $2+1^4$ odd, $2+2+1+1$ even, $2+2+2$ odd, $3+1^3$ even, $3+2+1$ odd, $3+3$ even, $4+1+1$ odd, $4+2$ even, $5+1$ even, $6$ odd. Here $1^k$ stands for $k$ fixed points.
2. If $\sigma$ has odd order, then every cycle length divides the order, so every cycle has odd length and is even.
3. No: $(1\ 2)(3\ 4)$ is even and has order 2.
:::

::: solution exr:alt-fifteen-check
1. The permutation of the cells is $(1\ 15)(2\ 14)(3\ 13)(4\ 12)(5\ 11)(6\ 10)(7\ 9)$, a product of 7 transpositions. It is odd and the blank is at home, so the board cannot be reached.
2. The permutation of the 16 cells sends cell $k$ to cell $k + 1$ for $k \leq 15$, and the blank from 16 to 1. It is a 16-cycle, with sign $-1$. But the blank moved 3 rows and 3 columns, so $(-1)^d = 1$. The board cannot be reached.
3. The permutation is $(2\ 5)(3\ 9)(4\ 13)(7\ 10)(8\ 14)(12\ 15)$, a product of six transpositions, and it fixes the home of the blank. It is even, so @prop:alt-fifteen-puzzle allows it, and by @sec:alt-schreier-sims or @exr:alt-fifteen-story it can be reached.
:::

::: solution exr:alt-s6-counts
1. By @eq:alt-class-size the sizes are: $1^6$: 1; $2+1^4$: 15; $2+2+1+1$: 45; $2+2+2$: 15; $3+1^3$: 40; $3+2+1$: 120; $3+3$: 40; $4+1+1$: 90; $4+2$: 90; $5+1$: 144; $6$: 120. The sum is 720.
2. The even types are $1^6$, $2+2+1+1$, $3+1^3$, $3+3$, $4+2$ and $5+1$ (@exr:alt-sign-cycle-type). By @prop:alt-class-split, only the type $5 + 1$ has odd and distinct cycle lengths, so only its class splits. The classes of $A_6$ have the sizes $1, 45, 40, 40, 90, 72, 72$, and the sum is 360.
:::

::: solution exr:alt-max-order-s10
1. The order is the lcm of the parts of a partition of 10. Going through the partitions, the largest lcm is 30, from $5 + 3 + 2$, for example $(1\ 2\ 3\ 4\ 5)(6\ 7\ 8)(9\ 10)$.
2. The type $5 + 3 + 2$ is odd, and it is the only partition of 10 with lcm 30. The next value is 21, from $7 + 3$, which is even. So the largest order in $A_{10}$ is 21, for example of $(1\ 2\ 3\ 4\ 5\ 6\ 7)(8\ 9\ 10)$.
:::

::: solution exr:alt-conjugators
1. Let $\sigma_0 = (1\ 2\ 5\ 3\ 4)$, which works by @sec:alt-conjugacy. Then $\sigma\tau\sigma^{-1} = \sigma_0\tau\sigma_0^{-1}$ exactly when $\sigma_0^{-1}\sigma$ commutes with $\tau$, that is, $\sigma \in \sigma_0 C_{S_5}(\tau)$. The class of the type $3 + 2$ has 20 elements, so the centralizer has $120/20 = 6$ elements, and there are 6 such $\sigma$.
2. They are $(1\ 2\ 5\ 3\ 4)$, $(1\ 2\ 5)(3\ 4)$, $(1\ 4)(3\ 5)$, $(1\ 4\ 3\ 5)$, $(1\ 5\ 3\ 2\ 4)$ and $(1\ 5)(2\ 4\ 3)$. Three of them are even: the two 5-cycles and $(1\ 4)(3\ 5)$.
:::

::: solution exr:alt-two-generators
1. By @eq:alt-relabel, $c^k(1\ 2)c^{-k} = (c^k(1)\ \ c^k(2)) = (k{+}1\ \ k{+}2)$. So the group generated by $(1\ 2)$ and $c$ contains all adjacent transpositions, and it is $S_n$ by @prop:alt-transpositions-generate.
2. Number the corners of a square 1 to 4 in turn. Then $(1\ 2\ 3\ 4)$ is the quarter turn and $(1\ 3)$ is the reflection in the diagonal through 2 and 4. Both are symmetries of the square, so they generate a subgroup of $D_4$, of order at most 8. It is all of $D_4$, since $(1\ 2\ 3\ 4)$ has order 4 and $(1\ 3)$ is not one of its powers.
:::

::: solution exr:alt-cycle-powers
1. Label the points of $c$ by $\mathbb{Z}/k$, so that $c$ adds 1. Then $c^m$ adds $m$. The orbits of $\langle c^m \rangle$ are the cosets of the subgroup of $\mathbb{Z}/k$ generated by $m$, which is generated by $d$ and has $k/d$ elements. So there are $d$ orbits of size $k/d$, and by @thm:alt-cycle-decomposition $c^m$ is a cycle on each of them.
2. Exactly when $\gcd(k, m) = 1$.
3. If $k$ is odd, then $c^{k+1} = c$ and $k + 1$ is even, so $c = (c^{(k+1)/2})^2$. A transposition is not a square, since squares are even.
:::

::: solution exr:alt-compute
1. `TestRubik` gives $43\,252\,003\,274\,489\,856\,000$ and `TestRubikTwoFaces` gives $73\,483\,200$.
2. The test `TestEight` takes the blank from cell 15 (counted from 0) round the four blocks of the lower right 3 by 3 corner and finds the order $20\,160 = 8!/2$.
3. For each cycle type of $S_7$ in a case, build a $\sigma$ of that type with `perm.MustParse`, and compare `perm.Mul(perm.Mul(rho, sigma), perm.Mul(rho.Inv(), sigma.Inv()))` with the 3-cycle or 5-cycle of the proof. All four cases give the stated results.
:::

::: solution exr:alt-inverse-conjugate
1. $\sigma^{-1}$ has the same cycles as $\sigma$, run backwards, so it has the same cycle type, and @thm:alt-conjugacy applies.
2. Writing $(1\ 2\ 3\ 4\ 5)$ above $(5\ 4\ 3\ 2\ 1)$ gives $\sigma = (1\ 5)(2\ 4)$, which is even.
3. The square is $(1\ 3\ 5\ 2\ 4)$. Writing $(1\ 2\ 3\ 4\ 5)$ above it gives $\sigma_0 = (2\ 3\ 5\ 4)$, which is odd. As in @exr:alt-conjugators, every $\sigma$ that conjugates the 5-cycle $x$ to $x^2$ lies in $\sigma_0 C_{S_5}(x)$. The centralizer has $120/24 = 5$ elements, so it is $\langle x \rangle \subseteq A_5$, and all such $\sigma$ are odd. So $x$ and $x^2$ are not conjugate in $A_5$, as @prop:alt-class-split predicts.
:::

::: solution exr:alt-three-cycles-proof
Let $K$ be the subgroup generated by the cycles $(1\ 2\ k)$. For the three formulas, follow the points from right to left; for the third, use @eq:alt-relabel with $(1\ 2\ a)^{-1} = (1\ a\ 2)$, which sends 1 to $a$ and fixes $b$ and $c$. Now take any 3-cycle. If its support contains 1 and 2, it is $(1\ 2\ a)$ or $(1\ a\ 2) = (1\ 2\ a)^{-1}$. If it contains exactly one of 1 and 2, it is $(1\ a\ b)$ or $(2\ a\ b)$, given by the first two formulas. If it contains neither, the third formula applies. So $K$ contains every 3-cycle, and $K = A_n$ by @prop:alt-three-cycles-generate.
:::

::: solution exr:alt-commutator-sn
1. $[(a\ b), (a\ c)] = \bigl((a\ b)(a\ c)\bigr)^2 = (a\ c\ b)^2 = (a\ b\ c)$. So for $n \geq 3$, $S_n'$ contains every 3-cycle and so contains $A_n$. Every commutator is even, so $S_n' \subseteq A_n$. For $n = 2$ both are $\{e\}$.
2. $A_n'$ is normal in $A_n$, and it is not $\{e\}$ because $A_n$ is not abelian for $n \geq 4$: $(1\ 2\ 3)$ and $(1\ 2\ 4)$ do not commute. As $A_n$ is simple, $A_n' = A_n$.
3. $A_4 / V$ has order 3, so it is abelian and $A_4' \subseteq V$. $A_4'$ is normal in $A_4$ and is not $\{e\}$, so it is a union of classes of $A_4$ inside $V$ with more than one element. By @ex:alt-classes-a4 it is $V$.
:::

::: solution exr:alt-normal-s4
A normal subgroup is a union of classes that contains $e$, so its order is 1 plus a sum of some of $3, 8, 6, 6$. These sums are $1, 4, 7, 9, 10, 12, 13, 15, 16, 18, 21, 24$, and the divisors of 24 among them are $1, 4, 12, 24$. The order 4 arises only as $1 + 3$, which gives $V$, a subgroup. The order 12 arises only as $1 + 3 + 8$, which gives $A_4$. So the normal subgroups are $\{e\}$, $V$, $A_4$ and $S_4$.
:::

::: solution exr:alt-a4-no-six
1. A subgroup of order 6 has index 2, so it is normal, and it is a union of classes of $A_4$ that contains $e$. The sums $1 + 3 = 4$, $1 + 4 = 5$, $1 + 3 + 4 = 8$, $1 + 4 + 4 = 9$ and $1 + 3 + 4 + 4 = 12$ show that no union has 6 elements.
2. The two 3-cycles generate two different subgroups of order 3. So the group they generate has an order divisible by 3 and greater than 3 that divides 12. It is 6 or 12, and by part 1 it is 12.
:::

::: solution exr:alt-icosahedron-a5
1. A rotation takes edges to edges, so it takes edge axes to edge axes, and it keeps right angles. So it takes a triple of perpendicular edge axes to another such triple. Let $\rho$ be the turn by $2\pi/5$ about a vertex axis. A rotation other than a half turn maps no line to itself except its axis, so $\rho$ moves every edge axis, and its orbits on the 15 edge axes have size 5. If $\rho$ fixed a triple, it would permute its three axes with orbits of size 5, which is impossible. So $\rho$ fixes no triple. Since $\rho^5 = e$, it permutes the 5 triples in a 5-cycle.
2. The action is a homomorphism $\varphi : I \to S_5$. Its kernel is normal in $I$ and is not $I$, by part 1. As $I$ is simple, the kernel is $\{e\}$. The kernel of $\operatorname{sgn} \circ \varphi$ is normal of index at most 2, and $I$ has no normal subgroup of index 2, so it is $I$. So the image lies in $A_5$.
3. $\varphi$ is injective, and its image has 60 elements, so it is all of $A_5$.
:::

::: solution exr:alt-fifteen-story
1. Following one walk by another gives a walk from home to home, the reverse of a walk gives the inverse, and the empty walk gives $e$. So $H$ is a group. By @prop:alt-fifteen-puzzle its elements are even.
2. Let $T = B \setminus \{f\}$, and let $w$ be the walk from home to $f$. The blank never enters a cell of $T$, so the tiles there do not move, and $w$ fixes each cell of $T$ as a permutation of cells. Taking the blank round $B$ from $f$, in either direction, turns the three tiles in $T$, as in @fig:alt-fifteen-parity. Walking back along $w$ reversed gives $w^{-1}$. The result $w^{-1} c\, w$ equals $c$ by @eq:alt-relabel, since $w$ fixes the support of $c$. The two directions give the two 3-cycles of $T$.
3. Let $a \neq b$ be points of $Y$. There is a permutation of $Y$ that sends $y_1$ to $a$ and $y_2$ to $b$. If it is odd, follow it by a transposition of two other points of $Y$, which exist because $|Y| \geq 4$. The result $g$ is even, so it is a product of 3-cycles of $Y$ (@prop:alt-three-cycles-generate) and lies in $K$. It fixes $z$, so $g(y_1\ y_2\ z)g^{-1} = (a\ b\ z)$ is in $K$. These, with the 3-cycles of $Y$, are all the 3-cycles of $Y \cup \{z\}$.
4. The block $\{11, 12, 15, 16\}$ with $f = 16$ gives the 3-cycles of $\{11, 12, 15\}$. The block $\{10, 11, 14, 15\}$ with $f = 10$, reached by the path $16, 12, 8, 7, 6, 10$, gives the 3-cycles of $\{11, 14, 15\}$. By @exr:alt-a4-no-six these generate all even permutations of $Y = \{11, 12, 14, 15\}$. Now add the cells in the order $10, 13, 9, 8, 7, 6, 5, 4, 3, 2, 1$ with the triples
$$ \begin{aligned} &\{10, 14, 15\},\ \{10, 13, 14\},\ \{9, 13, 14\},\ \{8, 11, 12\},\ \{7, 10, 11\},\ \{6, 9, 10\}, \\ &\{5, 6, 10\},\ \{4, 7, 8\},\ \{3, 6, 7\},\ \{2, 6, 7\},\ \{1, 5, 6\} . \end{aligned} $$
Each triple is $B \setminus \{f\}$ for a block $B$ whose fourth cell $f$ is not a corner of the board, and the blank can reach $f$ round the triple. Each triple holds the new cell and two cells already in $Y$, so part 3 applies at each step. At the end $H$ contains every 3-cycle of the 15 cells, and $H = A_{15}$.
:::

::: solution exr:alt-gods-number
1. The first move has 18 choices. Each later move turns one of the 5 other faces in one of 3 ways, so it has 15 choices.
2. The positions within 16 moves number at most
$$ 1 + \sum_{j=1}^{16} 18 \cdot 15^{j-1} = 1 + \frac{18\,(15^{16} - 1)}{14} \approx 8.4 \cdot 10^{18} , $$
which is less than $|G| \approx 4.3 \cdot 10^{19}$. So some position is not within 16 moves.
3. Order the faces, and allow a turn of the opposite face after a turn of a face only if it comes later in the order. A program that counts by the last face finds $19\,973\,266\,111\,335\,481\,264 \approx 2.0 \cdot 10^{19}$ sequences of length at most 17, still less than $|G|$. Each position within 17 moves has a shortest sequence of this form, so some position needs at least 18 moves. The true value 20 needed the computation of Rokicki and his coauthors.
:::
