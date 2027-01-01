---
title: Nil ideals
---

In a PI-algebra, a nonzero nil one-sided ideal gives a nonzero nilpotent ideal. So a semiprime PI-algebra has no nonzero nil one-sided ideals.

## Algebras without a unit element

In this section and the next, an algebra need not have a $1$. A $k$-algebra is then, as in @sec:plyi-identities, a vector space over $k$ with a bilinear associative product. A left ideal of $A$ is a subspace $L$ with $AL \subseteq L$, and an ideal is a subspace $I$ with $AI \subseteq I$ and $IA \subseteq I$. For subspaces $M$ and $M'$, the product $MM'$ is the span of the products $uv$ with $u \in M$ and $v \in M'$, and $M^e$ is the product of $e$ copies of $M$. A subspace $M$ is nil if each of its elements is nilpotent, and nilpotent if $M^e = 0$ for some $e \geq 1$. For rings with $1$ these are the notions of A6, @def:jrad-nil-ideal.

If $L$ is a left ideal and $x \in L$, then $Ax = \{ ax : a \in A \}$ is a left ideal of $A$ inside $L$. If $A$ has no $1$, then $x$ need not lie in $Ax$.

::: lemma lem:plyi-nil (Nil left ideals) {lean="none: Mathlib has IsNilpotent but no polynomial identities"}
Let $A$ be a $k$-algebra, with or without $1$, that satisfies a polynomial identity. Suppose that $A$ has a nonzero nil left ideal $L$.

1. Then $A$ has a nonzero nilpotent left ideal.
2. Then $A$ has a nonzero nilpotent ideal.
:::

::: proof
1. We use induction on the degree $d$ of the identity. We have $A \neq 0$, so by @prop:plyi-linearization $A$ satisfies an identity
$$ h = x_1 x_2 \cdots x_m + \sum_{\sigma \neq \mathrm{id}} \alpha_\sigma \, x_{\sigma(1)} \cdots x_{\sigma(m)} $$
with $1 \leq m \leq d$. If $m = 1$, then $h = x_1$ and $A = 0$, which is false. So $m \geq 2$, and in particular $d \geq 2$. Collect the monomials of $h$ that begin with $x_1$:
$$ h = x_1 \, g(x_2, \dots, x_m) + h' , $$
where $g$ is multilinear in $x_2, \dots, x_m$ with the coefficient $1$ at $x_2 \cdots x_m$, and no monomial of $h'$ begins with $x_1$.

*An element of square zero.* Let $a \in L$ with $a \neq 0$, and let $s$ be least with $a^s = 0$. Then $s \geq 2$. Put $x = a^{s-1}$. Then $x \neq 0$, $x \in L$, and $x^2 = a^{2s-2} = 0$, since $2s - 2 \geq s$. Put $\lambda = Ax$, a left ideal of $A$ inside $L$. If $\lambda = 0$, then $kx$ is a left ideal, since $A(kx) = 0$, and $(kx)^2 = kx^2 = 0$. So $kx$ is a nonzero nilpotent left ideal. From now on let $\lambda \neq 0$.

*The identity on $\lambda$.* Let $b_2, \dots, b_m \in A$, and put $x_1 = x$ and $x_i = b_i x$ for $i \geq 2$ in $h$. In a monomial of $h'$, the variable $x_1$ comes right after some $x_i$ with $i \geq 2$. So the monomial contains the factor $b_i x \cdot x = 0$. Hence
$$ 0 = h(x, b_2 x, \dots, b_m x) = x \, g(b_2 x, \dots, b_m x) . $$
Multiply on the left by $b \in A$. So $u \, g(u_2, \dots, u_m) = 0$ for all $u, u_2, \dots, u_m \in \lambda$.

*A quotient of $\lambda$.* The left ideal $\lambda$ is closed under products, so it is an algebra without $1$. Let $T = \{ u \in \lambda : \lambda u = 0 \}$. This is an ideal of the algebra $\lambda$: if $u \in T$ and $v \in \lambda$, then $\lambda (vu) \subseteq \lambda u = 0$ and $\lambda (uv) = (\lambda u) v = 0$. The polynomial $g$ has constant term $0$, so $g(u_2, \dots, u_m) \in \lambda$, and the last paragraph shows that it lies in $T$. So the algebra $\lambda / T$ satisfies the identity $g$ of degree $m - 1 \leq d - 1$.

*Case $\lambda = T$.* Then $\lambda \lambda = 0$, and $\lambda$ is a nonzero nilpotent left ideal of $A$.

*Case $\lambda \neq T$.* The algebra $\lambda / T$ is not $0$, and it is nil, since $\lambda \subseteq L$. So $\lambda / T$ is a nonzero nil left ideal of itself, and it satisfies an identity of degree less than $d$. By induction, $\lambda / T$ has a nonzero nilpotent left ideal. Let $U$ be its preimage in $\lambda$. Then $U$ is a subspace with $\lambda U \subseteq U$, $U \not\subseteq T$, and $U^e \subseteq T$ for some $e \geq 1$.

We claim that $\lambda U$ is a nonzero nilpotent left ideal of $A$. It is a left ideal, since $A \lambda U \subseteq \lambda U$. It is not $0$: if $\lambda U = 0$, then every element of $U$ lies in $T$. Since $\lambda U \subseteq U$, we get $(\lambda U)^e \subseteq U^e \subseteq T$. So
$$ (\lambda U)^{e+1} \subseteq (\lambda U) \, T \subseteq \lambda \, (\lambda T) = 0 , $$
since $U \subseteq \lambda$ and $\lambda T = 0$ (@fig:plyi-nil). This proves part 1.

2. Let $N$ be a nonzero nilpotent left ideal, with $N^e = 0$, and let $I = N + NA$. Then $AI \subseteq N + NA$ and $IA \subseteq NA$, so $I$ is an ideal, and $I \neq 0$. Since $AN \subseteq N$, we have $NAN \subseteq NN$. So $I^2 \subseteq N^2 + N^2 A$, and by induction $I^j \subseteq N^j + N^j A$. Hence $I^e = 0$.
:::

::: figure fig:plyi-nil {fig=a18-plyi-nil width=0.8}
The sets in the proof of @lem:plyi-nil, part 1. The element $x$ of the nil left ideal $L$ has $x^2 = 0$. It need not lie in $\lambda = Ax$. The ideal $T$ of $\lambda$ is killed by $\lambda$ from the left. The preimage $U$ of a nilpotent left ideal of $\lambda / T$ has $U^e \subseteq T$, and then $(\lambda U)^{e+1} = 0$.
:::

The lemma does not say that $L$ is nilpotent. This can fail even in a commutative algebra.

::: example ex:plyi-nil-not-nilpotent (A nil ideal that is not nilpotent)
Let $A = k[x_1, x_2, \dots] / (x_1^2, x_2^2, \dots)$. The products $x_{i_1} \cdots x_{i_r}$ with $i_1 < \dots < i_r$ form a basis of $A$. Let $I$ be the ideal generated by all $x_i$. An element of $I$ is a combination of products of the $x_i$ with $i \leq n$ for some $n$. Its $(n+1)$-st power is a combination of products of $n + 1$ such letters, so each product repeats a letter and is $0$. So $I$ is nil. But $x_1 x_2 \cdots x_r \in I^r$ is not $0$, so $I^r \neq 0$ for every $r$. The algebra $A$ is commutative, so it satisfies $s_2$. As the lemma says, $A$ has nonzero nilpotent ideals, for example $x_1 A$, with $(x_1 A)^2 = x_1^2 A = 0$.
:::

## Semiprime PI-algebras

For a polynomial $f = \sum_w \alpha_w w$ let $f^{\mathrm{op}} = \sum_w \alpha_w \bar w$, where $\bar w$ is the word $w$ read backwards. In the opposite algebra $A^{\mathrm{op}}$, with the product $a * b = ba$, the value of a word $\bar w$ is the value of $w$ in $A$. So $A^{\mathrm{op}}$ satisfies $f^{\mathrm{op}}$ if $A$ satisfies $f$, and $f^{\mathrm{op}} \neq 0$ if $f \neq 0$.

::: proposition prop:plyi-semiprime (Semiprime PI-algebras) {lean="none: Mathlib has no semiprime rings that do not commute"}
Let $A$ be a $k$-algebra with $1$ that satisfies a polynomial identity.

1. If $A$ is semiprime, then every nil left ideal and every nil right ideal of $A$ is $0$.
2. Every nil left ideal and every nil right ideal of $A$ lies in the prime radical $\operatorname{Nil}_*(A)$.
:::

::: proof
1. Let $L$ be a nonzero nil left ideal. By @lem:plyi-nil, $A$ has a nonzero nilpotent left ideal. This is impossible by @prop:prsr-semiprime, part 4. A right ideal of $A$ is a left ideal of $A^{\mathrm{op}}$, with the same products. By part 5 of the same proposition, $A$ has no nonzero nilpotent right ideal. So $A^{\mathrm{op}}$ has no nonzero nilpotent left ideal, and it is semiprime by part 4. It satisfies $f^{\mathrm{op}}$, where $f$ is an identity of $A$. So the first case applies to $A^{\mathrm{op}}$.

2. Let $N = \operatorname{Nil}_*(A)$. By @thm:prsr-prime-radical, part 3, the ring $A / N$ is semiprime. It satisfies the identity of $A$, by part 4 of @prop:plyi-standard. The image of a nil left ideal of $A$ is a nil left ideal of $A / N$. By part 1 it is $0$, so the left ideal lies in $N$. Right ideals are handled in the same way.
:::

Part 2 of @thm:prsr-prime-radical shows that $\operatorname{Nil}_*(A)$ is a nil ideal. So for a PI-algebra $A$ with $1$, the prime radical is the largest nil left ideal, and also the largest nil right ideal.

::: check chk:plyi-nil

1. In @ex:plyi-nil-not-nilpotent, compute $(x_1 + x_2)^2$ and $(x_1 + x_2)^3$. For which fields $k$ is the square $0$?
2. In the proof of @lem:plyi-nil, why is $x$ not always in $\lambda = Ax$, and why does the proof not need it there?
3. Let $A = M_2(k)$. Which left ideals of $A$ are nil? Check @prop:plyi-semiprime for $A$.
:::
