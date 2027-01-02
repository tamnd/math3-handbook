---
title: Doubling the quaternions
---

The quasifields of Sections 6.3 to 6.6 keep the left distributive law and lose the right one. Section 6.8 goes the other way. It keeps both distributive laws and gives up only a part of the associative law. This section builds the algebra for it. We double an algebra with a conjugation, such as the quaternions, into an algebra of twice the dimension. The doubled product is not associative, but the norm stays multiplicative, and two weak forms of the associative law hold.

## Algebras with a conjugation

In this section $F$ is a field. An algebra over $F$ is a vector space over $F$ with a bilinear product and an element $1$ with $1x = x1 = x$. We do not ask that the product is associative. We identify $c \in F$ with $c \cdot 1$.

Let $Q$ be an associative algebra over $F$, and let $a \mapsto \bar a$ be an $F$-linear map of $Q$ into $Q$. We say that it is a conjugation of $Q$ if for all $a, b \in Q$:

1. $\bar{\bar a} = a$, and $\overline{a b} = \bar b \, \bar a$;
2. $t(a) = a + \bar a$ lies in $F$;
3. $N(a) = a \bar a$ lies in $F$, and $\bar a a = a \bar a$.

We call $t(a)$ the trace and $N(a)$ the norm of $a$. Here are the two examples that we need.

- Let $F$ have characteristic not $2$, and let $Q = (\alpha, \beta)_F$ be a quaternion algebra (@def:csa-quaternion-algebra), with $\bar x = x_0 - x_1 i - x_2 j - x_3 ij$. Then $t(x) = 2 x_0$, the norm is the norm of @eq:csa-norm, the first half of rule 1 is clear, and the second half is part 1 of @prop:csa-quaternion-norm. For $F = \mathbb{R}$ and $\alpha = \beta = -1$ this is $\mathbb{H}$, with $N(x) = x_0^2 + x_1^2 + x_2^2 + x_3^2$.
- Let $F$ be any field and $Q = M_2(F)$. For a matrix $a$ with rows $(a_{11}, a_{12})$ and $(a_{21}, a_{22})$, let $\bar a$ be the adjugate, with rows $(a_{22}, -a_{12})$ and $(-a_{21}, a_{11})$. Then $t(a)$ is the trace of $a$ and $N(a) = \det a$, and $\overline{ab} = \bar b \, \bar a$ is the rule for the adjugate of a product. This example works in characteristic $2$ too.

Three facts follow from the rules. First, the norm is multiplicative:
$$ N(ab) = a b \, \bar b \, \bar a = a \, N(b) \, \bar a = N(a) N(b) , $$
since $N(b)$ lies in $F$ and commutes with $a$. Second, $a^2 - t(a) a + N(a) = a^2 - (a + \bar a) a + \bar a a = 0$. Third, $t(uv) = t(vu)$. Indeed, put $\bar u = t(u) - u$ and $\bar v = t(v) - v$ into $\bar v \bar u$ and $\bar u \bar v$. The terms with a trace are the same in both, so $\bar v \bar u - \bar u \bar v = vu - uv$, and
$$ t(uv) - t(vu) = uv + \bar v \bar u - vu - \bar u \bar v = 0 . $$ {#eq:ndpl-trace-swap}
From rules 1 and 2 we also get the rule for a sum. Since $N(u + v) = (u + v)(\bar u + \bar v)$, and $v \bar u$ is the conjugate of $u \bar v$, we have
$$ N(u + v) = N(u) + N(v) + t(u \bar v) . $$ {#eq:ndpl-norm-sum}

## The doubled algebra

::: definition def:ndpl-doubling (Cayley-Dickson doubling) {lean="none: Mathlib has no Cayley-Dickson doubling and no octonions"}
Let $Q$ be an associative algebra over $F$ with a conjugation, and let $\gamma \in F$, $\gamma \ne 0$. The **Cayley-Dickson doubling** of $Q$ by $\gamma$ is the vector space $C = Q \oplus Q$ with the product
$$ (a, b)(c, d) = (a c + \gamma \, \bar d \, b, \ \ d a + b \, \bar c) . $$ {#eq:ndpl-doubling}
On $C$ we put $\overline{(a, b)} = (\bar a, -b)$ and $N(a, b) = N(a) - \gamma N(b)$.
:::

The product is bilinear, and $(1, 0)$ is a unit: $(1, 0)(c, d) = (c, d)$ and $(a, b)(1, 0) = (a, b)$. The elements $(a, 0)$ form a copy of $Q$, and we write $a$ for $(a, 0)$. Let $\ell = (0, 1)$. Then the rule gives
$$ b \ell = (0, b), \qquad \ell a = (0, \bar a) = \bar a \ell, \qquad \ell^2 = \gamma . $$
So $(a, b) = a + b \ell$, and $C$ has twice the dimension of $Q$.

::: theorem thm:ndpl-doubling (The doubled algebra) {lean="none: Mathlib has QuaternionAlgebra, but no Cayley-Dickson doubling and no octonions"}
Let $C$ be the Cayley-Dickson doubling of $Q$ by $\gamma$, and let $x, y \in C$.

1. $x + \bar x$ and $x \bar x = \bar x x = N(x)$ lie in $F$, and $\overline{x y} = \bar y \, \bar x$.
2. $N(x y) = N(x) N(y)$.
3. $\bar x (x y) = N(x) \, y = (y x) \bar x$.
4. $x (x y) = x^2 y$ and $(y x) x = y x^2$.
:::

The plan of the proof:

1. Parts 1 and 2 are computations with @eq:ndpl-doubling and the three facts on $Q$.
2. The first half of part 3 is a computation too.
3. The second half of part 3 follows from the first half by conjugation.
4. Part 4 follows from part 3, since $\bar x = t(x) - x$ and $x^2 = t(x) x - N(x)$.

::: proof
Let $x = (a, b)$ and $y = (c, d)$.

Part 1. We have $x + \bar x = (a + \bar a, 0) = t(a)$. With $c = \bar a$ and $d = -b$ in @eq:ndpl-doubling we get
$$ x \bar x = (a \bar a - \gamma \bar b b, \ -b a + b a) = N(a) - \gamma N(b) , \qquad \bar x x = (\bar a a - \gamma \bar b b, \ b \bar a - b \bar a) = N(x) . $$
Now $xy = (ac + \gamma \bar d b, \ da + b \bar c)$, so $\overline{xy} = (\bar c \bar a + \gamma \bar b d, \ -da - b \bar c)$. On the other side, $\bar y \bar x = (\bar c, -d)(\bar a, -b) = (\bar c \bar a + \gamma \bar b d, \ -b \bar c - d a)$. These agree.

Part 2. By @eq:ndpl-norm-sum and the first fact,
$$ N(a c + \gamma \bar d b) = N(a) N(c) + \gamma^2 N(d) N(b) + \gamma \, t(a c \, \bar b d) , $$
$$ N(d a + b \bar c) = N(d) N(a) + N(b) N(c) + t(d a c \, \bar b) , $$
where we used $\overline{\bar d b} = \bar b d$ and $\overline{b \bar c} = c \bar b$. So
$$ N(xy) = \big(N(a) - \gamma N(b)\big)\big(N(c) - \gamma N(d)\big) + \gamma \big( t(a c \bar b \cdot d) - t(d \cdot a c \bar b) \big) , $$
and the last bracket is $0$ by @eq:ndpl-trace-swap.

Part 3. Write $xy = (p, r)$ with $p = ac + \gamma \bar d b$ and $r = da + b \bar c$. Then $\bar x (x y) = (\bar a, -b)(p, r) = (\bar a p - \gamma \bar r b, \ r \bar a - b \bar p)$. Here $\bar r = \bar a \bar d + c \bar b$ and $\bar p = \bar c \bar a + \gamma \bar b d$. So
$$ \bar a p - \gamma \bar r b = N(a) c + \gamma \bar a \bar d b - \gamma \bar a \bar d b - \gamma c \, \bar b b = \big(N(a) - \gamma N(b)\big) c , $$
$$ r \bar a - b \bar p = N(a) d + b \bar c \bar a - b \bar c \bar a - \gamma b \bar b d = \big(N(a) - \gamma N(b)\big) d . $$
So $\bar x (x y) = N(x) y$ for all $x, y$. Apply the conjugation of part 1 to this identity for $\bar x$ and $\bar y$. Since $\bar{\bar x} = x$ and $N(\bar x) = N(x)$, we get $(y x) \bar x = N(x) y$.

Part 4. By part 1, $\bar x = t(x) - x$ with $t(x) = x + \bar x \in F$, and $x^2 = t(x) x - x \bar x = t(x) x - N(x)$. So
$$ \bar x (x y) = t(x) \, x y - x (x y) , \qquad N(x) y = t(x) \, x y - x^2 y . $$
These are equal by part 3, so $x (x y) = x^2 y$. In the same way $(yx) \bar x = N(x) y$ gives $(y x) x = y x^2$.
:::

Part 1 says that the conjugation of $C$ satisfies rules 1 to 3, but $C$ need not be associative, as the example below shows. We did not use that $\gamma \ne 0$. The condition of the next consequence needs it, since $N(0, 1) = -\gamma$.

Suppose that $N(x) \ne 0$ for each $x \ne 0$ in $C$. Then each $x \ne 0$ has the inverse $x^{-1} = N(x)^{-1} \bar x$, and by part 3
$$ x^{-1} (x y) = y = (y x) x^{-1} . $$ {#eq:ndpl-doubling-inverse}
Also $x (x^{-1} w) = w = (w x^{-1}) x$, by part 3 for $\bar x$. So the equation $x z = w$ has the one solution $z = x^{-1} w$, and $z x = w$ has the one solution $z = w x^{-1}$. If $N(x) = 0$ for some $x \ne 0$, then $x \bar x = 0$ with $\bar x \ne 0$, and $x$ is a zero divisor.

## The octonions

Take $Q = \mathbb{H}$ and $\gamma = -1$. The doubling is the algebra $\mathbb{O}$ of the octonions, of dimension $8$ over $\mathbb{R}$. Its norm is
$$ N(a + b \ell) = N(a) + N(b) , $$
a sum of eight squares. It is $0$ only for $x = 0$, so each nonzero octonion has an inverse, and @eq:ndpl-doubling-inverse holds in $\mathbb{O}$. We number a basis:
$$ e_1 = i, \quad e_2 = j, \quad e_3 = i j, \quad e_4 = \ell, \quad e_5 = i \ell, \quad e_6 = j \ell, \quad e_7 = (ij) \ell . $$
With @eq:ndpl-doubling we find $e_s^2 = -1$ for each $s$, $e_s e_r = -e_r e_s$ for $s \ne r$, and the seven rules
$$ e_1 e_2 = e_3, \ e_1 e_4 = e_5, \ e_1 e_7 = e_6, \ e_2 e_4 = e_6, \ e_2 e_5 = e_7, \ e_3 e_4 = e_7, \ e_3 e_6 = e_5 . $$ {#eq:ndpl-octonion-rules}
For example, $e_1 e_7 = (i, 0)(0, ij) = (0, (ij) i) = (0, j) = e_6$, since $(ij) i = -i^2 j = j$. Each rule $e_r e_s = e_u$ comes with its cyclic shifts $e_s e_u = e_r$ and $e_u e_r = e_s$. Each triple $\{r, s, u\}$ of the seven rules is a line of the Fano plane on the points $1, \dots, 7$, and @fig:ndpl-fano draws the lines with arrows.

::: figure fig:ndpl-fano {fig=g25-ndpl-fano width=0.55}
The seven imaginary units of $\mathbb{O}$ on the Fano plane. An arrow from $e_r$ to $e_s$ on the line $\{r, s, u\}$ means $e_r e_s = e_u$. On a line with the arrows $e_r \to e_s \to e_u$ we also have $e_u e_r = e_s$. The product against the arrow has the sign $-1$.
:::

::: example ex:ndpl-octonions (Three octonions whose product depends on the brackets)
Take $e_1$, $e_2$ and $e_4$. By @eq:ndpl-octonion-rules,
$$ (e_1 e_2) e_4 = e_3 e_4 = e_7 , \qquad e_1 (e_2 e_4) = e_1 e_6 = -e_6 e_1 = -e_7 , $$
since $e_6 e_1 = e_7$ is a cyclic shift of $e_1 e_7 = e_6$. So $\mathbb{O}$ is not associative. Part 4 of @thm:ndpl-doubling still holds. For example, $e_1 (e_1 e_2) = e_1 e_3 = -e_2$ and $e_1^2 e_2 = -e_2$.
:::

Now take $Q = M_2(F)$ and $\gamma = 1$. The doubling is the algebra of the split octonions over $F$. Its norm is $N(a, b) = \det a - \det b$, and $N(1, 1) = 0$. So it has zero divisors. Section 8.7 uses this algebra.

::: check chk:ndpl-doubling
1. Compute $(1 + e_1)(e_2 + e_4)$ in $\mathbb{O}$, and check that its norm is $N(1 + e_1) N(e_2 + e_4) = 4$.
2. Doubling $\mathbb{R}$, with the identity as conjugation and $\gamma = -1$, gives $\mathbb{C}$. What does the doubling of $\mathbb{C}$ by $\gamma = -1$ give?
3. Where does the proof of part 3 of @thm:ndpl-doubling use that $Q$ is associative?
:::
