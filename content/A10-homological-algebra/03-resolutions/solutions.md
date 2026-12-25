---
title: Solutions
---

## Check yourself

::: answer chk:resl-opening
1. Every term becomes $\mathbb{Z}/2$ and every map becomes $0$. So the cohomology is $\mathbb{Z}/2$ in every degree $n \leq 0$.
2. $d_3(a, b) = (-(1 + g)a,\ 2a + (1 - g)b)$. The first entry of $d_2d_3(a, b)$ is $(1 - g)(1 + g)a = 0$. The second is $-2(1 + g)a + (1 + g)(2a + (1 - g)b) = 0$.
3. The kernel of $\mathbb{Z}^3 \to \mathbb{Z}/2$ has index $2$ in $\mathbb{Z}^3$, so it is free of rank $3$. The ranks are $3$ and $3$.
:::

::: answer chk:resl-objects
1. Yes. The morphisms from $0$ and to $0$ are $0$, and they always lift and extend.
2. The space itself in degree $0$, of length $0$.
3. The epi $f$ splits, so $P \cong \ker f \oplus M$, and a direct summand of a projective object is projective.
:::

::: answer chk:resl-comparison
1. The proof uses that $P_n$ is projective each time that it applies @lem:resl-lift, for $\varphi_n$ and for $s_n$. Exactness of the row of $Q$ is the other hypothesis of the lemma: an element that goes to $0$ comes from the left.
2. Take $s_n = 1$ for even $n$ and $s_n = 0$ for odd $n$. Then $ds_n + s_{n-1}d = 2(s_n + s_{n-1}) = 2$ for all $n \geq 0$, with $s_{-1} = 0$.
3. Take $\mathbb{Z} \to \mathbb{Z}^2$, $b \mapsto (0, b)$, with $\varepsilon(a, b) = a$. Then $\varepsilon$ is a homotopy equivalence. Its inverse is $a \mapsto (a, 0)$, and $s_0(a, b) = b$ is the homotopy.
:::

::: answer chk:resl-horseshoe
1. The complex $P''$ is $\mathbb{Z} \xrightarrow{2} \mathbb{Z}$. Take $\lambda(1) = 1$. Then $\lambda d''(1) = 2 = i(1)$, so $\mu(1) = 1$ and $\theta_1 = -1$. The result is $\mathbb{Z} \to \mathbb{Z}^2$, $c \mapsto (-c, 2c)$, with $\varepsilon(a, c) = 2a + c$.
2. Take $\lambda c = (0, \varepsilon''c)$ and $\theta = 0$.
3. @cor:resl-unique: the two are homotopy equivalent.
:::

::: answer chk:resl-enough-injectives
1. A sheaf on a point is an abelian group, and the theorem says that every abelian group embeds in a divisible one. The proof uses this fact.
2. The set $W = \{0\}$ is a neighborhood of $0$ with no second point, so there is no $w$. The claim $\pi_W = 0$ fails.
3. Embed $(0 \to \mathbb{Z})$ in $1_\ast\mathbb{Q}$. The quotient is $(\mathbb{Q} \to \mathbb{Q}/\mathbb{Z})$. Embed it in $0_\ast\mathbb{Q} \times 1_\ast(\mathbb{Q}/\mathbb{Z})$ by $q \mapsto (q, q + \mathbb{Z})$ on $S$. The next quotient is $0_\ast(\mathbb{Q}/\mathbb{Z})$, through $(q, r) \mapsto q + \mathbb{Z} - r$. So $1_\ast\mathbb{Q} \to 0_\ast\mathbb{Q} \times 1_\ast(\mathbb{Q}/\mathbb{Z}) \to 0_\ast(\mathbb{Q}/\mathbb{Z})$ is an injective resolution.
:::

::: answer chk:resl-complexes
1. $I$ is acyclic too, since $u$ is a quasi-isomorphism. By @lem:resl-acyclic-maps the identity of $I$ is homotopic to $0$, so $I$ is contractible.
2. At the start of the induction: $s^i = 0$ works for all small $i$.
3. For $\eta\colon M \to I$ and $\eta'\colon M \to I'$ there is one class $g$ with $g\eta = \eta'$ in $\mathsf{K}(\mathcal{A})$, and one class $g'$ with $g'\eta' = \eta$. Then $g'g\eta = \eta$, so $g'g = 1$ by the uniqueness, and $gg' = 1$ in the same way. A homotopy between morphisms $M \to I'$ goes to $I'^{-1} = 0$, so $g\eta = \eta'$ is an equality of morphisms.
:::

::: answer chk:resl-length
1. Over $\mathbb{Z}$ it is $1$: the resolution $\mathbb{Z} \xrightarrow{6} \mathbb{Z}$ has length $1$, and $\mathbb{Z}/6$ is not projective. Over $\mathbb{Z}/6$ the module is free, so it is $0$.
2. It is $2$. A resolution of $K$ followed by $P$ is a resolution of $M$, and $\Omega_n$ of $K$ is $\Omega_{n+1}$ of $M$. So $\operatorname{pd} K \leq n$ exactly when $\operatorname{pd} M \leq n + 1$, for $n \geq 0$.
3. Let $v$ be a basis element of $P_n$. Then $sv \neq 0$ and $d_n(sv) = s\,d_n(v) \in s\mathfrak{m}P_{n-1} = 0$. If $1 \leq \operatorname{pd} M = n < \infty$, the kernel $\Omega_n$ is finitely generated and projective, so it is free (@prop:jrad-local-free). So $M$ has a resolution of length $n$ by free modules of finite rank, and $P_{n+1} = 0$ by @prop:resl-minimal-free. Then $d_n$ is one to one, so $P_n = 0$. Hence $\operatorname{pd} M \leq n - 1$, a contradiction.
:::

::: answer chk:resl-hulls
1. $\mathbb{Z}/12 \cong \mathbb{Z}/4 \oplus \mathbb{Z}/3$, and the hull is $\mathbb{Z}(2^\infty) \oplus \mathbb{Z}(3^\infty)$. It is divisible. Each nonzero element has a multiple of order $2$ or $3$, and all elements of these orders are in $\mathbb{Z}/12$.
2. Yes. It is divisible, and every nonzero element has a multiple of prime order $p$. The elements of order $p$ in $\mathbb{Q}/\mathbb{Z}$ lie in the subgroup of order $p$.
3. No. The subgroup $\sqrt2\,\mathbb{Z}$ is not $0$, and it meets $\mathbb{Z}$ in $0$.
:::

## Exercises

::: solution exr:resl-z6-z36
Take $\mathbb{Z}/36$ in every degree, with all maps multiplication by $6$. The kernel of $6$ on $\mathbb{Z}/36$ is $6\mathbb{Z}/36$, and so is the image. The cokernel of the first map is $\mathbb{Z}/6$. After $- \otimes \mathbb{Z}/6$ all maps are $0$ and all terms are $\mathbb{Z}/6$. So the cohomology is $\mathbb{Z}/6 \neq 0$ in every degree $-n$, and by @prop:resl-invariant no projective resolution is finite.
:::

::: solution exr:resl-zn-over-z
The kernel of $n$ on $\mathbb{Q}/\mathbb{Z}$ is the set of the classes of $a/n$, which is the image of $\mathbb{Z}/n$. The map $n$ is onto, because $\mathbb{Q}/\mathbb{Z}$ is divisible. A homomorphism $\mathbb{Z}/m \to \mathbb{Q}/\mathbb{Z}$ is an element $r$ with $mr = 0$, so $\operatorname{Hom}(\mathbb{Z}/m, \mathbb{Q}/\mathbb{Z}) \cong \mathbb{Z}/m$. The complex becomes $\mathbb{Z}/m \xrightarrow{n} \mathbb{Z}/m$. Its image is generated by $g = \gcd(m, n)$, so it has $m/g$ elements. The kernel and the cokernel are cyclic with $g$ elements. So $H^0 \cong H^1 \cong \mathbb{Z}/\gcd(m, n)$.
:::

::: solution exr:resl-lift-three
A lift is a pair of integers $(a, b)$, for $P_0$ and $P_1$, with $a \equiv 3 \pmod 4$ and $4b = a \cdot 4$. So the lifts are the pairs $(a, a)$ with $a = 3 + 4t$. For $a = 3 + 4t$ and $a' = 3 + 4t'$ let $s_0 = t - t'$. Then $ds_0 = 4(t - t') = a - a'$ on $P_0$, and $s_0d$ is the same number on $P_1$. For example, $3$ and $-1$ differ by the homotopy $1$.
:::

::: solution exr:resl-pd-sum
Let $P$ and $P'$ be projective resolutions of $M$ and $N$. Then $P \oplus P'$ is a projective resolution of $M \oplus N$, and $\Omega_n(P \oplus P') = \Omega_n(P) \oplus \Omega_n(P')$. A direct sum of two objects is projective exactly when both are. By @thm:resl-syzygy, $\operatorname{pd}(M \oplus N) \leq n$ exactly when $\operatorname{pd} M \leq n$ and $\operatorname{pd} N \leq n$.
:::

::: solution exr:resl-unique
By part 1 of @thm:resl-comparison the identity of $M$ lifts to $\varphi\colon P \to P'$ and to $\psi\colon P' \to P$, and $\varphi$ is unique up to homotopy. Then $\psi\varphi$ and $1_P$ are both lifts of $1_M$ from $P$ to $P$, so they are homotopic. In the same way $\varphi\psi$ is homotopic to $1_{P'}$. So $\varphi$ is a homotopy equivalence. For injective resolutions use part 2.
:::

::: solution exr:resl-schanuel
Let $f\colon P \to M$ and $f'\colon P' \to M$ be the two epis, and let $W$ be the kernel of $(f, -f')\colon P \oplus P' \to M$. A morphism to $W$ is a pair $(x, y)$ with $fx = f'y$. The projection $W \to P'$ is epi: for $y$ with target $P'$ there is, after a cover, an $x$ with $fx = f'y$, since $f$ is epi. Then $(x, y)$ is a lift of $y$. Its kernel has the pairs $(x, 0)$ with $fx = 0$, so it is $K$. Since $P'$ is projective, $0 \to K \to W \to P' \to 0$ splits and $W \cong K \oplus P'$. By symmetry $W \cong K' \oplus P$.
:::

::: solution exr:resl-finite-groups
Let $P \neq 0$ be projective and let $p$ be a prime that divides $\lvert P \rvert$. Then $P/pP \neq 0$, so there is a nonzero map $f\colon P \to \mathbb{Z}/p$. Let $m \geq 1$. The epi $\mathbb{Z}/p^m \to \mathbb{Z}/p$ gives a lift $g\colon P \to \mathbb{Z}/p^m$ of $f$. The image of $g$ is not contained in $p\mathbb{Z}/p^m$, so it contains a generator, and $g$ is onto. So $\lvert P \rvert \geq p^m$ for every $m$. This is impossible for a finite group.
:::

::: solution exr:resl-product
Let $p_j\colon I \to I_j$ be the projections. Let all $I_j$ be injective, $f\colon A \to B$ mono and $x\colon A \to I$. Choose $y_j\colon B \to I_j$ with $y_jf = p_jx$. The $y_j$ form one morphism $y\colon B \to I$, and $p_jyf = p_jx$ for all $j$, so $yf = x$.

Conversely let $I$ be injective. Let $i_j\colon I_j \to I$ have the components $1$ at $j$ and $0$ elsewhere, so $p_ji_j = 1$. For $x\colon A \to I_j$ extend $i_jx$ to $y\colon B \to I$. Then $p_jyf = p_ji_jx = x$.
:::

::: solution exr:resl-zn-injective
Each ideal of $\mathbb{Z}/n$ is generated by a divisor $d$ of $n$. Let $f\colon d\mathbb{Z}/n \to \mathbb{Z}/n$ be linear, and $y = f(d)$. Then $(n/d)y = f(n) = 0$, so $n$ divides $(n/d)y$ and $d$ divides $y$. With $y = de$ we get $f(a) = ae$ for all $a$ in the ideal, and $\mathbb{Z}/n$ is injective by @thm:injf-baer.

Over $\mathbb{Z}/4$ the module $\mathbb{Z}/2$ is not injective, because $\mathbb{Z}/2 \cong 2\mathbb{Z}/4 \subseteq \mathbb{Z}/4$ is not a direct summand of the cyclic group $\mathbb{Z}/4$. Over $\mathbb{Z}/6$ it is injective, because it is a direct summand of $\mathbb{Z}/6 \cong \mathbb{Z}/2 \oplus \mathbb{Z}/3$ (@exr:resl-product).
:::

::: solution exr:resl-finite-index
Let $m$ be the index. For $a \in A$ with $a \neq 0$ we have $ma \in B$, and $ma \neq 0$ since $A$ is torsion-free. So $A$ is an essential extension of $B$ (@lem:resl-essential). A hull $E$ of $A$ is an essential extension of $A$, so it is one of $B$, and it is injective. So $E$ is a hull of $B$.

For $A = \mathbb{Z}/2$ and $B = 0$ the hull of $A$ is $\mathbb{Z}(2^\infty)$ and the hull of $B$ is $0$. An example with $B$ infinite is $A = \mathbb{Z} \oplus \mathbb{Z}/2$ and $B = \mathbb{Z}$.
:::

::: solution exr:resl-minimal-summand
1. Let $\alpha = \psi\varphi$. Let $L^0 \subseteq I^0$ be the image of $M$, and $L^n \subseteq I^n$ the image of $I^{n-1}$ for $n \geq 1$. So $L^n$ is the kernel of $d^n$, and $I^n$ is a hull of $L^n$. We show by induction that $\alpha^n$ is bijective on $L^n$ and on $I^n$. On $L^0$ it is the identity. For $n \geq 1$ we have $L^n \cong I^{n-1}/L^{n-1}$ through $d$, and $\alpha^{n-1}$ is bijective on $I^{n-1}$ and on $L^{n-1}$. So $\alpha^n$ is bijective on $L^n$. In both cases $\alpha^n$ is one to one on $I^n$, since $I^n$ is an essential extension of $L^n$. Its image is injective, so $I^n = \alpha^n(I^n) \oplus X$. The image contains $L^n$, so $X \cap L^n = 0$ and $X = 0$.
2. The morphism $\varphi\alpha^{-1}\colon I \to J$ is a section of $\psi$. So $J = \varphi(I) \oplus T$ with $T = \ker \psi$, and $\varphi$ is one to one. The terms of $T$ are direct summands of the $J^n$, so they are injective. The cohomology of $J$ is the sum of those of $I$ and $T$, and $\varphi$ is a quasi-isomorphism, so $T$ is acyclic. By @lem:resl-acyclic-maps the identity of $T$ is homotopic to $0$.
3. Let $J$ be minimal. The image of $M$ in $J^0$ is in $\varphi(I^0)$, so it meets $T^0$ in $0$, and $T^0 = 0$ since $J^0$ is an essential extension of it. If $T^{n-1} = 0$, the image of $J^{n-1}$ in $J^n$ is in $\varphi(I^n)$, and $T^n = 0$ for the same reason. So $J \cong I$. For the length, let $J$ have the length $\operatorname{id} M$. Its summand $I$ is not longer.
:::

::: solution exr:resl-pid
Let $M \subseteq I$ with $I$ injective. Over $R$ injective means divisible (@thm:injf-pid-divisible), and a quotient of a divisible module is divisible. So $I/M$ is injective, and $0 \to M \to I \to I/M \to 0$ is an injective resolution of length at most $1$.

If $R$ is a field, every module is injective. If $R$ is not a field, only $M = 0$ is both finitely generated and injective. Indeed, a finitely generated $M \neq 0$ is a direct sum of copies of $R$ and of modules $R/(q)$ with $q$ not $0$ and not a unit. A summand of a divisible module is divisible. But $q \cdot R/(q) = 0$, and $pR \neq R$ for a prime $p$.
:::

::: solution exr:resl-truncated-hull
The ideals of $R$ are the $x^iR$ with $0 \leq i \leq n$. Let $f\colon x^iR \to R$ be linear and $y = f(x^i)$. Then $x^{n-i}y = 0$, so $y = x^ie$ for some $e$, and $f(a) = ae$. By @thm:injf-baer $R$ is injective. A nonzero element is $x^iu$ with $u$ a unit and $i < n$, and $x^{n-1-i}$ times it is a nonzero element of $x^{n-1}R$. So $R$ is an essential extension of $x^{n-1}R \cong k$, and it is a hull of $k$.

For $n = 1$ the resolution is $k$ itself. For $n \geq 2$ multiplication by $x$ has the kernel $x^{n-1}R$, so $R/x^{n-1}R \cong xR \subseteq R$. Since $xR$ contains $x^{n-1}R$, $R$ is also a hull of $xR$. Next $R/xR = k$ embeds again as $x^{n-1}R$. So the minimal resolution is
$$ 0 \to k \to R \xrightarrow{x} R \xrightarrow{x^{n-1}} R \xrightarrow{x} R \xrightarrow{x^{n-1}} \cdots , $$
and $\operatorname{id} k = \infty$ for $n \geq 2$.
:::

::: solution exr:resl-finite-space
The set $U_x$ is the intersection of the finitely many open sets that contain $x$, so it is open, and $\mathcal{F}_x = \mathcal{F}(U_x)$. Let $U = U_x$. A section $s$ of $\mathbb{Z}_U$ over $W$ is a locally constant function on $W$ that is $0$ outside $U$. The sets $W_m = \{s = m\}$ are open and disjoint, and $W_m \subseteq U$ for $m \neq 0$. For $t \in \mathcal{F}(U)$ let $h(s)$ be the section over $W$ that is $mt$ on $W_m$ for $m \neq 0$ and $0$ on $W_0$. This is a morphism $h\colon \mathbb{Z}_U \to \mathcal{F}$ with $h(1) = t$, for the section $1$ over $U$. Any morphism with $h(1) = t$ is given by this formula. So $\operatorname{Hom}(\mathbb{Z}_U, \mathcal{F}) \cong \mathcal{F}(U)$.

The functor $\mathcal{F} \mapsto \mathcal{F}(U_x) = \mathcal{F}_x$ is exact, so $\mathbb{Z}_{U_x}$ is projective. For a sheaf $\mathcal{F}$ take the direct sum of one copy of $\mathbb{Z}_{U_x}$ for each $x \in X$ and each $t \in \mathcal{F}_x$. It is projective. Its morphism to $\mathcal{F}$ given by the elements $t$ is onto on each stalk, so it is epi.
:::

::: solution exr:resl-finitistic
1. Let $M$ be finitely generated with $\operatorname{pd} M < \infty$, and take a resolution $P$ by free modules of finite rank. Some syzygy $\Omega_n$ with $n \geq 1$ is projective, and it is finitely generated, so it is free (@prop:jrad-local-free). By @exr:resl-truncated-hull free modules of finite rank are injective. So $0 \to \Omega_n \to P_{n-1} \to \Omega_{n-1} \to 0$ splits, and $\Omega_{n-1}$ is projective. By descending induction $M = \Omega_0$ is projective.
2. The columns of $R$ are the projective modules $P_1 = Re_{11}$ of dimension $1$ and $P_2 = Re_{22}$ of dimension $2$. Then $P_1$ is simple, $\operatorname{rad} P_2 \cong P_1$, and $S = P_2/\operatorname{rad} P_2$ is the second simple module. Let $M$ be finitely generated. Then $M/\operatorname{rad} M$ is a sum of copies of $P_1$ and $S$. Lift it to $f\colon P \to M$ with $P$ a sum of copies of $P_1$ and $P_2$. It is onto by Nakayama's lemma (@thm:jrad-nakayama), and its kernel is in $\operatorname{rad} P$. This is a sum of copies of the simple module $P_1$, so the kernel is one too, and it is projective. Hence $\operatorname{pd} M \leq 1$. The module $S$ is not projective: otherwise $P_2 \cong S \oplus P_1$, and $\operatorname{rad} P_2 = 0$. So $\operatorname{pd} S = 1$.
3. The proof of part 1 works for every $R$ that is injective over itself, and part 2 for every $R$ with a common bound for all $\operatorname{pd} M$. Expect to find also the commutative algebras, the algebras with $(\operatorname{rad} R)^3 = 0$ and the monomial algebras. Cummings lists these classes, and says that the question is open in general [@cummings2024]. A preprint of OpenAI, dated September 23, 2026, claims an algebra over $\mathbb{C}$ for which the answer is no [@openai2026v]. It is not refereed at the time of writing, and this answer does not use it.
:::

::: solution exr:resl-perfect
1. Let $f\colon P \to \mathbb{Z}/2$ be epi with $P$ projective. Then $P$ is a subgroup of a free abelian group. Now $f(3P) = 3f(P) = \mathbb{Z}/2$. If $3P = P$, every element of $P$ is divisible by all powers of $3$ in a free abelian group, so it is $0$. But $P \neq 0$. So $3P \neq P$, and $f$ is not a projective cover.
2. Let $M$ be an $R$-module. If $N \subseteq M$ and $N + xM = M$, then $M = N + x(N + xM) = N$, because $x^2 = 0$. Choose elements of $M$ that map to a basis of $M/xM$ over $k$, and let $f\colon F \to M$ be the map from the free module on them. By the first remark $f$ is onto. The map $F/xF \to M/xM$ is an isomorphism, so $\ker f \subseteq xF$. If $f(X) = M$, then $X + \ker f = F$, so $X + xF = F$ and $X = F$.
3. One characterization to look for is by the radical: $R/J(R)$ is semisimple, and a condition holds on infinite products of elements of $J(R)$. Part 2 is the case in which a power of $J(R)$ is $0$. Your proof can follow the same steps.
:::

::: solution exr:resl-ranks
The ranks are $1, 2, 3, 4, 5, 6, 7, 8, 9, 10$, so the term of degree $-n$ has the rank $n + 1$.

For the proof let $k = \mathbb{F}_2$, and let $X$ be the resolution of $k$ over $k[x]/(x^2)$ with all terms of rank $1$ and all maps $x$. Let $Y$ be the same for $y$. Tensor products over the field $k$ are exact. So $X \otimes_k Y \to k \otimes_k Y$ is a quasi-isomorphism (@cor:chcx-rows-qis), and $k \otimes_k Y \to k$ is one. The complex $X \otimes_k Y$ has free terms over $k[x]/(x^2) \otimes_k k[y]/(y^2) = R$, and its term of degree $-n$ is the sum of the $X_i \otimes_k Y_j$ with $i + j = n$, of rank $n + 1$. The entries of its maps are $x$, $y$ and $0$ up to sign, so it is minimal. By @prop:resl-minimal-free the ranks of all minimal resolutions are the same.
:::

::: solution exr:resl-lean
The equivalence of @cor:resl-unique is in Mathlib as `ProjectiveResolution.homotopyEquiv`.

```lean
import Mathlib

open CategoryTheory

example {C : Type*} [Category C] [Abelian C] {X : C}
    (P Q : ProjectiveResolution X) :
    Nonempty (HomotopyEquiv P.complex Q.complex) :=
  ⟨ProjectiveResolution.homotopyEquiv P Q⟩
```
:::
