---
title: Exercises
---

::: exercise exr:rcrt-system {level=1}
1. Use @alg:rcrt-integers to solve $x \equiv 1 \pmod 4$, $x \equiv 2 \pmod 9$ and $x \equiv 3 \pmod 5$. Give the elements $e_1$, $e_2$, $e_3$ and the solution between $0$ and $179$.
2. The moduli of the system $x \equiv 3 \pmod 4$, $x \equiv 5 \pmod 6$ are not coprime. Show that it has solutions, and find them all.
3. Show that $x \equiv 1 \pmod 4$, $x \equiv 2 \pmod 6$ has no solution.
:::

::: exercise exr:rcrt-idempotents-z12 {level=1}
1. Find all idempotents of $\mathbb{Z}/12$ by squaring the twelve classes.
2. Check your list against @prop:rcrt-idempotents-zn.
3. Take $e = 4$. Find the rings $4 \cdot \mathbb{Z}/12$ and $9 \cdot \mathbb{Z}/12$, their identities, and the rings $\mathbb{Z}/n$ they are isomorphic to.
:::

::: exercise exr:rcrt-three-values {level=1}
1. Find the $f$ in $\mathbb{Q}[x]$ of degree at most $2$ with $f(-1) = 2$, $f(1) = 0$ and $f(2) = 5$, with the Lagrange basis.
2. Find the $f$ in $\mathbb{F}_7[x]$ of degree at most $2$ with $f(0) = 1$, $f(1) = 2$ and $f(2) = 4$.
:::

::: exercise exr:rcrt-x-and-x-minus-1 {level=2}
1. Show that the ideals $(x)$ and $(x - 1)$ of $\mathbb{Z}[x]$ are coprime, and that their product is $(x^2 - x)$.
2. Show that $\mathbb{Z}[x]/(x^2 - x) \cong \mathbb{Z} \times \mathbb{Z}$ by $f \mapsto (f(0), f(1))$.
3. Find the elements $e_1$ and $e_2$ of the proof of @thm:rcrt-crt, and check that their classes are idempotent.
4. Show that $\mathbb{Z}[x]/(x^2 - 2x)$ is not isomorphic to $\mathbb{Z} \times \mathbb{Z}$ by the same map. Find a pair of integers that is not a pair of values $(f(0), f(2))$.
:::

::: exercise exr:rcrt-product-intersection {level=2}
1. Show that $(I \cap J)(I + J) \subseteq IJ$ for all ideals $I$ and $J$ of a commutative ring.
2. Deduce @prop:rcrt-product-inter for two ideals.
3. Find $IJ$ and $I \cap J$ for the ideals $I = (x)$ and $J = (x, y)$ of $\mathbb{Q}[x, y]$, and show that they differ.
:::

::: exercise exr:rcrt-gaussian-5 {level=2}
1. Use @prop:ufd-gaussian-mod-p and the factorization $x^2 + 1 = (x - 2)(x + 2)$ over $\mathbb{F}_5$ to show that $\mathbb{Z}[i]/(5) \cong \mathbb{F}_5 \times \mathbb{F}_5$.
2. Find the two idempotents of $\mathbb{Z}[i]/(5)$ other than $0$ and $1$, in the form $a + bi$ with $0 \leq a, b \leq 4$, and check that they are idempotent.
3. Show that $\mathbb{Z}[i]/(3)$ is a field, so it is not a product of two nonzero rings.
:::

::: exercise exr:rcrt-hermite-one {level=2}
1. Find the $f$ in $\mathbb{Q}[x]$ of degree at most $2$ with $f(1) = 2$, $f'(1) = -1$ and $f''(1) = 4$. Write it in powers of $x - 1$.
2. Find the $f$ of degree at most $2$ with $f(0) = 1$, $f'(0) = 0$ and $f(1) = 0$, with the ideals $(x^2)$ and $(x - 1)$.
3. Explain why part 1 is the case $k = 1$ of @cor:rcrt-hermite, and why it is Taylor's formula.
:::

::: exercise exr:rcrt-roots-105 {level=2}
1. Find the elements $e_1$, $e_2$, $e_3$ of @alg:rcrt-integers for the moduli $3$, $5$ and $7$.
2. Find the eight square roots of $1$ in $\mathbb{Z}/105$ as the sums $\pm e_1 \pm e_2 \pm e_3$.
3. For each square root $u \neq \pm 1$, compute $\gcd(u - 1, 105)$.
:::

::: exercise exr:rcrt-crt-induction {level=3}
Prove @thm:rcrt-crt for $k$ ideals by induction on $k$, from the case $k = 2$.

1. Prove the case $k = 2$ with the elements $a$ and $b$ of @eq:rcrt-one.
2. For $k \geq 3$, let $J = I_1 \cdots I_{k-1}$. Show that $J$ and $I_k$ are coprime, and that $R/JI_k \cong R/J \times R/I_k$.
3. Finish the induction, and check that the isomorphism you get is the map of @eq:rcrt-map.
:::

::: exercise exr:rcrt-split-direct {level=3}
Let $e$ be an idempotent of a commutative ring $R$. Prove @prop:rcrt-idempotent-split without @thm:rcrt-crt.

1. Show that $Re = \{re : r \in R\}$ is closed under the addition and the product of $R$, and that it is a ring with identity $e$.
2. Show that $R \to Re \times R(1 - e)$, $r \mapsto (re, r(1 - e))$, is an isomorphism of rings.
3. Show that a domain has no idempotents but $0$ and $1$, so a domain is not a product of two nonzero rings.
4. Let $e$ and $f$ be idempotents with $ef = 0$. Show that $e + f$ is idempotent.
:::

::: exercise exr:rcrt-x4-minus-1 {level=3}
Write each ring as a product of fields, with the factorization of $x^4 - 1$ and @thm:rcrt-crt.

1. $\mathbb{C}[x]/(x^4 - 1)$.
2. $\mathbb{R}[x]/(x^4 - 1)$, with $\mathbb{R}[x]/(x^2 + 1) \cong \mathbb{C}$.
3. $\mathbb{F}_5[x]/(x^4 - 1)$ and $\mathbb{F}_3[x]/(x^4 - 1)$.

In each case, count the idempotents.
:::

::: exercise exr:rcrt-needs-coprime {level=3}
Let $I$ and $J$ be ideals of a commutative ring $R$.

1. Show that the map $R/(I \cap J) \to R/I \times R/J$ is onto exactly when $I + J = R$. Hint: if $r$ maps to $(1, 0)$, look at $1 - r$ and $r$.
2. Show that $\mathbb{Z}/mn \to \mathbb{Z}/m \times \mathbb{Z}/n$ is an isomorphism exactly when $\gcd(m, n) = 1$.
3. In $\mathbb{Z}[x]$, let $I = (2)$ and $J = (x)$. Show that $(1, 0)$ is not in the image of $\mathbb{Z}[x] \to \mathbb{Z}[x]/I \times \mathbb{Z}[x]/J$.
:::

::: exercise exr:rcrt-sunzi {level=4 source=oconnor2003sz}
The Sunzi Suanjing asks for a number that leaves $2$ when counted in threes, $3$ when counted in fives and $2$ when counted in sevens. Its rule multiplies the three remainders by $70$, $21$ and $15$, adds, and subtracts multiples of $105$ [@oconnor2003sz].

1. Show that $70$, $21$ and $15$ are the elements $e_1$, $e_2$, $e_3$ of @alg:rcrt-integers for the moduli $3$, $5$ and $7$, and check that they are idempotent modulo $105$.
2. Use the rule to find the number, and check it.
3. Find the numbers that play the role of $70$, $21$ and $15$ for the moduli $4$, $5$ and $9$.
:::

::: exercise exr:rcrt-qin {level=4 source=oconnor2003qj}
Qin Jiushao, in his treatise of 1247, solves systems whose moduli are not pairwise coprime. He first replaces the moduli by pairwise coprime ones with the same solutions [@oconnor2003qj].

1. Show that $x \equiv a \pmod{12}$, $x \equiv b \pmod{18}$ has a solution exactly when $a \equiv b \pmod 6$.
2. Show that when it has one, the system is the same as $x \equiv a \pmod 4$, $x \equiv b \pmod 9$. Solve it for $a = 5$ and $b = 11$.
3. Given moduli $m_1, \dots, m_k$, explain how to choose pairwise coprime divisors $n_i$ of $m_i$ with the same least common multiple. Hint: give each prime power to one modulus that contains it fully.
:::

::: exercise exr:rcrt-garner {level=4 source=knuth1997}
Garner's method writes the solution of $x \equiv a_i \pmod{m_i}$, $i = 1, \dots, k$, as
$$ x = v_1 + v_2 m_1 + v_3 m_1 m_2 + \dots + v_k m_1 \cdots m_{k-1}, \qquad 0 \leq v_i < m_i . $$
Read the method in [@knuth1997, Section 4.3.2].

1. Show that $v_1 = a_1 \bmod m_1$, and that $v_2 = (a_2 - v_1) c \bmod m_2$, where $c$ is the inverse of $m_1$ modulo $m_2$.
2. Give the step for $v_i$ in general, and show that it uses only numbers smaller than the moduli, if each $m_i$ is one word.
3. Solve the problem of Sunzi with the method.
4. Compare the number of word operations with that of @alg:rcrt-integers.
:::

::: exercise exr:rcrt-multiply-go {level=2 compute=true}
Use the package `crt` and its function `MulModular`.

1. How many primes below $2^{31}$ are needed to multiply two numbers of $1000$ decimal digits? Find them with `Primes`.
2. Multiply $50$ random pairs of $1000$-digit numbers through these primes, and compare each result with the product of `math/big`.
3. Repeat with too few primes, and check that the result is the product modulo $M$.
4. Time the two methods, and explain the result with @sec:rcrt-computing.
:::

## Talk about it

- The numbers $70$, $21$ and $15$ solve every system modulo $3$, $5$ and $7$ at once. Explain to a friend why a list of three numbers is enough, and what it has to do with the corners of a cube.
- Lagrange interpolation and the problem of Sunzi are the same theorem. Discuss which parts of the proof change when $\mathbb{Z}$ becomes $F[x]$, and which stay the same.
- A ring that is a product is a domain only when one factor is zero. Talk about why fields, which have no zero divisors, are the factors in so many of the examples, and the products never are.
- A small project: for each $n \leq 100$, count the idempotents and the square roots of $1$ in $\mathbb{Z}/n$. Find the $n$ where the two counts differ, and explain them.
