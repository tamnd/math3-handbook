---
title: Exercises
---

::: exercise exr:ufd-associates-zi {level=1}
In $\mathbb{Z}[i]$:

1. list the four associates of $3 + 2i$ and of $4 - i$;
2. decide which of $1 + 3i$, $-3 + i$, $3 - i$ and $-1 - 3i$ are associates of $3 + i$;
3. find the associate of $-5 - 2i$ with real part positive and imaginary part not negative.
:::

::: exercise exr:ufd-3-prime-zi {level=1}
Is $3$ a prime element of $\mathbb{Z}[i]$? Is $5$? Use the nine classes of $\mathbb{Z}[i]/(3)$ in @ex:rquo-gaussian-mod-3, and the factor $2 + i$ of $5$.
:::

::: exercise exr:ufd-gcd-algorithm {level=1}
Run @alg:ufd-gaussian-gcd on $a = 4 + 7i$ and $b = 2 - i$. Write each division step, find $\gcd(a, b)$, and find $s$, $t$ in $\mathbb{Z}[i]$ with $sa + tb = \gcd(a, b)$.
:::

::: exercise exr:ufd-sqrt-minus-two {level=2}
Let $R = \mathbb{Z}[\sqrt{-2}]$ with the norm $N(a + b\sqrt{-2}) = a^2 + 2b^2$.

1. Show that for $a$, $b \in R$ with $b \neq 0$ there are $q$, $r$ with $a = qb + r$ and $N(r) \leq \tfrac34 N(b)$. So $R$ is Euclidean.
2. Factor $3$, $6$ and $11$ into irreducibles in $R$.
3. Show that $\pm 1$ are the only units, and that $1 + \sqrt{-2}$ and $1 - \sqrt{-2}$ are not associates.
:::

::: exercise exr:ufd-3-sqrt-minus-five {level=2}
In $\mathbb{Z}[\sqrt{-5}]$, let $P$, $Q$ and $Q'$ be the ideals of @sec:ufd-failure.

1. Show that $3$ is irreducible and not prime.
2. Show that $P = \{a + b\sqrt{-5} : a \equiv b \pmod 2\}$ and $Q = \{a + b\sqrt{-5} : a \equiv b \pmod 3\}$, and find $Q'$ in the same way. Deduce that the quotients have 2, 3 and 3 elements.
3. Show that $QQ' = (3)$, $PQ = (1 + \sqrt{-5})$ and $PQ' = (1 - \sqrt{-5})$.
:::

::: exercise exr:ufd-associate-of-prime {level=2}
Let $R$ be a domain, let $p \in R$ and let $u$ be a unit.

1. Show that $up$ is irreducible if $p$ is irreducible, and that $up$ is prime if $p$ is prime.
2. Prove @prop:ufd-prime-irreducible again, with ideals: if $(p)$ is a nonzero prime ideal and $(p) \subseteq (a)$, show that $(a) = (p)$ or $(a) = R$.
:::

::: exercise exr:ufd-pid-prime-maximal {level=2}
Let $R$ be a PID. Show that every nonzero prime ideal of $R$ is maximal, and that it is $(p)$ for an irreducible $p$. Find a domain that is not a PID and has a nonzero prime ideal that is not maximal.
:::

::: exercise exr:ufd-lcm {level=2}
Let $R$ be a UFD, with $a = u \prod p_j^{e_j}$ and $b = v \prod p_j^{f_j}$ as in @sec:ufd-ufd, with exponents $0$ allowed.

1. Show that $d = \prod p_j^{\min(e_j, f_j)}$ is a gcd of $a$ and $b$.
2. A least common multiple of $a$ and $b$ is a common multiple that divides every common multiple. Show that $m = \prod p_j^{\max(e_j, f_j)}$ is one.
3. Show that $dm \sim ab$.
:::

::: exercise exr:ufd-norm-prime {level=2}
Let $R = \mathbb{Z}[\sqrt{d}]$ for a squarefree integer $d < 0$, with the norm $N(a + b\sqrt d) = a^2 - db^2$.

1. Show that an element whose norm is a prime of $\mathbb{Z}$ is irreducible.
2. Show by an example in $\mathbb{Z}[i]$ that an irreducible element need not have prime norm.
3. Show that an element of $\mathbb{Z}[\sqrt{-5}]$ of norm $4$, $6$ or $9$ is irreducible.
:::

::: exercise exr:ufd-factor-length {level=3}
Let $R = \mathbb{Z}[\sqrt{-5}]$.

1. Show that an irreducible element of $R$ has norm at least 4.
2. Show by induction on the norm that every nonzero nonunit $a$ is a product of irreducibles, and that each such product has at most $\log_4 N(a)$ factors.
3. Find all factorizations of $6$ and of $9$ into irreducibles, up to order and units.
:::

::: exercise exr:ufd-gaussian-primes-quotient {level=3}
Let $\pi$ be a Gaussian prime.

1. If $N(\pi) = p$ is prime, show that the map $\mathbb{Z} \to \mathbb{Z}[i]/(\pi)$ is onto with kernel $p\mathbb{Z}$, so $\mathbb{Z}[i]/(\pi) \cong \mathbb{F}_p$.
2. If $\pi = q$ with $q \equiv 3 \pmod 4$, show that $\mathbb{Z}[i]/(q)$ is a field with $q^2$ elements.
3. Conclude that $\mathbb{Z}[i]/(\pi)$ is a field with $N(\pi)$ elements, for every Gaussian prime $\pi$.
:::

::: exercise exr:ufd-zx-not-pid {level=3}
The ring $\mathbb{Z}[x]$ is a UFD (Chapter 5).

1. Show that $1$ is a gcd of $2$ and $x$ in $\mathbb{Z}[x]$, and that no $s$, $t$ give $2s + xt = 1$. So @prop:ufd-pid-bezout fails in a UFD.
2. Show that the irreducible element $x$ generates a prime ideal that is not maximal.
3. In $F[x, y]$ for a field $F$, show that $\gcd(x, y) = 1$ and that $(x, y)$ is not principal.
:::

::: exercise exr:ufd-semigroup-ring {level=3}
Let $R = \mathbb{Z}[x^2, x^3]$, the polynomials over $\mathbb{Z}$ with no term in $x$.

1. Show that the units of $R$ are $\pm 1$, and that $x^2$ and $x^3$ are irreducible in $R$.
2. Show that $x^6 = x^2 \cdot x^2 \cdot x^2 = x^3 \cdot x^3$ are two factorizations into irreducibles with different numbers of factors.
3. Show that $x^5$ and $x^6$ have no gcd in $R$.
:::

::: exercise exr:ufd-eisenstein-integers {level=3}
Let $\omega = (-1 + \sqrt{-3})/2$ and $R = \mathbb{Z}[\omega] = \{a + b\omega : a, b \in \mathbb{Z}\}$, with $N(a + b\omega) = a^2 - ab + b^2$.

1. Show that $R$ is a ring, that $N(\alpha) = \alpha\bar\alpha$, and that the units are $\pm 1$, $\pm\omega$, $\pm\omega^2$.
2. Show that each complex number is at distance less than 1 from a point of $R$. Deduce that $R$ is Euclidean for $N$.
3. Show that $3 = -\omega^2 (1 - \omega)^2$, that $2$ is prime in $R$, and that $7 = (3 + \omega)(3 + \omega^2)$.
:::

::: exercise exr:ufd-sum-two-squares-n {level=3}
Let $n \geq 1$ be an integer.

1. Show that $n$ is a sum of two squares if and only if $n = N(\alpha)$ for some $\alpha \in \mathbb{Z}[i]$.
2. Use @thm:ufd-gaussian-primes to show that $n$ is a sum of two squares if and only if each prime $q \equiv 3 \pmod 4$ divides $n$ to an even power.
3. Write $65$ as a sum of two squares in two ways that are not related by order and signs, and explain the two ways by the factors of $65$ in $\mathbb{Z}[i]$.
:::

::: exercise exr:ufd-kummer {level=4 source=kummer1847}
Kummer described an ideal prime factor by a test: a congruence that tells whether the ideal prime divides a given number. Follow his idea in $R = \mathbb{Z}[\sqrt{-5}]$, with $\alpha = a + b\sqrt{-5}$.

1. Say that the ideal prime $\mathfrak p$ divides $\alpha$ when $a \equiv b \pmod 2$, that $\mathfrak q$ divides $\alpha$ when $a \equiv b \pmod 3$, and that $\mathfrak q'$ divides $\alpha$ when $a \equiv -b \pmod 3$. Show that each test is prime: if it holds for $\alpha\beta$, it holds for $\alpha$ or for $\beta$.
2. Show that no element $\gamma$ of $R$ has the property "$\gamma \mid \alpha$ if and only if $\mathfrak p$ divides $\alpha$". So $\mathfrak p$ is ideal: it is not an element of $R$.
3. Define the exponent of $\mathfrak p$ in $\alpha$ as the largest $k$ with $\alpha \in P^k$, and similarly for $\mathfrak q$ and $\mathfrak q'$. Find the exponents in $2$, $3$, $1 + \sqrt{-5}$ and $1 - \sqrt{-5}$, and show that both factorizations of $6$ give $\mathfrak p^2 \mathfrak q \mathfrak q'$.
4. Show that $P^2$, $Q^2$ and $Q'^2$ are principal ideals. So the square of each ideal prime is an element of $R$.
:::

::: exercise exr:ufd-motzkin {level=4 source=motzkin1949}
Let $\theta = (1 + \sqrt{-19})/2$ and $R = \mathbb{Z}[\theta]$, with $N(a + b\theta) = a^2 + ab + 5b^2$. Follow Motzkin's argument to show that $R$ has no Euclidean function.

1. Show that $N$ is multiplicative, that the units of $R$ are $\pm 1$, and that no element has norm $2$ or $3$.
2. Suppose that $\delta$ is a Euclidean function on $R$. Let $u$ be a nonzero nonunit with the least value of $\delta$. Show that every element of $R$ is congruent modulo $u$ to $0$, $1$ or $-1$.
3. Deduce that $u$ divides $2$ or $3$, and then that $u$ is an associate of $2$ or of $3$.
4. Show that $R/(2)$ has 4 elements and $R/(3)$ has 9, and conclude.
:::

::: exercise exr:ufd-factor-compute {level=2 compute=true}
Use the package `gaussint` of @alg:ufd-gaussian-factor.

1. Factor $2025 + 1000i$, $10^6 + i$ and $12345 + 6789i$, and check each answer with `Product`.
2. For $x = 10^3$, $10^4$, $10^5$ and $10^6$, count the Gaussian primes in normal form of norm at most $x$. Compare the counts with $x / \ln x$.
3. For every prime $p \equiv 1 \pmod 4$ below $10^6$, compute $a$ and $b$ with `TwoSquares`, and check that $a^2 + b^2 = p$. How long does the check take?
:::

## Talk about it

- In $\mathbb{Z}$ the words "prime" and "irreducible" mean the same thing, and most of us learn the definition of an irreducible number as the definition of a prime. Discuss with a friend why the algebraic definition of a prime is Euclid's lemma.
- The proof that a PID is a UFD never divides with remainder. Explain to a friend why the existence of factorizations needs a chain argument in a PID, while in $\mathbb{Z}$ it needs only induction on the size of the number.
- Lamé's mistake was to use a property of $\mathbb{Z}$ in a ring where it fails. Talk about other places where a familiar rule of the integers fails in a larger ring.
- A small project: draw the Gaussian primes of norm at most 1000, and look for patterns. Compare the primes on the axes with the primes on the lines $b = \pm a$.
