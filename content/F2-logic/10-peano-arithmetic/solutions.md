---
title: Solutions
---

## Check yourself

::: answer chk:pa-two-kinds
1. The successor is injective on $\mathbb{N}$ and maps $\infty$ to itself, so it is injective, and $0$ is not a value. The induction axiom fails: $\mathbb{N}$ contains $0$ and is closed under $s$, but it misses $\infty$.
2. The sentence is $\bigl( (0 = 0 \vee \exists y \, (0 = S(y))) \wedge \forall x \, (\varphi(x) \to \varphi(S(x))) \bigr) \to \forall x \, \varphi(x)$. It is true in $\mathfrak{N}$ because its conclusion is true: each $n$ is $0$ or $m + 1$.
3. With parameters $\bar{b}$, the sentence $\mathrm{I}_\varphi$ starts with $\forall \bar{y}$, and it is true in $\mathfrak{N}$, so it holds in $\mathfrak{M}$ for each choice of $\bar{b}$. If $\varphi(x, \bar{b})$ defined the set $S$, it would hold at $0$ and pass from $x$ to $S(x)$, so $\mathrm{I}_\varphi$ would make it hold at $c$.
:::

::: answer chk:pa-axioms
1. $\bar{1} + \bar{1} = \bar{1} + S(0) = S(\bar{1} + 0)$ by Q5, and $S(\bar{1} + 0) = S(\bar{1}) = \bar{2}$ by Q4.
2. Q1 fails, since $S(-1) = 0$. Q8 does not give the order: $x + S(z) = y$ has the solution $z = y - x - 1$ in $\mathbb{Z}$ for all $x$ and $y$, so Q8 would make $x < y$ true for each pair.
3. $\mathrm{I}_\varphi$ is $\forall y \, \bigl( (y + 0 = 0 + y \wedge \forall x \, (y + x = x + y \to y + S(x) = S(x) + y)) \to \forall x \, (y + x = x + y) \bigr)$. For a fixed $y$ in a model it speaks about the set of the $x$ that commute with $y$.
:::

::: answer chk:pa-proves
1. The axiom $\mathrm{I}_\varphi$ for $\varphi(x)$ equal to $0 + x = x$, with no parameters.
2. $x \neq 0 \wedge \forall d < S(x) \; \bigl( (\exists w < S(x) \; (d \cdot w = x) \wedge d \neq \bar{1}) \to \exists v < d \; (d = v + v) \bigr)$.
3. It is not bounded, because $\forall x$ is not bounded. It is true in $\mathfrak{N}$. $\mathsf{PA}$ proves it by @prop:pa-division, since the quotient $q$ satisfies $q \leq x$.
:::

::: answer chk:pa-nonstandard
1. $c \neq 0$, so $c = S(d)$ by Q3, and $d = c - \bar{1}$. If $d$ were standard, so would be $c = S(d)$. So there is no least nonstandard element.
2. If $a = \bar{m}$ and $b = \bar{n}$, then $a + b = \overline{m + n}$ by @prop:pa-numerals.
3. No. $c \cdot c = c \cdot (c - \bar{1}) + c$ by Q7, and $c \cdot (c - \bar{1}) \geq c - \bar{1}$ is nonstandard. So $c \cdot c$ lies a nonstandard distance above $c$, as in the proof of @thm:pa-order-type.
:::

::: answer chk:pa-overspill
1. Let $\varphi(x)$ be $x \cdot x < d$, with the parameter $d$. For standard $n$, $\bar{n} \cdot \bar{n} = \overline{n^2}$ is standard and so lies below $d$. By overspill, $\varphi[c]$ holds for some nonstandard $c$.
2. Without $y \neq 0$ the witness $y = 0$ works for each $x$, since each $z$ divides $0$. Then $d = 0$ would not be nonstandard.
3. The even elements are defined by $\exists y \, (x = y + y)$. The set of standard even elements is not definable: if $\psi$ defined it, then $\psi(x) \vee \exists y \, (x = S(y) \wedge \psi(y))$ would define the standard part, against @prop:pa-standard-not-definable.
:::

::: answer chk:pa-presburger
1. Yes: $\exists z \, (x = z + z + z + S(0))$.
2. No. If the primes were periodic from $N$ with period $p$, take a prime $q \geq N$. Then $q + p$, $q + 2p$, $\dots$ would all be prime. But $q + qp = q(1 + p)$ is not prime.
3. To get $n^2 + p < (n + 1)^2$ we need $p < 2n + 1$, which holds when $n \geq p$.
:::

::: answer chk:pa-independent
1. $35 = 2^5 + 2 + 1 = 2^{2^2 + 1} + 2 + 1$. So $\beta_2(35) = 3^{3^3 + 1} + 3 + 1 = 3^{28} + 4 = 22\,876\,792\,454\,965$.
2. $2 = 2^1$ becomes $3$, so $g_1 = 2$. In base $3$, $2$ is a digit, so $g_2 = 1$ and $g_3 = 0$.
3. By @cor:henk-strong-completeness, $\mathsf{PA} \not\models$ the sentence. So some model of $\mathsf{PA}$ satisfies its negation. In that model, the Goodstein sequence from some element never reaches $0$.
:::

## Exercises

::: solution exr:pa-numerals
1. $\bar{2} + \bar{2} = S(\bar{2} + \bar{1})$ by Q5, $\bar{2} + \bar{1} = S(\bar{2} + 0)$ by Q5, and $\bar{2} + 0 = \bar{2}$ by Q4. So $\bar{2} + \bar{2} = S(S(\bar{2})) = \bar{4}$. Next, $\bar{2} \cdot \bar{2} = \bar{2} \cdot \bar{1} + \bar{2}$ by Q7, $\bar{2} \cdot \bar{1} = \bar{2} \cdot 0 + \bar{2}$ by Q7, $\bar{2} \cdot 0 = 0$ by Q6, and $0 + \bar{2} = \bar{2}$ by Q5 and Q4 twice. So $\bar{2} \cdot \bar{2} = \bar{2} + \bar{2} = \bar{4}$.
2. If $S(0) = S(\bar{2})$, then $0 = \bar{2} = S(\bar{1})$ by Q2, against Q1.
3. With $z = \bar{1}$: $\bar{1} + S(\bar{1}) = S(\bar{1} + \bar{1}) = S(\bar{2}) = \bar{3}$ by Q5 and the computation of @chk:pa-axioms. By Q8, $\bar{1} < \bar{3}$.
:::

::: solution exr:pa-bounded
1. The first and second are bounded: the second is $\forall y < x \; (y + y < x + x)$. The third is not, since the bound $y$ is the bound variable. The fourth is not.
2. $\exists z < S(y) \; (x \cdot z = y)$; $\exists y < S(x) \; (y \cdot y = x)$. For the greatest common divisor: $z$ divides $x$ and $y$, and each $w < S(x + y)$ that divides $x$ and $y$ divides $z$, where "divides" is the first formula.
3. The sentence is bounded and true in $\mathfrak{N}$, with $y = 3$. By @prop:pa-delta-zero-absolute, $\mathsf{Q}$ proves it.
:::

::: solution exr:pa-periodic
1. Periodic from $0$ with period $3$; definable by $\exists y \, (x = y + y + y)$.
2. Periodic from $0$ with period $10$; definable.
3. Not periodic, by the answer to @chk:pa-presburger; not definable.
4. Periodic from $10$ with period $1$; definable.
5. Not periodic: the gap between $2^k$ and $2^{k + 1}$ grows. Not definable, by @prop:dfn-presburger-periodic.
:::

::: solution exr:pa-successor
1. For $x = 0$, $S(0) \neq 0$ by Q1. If $S(S(x)) = S(x)$, then $S(x) = x$ by Q2. So the step holds, and induction gives the claim.
2. If $x + y = x$ and $y = S(z)$, then $x + S(z) = x$, so $x < x$ by Q8, against part 1 of @prop:pa-order. So $y = 0$ by Q3. If $x + y = 0$ and $y = S(z)$, then $S(x + z) = 0$, against Q1. So $y = 0$, and $x = x + 0 = 0$.
3. In the model of @prop:pa-q-not-commutative, $a + \bar{1} = a$ and $\bar{1} \neq 0$.
:::

::: solution exr:pa-q-model
1. For $x = a$, $y = 3$: $a \cdot 4 = a$, and $a \cdot 3 + a = a + a = a$. For $x = 2$, $y = b$: $2 \cdot S(b) = 2 \cdot b = b$, and $2 \cdot b + 2 = b + 2 = b$.
2. $0 + a = a$ and $0 + b = b$, so yes. Multiplication is not commutative: $a \cdot b = a$ and $b \cdot a = b$.
3. Take $\varphi(x, y)$ equal to $y + x = x + y$. With $y = a$, it holds at $0$, since $a + 0 = a = 0 + a$. If $a + n = n + a$ for $n \in \mathbb{N}$, then both sides are $a$ at $n + 1$ too; and for new $x$ the step holds since $S(x) = x$. But it fails at $x = b$. So $\mathrm{I}_\varphi$ is false.
:::

::: solution exr:pa-sigma-one
1. The witness is $x = 4$: $16 = 8 + 8$. The formula $\bar{4} \cdot \bar{4} = \bar{2} \cdot \bar{4} + \bar{8}$ is bounded and true, so $\mathsf{Q}$ proves it, and so it proves $\sigma$.
2. In the model of @prop:pa-q-not-commutative, $S(a) = a$. So that model of $\mathsf{Q}$ satisfies the sentence, and $\mathsf{Q}$ does not prove its negation. So $\mathsf{Q}$ proves each true $\Sigma_1$ sentence but does not refute each false one.
3. Yes, by @exr:pa-successor.
:::

::: solution exr:pa-no-sup
1. Each nonstandard $c$ is an upper bound of the standard part (@prop:pa-standard-initial), and so is $c - \bar{1}$, which is nonstandard by @chk:pa-nonstandard. So no upper bound is least. A standard element is no upper bound, since its successor is standard.
2. If $c$ were least, $c - \bar{1}$ would be smaller and nonstandard.
3. The least number principle applies only to sets defined by a formula. The set of nonstandard elements is not definable (@prop:pa-standard-not-definable).
:::

::: solution exr:pa-descending
1. Let $c_{k + 1}$ be the $d$ of the proof of @thm:pa-order-type for $c = c_k$: $c_k = d + d$ or $c_k = d + d + \bar{1}$. The proof shows that $c_{k + 1}$ is nonstandard and in a lower block.
2. Let $c_{k + 1}' = c_k' + c_k'$, starting with $c_0' = c$.
3. In $\mathbb{N}$ the set of the terms of the sequence has a least element, which ends the sequence. In $\mathfrak{M}$ the set $\{c_0, c_1, \dots\}$ is not definable, so the least number principle does not apply to it.
:::

::: solution exr:pa-goodstein-hand
1. $35 = 2^{2^2 + 1} + 2 + 1$ and $100 = 2^6 + 2^5 + 2^2 = 2^{2^2 + 2} + 2^{2^2 + 1} + 2^2$.
2. $5 = 2^2 + 1$ gives $3^3 + 1 - 1 = 27$. In base $3$, $27 = 3^3$ gives $4^4 - 1 = 255$. In base $4$, $255 = 3 \cdot 4^3 + 3 \cdot 4^2 + 3 \cdot 4 + 3$ gives $3 \cdot 125 + 3 \cdot 25 + 3 \cdot 5 + 3 - 1 = 467$. So the sequence starts $5, 27, 255, 467$.
3. For $m \geq 4$ the leading term of $m$ is $2^e$ with $e \geq 2$, and it becomes $3^{\beta_2(e)} \geq 3^e \geq 2^e + 2$. The other terms do not shrink. So $\beta_2(m) \geq m + 2$ and $g_1 \geq m + 1$.
:::

::: solution exr:pa-compute
1. The sequences are $1, 0$; $2, 2, 1, 0$; and $3, 3, 3, 2, 1, 0$. From $4$ the first terms are $4, 26, 41, 60, 83, 109, 139, 173, 211, 253, 299, 348, \dots$; for instance $41 = 2 \cdot 4^2 + 2 \cdot 4 + 1$ in base $4$.
2. The first term above $10^4$ is $g_{88} = 10\,085$, written in base $90$. The first term above $10^5$ is $g_{305} = 100\,465$, in base $307$.
3. The list is $0$, $1$ and the primes below $100$. For $x = 0$ there is no $y < 0$, and for $x = 1$ the only product is $0 \cdot 0 = 0$. So the formula is true at both, and "prime" needs the extra conjunct $\bar{1} < x$.
:::

::: solution exr:pa-arith-laws
1. Induction on $z$: for $z = 0$ use Q4. If $x + S(z) = y + S(z)$, then $S(x + z) = S(y + z)$ by Q5, and $x + z = y + z$ by Q2.
2. First the distributive law $x \cdot (y + z) = x \cdot y + x \cdot z$, by induction on $z$, with Q6, Q7 and associativity of $+$. Then $0 \cdot x = 0$ by induction on $x$. Then $S(x) \cdot y = x \cdot y + y$ by induction on $y$: the step is $S(x) \cdot S(y) = S(x) \cdot y + S(x) = x \cdot y + y + S(x) = x \cdot y + x + S(y) = x \cdot S(y) + S(y)$, by the laws of $+$. Commutativity follows by induction on $y$ from these two, as in @prop:pa-add-commutative. Associativity follows by induction on $z$ with the distributive law.
3. If $x + S(u) = y$, then $(x + z) + S(u) = y + z$ by the laws of $+$. For the product, $y \cdot z = (x + S(u)) \cdot z = x \cdot z + S(u) \cdot z$, and $S(u) \cdot z = u \cdot z + z$ with $z = S(v)$, so $S(u) \cdot z = S(u \cdot z + v)$ and $x \cdot z < y \cdot z$.
:::

::: solution exr:pa-underspill
1. If $\varphi$ failed at standard elements beyond each bound, let $\chi(x)$ be $\exists y \, (x \leq y \wedge \neg \varphi(y, \bar{b}))$. Then $\chi$ holds at each standard element. By overspill $\chi$ holds at some nonstandard $c$, so $\neg \varphi$ holds at some $y \geq c$, which is nonstandard. This contradicts the assumption.
2. Let $\chi(x)$ be the formula of the hint. It holds at each standard $\bar{n}$, by a standard $y \geq \bar{n}$. By overspill it holds at some nonstandard $c$, and then $\varphi$ holds at some $y \geq c$, which is nonstandard.
:::

::: solution exr:pa-nonstandard-prime
1. For each $n$ there is a prime $q > n$ in $\mathbb{N}$, so the $\Sigma_1$ sentence is true in $\mathfrak{N}$, with a bounded matrix. By @prop:pa-delta-zero-absolute, it holds in $\mathfrak{M}$.
2. Let $\varphi(x)$ be $\exists p \, (x < p \wedge \pi(p))$. It holds at each standard element by part 1. By overspill it holds at a nonstandard $c$, which gives a prime $p > c$ of $\mathfrak{M}$, and $p$ is nonstandard.
3. If $d$ divides $p$ with $d \neq \bar{1}, p$, then $p = d \cdot w$ with $d, w < p$, which $\pi(p)$ excludes. A standard $\bar{n}$ with $n \geq 2$ is not $p$ and not $\bar{1}$, so it does not divide $p$.
:::

::: solution exr:pa-divisible-induction
1. For $x = 0$ take $y = \bar{1}$. If $y$ works for $x$, then $y \cdot S(x)$ works for $S(x)$: each $z \leq x$ divides $y$, and $S(x)$ divides $y \cdot S(x)$.
2. Take $x$ nonstandard and a witness $y$. Each standard $\bar{n}$ with $n \geq 1$ is at most $x$, so it divides $y$. As in the proof of @prop:pa-divisible-element, $y$ is nonstandard.
3. If $\bar{n}$ with $n \geq 2$ divided $k d + \bar{1}$, then, since it divides $k d$, it would divide $\bar{1}$.
:::

::: solution exr:pa-order-only
1. By @exr:dfn-ehrenfeucht, $\mathbb{N} + \mathbb{Z} \equiv (\mathbb{N}, <)$, so it is a model of $\operatorname{Th}(\mathbb{N}, <)$. Its nonstandard elements are those of the copy of $\mathbb{Z}$, which form one block.
2. The steps "no least block", "no greatest block" and "density" use $d$ with $c = d + d$ or $d + d + 1$, the element $c + c$, and $a + f$. All of them use addition. In $\mathbb{N} + \mathbb{Z}$ the one block is least and greatest, so the first two fail.
3. Yes. Duplicator wins the game of $n$ rounds on $\mathbb{N} + \mathbb{Z}$ and $\mathbb{N} + \mathbb{Z} + \mathbb{Z}$ by the strategy for $\mathbb{N}$ and $\mathbb{N} + \mathbb{Z}$. Two points in different blocks are at a distance larger than $2^n$, and so look the same as two points far apart in one block.
:::

::: solution exr:pa-paris-harrington
Assume that for $n$, $k$ and $m$ each $N$ has a bad coloring $C_N$: no set $H \subseteq \{1, \dots, N\}$ with $|H| \geq m$ and $|H| \geq \min H$ has its $n$-element subsets of one color. The colorings of the subsets of $\{1, \dots, N\}$ form a finitely branching tree under restriction, and König's lemma gives a coloring $C$ of the $n$-element subsets of $\mathbb{N}$ whose restriction to each $\{1, \dots, N\}$ is bad. By the infinite Ramsey theorem, $C$ has an infinite set $H$ of one color. Take the first $\max(m, \min H)$ elements of $H$, and $N$ their largest. This set is good for the restriction of $C$ to $\{1, \dots, N\}$, a contradiction. The hard half is the independence, which [@paris1977] proves with nonstandard models of $\mathsf{PA}$.
:::

::: solution exr:pa-kirby-paris
From $4$ in base $2$, $4 = 2^2$ gives the ordinal $\omega^{\omega}$. Then $26 = 2 \cdot 3^2 + 2 \cdot 3 + 2$ gives $\omega^2 \cdot 2 + \omega \cdot 2 + 2$, $41$ gives $\omega^2 \cdot 2 + \omega \cdot 2 + 1$, $60 = 2 \cdot 5^2 + 2 \cdot 5$ gives $\omega^2 \cdot 2 + \omega \cdot 2$, and $83 = 2 \cdot 6^2 + 6 + 5$ gives $\omega^2 \cdot 2 + \omega + 5$. The ordinals decrease. [@kirby1982] proves the independence with nonstandard models of $\mathsf{PA}$. One reason behind it: the function that sends $m$ to the number of steps from $m$ grows faster than each function that $\mathsf{PA}$ proves to be total.
:::

::: solution exr:pa-tennenbaum
Let $p_n$ be the $n$-th prime. For each $N$, the sentence that some $c$ has $p_n \mid c$ for $n \in A$, $n < N$ and $p_n \nmid c$ for $n \in B$, $n < N$ is true in $\mathfrak{N}$ and $\Sigma_1$. Written with a formula that lists $A$ and $B$ up to a bound, overspill gives one $c$ that works for all standard $n$. Let $C$ be the set of $n$ with $p_n \mid c$. Then $A \subseteq C$ and $C \cap B = \emptyset$. If $+^{\mathfrak{M}}$ were computable, then $c = q \cdot p_n + r$ with $r < p_n$ could be found by searching through $q$ and $r$, computing $q \cdot p_n$ as a sum of $p_n$ copies of $q$. So $C$ would be decidable, against the choice of $A$ and $B$. [@kaye1991] gives the details, including the formula that lists $A$ and $B$.
:::
