---
title: Solutions
---

## Check yourself

::: answer chk:prsr-opening
1. $E_{12} E_{21} = E_{11}$ and $E_{21} E_{12} = E_{22}$, by @eq:prsr-matrix-units.
2. $r = E_{21}$: then $E_{22} E_{21} E_{11} = E_{21} E_{11} = E_{21} \neq 0$.
3. $M_2(24\mathbb{Z})$, by @eq:prsr-matrix-ideal-product.
:::

::: answer chk:prsr-prime-ideals
1. A prime ideal $P$ must satisfy $P \neq R$. The only ideal of the zero ring is $0 = R$, so the zero ring has no prime ideal, and $0$ is not prime.
2. Let $I = J = M_2(2\mathbb{Z})$. Then $IJ = M_2(4\mathbb{Z})$ by @eq:prsr-matrix-ideal-product, but $2 E_{11} \in I$ does not lie in $M_2(4\mathbb{Z})$.
3. $a = (1, 0, 0)$ and $b = (0, 0, 1)$. For $t = (x, y, z)$ we get $a t b = (0, y, 0) \in N$.
:::

::: answer chk:prsr-prime-radical
1. $\{1, -1\}$ is an m-system: for $a, b$ in it take $r = 1$, and $ab = \pm 1$. The set $\{2\}$ is not: $2 r 2 = 4 r \neq 2$ for every integer $r$.
2. $\{E_{12}\}$, with $r = E_{21}$: $E_{12} E_{21} E_{12} = E_{11} E_{12} = E_{12}$.
3. Let $I^n = 0 \subseteq P$. If $n = 1$, then $I \subseteq P$. If $n \geq 2$, then $I \cdot I^{n-1} \subseteq P$, so $I \subseteq P$ or $I^{n-1} \subseteq P$, and induction on $n$ ends the proof.
:::

::: answer chk:prsr-minimal-primes
1. The ring $\mathbb{Z} \times \mathbb{Z}$ is commutative. Its primes are $p\mathbb{Z} \times \mathbb{Z}$ and $\mathbb{Z} \times p\mathbb{Z}$ with $p = 0$ or $p$ prime (@exr:prsr-product). The minimal primes are $0 \times \mathbb{Z}$ and $\mathbb{Z} \times 0$, and $(0 \times \mathbb{Z})(\mathbb{Z} \times 0) = 0$.
2. $(\ker \alpha)^2 = \ker \alpha$: products of elements of $\ker \alpha$ lie in $\ker \alpha$, and $(0, b, c) = (0, b, c)(0, 0, 1)$.
3. Yes. Every prime contains a minimal prime by @lem:prsr-minimal-exist, so every prime contains $P$. So the intersection of all primes is $P$.
:::

::: answer chk:prsr-levitzki
1. $\ell(2) = \{0, 4\}$ and $\ell(4) = \{0, 2, 4, 6\}$. Since $4 = 2 \cdot 2$, every $x$ with $2x = 0$ has $4x = 0$.
2. $m = 2$ and $c = br$.
3. $N = \{(0, b, 0)\}$. By @thm:prsr-levitzki the largest nil left ideal is $\operatorname{Nil}_*(T)$, and $\operatorname{Nil}_*(T) = N$ by @sec:prsr-minimal-primes.
:::

::: answer chk:prsr-artinian
1. $T_k$ has finite dimension over $k$, and its left ideals are subspaces, so it is left Artinian. By @prop:prsr-artinian and @ex:prsr-two-radicals, all three radicals are $N = k E_{12}$.
2. $x_2$ sits at the places $i$ with $v(i) = 2$, the first three are $4$, $12$ and $20$. The longest factor in $x_0$ and $x_1$ is $x_0 x_1 x_0$, of length $3 = 2^2 - 1$.
3. $p \nmid 1 + p$, so $1/(1 + p)$ lies in $\mathbb{Z}_{(p)}$, and it is the inverse of $1 + p$.
:::

::: answer chk:prsr-extensions
1. The only prime of $\mathbb{Z}/8$ is $2\mathbb{Z}/8$, so $\operatorname{Nil}_*(\mathbb{Z}/8) = 2\mathbb{Z}/8$, and $\operatorname{Nil}_*(M_2(\mathbb{Z}/8)) = M_2(2\mathbb{Z}/8)$ by @prop:prsr-matrices.
2. Yes. $\mathbb{Z}[t]$ is a domain, so it is prime, and $M_2$ of a prime ring is prime by @prop:prsr-first-examples.
3. $2t$. By @prop:prsr-polynomials, $\operatorname{Nil}_*((\mathbb{Z}/4)[t]) = (2\mathbb{Z}/4)[t]$.
:::

## Exercises

::: solution exr:prsr-reduced-prime
A prime ring is not $0$. Let $ab = 0$. Then $(ba)^2 = b (ab) a = 0$, so $ba = 0$. For $r \in R$, $(arb)^2 = ar (ba) rb = 0$, so $arb = 0$. Thus $aRb = 0$, and $a = 0$ or $b = 0$ since $R$ is prime.
:::

::: solution exr:prsr-matrices-z3
By @ex:prsr-matrices-z the primes of $M_3(\mathbb{Z})$ are $0$ and the $M_3(p\mathbb{Z})$. The ideal $M_3(p\mathbb{Z})$ contains $M_3(12\mathbb{Z})$ exactly when $p \mid 12$, so the answer is $M_3(2\mathbb{Z})$ and $M_3(3\mathbb{Z})$.

For an ideal $P \supseteq M_3(12\mathbb{Z})$ of $M_3(\mathbb{Z})$, the quotient of $M_3(\mathbb{Z}/12)$ by the image of $P$ is $M_3(\mathbb{Z})/P$. So by @prop:prsr-elements the primes of $M_3(\mathbb{Z}/12)$ are the images $M_3(2\mathbb{Z}/12)$ and $M_3(3\mathbb{Z}/12)$. Their intersection is $\operatorname{Nil}_*(M_3(\mathbb{Z}/12)) = M_3(6\mathbb{Z}/12)$. This agrees with @prop:prsr-matrices and @exr:prsr-z12.
:::

::: solution exr:prsr-nilpotent-2x2
By the Cayley-Hamilton theorem, $A^2 - (\operatorname{tr} A) A + (\det A) \cdot 1 = 0$. If $\operatorname{tr} A = \det A = 0$, then $A^2 = 0$. Conversely let $A^n = 0$. Then $(\det A)^n = 0$, so $\det A = 0$ and $A^2 = (\operatorname{tr} A) A$. By induction $A^n = (\operatorname{tr} A)^{n-1} A$. If $A \neq 0$, this forces $\operatorname{tr} A = 0$, and $A = 0$ has trace $0$ too.

So the nilpotent matrices are the $\begin{pmatrix} a & b \\ c & -a \end{pmatrix}$ with $a^2 + bc = 0$. Over $\mathbb{Z}/p$, for $a = 0$ we need $bc = 0$, with $2p - 1$ solutions. For each of the $p - 1$ values $a \neq 0$ we need $bc = -a^2 \neq 0$: there are $p - 1$ choices of $b \neq 0$, and then $c$ is fixed. The total is $2p - 1 + (p - 1)^2 = p^2$. For $p = 2$ this gives $4$, the four matrices of @ex:prsr-nilpotent-elements.
:::

::: solution exr:prsr-z12
$\mathbb{Z}/12$ is commutative. Its ideals are the $d\mathbb{Z}/12$ for $d \mid 12$, and the quotient by $d\mathbb{Z}/12$ is $\mathbb{Z}/d$. This is a domain exactly when $d$ is prime. So the primes are $2\mathbb{Z}/12$ and $3\mathbb{Z}/12$. Neither contains the other, so both are minimal. The prime radical is their intersection $6\mathbb{Z}/12 = \{0, 6\}$. Since $6 \cdot 6 = 36 \equiv 0$, the least $m$ is $2$. The program `examples/A18/primes` finds the same $6$ ideals, $2$ primes and radical.
:::

::: solution exr:prsr-semiprime-meet
The intersection contains $I$. If $I = R$, no prime contains $I$, and the intersection of the empty family is $R$. Let $a \notin I$. The proof of @thm:prsr-prime-radical, part 3, builds an m-system $S$ with $a \in S$ and $S \cap I = \emptyset$. By @lem:prsr-avoid there is a prime $P \supseteq I$ with $P \cap S = \emptyset$, so $a \notin P$. Thus $a$ is not in the intersection.
:::

::: solution exr:prsr-centre
Let $Z$ be the center. It is a commutative ring, and $1 \neq 0$ in $Z$, since $R \neq 0$. Let $a, b \in Z$ with $ab = 0$. For $r \in R$, $arb = abr = 0$, so $aRb = 0$. Since $R$ is prime, $a = 0$ or $b = 0$.
:::

::: solution exr:prsr-minimal-left
Pick $a \neq 0$ in $L$ and $b \neq 0$ in $L'$. Since $R$ is prime, there is $r$ with $arb \neq 0$. The map $\varphi(x) = x r b$ sends $L$ into $L'$, since $L'$ is a left ideal, and $\varphi(sx) = s \varphi(x)$. Its kernel is a left ideal inside $L$, and it is not $L$, since $\varphi(a) \neq 0$. So the kernel is $0$ by minimality. The image is a nonzero left ideal inside $L'$, so it is $L'$. Thus $\varphi$ is an isomorphism.
:::

::: solution exr:prsr-nilpotent-ra
The product $(aR)^{n+1}$ is spanned by the products $a r_1 a r_2 \cdots a r_{n+1} = a (r_1 a)(r_2 a) \cdots (r_n a) r_{n+1}$. So $(aR)^{n+1} \subseteq a (Ra)^n R$, and $(Ra)^n = 0$ gives $(aR)^{n+1} = 0$. In the same way $(Ra)^{n+1} \subseteq R (aR)^n a$.
:::

::: solution exr:prsr-commutative-minimal
If $R = 0$ there is nothing to prove. Otherwise, by @thm:noeth-lasker-noether, $0 = Q_1 \cap \dots \cap Q_r$ with primary ideals $Q_i$, and $P_i = \sqrt{Q_i}$ is prime by @prop:noeth-primary-radical. Let $P$ be a prime. Then $Q_1 Q_2 \cdots Q_r \subseteq Q_1 \cap \dots \cap Q_r = 0 \subseteq P$, so $Q_i \subseteq P$ for some $i$. By @prop:noeth-primary-radical, $P_i \subseteq P$. If $P$ is minimal, then $P = P_i$. So the minimal primes are among $P_1, \dots, P_r$.
:::

::: solution exr:prsr-corner
For $x \in eRe$ we have $ex = x = xe$, so $e$ is a unit element of $eRe$, and $eRe \neq 0$, since $e \neq 0$. Let $x, y \in eRe$ be nonzero. Since $R$ is prime, $x r y \neq 0$ for some $r \in R$. Then $x r y = (xe) r (ey) = x (ere) y$ with $ere \in eRe$. So $x (eRe) y \neq 0$.
:::

::: solution exr:prsr-product
Let $e_1 = (1, 0)$ and $e_2 = (0, 1)$. They are central, $e_1 + e_2 = 1$ and $e_1 e_2 = 0$. Let $U$ be an ideal of $R \times S$. Each $u \in U$ is $e_1 u + e_2 u$ with $e_i u \in U$, so $U = I \times K$ with ideals $I$ of $R$ and $K$ of $S$. If $U$ is prime, then $e_1 (R \times S) e_2 = 0 \subseteq U$ gives $e_1 \in U$ or $e_2 \in U$, that is, $I = R$ or $K = S$. Since $(R \times S)/(R \times K) \cong S/K$, the ideal $R \times K$ is prime exactly when $K$ is prime, and in the same way for $I \times S$. So the primes are the $P \times S$ and the $R \times Q$ with $P$ prime in $R$ and $Q$ prime in $S$. Their intersection is $\operatorname{Nil}_*(R) \times \operatorname{Nil}_*(S)$.
:::

::: solution exr:prsr-nilpotent-sum
Let $M = m + n - 1$. The ideal $(I + K)^M$ is spanned by products $y_1 \cdots y_M$ with each $y_j$ in $I$ or in $K$. Either at least $m$ factors lie in $I$, or at least $n$ lie in $K$, since otherwise $M \leq (m - 1) + (n - 1)$. In the first case, cut the product into $m$ blocks, each with one factor from $I$. Each block lies in $I$, since $I$ is an ideal, so the product lies in $I^m = 0$. The second case is the same.
:::

::: solution exr:prsr-compute
Let $T$ be the triangular ring over $\mathbb{Z}/n$, and $e = (1, 0, 0)$, $f = (0, 0, 1)$. For $u = (a, b, c)$ we have $eue = (a, 0, 0)$, $euf = (0, b, 0)$ and $fuf = (0, 0, c)$. So an ideal $U$ is the set of $(a, b, c)$ with $a \in I_1$, $b \in M$ and $c \in I_2$, for subsets $I_1, M, I_2$ of $\mathbb{Z}/n$. From $(x, y, z)(a, b, c) = (xa, xb + yc, zc)$ and $(a, b, c)(x, y, z) = (ax, ay + bz, cz)$, such a set is an ideal exactly when $I_1$, $M$ and $I_2$ are ideals of $\mathbb{Z}/n$ with $I_1 + I_2 \subseteq M$.

For $n = p$ prime, $\mathbb{Z}/p$ has the ideals $0$ and $\mathbb{Z}/p$. With $M = 0$ there is $1$ triple, and with $M = \mathbb{Z}/p$ there are $4$, so $T$ has $5$ ideals. For $n = 4$ the ideals of $\mathbb{Z}/4$ form the chain $0 \subset 2\mathbb{Z}/4 \subset \mathbb{Z}/4$. With $M = 0$, $2\mathbb{Z}/4$ and $\mathbb{Z}/4$ there are $1$, $4$ and $9$ triples, so $T$ has $14$ ideals.

The argument of @ex:prsr-triangular works with $\mathbb{Z}/n$ in place of $\mathbb{Z}$. So the primes are $\alpha^{-1}(P)$ and $\gamma^{-1}(P)$ for the primes $P$ of $\mathbb{Z}/n$. For $n = p$ there are $2$ primes, and $\operatorname{Nil}_*(T) = N$ has $p$ elements. For $n = 4$ the only prime of $\mathbb{Z}/4$ is $2\mathbb{Z}/4$, so $T$ has $2$ primes with $32$ elements each, and $\operatorname{Nil}_*(T)$ is the triple $(2\mathbb{Z}/4, \mathbb{Z}/4, 2\mathbb{Z}/4)$ with $16$ elements. The program `examples/A18/primes` gives the same numbers, and in each case it finds $\operatorname{Nil}_*(T) = J(T)$.
:::

::: solution exr:prsr-subdirect
Let $\varphi(r) = (r + P_1, \dots, r + P_n)$. This is a ring map with kernel $P_1 \cap \dots \cap P_n$. Every prime contains some $P_i$ by @lem:prsr-minimal-exist, so the kernel is $\operatorname{Nil}_*(R)$, which is $0$ by @prop:prsr-semiprime. So $R \cong \varphi(R)$. Each $R/P_i$ is a prime ring by @prop:prsr-elements.
:::

::: solution exr:prsr-reduced-minimal
First, if $xy = 0$, then $(yx)^2 = y (xy) x = 0$, so $yx = 0$, and $(xry)^2 = xr (yx) ry = 0$, so $xry = 0$ for every $r$.

Next, if $s_1 s_2 \cdots s_k = 0$, then $s_1 r_1 s_2 r_2 \cdots r_{k-1} s_k = 0$ for all $r_i$. By induction on $j$, the element $s_1 r_1 \cdots r_{j-1} s_j \cdot s_{j+1} \cdots s_k$ is $0$: apply the first step to $x = s_1 r_1 \cdots r_{j-1} s_j$ and $y = s_{j+1} \cdots s_k$ with $r = r_j$.

Let $T$ be the set of products $s_1 \cdots s_k$, $k \geq 1$, of elements of $R \setminus P$. Suppose $s_1 \cdots s_k = 0$. Since $R \setminus P$ is an m-system, we can choose $r_1, r_2, \dots$ one after another with $s_1 r_1 s_2 \notin P$, then $s_1 r_1 s_2 r_2 s_3 \notin P$, and so on. Then $s_1 r_1 \cdots r_{k-1} s_k \notin P$, but it is $0$ by the second step. So $0 \notin T$.

$T$ is closed under products, so it is an m-system, and $1 \in T$. By @lem:prsr-avoid with $I = 0$, there is a prime $Q$ with $Q \cap T = \emptyset$. Since $R \setminus P \subseteq T$, we get $Q \subseteq P$, and $Q = P$ since $P$ is minimal. So $P \cap T = \emptyset$: if $a, b \notin P$, then $ab \in T$, so $ab \notin P$. Thus $R/P$ is a ring $\neq 0$ without zero divisors, a domain.
:::

::: solution exr:prsr-lean
```lean
example {R : Type*} [Ring R] (P : TwoSidedIdeal R)
    (hP : ∀ a b : R, (∀ r : R, a * r * b ∈ P) → a ∈ P ∨ b ∈ P)
    (I J : TwoSidedIdeal R) (hIJ : ∀ x ∈ I, ∀ y ∈ J, x * y ∈ P) :
    (∀ x ∈ I, x ∈ P) ∨ (∀ y ∈ J, y ∈ P) := by
  by_contra h
  push_neg at h
  obtain ⟨⟨a, ha, haP⟩, ⟨b, hb, hbP⟩⟩ := h
  have key : ∀ r : R, a * r * b ∈ P := fun r => by
    rw [mul_assoc]
    exact hIJ a ha (r * b) (J.mul_mem_left r b hb)
  rcases hP a b key with h | h
  · exact haP h
  · exact hbP h
```

The proof follows the steps from 2 to 3 and from 3 to 1 in @prop:prsr-elements: $r b$ lies in $J$, so $a r b = a (r b)$ is a product of an element of $I$ and an element of $J$.
:::
