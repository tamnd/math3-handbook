---
title: Solutions
---

## Check yourself

::: answer chk:injf-injective
1. Put $\mathbb{Z}/3$ inside $\mathbb{Z}/9$ by $1 \mapsto 3$. A complement $C$ would have order $3$ and meet $\{0, 3, 6\}$ in $0$. But $\{0, 3, 6\}$ is the only subgroup of order $3$ of the cyclic group $\mathbb{Z}/9$. So the injection does not split.
2. An extension $g$ has $3g(1) = g(3) = 1$, so $g(1) = 1/3$. There is exactly one extension, $g(x) = x/3$.
3. The identity of $E$ extends to $r: B \to E$ with $r(e) = e$ for $e \in E$. Then $fr$ is a homomorphism $B \to M$ that extends $f$.
:::

::: answer chk:injf-baer
1. The ideals of $R = \mathbb{Z}/9$ are $0$, $3R = \{0, 3, 6\}$ and $R$. For $I = 3R$ and a linear map $f: I \to R$, let $c = f(3)$. Then $3c = f(9) = 0$, so $c = 3d$ for some $d$, and $g(x) = dx$ extends $f$. For $I = 0$ and $I = R$ there is nothing to prove.
2. $\mathbb{Z} \oplus \mathbb{Q}$ is not divisible, since $2y = (1, 0)$ has no solution. $\mathbb{Q}/\mathbb{Z} \oplus \mathbb{Q}$ is divisible, so it is injective. In $\mathbb{Z}[1/2]$, $3y = 1$ has no solution. So only the second is injective.
3. $n = 2$ and $d = 1$: the multiples of $2$ in $\mathbb{Z}/6$ are $0$, $2$ and $4$.
:::

::: answer chk:injf-divisible
1. $H_2 = \{0, 1/9, 2/9, \dots, 8/9\}$. The solutions of $3y = 1/3$ are $1/9$, $4/9$ and $7/9$.
2. $1/12 = 3/4 + 1/3$ in $\mathbb{Q}/\mathbb{Z}$, since $3/4 + 1/3 = 13/12$.
3. Let $\varphi(a, b) = b/6$. It is well defined, since $6 \cdot 1/6 = 0$ in $\mathbb{Q}/\mathbb{Z}$, and $\varphi(0, 3) = 1/2$.
:::

::: answer chk:injf-flat
1. Multiplication by $3$ on $\mathbb{Z}$ is injective. Tensored with $\mathbb{Z} \oplus \mathbb{Z}/3$ it is multiplication by $3$ on $\mathbb{Z} \oplus \mathbb{Z}/3$, which sends $(0, 1)$ to $0$.
2. $\mathbb{Z}[1/2]$ and $\mathbb{Z}^3 \oplus \mathbb{Q}$ are torsion-free, so they are flat by @thm:injf-flat-torsion-free. $\mathbb{Q}/\mathbb{Z}$ has torsion, so it is not flat.
3. By @prop:tnsm-unit, $\mathbb{Z}/4 \otimes \mathbb{Z}/2 \cong \mathbb{Z}/2$, and $\mathbb{Z}/2 \otimes \mathbb{Z}/2 \cong \mathbb{Z}/2$ is not $0$. The map sends $1 \otimes 1$ to $2 \otimes 1 = 1 \otimes 2 = 0$. So it is $0$ on a nonzero group, and $\mathbb{Z}/2$ is not a flat $\mathbb{Z}/4$-module.
:::

::: answer chk:injf-localization
1. The number $2$ is not in $3\mathbb{Z}$ and kills $9$. No number prime to $3$ kills another nonzero element. So $\ker \lambda = \{0, 9\}$, and $(\mathbb{Z}/18)_{(3)} \cong \mathbb{Z}/9$, as @eq:injf-zp-zn gives.
2. At $2$ it is $\mathbb{Z}/2 \oplus \mathbb{Z}/4$, and at $3$ it is $\mathbb{Z}/9$.
3. By @thm:injf-localization-tensor the group is $S^{-1}(\mathbb{Z}/6)$. The number $2$ kills $\{0, 3\}$, so this is the kernel of $\lambda$. Each power of $2$ is a unit modulo $3$, so $\lambda$ is onto as in @ex:injf-z12, and the group is $\mathbb{Z}/6 / \{0, 3\} \cong \mathbb{Z}/3$.
:::

::: answer chk:injf-local
1. $f_{(2)}$ is multiplication by $2$ on $\mathbb{Z}/4$, which kills $2$. $f_{(3)}$ is multiplication by $2$ on $\mathbb{Z}/3$, which is bijective. At other primes both sides are $0$. So $p = 2$ is the only prime.
2. The number $p \neq q$ lies in $S = \mathbb{Z} \setminus q\mathbb{Z}$ and kills $\mathbb{Z}/p$. So $M_{(q)} \cong (\mathbb{Z}/q)_{(q)} \cong \mathbb{Z}/q$.
3. At $p = 2$ and $p = 3$, the number $6$ is not a unit of $\mathbb{Z}_{(p)}$, so $1$ is not in the image. At other primes $6$ is a unit, and $f_{(p)}$ is onto. By @thm:injf-local-global, $f$ is not onto.
:::

## Exercises

::: solution exr:injf-q-mod-z
1. $y = a/(nb)$.
2. The solutions differ from $1/30$ by the solutions of $10y = 0$, which are $i/10$. So they are $(1 + 3i)/30$ for $i = 0, \dots, 9$: $1/30$, $2/15$, $7/30$, $1/3$, $13/30$, $8/15$, $19/30$, $11/15$, $5/6$ and $14/15$.
3. Only $1/3$ has order a power of $3$. In @alg:injf-prufer, $p = 3$, $k = 1$, $j = 0$ and $m = 10$, with $m' = 1$, so $y_0 = 1/3$ is the only solution.
:::

::: solution exr:injf-z-not-divisible
1. An extension $g$ would give $2g(1) = g(2) = 1$, but $2g(1) = 0$ in $\mathbb{Z}/2$.
2. Take $x = (1, 0)$. For $y = (a, q)$, $ny = (na, nq) = (0, nq)$, and this is not $x$, since $1 \neq 0$ in $\mathbb{Z}/n$.
3. $n = 3$ and $x = 1$. If $y = a/2^k$, then $3a = 2^k$, which is not possible.
:::

::: solution exr:injf-zp-tensor
1. $\mathbb{Z}/p^k$ by @eq:injf-zp-zn, and $0$, since $q^k$ is a unit of $\mathbb{Z}_{(p)}$ that kills $\mathbb{Z}/q^k$.
2. By @prop:tnsm-direct-sums and @eq:injf-zp-zn it is $\mathbb{Z}/3 \oplus \mathbb{Z}_{(3)}$.
3. The number $4$ kills $\{0, 3, 6, 9\}$, and no element $(x, n)$ with $n \neq 0$ is killed by a nonzero integer. The kernel is $\{(x, 0) : x \in \{0, 3, 6, 9\}\}$.
:::

::: solution exr:injf-quotient-divisible
1. Let $\pi: D \to D/H$ and $\pi(x)$ be given. Choose $y$ with $ny = x$; then $n\pi(y) = \pi(x)$. In a sum or a product, divide in each coordinate.
2. $\mathbb{R}$ is divisible, so its quotient $\mathbb{R}/\mathbb{Z}$ is. In $\mathbb{C}^\times$, write $z = re^{i\theta}$. Then $w = r^{1/n} e^{i\theta/n}$ has $w^n = z$.
3. $\mathbb{Z} \subseteq \mathbb{Q}$.
:::

::: solution exr:injf-prufer-index
1. Let $H$ have index $n$. Then $nx \in H$ for each $x$, so $n\mathbb{Z}(p^\infty) \subseteq H$. But $n\mathbb{Z}(p^\infty) = \mathbb{Z}(p^\infty)$, since the group is divisible.
2. The map $x \mapsto p^k x$ is onto, since the group is divisible. Its kernel is the set of $x$ of order dividing $p^k$, which is $H_k$.
3. The proof of part 1 applies to each divisible group, so to $\mathbb{Q}$. The subgroup $\mathbb{Z}$ has infinite index, since $\mathbb{Q}/\mathbb{Z}$ is infinite.
:::

::: solution exr:injf-z6
1. $(\mathbb{Z}/6)_{(2)} \cong \mathbb{Z}/2$ with kernel $\{0, 2, 4\}$, killed by $3$. $(\mathbb{Z}/6)_{(3)} \cong \mathbb{Z}/3$ with kernel $\{0, 3\}$, killed by $2$. $(\mathbb{Z}/6)_{(5)} = 0$, since $6$ is in $S$, and the kernel is $\mathbb{Z}/6$.
2. The number $3$ kills $\{0, 2, 4\}$, and each power of $3$ is a unit modulo $2$. As in @ex:injf-z12, $S^{-1}(\mathbb{Z}/6) \cong \mathbb{Z}/2$, with kernel $\{0, 2, 4\}$.
3. Each $m/s$ equals $6m/(6s) = 0$. By @prop:tnsm-direct-sums, $S^{-1}(\mathbb{Z}/6 \oplus \mathbb{Z}) \cong S^{-1}\mathbb{Z} = \mathbb{Z}[1/6]$, the fractions $a/6^k$.
:::

::: solution exr:injf-products
1. Let $i: A \to B$ be injective and $f: A \to \prod_k E_k$. Each coordinate $f_k = \pi_k f$ extends to $g_k: B \to E_k$. The map $g = (g_k)$ has $gi = f$.
2. Let $E = E' \oplus E''$, with inclusion $\iota$ and projection $\pi$ for $E'$. For $f: A \to E'$, extend $\iota f$ to $g: B \to E$. Then $\pi g$ extends $f$.
3. $(\mathbb{Q}/\mathbb{Z})^{\mathbb{N}}$ is a product of injective modules. If $\mathbb{Q} \oplus \mathbb{Z}$ were injective, its summand $\mathbb{Z}$ would be injective by part 2.
:::

::: solution exr:injf-z6-ring
1. The ideals are $0$, $2R = \{0, 2, 4\}$, $3R = \{0, 3\}$ and $R$. Then $R = 2R \oplus 3R$, since $1 = 4 + 3$, and $R = 0 \oplus R$.
2. Let $M$ be an $R$-module, $I$ an ideal with $R = I \oplus J$, and $f: I \to M$ linear. Put $g(i + j) = f(i)$. Then $g$ is linear and extends $f$. So the condition of @thm:injf-baer holds for $M$.
3. Yes by part 2. No, since $\mathbb{Z}/2$ is not divisible.
:::

::: solution exr:injf-local-groups
1. In $\mathbb{Q}$, no $s \neq 0$ kills a nonzero element, so $\lambda$ is injective. Also $x/s = (x/s)/1$, so $\lambda$ is onto. In $\mathbb{Z}(q^\infty)$, each element is killed by a power of $q$, which lies in $S$. So the localization is $0$.
2. By @thm:injf-localization-tensor and @prop:tnsm-direct-sums, localization keeps direct sums. With part 3 of @prop:injf-prufer and part 1, $(\mathbb{Q}/\mathbb{Z})_{(p)} \cong \mathbb{Z}(p^\infty)_{(p)}$. On $\mathbb{Z}(p^\infty)$, each $s$ prime to $p$ kills no nonzero element. By @alg:injf-prufer with $j = 0$, $sy = x$ has a solution $y$, so $x/s = y/1$. So $\lambda$ is bijective.
3. The exact sequence $0 \to \mathbb{Z} \to \mathbb{Q} \to \mathbb{Q}/\mathbb{Z} \to 0$ stays exact at each place after localization. With part 1 this gives the exact sequence $0 \to \mathbb{Z}_{(p)} \to \mathbb{Q} \to (\mathbb{Q}/\mathbb{Z})_{(p)} \to 0$, and part 2 ends the proof.
:::

::: solution exr:injf-zp-not-projective
1. Let $f: \mathbb{Z}_{(p)} \to \mathbb{Z}$ and $a = f(1)$. For each $n$ prime to $p$, $n f(1/n) = a$, so each such $n$ divides $a$, and $a = 0$. Then $s f(r/s) = f(r) = ra = 0$, so $f(r/s) = 0$. For $\mathbb{Z}[1/2]$, use $n = 2^k$ for all $k$ in the same way.
2. It is flat by part 2 of @prop:injf-localization-exact. Suppose that it is projective. By @thm:proj-equivalent it is a direct summand of a free group, and some coordinate function of that free group is nonzero on it. This gives a nonzero map to $\mathbb{Z}$, against part 1. The same proof works for $\mathbb{Z}[1/2]$.
3. $py = 1$ has no solution: $y = a/s$ with $p \nmid s$ would give $pa = s$. So $\mathbb{Z}_{(p)}$ is not divisible, and part 1 of @thm:injf-pid-divisible ends the proof.
:::

::: solution exr:injf-compute
1. $360 = 2^3 \cdot 3^2 \cdot 5$, so the localizations are $\mathbb{Z}/8$, $\mathbb{Z}/9$ and $\mathbb{Z}/5$, and $8 \cdot 9 \cdot 5 = 360$.
2. The invariant factors are $12 \mid 360 \mid 2520$. At $2$: $\mathbb{Z}/4 \oplus \mathbb{Z}/8 \oplus \mathbb{Z}/8$. At $3$: $\mathbb{Z}/3 \oplus \mathbb{Z}/9 \oplus \mathbb{Z}/9$. At $5$: $\mathbb{Z}/5 \oplus \mathbb{Z}/5$. At $7$: $\mathbb{Z}/7$. The orders are $256$, $243$, $25$ and $7$, with product $10886400 = 12 \cdot 360 \cdot 2520$. `TestLocalize` checks this.
3. For $12y = 1/8$: $j = 2$, $m = 3$ and $m' = 11$ modulo $32$, so $y_0 = 11/32$. The solutions are $3/32$, $11/32$, $19/32$ and $27/32$. For $12y = 1/9$: $j = 1$, $m = 4$ and $m' = 7$ modulo $27$. The solutions are $7/27$, $16/27$ and $25/27$. `TestDivide` checks both.
:::

::: solution exr:injf-lean
Take $r = q/n$. After `nsmul_eq_mul` the goal is `n * (q / n) = q`, and `field_simp` closes it once it knows that `(n : ℚ) ≠ 0`.

```lean
example : ∀ (q : ℚ) (n : ℕ), n ≠ 0 → ∃ r : ℚ, n • r = q := by
  intro q n hn
  have h : (n : ℚ) ≠ 0 := Nat.cast_ne_zero.mpr hn
  refine ⟨q / n, ?_⟩
  rw [nsmul_eq_mul]
  field_simp
```
:::

::: solution exr:injf-reduced
1. Let $x = x_1 + \dots + x_r$ with $x_i$ in a divisible subgroup $D_i$, and let $n \geq 1$. Choose $y_i \in D_i$ with $ny_i = x_i$. Then $y = y_1 + \dots + y_r$ lies in $dA$ and $ny = x$.
2. $dA$ is injective by @thm:injf-pid-divisible, so the inclusion $dA \to A$ splits by @prop:injf-injective-forms, and $A = dA \oplus C$. A divisible subgroup of $C$ lies in $dA \cap C = 0$.
3. For $\mathbb{Q} \oplus \mathbb{Z}/4$: a divisible subgroup $D$ projects to a finite divisible subgroup of $\mathbb{Z}/4$, which is $0$ (@exr:injf-z-not-divisible). So $D \subseteq \mathbb{Q}$, $dA = \mathbb{Q}$ and $C = \mathbb{Z}/4$. In the same way $dA = \mathbb{Z}(2^\infty)$ and $C = \mathbb{Z}$ in the second case, since $\mathbb{Z}$ has no divisible subgroup other than $0$.
:::

::: solution exr:injf-hom-local
1. If $f/s = f'/s'$, then $u(s'f - sf') = 0$ for some $u \in S$. Then $u(s'f(m) - sf'(m)) = 0$, so $f(m)/(st) = f'(m)/(s't)$. If $m/t = m'/t'$ with $v(t'm - tm') = 0$, apply $f$ to get $f(m)/(st) = f(m')/(st')$. The map is linear in the same way.
2. Both sides are additive in $M$, and $\theta$ respects finite sums, so it is enough to take $M = R$. Then $\operatorname{Hom}_R(R, N) \cong N$ by $f \mapsto f(1)$, and $\operatorname{Hom}_{S^{-1}R}(S^{-1}R, S^{-1}N) \cong S^{-1}N$ in the same way. Under these, $\theta$ is the identity of $S^{-1}N$.
3. $\operatorname{Hom}(\mathbb{Q}, \mathbb{Z}) = 0$, so the left side is $0$. For $S = \mathbb{Z} \setminus \{0\}$, $S^{-1}\mathbb{Q} = \mathbb{Q}$, since each $s$ is already a unit of $\mathbb{Q}$. So the right side is $\operatorname{Hom}_{\mathbb{Q}}(\mathbb{Q}, \mathbb{Q}) \cong \mathbb{Q}$.
:::

::: solution exr:injf-flat-local
1. Let $N$ be torsion-free and $a \cdot x/s = 0$ with $a \neq 0$. Then $uax = 0$ for some $u \in S$, and $ua \neq 0$, so $x = 0$. Conversely, let $T$ be the torsion subgroup of $N$. By @prop:injf-localization-exact, $T_{(p)}$ is a subgroup of $N_{(p)}$. Each $t/s$ is killed by the order of $t$, so $T_{(p)}$ is torsion and so $0$. By @thm:injf-local-global, $T = 0$.
2. Over $\mathbb{Z}$, flat means torsion-free (@thm:injf-flat-torsion-free), and part 1 applies.
3. $(\mathbb{Q}/\mathbb{Z})_{(p)} \cong \mathbb{Z}(p^\infty)$ is torsion at each prime $p$. For $N = \mathbb{Z}/2$, $N_{(p)} = 0$ for $p \neq 2$, and $N_{(2)} \cong \mathbb{Z}/2$ is not flat.
:::

::: solution exr:injf-eckmannschopf1953
1. A nonzero subgroup of $\mathbb{Q}$ contains some $a/b \neq 0$, and then $a = b \cdot a/b$ is a nonzero integer in it. A nonzero subgroup of $\mathbb{Z}(p^\infty)$ contains $H_1$ by part 2 of @prop:injf-prufer, and $H_1 \subseteq H_n$, the image of $\mathbb{Z}/p^n$.
2. $\mathbb{Z}/6 \cong \mathbb{Z}/2 \oplus \mathbb{Z}/3$ lies in $\mathbb{Z}(2^\infty) \oplus \mathbb{Z}(3^\infty)$, which is divisible. A nonzero subgroup contains an element of order $2$ or $3$, and the only such elements are those of $H_1 \oplus H_1 \cong \mathbb{Z}/6$. The subgroup $\mathbb{Z}(5^\infty)$ of $\mathbb{Q}/\mathbb{Z}$ meets the image of $\mathbb{Z}/6$ in $0$.
3. The union of a chain of submodules in which $M$ is essential is again one, so Zorn's lemma gives $K$. Choose $L \subseteq E$ maximal with $L \cap K = 0$, again by Zorn's lemma. Then $K \to E/L$ is injective, and its image is essential, by the choice of $L$. Since $E$ is injective, the inclusion $K \to E$ extends to $h: E/L \to E$. The kernel of $h$ meets the image of $K$ in $0$, so $h$ is injective. The image $h(E/L)$ contains $K$, and $M$ is essential in it. By the choice of $K$, $h(E/L) = K$. So $E \to E/L \to K$ is the identity on $K$, and $K$ is a direct summand of $E$. By @exr:injf-products, $K$ is injective.
:::

::: solution exr:injf-baer1940
1. If $x \in T$ and $ny = x$, then $y$ has finite order, so $T$ is divisible. By @thm:injf-pid-divisible and @prop:injf-injective-forms, $D = T \oplus V$. The group $V \cong D/T$ is divisible and torsion-free, so $ny = x$ has exactly one solution in $V$. This makes $V$ a vector space over $\mathbb{Q}$.
2. The proof of part 3 of @prop:injf-prufer gives $T = \bigoplus_p T_p$ for each torsion group. If $x \in T_p$ and $ny = x$ with $n = p^j m$, then $y$ is torsion and $y = \sum_q y_q$ with $y_q \in T_q$. Comparing parts, $ny_p = x$, so $T_p$ is divisible.
3. Let $E = \bigoplus_B \mathbb{Z}(p^\infty)$, which is divisible, with $E[p] \cong T_p[p]$. Since $T_p$ is injective, the map $E[p] \to T_p$ extends to $g: E \to T_p$. Each nonzero subgroup of $E$ has an element of order $p$, so $\ker g = 0$. Then $T_p = g(E) \oplus C$, since $g(E)$ is injective. The elements of order $p$ lie in $g(E)$, so $C$ has none, and $C = 0$.
4. Parts 1 to 3 give $D \cong \bigoplus_I \mathbb{Q} \oplus \bigoplus_p \bigoplus_{B_p} \mathbb{Z}(p^\infty)$. The size of $I$ is the dimension of $D/T$ over $\mathbb{Q}$. The size of $B_p$ is the dimension of $D[p]$ over $\mathbb{Z}/p$. Both depend only on $D$.
:::

::: solution exr:injf-lambek1964
1. By @thm:hadj-adjunction, $\operatorname{Hom}_R(-, \operatorname{Hom}_R(N, E)) \cong \operatorname{Hom}_R(- \otimes_R N, E)$. If $N$ is flat, the right side takes injective maps to onto maps. Conversely, take $E = \operatorname{Hom}_{\mathbb{Z}}(R, \mathbb{Q}/\mathbb{Z})$, which is injective by @thm:injf-enough-injectives. Then $\operatorname{Hom}_R(N, E) \cong \operatorname{Hom}_{\mathbb{Z}}(R \otimes_R N, \mathbb{Q}/\mathbb{Z}) \cong N^+$, and @prop:injf-lambek applies.
2. For a right $R$-module $A$, the map $\varphi \mapsto (a \mapsto (n \mapsto \varphi(a \otimes n)))$ is an isomorphism $(A \otimes_R N)^+ \cong \operatorname{Hom}_R(A, N^+)$. Its proof is that of @thm:hadj-adjunction with the sides exchanged. With part 2 of @prop:injf-character, the proof of @prop:injf-lambek then applies with no change.
3. A homomorphism $\mathbb{Z}/2 \to \mathbb{Q}/\mathbb{Z}$ sends $1$ to $0$ or $1/2$, so $(\mathbb{Z}/2)^+ \cong \mathbb{Z}/2$. It is not injective over $\mathbb{Z}/4$, since the injection $1 \mapsto 2$ into $\mathbb{Z}/4$ does not split: $\{0, 2\}$ is the only subgroup of order $2$. So $\mathbb{Z}/2$ is not flat, as @chk:injf-flat found.
:::
