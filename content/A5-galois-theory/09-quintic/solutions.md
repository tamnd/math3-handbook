---
title: Solutions
---

## Check yourself

::: answer chk:quin-general
1. $t_1^2 + t_2^2 + t_3^2 = (t_1 + t_2 + t_3)^2 - 2(t_1t_2 + t_1t_3 + t_2t_3) = e_1^2 - 2e_2$.
2. A transposition changes the sign of $\delta$, and a 3-cycle keeps it, so the subgroup is $A_3$ when $K$ does not have characteristic 2. By the fundamental theorem, $E(\delta)$ is the fixed field of $A_3$, of degree $[S_3 : A_3] = 2$ over $E$.
3. The fundamental theorem starts from a Galois extension, and at the start we know neither that $F/E$ is Galois nor its group. Artin's theorem starts from a finite group of automorphisms, here $S_n$, and produces the Galois extension $F/F^{S_n}$ with that group.
:::

::: answer chk:quin-abel-ruffini
1. Yes. Its group $S_4$ is solvable, so it is solvable by radicals by Galois's criterion (@thm:kumm-criterion), and Ferrari's method (@thm:kumm-quartic) gives the formula.
2. The quintic $x^5 - 2$, with the group $F_{20}$ of order 20 (@prop:kumm-x5-minus-2).
3. The fixed field of $A_5$ is $E(\sqrt\Delta)$, where $\sqrt\Delta = \delta = \prod_{i < j}(t_i - t_j)$. It is radical over $E$ since $\delta^2 = \Delta$ lies in $E$.
:::

::: answer chk:quin-example
1. It is Eisenstein at 3: the prime 3 divides $-6$ and $3$, it does not divide the leading coefficient 1, and 9 does not divide 3.
2. The values are $-17$, $8$, $3$, $-2$ and $23$. The signs change on $(-2, -1)$, $(0, 1)$ and $(1, 2)$, so there are at least three real roots. The derivative $5x^4 - 6$ has two real zeros, so by Rolle's theorem there are at most three. So there are exactly three.
3. The order of a permutation is the least common multiple of its cycle lengths. The lengths add up to 5, and their least common multiple is 5 only when one of them is 5.
:::

::: answer chk:quin-prime-degree
1. Here $m = 1$, so $g = (x^2 + 2)\,x\,(x^2 - 4) = x^5 - 2x^3 - 8x$ and $f = x^5 - 2x^3 - 8x - 2$. It is Eisenstein at 2: the prime 2 divides $-2$, $-8$ and $-2$, and 4 does not divide 2.
2. The degree 4 is not prime. The group has an element of order 2 by Cauchy's theorem but need not have a 4-cycle, and a 4-cycle with a transposition can generate a group of order 8 (@exr:quin-s4-not-generated).
3. No. Complex conjugation fixes every root, so it gives the identity and no transposition. The group is then found by other means, as for the quintic of @fig:quin-cos11.
:::

::: answer chk:quin-solvable
1. The ten elements are the five translations $k \mapsto k + b$ and the five maps $k \mapsto -k + b$, for $b \in \mathbb{Z}/5$. The map $k \mapsto -k$ fixes 0 and swaps 1 with 4 and 2 with 3, so it is $(1\ 4)(2\ 3)$.
2. Every element of this $S_4$ fixes the point 5, so no element sends 5 to 1.
3. A transitive subgroup of order 10 is conjugate to $D_5$ by @thm:quin-transitive-s5, which is solvable, so the quintic is solvable by radicals. By @thm:quin-galois-prime, $L = \mathbb{Q}(\alpha, \beta)$ for any two roots.
:::

::: answer chk:quin-beyond
1. The minimal polynomial is $f(x - 1) = x^5 - 5x^4 + 10x^3 - 10x^2 + x + 5$. By @prop:quin-bring with $g = x + 1$, it has the same splitting field as $x^5 - 4x + 2$, so its group is $S_5$ (@thm:quin-example).
2. Take $\lambda = 2$, so that $\lambda^4 = 16$. Then $32z^5 + 32z + 32 = 0$, that is, $z^5 + z + 1$.
3. The identity gives 1. The 6 axes through opposite vertices carry 4 rotations each, 24 in all. The 10 axes through opposite faces carry 2 each, 20 in all. The 15 axes through opposite edges carry 1 each, 15 in all.
:::

## Exercises

::: solution exr:quin-x5-6x-3-roots
Let $f = x^5 - 6x + 3$. Then $f(-2) = -17$, $f(-1) = 8$, $f(0) = 3$, $f(1) = -2$ and $f(2) = 23$. So there is a root in each of $(-2, -1)$, $(0, 1)$ and $(1, 2)$. The derivative $5x^4 - 6$ has only the two real zeros $\pm(6/5)^{1/4}$, so by Rolle's theorem $f$ has at most three real roots. The roots are near $-1.6709$, $0.5055$ and $1.4016$.
:::

::: solution exr:quin-x5-5x-12-irreducible
Yes. Eisenstein's criterion at a prime $q$ needs $q \mid 5$ and $q \mid 12$, and no prime does both. A shift changes the coefficients but not irreducibility, since $h(x) \mapsto h(x - 2)$ is a ring automorphism of $\mathbb{Q}[x]$. Here
$$ f(x - 2) = x^5 - 10x^4 + 40x^3 - 80x^2 + 75x - 10 . $$
The prime 5 divides $-10$, $40$, $-80$, $75$ and $-10$, and 25 does not divide 10. So $f(x - 2)$ is irreducible by Eisenstein, and so is $f$.
:::

::: solution exr:quin-which-transpositions
1. All ten, by @prop:quin-cycle-transposition, since 5 is prime. The package confirms this: `GroupOrder(5, "(1 2 3 4 5)", tau)` is 120 for each $\tau$.
2. Take the pairs $\{1, 4\}$, $\{2, 5\}$ and $\{3, 6\}$. The 6-cycle maps them to $\{2, 5\}$, $\{3, 6\}$ and $\{4, 1\}$, and $(1\ 4)$ maps each pair to itself. So every element of the group maps the three pairs to the three pairs. The transposition $(1\ 2)$ maps $\{1, 4\}$ to $\{2, 4\}$, which is not one of them, so the group is not $S_6$. Its order is 24.
:::

::: solution exr:quin-conjugation-type
The nonreal roots come in conjugate pairs, since $f(\bar z) = \overline{f(z)}$. So $5 - r$ is even and $r$ is 1, 3 or 5. Conjugation fixes the real roots and swaps each pair. For $r = 5$ it is the identity, for $r = 3$ a transposition, and for $r = 1$ a product of two disjoint transpositions.
:::

::: solution exr:quin-x5-6x-3-group
The polynomial is Eisenstein at 3, so it is irreducible. It has exactly three real roots (@exr:quin-x5-6x-3-roots), so exactly two nonreal roots. By @thm:quin-prime-two-nonreal with $p = 5$, its group is $S_5$. The splitting field has degree $\lvert S_5\rvert = 120$.
:::

::: solution exr:quin-s4-not-generated
1. Draw the square with vertices $1, 2, 3, 4$ in order. The 4-cycle $(1\ 2\ 3\ 4)$ is a rotation by a quarter turn. The transposition $(1\ 3)$ is the reflection in the diagonal through 2 and 4. Both map edges of the square to edges, so the group lies in the symmetry group of the square, of order 8. It contains the rotation of order 4 and a reflection outside the rotations, so it has order 8.
2. Conjugating $(1\ 2)$ by powers of $(1\ 2\ 3\ 4)$ gives $(2\ 3)$ and $(3\ 4)$. The adjacent transpositions generate $S_4$ (@prop:alt-transpositions-generate).
3. The power of $\sigma = (1\ 2\ 3\ 4)$ that sends 1 to 3 is $\sigma^2 = (1\ 3)(2\ 4)$. It is not a 4-cycle, since 2 divides 4, so the relabeling step fails.
:::

::: solution exr:quin-x5-x-1
1. The derivative $5x^4 - 1$ vanishes at $\pm a$ with $a = 5^{-1/4} \approx 0.6687$. So $f$ increases on $(-\infty, -a)$, decreases on $(-a, a)$ and increases on $(a, \infty)$. The local maximum $f(-a) = a - a^5 - 1 = \tfrac45 a - 1 \approx -0.465$ is negative. So $f$ is negative on $(-\infty, a]$ and has exactly one real root, in $(1, 2)$ since $f(1) = -1$ and $f(2) = 29$.
2. With one real root there are two conjugate pairs, so complex conjugation is a product of two transpositions (@exr:quin-conjugation-type). The proof of @thm:quin-example needs a transposition, and none appears.
3. Modulo 2, $(x^2 + x + 1)(x^3 + x^2 + 1) = x^5 + 2x^4 + 2x^3 + 2x^2 + x + 1 = x^5 + x + 1$, which is $f$ since $-1 = 1$. Let $\pi$ be an element of type $(2, 3)$, a transposition times a disjoint 3-cycle. Then $\pi^3$ is the transposition. The group is transitive of degree 5, so it has a 5-cycle, as in the proof of @thm:quin-example. By @prop:quin-cycle-transposition it is $S_5$. Irreducibility holds because $f$ is irreducible modulo 5. Let $\beta$ be a root of $x^5 - x - 1$ over $\mathbb{F}_5$. The Frobenius map sends $\beta$ to $\beta^5 = \beta + 1$, so its powers move $\beta$ through $\beta, \beta + 1, \dots, \beta + 4$. These are five different conjugates, so $\beta$ has degree 5 over $\mathbb{F}_5$. A factorization of $f$ over $\mathbb{Z}$ into monic factors would reduce to one modulo 5.
:::

::: solution exr:quin-x5-2-two-roots
The field $\mathbb{Q}(\alpha, \alpha\zeta)$ contains $\zeta = (\alpha\zeta)/\alpha$, so it contains $\mathbb{Q}(\alpha, \zeta)$, which contains all five roots $\alpha\zeta^k$. It lies in the splitting field, so it equals it. Its degree is 20 (@prop:kumm-x5-minus-2). An automorphism that fixes $\alpha$ and $\alpha\zeta$ fixes $\zeta$, so it fixes every root and is the identity. This is statement 2 of @thm:quin-galois-prime for the solvable group $F_{20}$.
:::

::: solution exr:quin-cos11
Write $d_k = \zeta^k + \zeta^{-k}$. The binomial theorem gives
$$ c^2 = d_2 + 2, \quad c^3 = d_3 + 3d_1, \quad c^4 = d_4 + 4d_2 + 6, \quad c^5 = d_5 + 5d_3 + 10d_1 . $$
So $c^5 + c^4 - 4c^3 - 3c^2 + 3c + 1 = d_5 + d_4 + d_3 + d_2 + d_1 + 1$. This is $1 + \zeta + \dots + \zeta^{10} = 0$. For irreducibility, $\zeta$ is a root of $x^2 - cx + 1$ over $\mathbb{Q}(c)$, so $[\mathbb{Q}(\zeta) : \mathbb{Q}(c)] \le 2$ and $[\mathbb{Q}(c) : \mathbb{Q}] \ge 5$. The minimal polynomial of $c$ divides the quintic and has degree at least 5, so it is the quintic.
:::

::: solution exr:quin-septic
Since $\lvert g\rvert \ge 135 > 2$ at the six points $\pm 1, \pm 3, \pm 5$, the polynomial $f = g - 2$ has the sign of $g$ there. The signs at $-5, -3, -1, 1, 3, 5$ are $-, +, -, +, -, +$, with five changes. So $f$ has a root in each of five intervals. The coefficients $-18$, $24$, $128$ and $-2$ are even, and 4 does not divide 2, so $f$ is Eisenstein at 2 and irreducible. With exactly five real roots it has two nonreal roots, and by @thm:quin-prime-two-nonreal with $p = 7$ its group is $S_7$, of order 5040.
:::

::: solution exr:quin-compute-search
1. `RealRoots` gives 3 for $x^5 - 4x + 2$, 1 for $x^5 - x - 1$ and 5 for the septic, as the test `TestRealRoots` checks.
2. `Search(20)` returns 96 trinomials, among them $x^5 - 4x + 2$ with the prime 2 and $x^5 - 6x + 3$ with the prime 3. Each is irreducible by Eisenstein, of prime degree 5, with exactly two nonreal roots. So @thm:quin-prime-two-nonreal gives the group $S_5$.
3. Counting with `RealRoots` and no other test gives 422 trinomials with three distinct real roots. Not all are irreducible. With $b = 0$, the polynomial $x(x^4 + a)$ has the three real roots $0, \pm\lvert a\rvert^{1/4}$ for $a < 0$. And $x^5 - 20x - 19$ has the root $-1$. A computer algebra system finds 348 irreducible ones among the 422.
:::

::: solution exr:quin-lean-s5
The lemma needs $5 \le \#(\mathrm{Fin}\ n)$ as cardinals, and `simpa` turns it into $5 \le n$.

```lean
example (n : ℕ) (hn : 5 ≤ n) : ¬ Group.IsSolvable (Equiv.Perm (Fin n)) := by
  apply Equiv.Perm.not_isSolvable
  simpa using hn
```

For $n = 5$ Mathlib also has the special case `Equiv.Perm.not_isSolvable_fin_5`.
:::

::: solution exr:quin-transitive-transposition
The relation is reflexive and symmetric. If $(i\ j)$ and $(j\ k)$ lie in $G$ with $i \neq k$, then $(j\ k)(i\ j)(j\ k) = (i\ k)$ lies in $G$, so it is transitive. For $\sigma \in G$, $\sigma(i\ j)\sigma^{-1} = (\sigma(i)\ \sigma(j))$, so $\sigma$ maps each class onto a class. Since $G$ is transitive on points, it is transitive on classes, so all classes have the same size $s$, and $s$ divides $p$. The transposition in $G$ gives a class with two points, so $s = p$. Thus one class holds all points, every transposition lies in $G$, and $G = S_p$.
:::

::: solution exr:quin-cycle-gcd
Let $d = b - a$, and read the points modulo $n$. Conjugation by $\sigma^j$ maps $(a\ b)$ to $(a + j\ \ b + j)$, so the group $H$ contains every $(i\ \ i + d)$.

If $\gcd(d, n) = 1$, then $\sigma^d$ is an $n$-cycle, $i \mapsto i + d$. Its adjacent transpositions $(i\ \ i + d)$ lie in $H$, so after relabeling along $\sigma^d$ they generate $S_n$ (@prop:alt-transpositions-generate).

If $e = \gcd(d, n) > 1$, split the points into the $e$ classes modulo $e$. Since $e \le d < n$, there are at least two classes, each with at least two points. The cycle $\sigma$ maps the class of $i$ to the class of $i + 1$, and $(a\ b)$ keeps each class, since $a \equiv b \pmod e$. So $H$ maps classes to classes. The transposition $(1\ 2)$ does not: it maps the class of 1 to a set that contains 2 and another point of the class of 1. So $H \neq S_n$.
:::

::: solution exr:quin-solvable-prime
1. The derived subgroup $N'$ is characteristic in $N$, so it is normal in $G$. Since $N$ is solvable and not trivial, $N' \neq N$, and minimality gives $N' = \{e\}$. So $N$ is abelian. Let $q$ be a prime dividing $\lvert N\rvert$. The elements $x$ with $x^q = e$ form a characteristic subgroup of $N$, not trivial by Cauchy's theorem. By minimality it is $N$.
2. For $g \in G$, $g$ maps the $N$-orbit of $i$ onto the $N$-orbit of $g(i)$, because $gNg^{-1} = N$. Since $G$ is transitive, all $N$-orbits have the same size, which divides $p$. It is not 1, since $N \ne \{e\}$ moves some point. So $N$ is transitive, $p$ divides $\lvert N\rvert$ and $q = p$. In an abelian transitive group, the stabilizer of $i$ also fixes $n(i)$ for each $n \in N$, so it fixes every point and is trivial. Then $\lvert N\rvert = p$ by the orbit-stabilizer theorem.
3. Number the points by $\mathbb{Z}/p$ so that a generator $\sigma$ of $N$ is $k \mapsto k + 1$. For $\pi \in G$, $\pi\sigma\pi^{-1} = \sigma^a$ for some $a \neq 0$, that is $\pi(k + 1) = \pi(k) + a$. With $b = \pi(0)$ this gives $\pi(k) = ak + b$. As in the proof of @thm:quin-galois-prime, such a map with two fixed points is the identity.
:::

::: solution exr:quin-general-discriminant
Each $\sigma$ permutes the unordered pairs $\{i, j\}$, so $\sigma(\delta) = \varepsilon(\sigma)\delta$ with $\varepsilon(\sigma) = \pm 1$, and $\varepsilon$ is a homomorphism. For $(1\ 2)$, the factor $t_1 - t_2$ changes sign. For $k > 2$ the factors $t_1 - t_k$ and $t_2 - t_k$ trade places. So $\varepsilon((1\ 2)) = -1$. All transpositions are conjugate, so $\varepsilon$ is $-1$ on each, and $\varepsilon = \operatorname{sgn}$.

So $A_n$ fixes $\delta$, and an odd permutation does not, since $\delta \neq -\delta$ in characteristic 0. The fixed field of $A_n$ has degree $[S_n : A_n] = 2$ over $E$ by the fundamental theorem. It contains $E(\delta)$, which is not $E$ since $\delta \notin F^{S_n} = E$. So the two are equal. Finally $\delta^2$ is fixed by $S_n$, so it lies in $E$.
:::

::: solution exr:quin-abel1826b
1. Since $\sigma$ fixes $u \in E$, $\sigma(r)^p = u = r^p$, so $\sigma(r) = \zeta^{k(\sigma)}r$ for a primitive $p$-th root of unity $\zeta \in K$. Since $\sigma$ fixes $\zeta$, $\sigma\tau(r) = \zeta^{k(\tau)}\zeta^{k(\sigma)}r$, so $k$ is a homomorphism to $\mathbb{Z}/p$. It is not trivial, since $r \notin E = F^{S_5}$, so it is onto.
2. The kernel is a normal subgroup of $S_5$ of index $p$. The normal subgroups of $S_5$ are $\{e\}$, $A_5$ and $S_5$ (@cor:alt-normal-sn), so the kernel is $A_5$ and $p = 2$. Then $\sigma(r) = \operatorname{sgn}(\sigma)r$, so $r/\delta$ is fixed by $S_5$ and lies in $E$.
3. Over $E(\delta)$ the same argument gives a homomorphism from $A_5$ onto $\mathbb{Z}/q$, whose kernel would be a normal subgroup of $A_5$ of index $q$. Since $A_5$ is simple, there is none. So every later radical lies in $E(\delta)$, and the tower never leaves $E(\delta)$. But $t_1 \notin E(\delta)$, since the fixed group of $E(\delta)$ is $A_5$, which moves $t_1$.
:::

::: solution exr:quin-ruffini1799
1. The roots satisfy $t_1 + t_2 = -b$ and $t_1t_2 = c$. So $(t_1 - t_2)^2 = (t_1 + t_2)^2 - 4t_1t_2 = b^2 - 4c$, and $\sqrt{b^2 - 4c} = \pm(t_1 - t_2)$.
2. Take $\mathbb{Q} \subseteq \mathbb{Q}(i) \subseteq \mathbb{Q}(i, \sqrt[3]{2})$, with exponents 2 and 3. The splitting field $\mathbb{Q}(\sqrt[3]{2}, \omega)$ has group $S_3$, with one subgroup of index 2, so its only quadratic subfield is $\mathbb{Q}(\sqrt{-3})$. It does not contain $i$. So the radical $i$ of this tower is not a rational function of the roots.
3. Galois does not need the radicals to lie in the splitting field $L$. By @prop:kumm-radical-galois-closure the tower lies in a radical extension $M$ that is Galois over $K$, with solvable group. Restriction maps $\operatorname{Gal}(M/K)$ onto $\operatorname{Gal}(L/K)$, and a quotient of a solvable group is solvable.
:::
