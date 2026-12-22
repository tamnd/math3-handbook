---
title: Primitive characters
---

The second character modulo $12$ in the table of Section 4.2 has the values $1, -1, 1, -1$ at $1, 5, 7, 11$. These are the values of the character modulo $3$ with $\chi(2) = -1$. The modulus $12$ adds nothing but zeros at the even numbers. Formulas for Gauss sums and for $L(s, \chi)$ are clean only for characters without such additions. So we find the smallest modulus of a character.

## Induced characters

Let $d$ divide $q$, and let $\psi$ be a character modulo $d$. The function
$$ \chi(n) = \begin{cases} \psi(n) & \text{if } \gcd(n, q) = 1 , \\ 0 & \text{otherwise} \end{cases} $$ {#eq:anch-induced}
is a character modulo $q$. It is the **induced character modulo q** of $\psi$, and we say that $\psi$ *induces* $\chi$.

::: lemma lem:anch-induced (When a character is induced)
Let $d \mid q$ and let $\chi$ be a character modulo $q$. A character modulo $d$ induces $\chi$ if and only if
$$ \chi(n) = 1 \quad \text{for all } n \text{ with } \gcd(n, q) = 1 \text{ and } n \equiv 1 \pmod d . $$ {#eq:anch-induced-test}
This character modulo $d$ is unique.
:::

::: proof
If $\psi$ induces $\chi$, then $\chi(n) = \psi(n) = \psi(1) = 1$ for such $n$.

Now assume @eq:anch-induced-test. We first need a number prime to $q$ in each class $n$ modulo $d$ with $\gcd(n, d) = 1$. Let $r$ be the product of the primes that divide $q$ but divide neither $d$ nor $n$, and put $m = n + dr$. A prime factor $p$ of $q$ divides exactly one of the numbers $n$ and $dr$: if $p \mid d$, then $p \nmid n$, and if $p \nmid d$, then $p \mid r$ exactly when $p \nmid n$. So $p \nmid m$, and $\gcd(m, q) = 1$.

Put $\psi(n) = \chi(m)$. This does not depend on the choice of $m$. If $m'$ is another choice, let $u$ be a solution of $m' \equiv mu$ modulo $q$. Then $u$ is prime to $q$ and $u \equiv 1$ modulo $d$, so $\chi(u) = 1$ and $\chi(m') = \chi(m)$. With $\psi(n) = 0$ for $\gcd(n, d) > 1$ we get a character modulo $d$, since the product of two choices is a choice for the product. It induces $\chi$. Any other character that induces $\chi$ has the same value at $m$, so it is equal to $\psi$.
:::

::: example ex:anch-induced-twelve (Two tests)
The numbers prime to $12$ with $n \equiv 1$ modulo $3$ are the classes $1$ and $7$. The character $1, -1, 1, -1$ is $1$ at both, so it is induced from modulus $3$. The last character $1, -1, -1, 1$ is $-1$ at $7 \equiv 1 \pmod 6$ and at $5 \equiv 1 \pmod 4$. So it is not induced from $6$ or $4$, nor from their divisors $1$, $2$ and $3$.
:::

## The conductor

A character may be induced from several moduli. The next theorem shows that one of them is behind all others.

::: theorem thm:anch-primitive (The primitive character behind a character)
Let $\chi$ be a character modulo $q \ge 1$.

1. If $\chi$ is induced from the moduli $d$ and $d'$, it is induced from the modulus $\gcd(d, d')$.
2. There is a least modulus $f$ from which $\chi$ is induced. It divides all the other ones.
3. The character $\chi^*$ modulo $f$ that induces $\chi$ is unique, and it is not induced from a proper divisor of $f$.
:::

::: proof
Part 1 is the main step. Let $e = \gcd(d, d')$, and let $n$ be prime to $q$ with $n \equiv 1$ modulo $e$. By @lem:anch-induced we must show that $\chi(n) = 1$. Since $e$ divides $n - 1$, there is an integer $x$ with $dx \equiv n - 1 \pmod{d'}$. Put $m = 1 + dx$. Then
$$ m \equiv 1 \pmod d , \qquad m \equiv n \pmod{d'} . $$
So $m$ is prime to $d$ and to $d'$, and hence to their least common multiple $l$, which divides $q$. By the first step of the proof of @lem:anch-induced, the class of $m$ modulo $l$ contains a number that is prime to $q$, and we take this one for $m$. The two congruences still hold. The first one gives $\chi(m) = 1$. Let $u$ be a solution of $n \equiv mu$ modulo $q$. The second one gives $u \equiv 1$ modulo $d'$, so $\chi(u) = 1$. Hence $\chi(n) = \chi(m) \chi(u) = 1$.

For part 2 let $f$ be the greatest common divisor of all moduli from which $\chi$ is induced. There are finitely many, so $\chi$ is induced from $f$ by part 1.

In part 3 the uniqueness is in @lem:anch-induced. If a character $\psi$ modulo a proper divisor $f'$ of $f$ induced $\chi^*$, it would also induce $\chi$, and $f$ would not be the least modulus.
:::

The number $f$ is the **conductor of a character** $\chi$. A character is a **primitive character** if its conductor is its modulus. So each character $\chi$ is induced by exactly one primitive character $\chi^*$. The principal character modulo $q$ has the conductor $1$, so it is primitive only for $q = 1$. If $\chi(-1) = \pm 1$, then $\chi^*(-1)$ is the same number, since $-1$ is prime to $q$.

::: example ex:anch-conductors (Conductors)
The four characters modulo $5$ have the conductors $1, 5, 5, 5$, because $5$ is prime. In the order of @ex:anch-five-eight-twelve the conductors are $1, 4, 8, 8$ modulo $8$ and $1, 3, 4, 12$ modulo $12$.
:::

::: pitfall pit:anch-period (The conductor and the least period)
The conductor is not always the least period of $\chi$. The principal character modulo $6$ is $1, 0, 0, 0, 1, 0$. Its least period is $6$, and its conductor is $1$. The conductor looks only at the $n$ that are prime to $q$.
:::

## Products and counting

::: lemma lem:anch-conductor-product (Conductor of a product)
Let $\gcd(q_1, q_2) = 1$, and let $\chi_1$ and $\chi_2$ be characters modulo $q_1$ and $q_2$ with the conductors $f_1$ and $f_2$. Then $\chi_1\chi_2$ has the conductor $f_1 f_2$. So it is primitive if and only if both factors are primitive.
:::

::: proof
The character $\chi_1^* \chi_2^*$ modulo $f_1 f_2$ induces $\chi_1 \chi_2$. So the conductor $f$ divides $f_1 f_2$, and $f = d_1 d_2$ with $d_1 \mid f_1$ and $d_2 \mid f_2$. Let $n$ be prime to $q_1$ with $n \equiv 1$ modulo $d_1$, and take $n'$ as in @eq:anch-factor. Then $n' \equiv 1$ modulo $d_1 d_2$, so $\chi_1(n) = (\chi_1\chi_2)(n') = 1$. By @lem:anch-induced, $\chi_1$ is induced from $d_1$, and $f_1 \mid d_1$. In the same way $f_2 \mid d_2$.
:::

::: proposition prop:anch-primitive-count (The number of primitive characters)
Let $\varphi^*(q)$ be the number of primitive characters modulo $q$. Then $\sum_{d \mid q} \varphi^*(d) = \varphi(q)$ for each $q \ge 1$, and
$$ \varphi^*(q) = q \prod_{p \mid q, \, p^2 \nmid q} \Big( 1 - \frac2p \Big) \prod_{p^2 \mid q} \Big( 1 - \frac1p \Big)^2 . $$ {#eq:anch-primitive-count}
So $\varphi^*(p) = p - 2$ for a prime $p$, and $\varphi^*(q) = 0$ exactly when $q \equiv 2 \pmod 4$.
:::

::: proof
Each character modulo $q$ is induced by exactly one primitive character, whose modulus divides $q$. Conversely each primitive character modulo a divisor $d$ of $q$ induces one character modulo $q$. This is the first formula. The second one follows by Möbius inversion (@exr:anch-primitive-count). A factor $1 - \frac2p$ is $0$ only for $p = 2$.
:::

For $q = 24$ the primitive characters behind the eight characters have the moduli $1, 3, 4, 8, 8, 12, 24, 24$ (@fig:anch-conductor).

::: figure fig:anch-conductor {fig=t3-anch-conductor width=0.75}
The divisors of $24$, with a line between $d$ and $d'$ if $\frac{d'}{d}$ is prime. The number below each divisor $d$ counts the primitive characters modulo $d$. The sum of all these numbers is $\varphi(24) = 8$. For $2$ and $6$ the number is $0$.
:::

There are $3044$ characters with modulus $q \le 100$, and $1816$ of them are primitive.

::: check chk:anch-primitive-characters
1. A character modulo $15$ has $\chi(11) = 1$ and $\chi(7) = -1$. Can its conductor be $3$? Can it be $5$?
2. How many primitive characters are there modulo $9$, modulo $16$ and modulo $45$?
3. Let $\chi$ modulo $35$ be primitive. Are $\chi^2$ and $\bar\chi$ always primitive modulo $35$?
:::
