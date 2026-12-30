---
title: Solutions
---

## Check yourself

::: answer chk:oreq-opening
1. $\partial^2 x = \partial (x \partial + 1) = (x \partial + 1) \partial + \partial = (x \partial + 2) \partial$.
2. $x^{-1} = (x^2 \partial)^{-1} (x \partial - 1)$, since $(x \partial - 1) x = x^2 \partial$. Also $\partial^{-1} = (x^2 \partial)^{-1} x^2$.
3. $a b = a \cdot b = 1 \cdot a b$, so $a b$ is a nonzero common left multiple.
:::

::: answer chk:oreq-localization
1. For $r \in R$ and a unit $s$, take $s' = 1$ and $r' = r s^{-1}$. If $r s = 0$, then $r = 0$, so $1 \cdot r = 0$. The identity map of $R$ satisfies the three conditions of @def:oreq-left-fractions: $r = 1^{-1} r$, and the kernel $0$ is the set of $r$ with $s r = 0$. By part 3 of @thm:oreq-localization, $\varphi$ is an isomorphism.
2. $t r = r t$, so $(t, r)$ is an Ore pair for $(r, t)$. Then $[s, r] \cdot [t, u] = [t s, r u]$ by @eq:oreq-product.
3. $m' = e_3 + e_5$, since $e_j x^2 = e_{j-2}$ for $j \geq 3$.
:::

::: answer chk:oreq-modules
1. $S^{-1} M \cong \mathbb{Z}/3$. The map $[2^n, m] \mapsto 2^{-n} m$ modulo $3$ respects the relation, since $2$ is a unit modulo $3$, and it is onto. If $2^{-n} m \equiv 0$ modulo $3$, then $m \in \{0, 3\}$ and $2 m = 0$, so $[2^n, m] = [2^{n+1}, 2 m] = 0$.
2. $J = Q$ has the preimage $R$. $J = 0$ has the preimage $\ker \varphi$.
3. $\varphi(2) = 2$ is a unit of $\mathbb{Z}/3$, so $Q \varphi(I) = \mathbb{Z}/3 = Q$.
:::

::: answer chk:oreq-ore-domains
1. For nonzero $a, b$ in a division ring $D$, $D a \cap D b = D \neq 0$. The identity map $D \to D$ is a division ring of left fractions, since $d = 1^{-1} d$. By the uniqueness in @thm:oreq-ore, it is the only one.
2. Take $w = x a = y b \neq 0$. Then $z w = u c \neq 0$ for some $z, u$, and $z w = z x a = z y b$ lies in $R a \cap R b \cap R c$.
3. $R a \cap R b = 0$ in $k\langle a, b \rangle$, by @exr:oreq-free-not-ore. The proof then gives a chain of left ideals that does not stop.
:::

::: answer chk:oreq-jategaonkar
1. Two elements $f, g$ of $k[x]$ satisfy $f g - g f = 0$, and $x y - y x$ is not $0$ in $k\langle x, y \rangle$. So the map from the free algebra is not one to one.
2. The step $b c = c b$. Without it, $b c$ need not lie in $R b$, and the left side is not in $R a \cap R b$.
3. The elements of $R a b$ are combinations of words that end in $a b$, and those of $R a b^2$ of words that end in $a b b$. No word ends in both.
:::

::: answer chk:oreq-weyl-division-ring
1. $x \partial^{-1} = (\partial^2)^{-1} (x \partial + 2)$, since $\partial^2 x = (x \partial + 2) \partial$.
2. $(x^{-1} \partial - x^{-2}) x = x^{-1} (x \partial + 1) - x^{-1} = \partial$.
3. Yes. $\partial^p$ is central in $A_1(k)$ by @prop:weya-centre. If $z$ commutes with $s$ and $r$, then $z s^{-1} = s^{-1} z$, so $z$ commutes with $s^{-1} r$. So the center of $D_1(k)$ is larger than $k$.
:::

::: answer chk:oreq-free-embeds
1. $(s t)(s t) = s \sigma(s) t^2 = s^3 t^2$ and $t (s t) = \sigma(s) t^2 = s^2 t^2$.
2. $(s t) \, t \, (s t)$: first $(s t) t = s t^2$, then $(s t^2)(s t) = s \sigma^2(s) t^3 = s^5 t^3$.
3. The new ring is the polynomial ring $K[t]$. It is a commutative domain, so $a b \in R a \cap R b$ is not $0$. It is left and right Ore.
:::

::: answer chk:oreq-malcev
1. $a x = 12 = b y$. From $c x = 24 = 3 d$ we get $d = 8$, and from $a u = 4 = 4 v$ we get $v = 1$. Then $c u = 8 = d v$.
2. A left Ore domain is a subring of its division ring of left fractions, by @thm:oreq-ore. So the argument with group elements applies.
:::

## Exercises

::: solution exr:oreq-x-d2
By induction, $\partial^n x = x \partial^n + n \partial^{n-1}$: indeed $\partial^{n+1} x = \partial x \partial^n + n \partial^n = x \partial^{n+1} + (n + 1) \partial^n$. So $\partial^3 x = (x \partial + 3) \partial^2$, and $u = \partial^3$, $v = x \partial + 3$ work. With $r = x$ and $s = \partial^2$ in @eq:oreq-move, $s' = \partial^3$ and $r' = x \partial + 3$, so $x \partial^{-2} = (\partial^3)^{-1} (x \partial + 3)$.
:::

::: solution exr:oreq-central
For $r \in R$ and $s \in S$, $s r = r s$, so $s' = s$ and $r' = r$ give the Ore condition. If $r s = 0$, then $s r = r s = 0$, so $s' = s$ works.
:::

::: solution exr:oreq-matrices
The matrices $n I$ are central and $S$ is multiplicative, so $S$ is a left denominator set by @exr:oreq-central. Let $\iota : M_2(\mathbb{Z}) \to M_2(\mathbb{Q})$ be the inclusion. Then $\iota(n I)$ has the inverse $\frac1n I$. For $A \in M_2(\mathbb{Q})$, let $n$ be a common denominator of its entries. Then $n A \in M_2(\mathbb{Z})$ and $A = (n I)^{-1} (n A)$. The kernel of $\iota$ is $0$, and $n I \cdot r = 0$ forces $r = 0$. So $\iota$ is a ring of left fractions, and part 3 of @thm:oreq-localization gives $S^{-1} R \cong M_2(\mathbb{Q})$.
:::

::: solution exr:oreq-free-not-ore
The words form a basis. If $f = \sum c_w w$, then $f a = \sum c_w\, w a$ is a combination of words that end in $a$. In the same way, the elements of $R b$ are combinations of words that end in $b$. No word ends in both letters, so an element of $R a \cap R b$ has all coefficients $0$. On the right, $a R$ and $b R$ consist of combinations of words that begin with $a$ and with $b$.
:::

::: solution exr:oreq-same-fraction
$\varphi(t) \varphi(s) = \varphi(t s)$, and $\varphi(s)$ and $\varphi(t s)$ are units. So $\varphi(t) = \varphi(t s) \varphi(s)^{-1}$ is a unit. Then $\varphi(t s)^{-1} \varphi(t r) = \varphi(s)^{-1} \varphi(t)^{-1} \varphi(t) \varphi(r) = \varphi(s)^{-1} \varphi(r)$, which by @eq:oreq-class says $[t s, t r] = [s, r]$. The relation shows it directly: the witnesses $1$ and $t$ give $1 \cdot t s = t \cdot s \in S$ and $1 \cdot t r = t \cdot r$.
:::

::: solution exr:oreq-units
If $s r = 0$ with $s \in S$, then $s \neq 0$, so $r = 0$. By @prop:oreq-common-denominator, $\varphi$ is one to one, so $s^{-1} r = 0$ only for $r = 0$. Let $r, u \neq 0$ and $s, t \in S$. By @eq:oreq-product, $s^{-1} r \cdot t^{-1} u = (t' s)^{-1} r' u$ with $t' r = r' t$. Here $t' \neq 0$, so $t' r \neq 0$, so $r' \neq 0$ and $r' u \neq 0$. So $Q$ is a domain.

If $u r = w \in S$, then $\varphi(w)^{-1} \varphi(u)$ is a left inverse of $\varphi(r)$. In a domain a left inverse is an inverse: $y x = 1$ gives $(x y - 1) x = 0$, so $x y = 1$. So $\varphi(r)$ and $s^{-1} r$ are units. Conversely, if $s^{-1} r$ is a unit, so is $\varphi(r)$. Write its inverse as $w^{-1} u$. Then $\varphi(u r) = \varphi(w)$, so $u r = w \in S$.
:::

::: solution exr:oreq-plid
Let $a, b \neq 0$ with $R a \cap R b = 0$, and write $R a + R b = R d$, with $a = u d$, $b = v d$ and $d = p a + q b$. If $x u = y v$, then $x a = y b \in R a \cap R b = 0$, so $x = 0$. Hence $R u \cap R v = 0$. From $d = (p u + q v) d$ we get $1 = p u + q v$. Put $e = p u$ and $f = q v$. Then $e f = e - e^2$ lies in $R v \cap R u = 0$, so $e^2 = e$ and $e \in \{0, 1\}$. If $e = 0$, then $1 = f \in R v$, so $u \in R u \cap R v$, and $u \neq 0$ since $a = u d \neq 0$, a contradiction. If $e = 1$, then $1 = e \in R u$, so $v \in R u \cap R v$, and $v \neq 0$ since $b = v d \neq 0$, also a contradiction.
:::

::: solution exr:oreq-left-not-right
The proofs of associativity and of the domain property in @sec:oreq-free-embeds use only that $\sigma$ is a one to one ring homomorphism. So does the division of @prop:oreq-one-sided: if $f$ has the leading term $a t^m$ and $g$ the leading term $b t^n$ with $m \geq n$, then $f - a \sigma^{m-n}(b)^{-1} t^{m-n} g$ has degree less than $m$. So every left ideal is principal, and $R$ is a left Ore domain by @prop:oreq-noetherian-domain.

Now $t \sum f_i t^i = \sum \sigma(f_i) t^{i+1}$ and $b t \sum g_i t^i = \sum b \sigma(g_i) t^{i+1}$. If they are equal, then $\sigma(f_i) = b \sigma(g_i)$ for all $i$. If some $g_i \neq 0$, then $b = \sigma(f_i g_i^{-1}) \in \sigma(K)$, which is false. So all $g_i = 0$, and the intersection is $0$. Since $t, b t \neq 0$, $R$ is not right Ore.
:::

::: solution exr:oreq-opposite
Write $r * s = s r$ for the product of $R^{\mathrm{op}}$. The equation $s' r = r' s$ reads $r * s' = s * r'$, which is the right Ore condition in $R^{\mathrm{op}}$. The statement "$r s = 0$ gives $s' r = 0$" reads "$s * r = 0$ gives $r * s' = 0$", which is right reversibility in $R^{\mathrm{op}}$. For a domain, $R a = \{ a * x : x \in R \}$, so $R a \cap R b$ in $R$ is $a * R \cap b * R$ in $R^{\mathrm{op}}$.
:::

::: solution exr:oreq-intermediate
$T$ is a domain, since it lies in a division ring. Every element of $D$ is $s^{-1} r$ with $r, s \in R \subseteq T$ and $s \neq 0$. So the inclusion $T \to D$ is a left division ring of fractions of $T$. By @thm:oreq-ore, $T$ is a left Ore domain, and $D$ is its division ring of left fractions.
:::

::: solution exr:oreq-directed-union
Nonzero $a, b \in R$ lie in some $R_i$ and $R_j$, so both lie in some $R_l$. Then $a b \neq 0$, since $R_l$ is a domain. Also $R_l a \cap R_l b \neq 0$, and it lies in $R a \cap R b$.
:::

::: solution exr:oreq-noetherian-reversible
Let $r s = 0$ with $s \in S$. The left ideals $A_n = \{ x : x s^n = 0 \}$ form a chain $A_1 \subseteq A_2 \subseteq \cdots$, so $A_N = A_{N+1}$ for some $N$. The Ore condition for $r$ and $s^N$ gives $s' r = r' s^N$ with $s' \in S$. Then $r' s^{N+1} = s' r s = 0$, so $r' \in A_{N+1} = A_N$. Hence $s' r = r' s^N = 0$.
:::

::: solution exr:oreq-compute
The test `TestHundredMultiples` puts each of the $10$ monomials of $B_3$ into $a$ with probability $\frac25$, with a coefficient in $\{-2, -1, 1, 2\}$, and the same for $b$. With its generator, the least $m$ was $3$ for $4$ pairs, $4$ for $5$ pairs, $5$ for $12$ pairs and $6$ for $79$ pairs. Other random choices give other counts. The bound $6$ always holds: pairs in $B_6 \times B_6$ give $2 \cdot 28 = 56$ unknowns, and $p a - q b$ lies in $B_9$, of dimension $55$. A nonzero solution has $p, q \neq 0$, since $A_1(\mathbb{Q})$ is a domain.
:::

::: solution exr:oreq-finite-dim
Let $a \neq 0$. The map $x \mapsto x a$ is $k$-linear and one to one, since $R$ is a domain. $R$ has finite dimension, so the map is onto, and $x a = 1$ for some $x$. In the same way, $a y = 1$ for some $y$. Then $x = x a y = y$, so $a$ is a unit.
:::

::: solution exr:oreq-countable
By @thm:talg-universal there is an algebra homomorphism $\varphi$ from $k\langle x_1, x_2, \dots \rangle$ with $\varphi(x_i) = a b^i$. It sends the word $x_{i_1} \cdots x_{i_m}$ to the word $a b^{i_1} a b^{i_2} \cdots a b^{i_m}$. That word gives back $m$, the number of letters $a$, and each $i_j$, the number of letters $b$ after the $j$-th $a$. So $\varphi$ sends distinct words to distinct words, and it is one to one. If $c, d$ in a domain generate a free algebra, then the elements $c d^i$ generate a free algebra on countably many letters.
:::

::: solution exr:oreq-lean
```lean
example {R : Type*} [CommRing R] [IsDomain R] :
    OreLocalization.OreSet (nonZeroDivisors R) where
  ore_right_cancel r₁ r₂ s h := ⟨s, by rw [mul_comm (s : R) r₁, mul_comm (s : R) r₂, h]⟩
  oreNum r _ := r
  oreDenom _ s := s
  ore_eq r s := by rw [mul_comm]
```

With $r = r_1 - r_2$, the field `ore_right_cancel` is left reversibility. The proof does not use `IsDomain`. Mathlib proves the same for every commutative monoid in the instance `OreLocalization.oreSetComm`.
:::
