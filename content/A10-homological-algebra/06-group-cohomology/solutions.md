---
title: Solutions
---

## Check yourself

::: answer chk:grco-opening
1. For the trivial action $\{a : sa = a\} = \mathbb{Z}/3$, and $b + sb = 2b$ gives all of it. For the inversion only $0$ is fixed. So both groups $T^2(A)$ are $0$, and there is one group for each action: $C_6$ and $S_3$.
2. For the trivial action $T^2 = \mathbb{Z}/2\mathbb{Z}$. The class of $0$ gives $\mathbb{Z} \times C_2$, and the class of $1$ gives $\mathbb{Z}$, with $A = 2\mathbb{Z}$. For $s = -1$ only $0$ is fixed, and there is one group, the infinite dihedral group.
3. The action is inversion, so $b + sb = 0$ for all $b$, and all elements $bu$ have the same square.
:::

::: answer chk:grco-definition
1. An element of $\mathbb{Z}[G]^G$ has the same coefficient at all $g$. For finite $G$ the invariants are $\mathbb{Z} \cdot \sum_g g$, and for infinite $G$ they are $0$. The coinvariants are $\mathbb{Z}[G]/I_G = \mathbb{Z}$ in both cases.
2. From $0 = f(gg^{-1}) = f(g) + gf(g^{-1})$ we get $f(g^{-1}) = -g^{-1}f(g)$. Also $f(g^2) = f(g) + gf(g)$.
3. $(dc)(g, h) = gc - c + c = gc$.
:::

::: answer chk:grco-cyclic
1. $H_0 = \mathbb{Z}/2$. As $N = 0$ and $s - 1 = -2$, the odd groups are $A^G/NA = 0$, and the even ones are $\mathbb{Z}/2$.
2. Here $N = 1 + \zeta_3 + \zeta_3^2 = 0$ and $A^G = 0$. So the even groups are $0$. The odd ones are $A/(\zeta_3 - 1)A$, which has $3$ elements, since the norm of $\zeta_3 - 1$ is $3$.
3. An element of finite order $n > 1$ generates a subgroup $C_n$. The resolution @eq:grco-free consists of free modules over $\mathbb{Z}[C_n]$ too, so $H^2(C_n, \mathbb{Z})$ would be $0$. But it is $\mathbb{Z}/n$.
:::

::: answer chk:grco-h1
1. As many as there are homomorphisms $G \to A$. Two of them are conjugate only when they are equal, since the principal crossed homomorphisms are $0$.
2. A crossed homomorphism is given by $a = f(s)$ with $a + sa = 0$, so $a = (x, -x)$. There are $3$ complements. By @cor:grco-annihilate they form one class, since $2$ is invertible on $A$.
3. It is the class of $f(n) = n$ for the trivial action of $\mathbb{Z}$ on $\mathbb{R}$. All principal crossed homomorphisms are $0$. In the other language, a translation has no fixed point.
:::

::: answer chk:grco-h2
1. By @prop:grco-cyclic-extensions it is $A^G/NA = \mathbb{F}_2/0$. The two extensions are $C_2 \times C_2$ and $C_4$.
2. The classes of the integers $a$ that are coprime to $n$. Let $E = \mathbb{Z}$ with the kernel $n\mathbb{Z}$, and let $s$ be the image of $k$. Then an element $u$ over $s$ is $k$ modulo $n$. So $u^n$ is $nk$, which is $\pm k$ times the generator of the kernel. Here $k$ can be each integer coprime to $n$.
3. The only automorphism of $\mathbb{Z}/2$ is $1$, and the orders are coprime. So $E \cong \mathbb{Z}/2 \times C_3 \cong C_6$.
:::

::: answer chk:grco-subgroups
1. $\mathbb{Z}^2$ is the module of all functions $C_2 \to \mathbb{Z}$, so it is $\operatorname{Coind}_1^{C_2}\mathbb{Z}$. So $H^0 = \mathbb{Z}$, and all other groups are $0$.
2. Multiplication by $[G : H]$ on $\mathbb{Z}$.
3. A subgroup of order $2$, by @cor:grco-sylow, since $2$ kills $A$.
:::

::: answer chk:grco-cup
1. By part 4 of @prop:grco-cup-rules for $A = B = \mathbb{Z}$ and $p = q = 1$, we have $x \cup x = -(x \cup x)$.
2. It is onto, but in general it is not injective. For $A = \mathbb{Z}$ it is $\mathbb{Z} \to \mathbb{Z}/n$. The kernel is $NA$.
3. It is the group of the continuous homomorphisms $\widehat{\mathbb{Z}} \to \mathbb{Z}/n$. Each is given by its value at $1$, so it is $\mathbb{Z}/n$.
:::

::: answer chk:grco-galois
1. $(3 + 4i)/5 = (2 + i)^2/((2 + i)(2 - i)) = (2 + i)/(2 - i)$. So $c = 2 - i$ is one answer.
2. The sum $b = \sum f(\tau)\tau(c)$ is an element of $L^\times$, but it need not be a root of unity, also when $c$ is one.
3. In the first case $G_k = 1$. In the second case $G_k$ has order $2$, which is invertible on $\mathbb{F}_p$, and @cor:grco-annihilate applies.
:::

::: answer chk:grco-brauer
1. $f(\sigma^{-1}, \sigma)^{-1} u_{\sigma^{-1}}$, since $u_{\sigma^{-1}}u_\sigma = f(\sigma^{-1}, \sigma)$. A left inverse in a finite dimensional algebra is also a right inverse.
2. For $p = 5$ yes, since $5 = N(2 + i)$. For $p = 3$ no: if $3$ is a sum of two rational squares, then $3c^2 = a^2 + b^2$ with integers that have no common divisor. As $-1$ is not a square modulo $3$, the prime $3$ divides $a$ and $b$, and then it divides $c$.
3. $1$, $2$, $3$ and $6$, since $6$ kills $H^2(G, L^\times)$. The number 6 does not say which of them occur.
:::

## Exercises

::: solution exr:grco-order-five
By @ex:grco-cyclic, $H^n(C_5, \mathbb{Z})$ is $\mathbb{Z}, 0, \mathbb{Z}/5, 0, \mathbb{Z}/5$ for $n = 0, \dots, 4$, and $H_n(C_5, \mathbb{Z})$ is $\mathbb{Z}, \mathbb{Z}/5, 0, \mathbb{Z}/5, 0$. Since $5$ is invertible on $\mathbb{Q}$, $H^0(C_5, \mathbb{Q}) = \mathbb{Q}$ and the other groups are $0$.
:::

::: solution exr:grco-degree-one
$H^1(G, \mathbb{Z}) = \operatorname{Hom}(G, \mathbb{Z})$, and an element of finite order goes to $0$. The same argument works for each group that is generated by elements of finite order, for instance the infinite dihedral group.
:::

::: solution exr:grco-permutation
In $\mathbb{Z}[X]_G$ the points of one orbit become equal, and there is no other relation. So it is the free abelian group on the set of orbits. An element $\sum n_x x$ is invariant when $n$ is constant on orbits, and only finitely many $n_x$ are not $0$. So $\mathbb{Z}[X]^G$ is free on the sums of the finite orbits.
:::

::: solution exr:grco-one-value
1. By induction $f(s^k) = (1 + s + \cdots + s^{k-1})a$. For $k = n$ this is $f(1) = 0$, so $Na = 0$.
2. Define $f(s^k)$ by the formula for $k \geq 1$. For $k + n$ in place of $k$ the sum grows by $s^kNa = 0$, so $f$ is well defined on $C_n$. The sum for $k + l$ is the sum for $k$ plus $s^k$ times the sum for $l$, which is @eq:grco-crossed.
:::

::: solution exr:grco-four-group
1. Let $u(v)$ be the section of $f$ with $u(0) = 1$. Then $u(v)^2 = f(v, v)$. The other lift is $-1$ times $u(v)$ in the notation of @ex:grco-q8, and it has the same square, since $\mathbb{F}_2$ is central of order $2$. So $q$ depends only on the extension.
2. If $q = 0$, then every element of $E$ has the square $1$. So $E$ is abelian and a vector space over $\mathbb{F}_2$, and the extension splits. The map $f \mapsto q$ is additive, so it is injective on classes. The cochains $xx'$, $yy'$ and $yx'$ in the coordinates of @ex:grco-q8 are cocycles, since they are bilinear and the action is trivial. They give $q = x^2$, $y^2$ and $xy$. Their sums are the eight functions with $q(0) = 0$: the values at $(1, 0)$, $(0, 1)$ and $(1, 1)$ are $\alpha$, $\beta$ and $\alpha + \beta + \gamma$.
3. The function $q$ has the value $1$ at $k$ of the three elements $v \neq 0$, and then $E$ has $2k$ elements of order $4$. For $k = 0$ it is $C_2^3$ (one class), for $k = 1$ it is $D_4$ (three classes), for $k = 2$ it is $C_4 \times C_2$ (three classes), and for $k = 3$ it is $Q_8$ (one class).
:::

::: solution exr:grco-automorphisms
1. Let $g = \pi(x)$ and $h = \pi(y)$. Then $\alpha_f(xy) = f(g) \cdot gf(h) \cdot xy = f(g) \cdot xf(h)x^{-1} \cdot xy = \alpha_f(x)\alpha_f(y)$. As $f(1) = 0$, it is the identity on $A$. Its inverse is $\alpha_{-f}$. Conversely, let $\alpha$ be such an automorphism. Then $\alpha(x)x^{-1} \in A$, and $\alpha(ax)(ax)^{-1} = a\alpha(x)x^{-1}a^{-1} = \alpha(x)x^{-1}$ for $a \in A$. So $\alpha(x)x^{-1} = f(\pi(x))$ for a function $f$, and the first calculation shows that $f$ is crossed.
2. $axa^{-1} = a \cdot xa^{-1}x^{-1} \cdot x = (a - \pi(x)a)x$. So these are the $\alpha_f$ with $f$ principal.
3. Let $A = \mathbb{Z}/4$ be the group of the rotations. Each $a = f(s)$ gives a crossed homomorphism, since $N = 0$, and it is principal exactly when $a$ is even. So $r \mapsto r$, $s \mapsto rs$ is an automorphism of the desired kind.
:::

::: solution exr:grco-finite
The group $C^n(G, A)$ is a product of $\lvert G \rvert^n$ copies of $A$, so it is finitely generated, and so are its subgroups and their quotients. So $H^n(G, A)$ is a finitely generated abelian group. For $n \geq 1$ it is killed by $\lvert G \rvert$ (@cor:grco-annihilate), so it is finite.
:::

::: solution exr:grco-inner
1. Let $\Phi\colon F_n \to A$ be the $G$-linear map of $f$. The tuple $[x_1 | \cdots | x_n]$ multiplied by $g^{-1}$ from the right is $g^{-1}[gx_1g^{-1} | \cdots | gx_ng^{-1}]$. So the map of $f^g$ is $c \mapsto \Phi(cg^{-1})$. The map $c \mapsto cg^{-1}$ is a morphism of complexes of $G$-modules $F \to F$ over the identity of $\mathbb{Z}$. So it is homotopic to the identity (@thm:resl-comparison).
2. Now $f^g = g^{-1}f$, so $g^{-1}$ acts on $H^n(G, A)$ as the identity, and so does $g$. But it also acts as $m$.
3. The matrix $-1$ is in the center and acts by $m = -1$. So $2$ kills the group. Also $3$ kills it, since $3$ kills the module. So it is $0$.
:::

::: solution exr:grco-normalized
1. Let $g_i = g_{i+1}$. In $d(g_0, \dots, g_n)$ the terms without $g_i$ and without $g_{i+1}$ are equal and have opposite signs. All other terms still have the two equal neighbors. So $dD_n \subseteq D_{n-1}$. The homotopy $h$ in the proof of @thm:grco-bar maps $D_n$ to $D_{n+1}$, so it acts on $F/D$, and $F/D \to \mathbb{Z}$ is still contractible. The module $F_n/D_n$ is free on the $[g_1 | \cdots | g_n]$ with all $g_i \neq 1$.
2. A normalized cochain is a homomorphism $F_n/D_n \to A$, so these cochains compute $H^n(G, A)$ by @eq:grco-resolution. The quotient $F \to F/D$ is a morphism between two free resolutions over the identity of $\mathbb{Z}$, so it is a homotopy equivalence. So the inclusion of the normalized cochains is an isomorphism on cohomology.
:::

::: solution exr:grco-rational
1. The first claim is @cor:grco-annihilate, and the second is the long exact sequence of $0 \to \mathbb{Z} \to \mathbb{Q} \to \mathbb{Q}/\mathbb{Z} \to 0$.
2. $H^2(G, \mathbb{Z}) \cong \operatorname{Hom}(G, \mathbb{Q}/\mathbb{Z}) = \operatorname{Hom}(G^{\mathrm{ab}}, \mathbb{Q}/\mathbb{Z})$. For a cyclic group of order $n$ this has $n$ elements, and a finite abelian group is a product of cyclic groups. For $S_3$ the largest abelian quotient is $C_2$, so $H^2(S_3, \mathbb{Z}) = \mathbb{Z}/2$.
:::

::: solution exr:grco-coprime
Let $m = [E : N]$. A subgroup of order $m$ meets $N$ only in $1$, so it is a complement.

1. Let $M = N_E(P) \neq E$. Since $E = NM$, we have $M/(M \cap N) \cong E/N$, of order $m$. By induction $M \cap N$ has a complement in $M$. It has order $m$.
2. If $N = 1$, take $E$. Otherwise let $P \neq 1$ be a Sylow subgroup of $N$, and let $Z$ be its center. Then $Z \neq 1$, since $P$ is a $p$-group. It is normal in $E$, because conjugation by $x \in E$ maps $P$ to $P$ and so $Z$ to $Z$. By induction $N/Z$ has a complement $K/Z$ in $E/Z$, and $K$ has the order $\lvert Z \rvert m$. By @thm:grco-schur-zassenhaus the abelian group $Z$ has a complement in $K$. It has order $m$.
3. Let $N \neq 1$, and let $A$ be the last subgroup $\neq 1$ in the derived series of $N$. It is abelian and normal in $E$. Let $H$ and $H'$ be complements of $N$. Then $HA/A$ and $H'A/A$ are complements of $N/A$ in $E/A$. By induction they are conjugate, so after a conjugation $HA = H'A$. In this group $H$ and $H'$ are complements of $A$, so they are conjugate by @thm:grco-schur-zassenhaus.

If $N$ is not solvable, then $\lvert N \rvert$ is even by the theorem of Feit and Thompson. So $m$ is odd, and $E/N$ is solvable. The complements are conjugate in this case too, with another induction.
:::

::: solution exr:grco-periodic
1. By @thm:grco-shapiro, $H^n(H, B) \cong H^n(G, \operatorname{Coind}_H^GB) \cong H^{n+d}(G, \operatorname{Coind}_H^GB) \cong H^{n+d}(H, B)$.
2. Let $P$ and $P'$ be the resolution @eq:grco-periodic for the two factors. The complex $P \otimes P'$ over $\mathbb{Z}$ consists of free modules over $\mathbb{Z}[C_p] \otimes \mathbb{Z}[C_p] = \mathbb{Z}[C_p \times C_p]$, and it is a resolution of $\mathbb{Z} \otimes \mathbb{Z} = \mathbb{Z}$, as in part 4 of @prop:grco-cup-rules. In degree $n$ it is the sum of the $P_i \otimes P'_{n-i}$, so it is free of rank $n + 1$. On homomorphisms to $\mathbb{F}_p$ the elements $s - 1$ and $N$ act as $0$ and $p = 0$. So all differentials are $0$, and the dimension is $n + 1$.
3. For a group with periodic cohomology the numbers $\dim H^n(G, \mathbb{F}_p)$ take finitely many values. They are finite by @exr:grco-finite. By part 1 this also holds for its subgroups, so $C_p \times C_p$ is not one of them. Among the groups of order $8$ only $C_8$ and $Q_8$ have no subgroup $C_2 \times C_2$.
:::

::: solution exr:grco-gaussian
1. By @cor:grco-cyclic-algebra the group is $\mathbb{Q}^\times/N(\mathbb{Q}(i)^\times)$, and $N(a + bi) = a^2 + b^2$. All squares are norms. So the group is a vector space over $\mathbb{F}_2$, and $-1$ and the primes generate it. The prime $2 = 1 + 1$ is a norm, and so is each $p \equiv 1 \pmod 4$ (@thm:ufd-two-squares). Now let $x = \pm p_1 \cdots p_r$ with different primes $p_j \equiv 3 \pmod 4$ be a norm. Then $x > 0$. Suppose $r \geq 1$ and write $xc^2 = a^2 + b^2$ with integers. By @thm:ufd-gaussian-primes, $p_1$ is a prime element of $\mathbb{Z}[i]$, and it divides $a + bi$ and $a - bi$ to the same power. So $p_1$ divides $a^2 + b^2$ to an even power, but it divides $xc^2$ to an odd power. This is a contradiction. So the classes are independent.
2. The cyclic algebra of $3$, with $i^2 = -1$, $u^2 = 3$ and $iu = -ui$. Its class is not $0$, and an algebra of degree $2$ that is not a matrix algebra is a division algebra, by the theorem of Wedderburn. The other algebra has the class of $-1$, which is a different class.
:::

::: solution exr:grco-koszul
1. For $\mathbb{Z} = \langle s \rangle$ let $P$ be the resolution $0 \to \mathbb{Z}[s^{\pm 1}] \xrightarrow{s - 1} \mathbb{Z}[s^{\pm 1}]$ of @thm:grco-free, and let $P'$ be the one for $t$. As in @exr:grco-periodic, $P \otimes P'$ is a free resolution of $\mathbb{Z}$ over $\mathbb{Z}[G]$, with the ranks $1$, $2$, $1$. With the signs of a tensor product the maps are the given ones: $e_s \otimes e_t$ goes to $(s - 1)e_t - (t - 1)e_s$.
2. On $\operatorname{Hom}_G(-, \mathbb{Z})$ all maps are $0$. So the groups are $\mathbb{Z}$, $\mathbb{Z}^2$, $\mathbb{Z}$ in the degrees $0$, $1$, $2$, and $0$ above.
3. The function $f$ is bilinear, so it is a cocycle. Let $K$ be the complex of part 1. The maps $e_s \mapsto [s]$, $e_t \mapsto [t]$ and $e_s \otimes e_t \mapsto [s | t] - [t | s]$ are part of a morphism $K \to F$ over the identity of $\mathbb{Z}$, since $d([s | t] - [t | s]) = (s - 1)[t] - (t - 1)[s]$ by @eq:grco-bar. It is a homotopy equivalence, so the isomorphism $H^2(G, \mathbb{Z}) \to \mathbb{Z}$ is $f \mapsto f(s, t) - f(t, s)$. For our $f$ this is $1 - 0 = 1$. In $E_{mf}$ let $x$ and $y$ be the lifts $(0, s)$ and $(0, t)$, and let $z = (1, 1)$. Then $z$ is central and $xy = z^myx$. For $m = 0$ the group is $\mathbb{Z}^3$, and for $m = \pm 1$ it is the group of the integer matrices of size $3$ with $1$ on the diagonal and $0$ below it.
:::

::: solution exr:grco-dimension-one
1. Shift degrees in the first variable with $0 \to I_G \to \mathbb{Z}[G] \to \mathbb{Z} \to 0$: $H^{n+1}(G, A) = \operatorname{Ext}^{n+1}(\mathbb{Z}, A) \cong \operatorname{Ext}^n(I_G, A)$ for $n \geq 1$. So the condition says that $\operatorname{Ext}^n(I_G, A) = 0$ for all $n \geq 1$ and all $A$, that is, that $I_G$ is projective.
2. For a subgroup $H$ use @thm:grco-shapiro. A finite cyclic subgroup $C_n$ with $n > 1$ has $H^2(C_n, \mathbb{Z}) \neq 0$.
3. The main step of Stallings is a theorem on ends. Let a finitely generated group have more than one end and no element of finite order except $1$. Then it is infinite cyclic or a free product of two groups $\neq 1$. Your report should say how the cohomology with values in $\mathbb{F}_2[G]$ counts the ends, and why the condition on the dimension gives more than one. The number of generators drops in both factors, and this ends an induction.
:::

::: solution exr:grco-quillen
1. All groups have dimension $1$ by @ex:grco-cyclic. Let $x$ be the cocycle with $x(s) = 1$. The cocycle $x \cup x$ has the value $1$ at $(s, s)$, so it is $c_1$ of @eq:grco-carry, and its class is not $0$. In fact $x \cup x$ is the image $\bar t$ of $t$ in $H^2(C_2, \mathbb{F}_2)$: by @prop:grco-cyclic-ring, $\bar t$ generates this group, which has two elements. So multiplication by $x^2$ is an isomorphism in degrees $\geq 1$, and also in degree $0$. So all $x^n$ are different from $0$.
2. The tensor product of $r$ copies of @eq:grco-periodic has in degree $n$ one free module of rank $1$ for each $(i_1, \dots, i_r)$ with the sum $n$, and all differentials become $0$, as in @exr:grco-periodic. The number of these sequences is $\binom{n + r - 1}{r - 1}$.
3. The largest $r$ is $1$ for $Q_8$ and $2$ for $D_4$. This agrees with @exr:grco-compute-eight: the dimensions for $D_4$ grow like a polynomial of degree $1$, and those for $Q_8$ stay bounded. Your report should say in which sense each class of the family of the $H^\ast(C_p^r, \mathbb{F}_p)$ that is compatible with conjugation and inclusion comes from $G$, after a power $p^k$.
:::

::: solution exr:grco-compute-eight
The test `TestOrderEight` prints these dimensions.

| $G$ | $n = 0$ | $n = 1$ | $n = 2$ | $n = 3$ |
| --- | --- | --- | --- | --- |
| $C_8$ | 1 | 1 | 1 | 1 |
| $C_4 \times C_2$ | 1 | 2 | 3 | 4 |
| $C_2^3$ | 1 | 3 | 6 | 10 |
| $D_4$ | 1 | 2 | 3 | 4 |
| $Q_8$ | 1 | 2 | 2 | 1 |

In degree $1$ the group is $\operatorname{Hom}(G, \mathbb{F}_2)$, and its dimension is the number of factors of even order in $G^{\mathrm{ab}}$: $C_8$, $C_4 \times C_2$, $C_2^3$, $C_2^2$ and $C_2^2$. The groups $C_4 \times C_2$ and $D_4$ have the same dimensions, so these numbers do not separate all groups.
:::

::: solution exr:grco-lean-hilbert
The hypothesis and the claim are the definitions of `IsMulCocycle₁` and `IsMulCoboundary₁`.

```lean
import Mathlib

example {K L : Type*} [Field K] [Field L] [Algebra K L]
    [FiniteDimensional K L] (f : Gal(L/K) → Lˣ)
    (hf : ∀ g h, f (g * h) = g • f h * f g) :
    ∃ b : Lˣ, ∀ g, g • b / b = f g :=
  groupCohomology.isMulCoboundary₁_of_isMulCocycle₁_of_aut_to_units f hf
```
:::
