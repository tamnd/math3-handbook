---
title: How many fields?
---

For a prime $p$ and a degree $n$ there are finitely many extensions of $\mathbb{Q}_p$ of degree $n$ (@thm:lunr-finitely-many). For $\mathbb{Q}$ this is false: there are infinitely many quadratic fields. But if we fix the primes that may be ramified, the local bound for the different gives a bound for the discriminant.

::: theorem thm:ldif-finite (Fields with given ramified primes) {lean="none: Mathlib has the finiteness of number fields with bounded discriminant, but not the bound from the ramified primes"}
Let $S$ be a finite set of primes and $n \geq 1$. For each number field $E$ of degree $n$ that is unramified outside $S$
$$ \lvert d_E \rvert \leq \prod_{p \in S} p^{\,n(1 + \lfloor \log_p n \rfloor) - 1} . $$ {#eq:ldif-finite}
So there are only finitely many number fields $E \subset \mathbb{C}$ of degree $n$ that are unramified outside $S$.
:::

::: proof
Let $\mathfrak{P}$ be a prime of $E$ over $p$, with $e$ and $f$. By @thm:ldif-exponent its exponent in the different is at most $e - 1 + e\,v_p(e)$. This is true also for tame primes. From $p^{v_p(e)} \leq e \leq n$ we get $v_p(e) \leq \lfloor \log_p n \rfloor = c$. So $f \cdot d \leq ef(1 + c) - f$. The sum of the $ef$ over all $\mathfrak{P} \mid p$ is $n$, and the sum of the $f$ is at least $1$. By @thm:ldif-local-global the exponent of $p$ in $d_E$ is at most $n(1 + c) - 1$. A prime outside $S$ does not divide $d_E$. This proves the bound, and the rest is Hermite's theorem (@thm:geon-hermite).
:::

For $n > 1$ the empty set $S$ gives no field (@thm:geon-ramified-prime).

::: pitfall pit:ldif-finite (The degree must be fixed)
Without a bound for the degree the number of fields can be infinite. The fields $\mathbb{Q}(\zeta_{2^k})$ with $k = 2, 3, \dots$ are all unramified outside $2$. Their discriminants grow without a bound, and also the numbers $\lvert d_E \rvert^{1/n}$ do: in @eq:ldif-upper the largest upper break is $k - 1$.
:::

## The fields for the primes 2 and 3

We make the theorem explicit for $S = \{2, 3\}$. The quadratic fields that are unramified outside $S$ are $\mathbb{Q}(\sqrt c)$ with $c = -1, \pm2, \pm3, \pm6$. Their discriminants are
$$ -3 , \quad -4 , \quad \pm8 , \quad 12 , \quad \pm24 . $$

For cubic fields the bound in @eq:ldif-finite is $2^5 \cdot 3^5$. We can do better. If $2$ is ramified, then either $e = 3$ with $d = 2$, or there is a place with $e = 2$ and $f = 1$, and then $d \leq 3$. So the exponent of $2$ is at most $3$. For $3$ the bound $5$ is reached by $\mathbb{Q}_3(\sqrt[3]3)$. So $\lvert d_E \rvert \leq 2^3 \cdot 3^5 = 1944$.

::: example ex:ldif-two-three (The nine cubic fields)
By a theorem of Hunter there is an integer $\alpha$ of $E$ with these three properties [@cohen1993, Theorem 6.4.2]: $\alpha \notin \mathbb{Z}$, its trace is $0$ or $1$, and the sum of the squares of the absolute values of its conjugates is at most $\frac13 + \frac2{\sqrt3}\sqrt{\frac{\lvert d_E \rvert}3}$. Since the degree is $3$, $\alpha$ generates $E$. For $\lvert d_E \rvert \leq 1944$ the sum is less than $30$. So the minimal polynomial of $\alpha$ is one of finitely many. A computer finds $d_E$ for all of them with @alg:ldif-discriminant. Up to isomorphism there are nine cubic fields that are unramified outside $\{2, 3\}$.

| $d_E$ | polynomial | $d_E$ | polynomial | $d_E$ | polynomial |
| --- | --- | --- | --- | --- | --- |
| $81 = 3^4$ | $x^3 - 3x - 1$ | $-243 = -3^5$ | $x^3 - 3$ | $-972 = -2^2 \cdot 3^5$ | $x^3 - 6$ |
| $-108 = -2^2 \cdot 3^3$ | $x^3 - 2$ | $-324 = -2^2 \cdot 3^4$ | $x^3 - 3x - 4$ | $-972 = -2^2 \cdot 3^5$ | $x^3 - 12$ |
| $-216 = -2^3 \cdot 3^3$ | $x^3 + 3x - 2$ | $-648 = -2^3 \cdot 3^4$ | $x^3 - 3x - 10$ | $1944 = 2^3 \cdot 3^5$ | $x^3 - 9x - 6$ |

The exponent of $3$ is $3$, $4$ or $5$ for all of them. So $3$ is totally ramified in each field, and all three values of @ex:ldif-exponents occur. No cubic field is ramified only at $2$. The two fields with $d_E = -972$ are different. Over $\mathbb{Q}_7$ the number $6 \equiv -1$ is a cube, while $12 \equiv 5$ is not. So $7$ splits completely in the first field, and it is inert in the second one. @fig:ldif-finite shows the fields on a line.
:::

::: figure fig:ldif-finite {fig=t5-ldif-finite width=0.95}
The $7$ quadratic and the $9$ cubic fields that are unramified outside $2$ and $3$, on a line by $\log\lvert d_E \rvert$. Fields with a positive discriminant are above the line, and the others are below it. The thick mark on each row is the bound of @thm:ldif-finite, $24$ for degree $2$ and $7776$ for degree $3$.
:::

## Computing a discriminant prime by prime

For a cubic field the local method is short enough for a program. Let $h(x)$ be a monic irreducible polynomial of degree $3$ with whole coefficients and the discriminant $D$. By @thm:nrmd-index the exponents of $p$ in $D$ and in $d_E$ differ by an even number. So only the primes with $p^2 \mid D$ are interesting.

If $h(x)$ has a root $c$ in $\mathbb{Z}_p$, then $h(x) = (x - c)q(x)$ and $D = \operatorname{disc}(q) \cdot q(c)^2$. So $\mathbb{Q}_p[x]/(q) \cong \mathbb{Q}_p[x]/(x^2 - D)$, the algebra of $\sqrt D$, and the exponent depends only on the class of $D$ modulo squares.

::: algorithm alg:ldif-discriminant (The discriminant of a cubic field)
Input: the coefficients of $h(x) = x^3 + bx^2 + cx + d$, irreducible over $\mathbb{Q}$. Output: $d_E$ for the field $E$ of a root.

1. Compute $D = \operatorname{disc}h$, and find the primes $p$ with $p^2 \mid D$. For each of them compute the exponent $s_p$ of $p$ in $d_E$ by steps 2 to 5. Then $d_E = D\prod_p p^{s_p - v_p(D)}$.
2. If $h(x)$ is not a cube $(x - a)^3$ modulo $p$, go to step 5. If it is, replace $h(x)$ by $h(x + a)$. Now $p$ divides $b$, $c$ and $d$.
3. If the Newton polygon of $h(x)$ has more than one side, go to step 5. If not, let $r = v_p(d)$. If $3 \mid r$, replace $h(x)$ by $p^{-r}h(p^{r/3}x)$ and go to step 2.
4. Now $L = \mathbb{Q}_p[x]/(h)$ is totally ramified. If $p \neq 3$, then $s_p = 2$. If $p = 3$, find the Eisenstein polynomial of $\Pi = \alpha/3^{(r - 1)/3}$ for $r \equiv 1 \pmod 3$ or of $\Pi = \alpha^2/3^{(2r - 1)/3}$ for $r \equiv 2 \pmod 3$, where $\alpha$ is a root of $h(x)$. Then $s_p = d(L/\mathbb{Q}_3)$ by @alg:ldif-exponent.
5. $h(x)$ has a root in $\mathbb{Z}_p$, or it is irreducible modulo $p$. For odd $p$ let $s_p$ be $0$ if $v_p(D)$ is even, and $1$ if it is odd. For $p = 2$ write $D = 4^jD'$ with $4 \nmid D'$. Then $s_2$ is $0$ for $D' \equiv 1 \pmod 4$, it is $2$ for $D' \equiv 3 \pmod 4$, and $3$ for even $D'$.
:::

In step 5 we use $D$ of the last polynomial. Each replacement in step 3 divides it by $p^{2r}$, so its class does not change and the algorithm stops. If $h(x)$ is irreducible modulo $p$, then $L$ is unramified and $D$ is a unit. For $p = 2$ the field of $\sqrt D$ is unramified in this case too, so $D \equiv 1 \pmod 4$, and the step gives $0$.

::: example ex:ldif-algorithm (The algorithm by hand)
Let $h(x) = x^3 - 3x - 10$, with $D = 108 - 2700 = -2592 = -2^5 \cdot 3^4$.

*$p = 2$.* Modulo $2$ we have $h(x) \equiv x^3 + x = x(x + 1)^2$. This is not a cube. So step 5 applies with $D = 4^2 \cdot (-162)$, and $s_2 = 3$.

*$p = 3$.* Modulo $3$ we have $h(x) \equiv x^3 - 1 = (x - 1)^3$. Then $h(x + 1) = x^3 + 3x^2 - 12$. The points $(0, 1)$, $(2, 1)$ and $(3, 0)$ give one side with $r = 1$. This is an Eisenstein polynomial. In @eq:ldif-eisenstein the term with $i = 1$ is missing, the one with $i = 2$ is $3 + 1 = 4$, and the one with $i = 3$ is $5$. So $s_3 = 4$, and $d_E = -2^3 \cdot 3^4 = -648$.
:::

```go file=examples/T5/different/different.go region=cubic
// local returns the exponent of p in the discriminant of the field of a root
// of x^3 + bx^2 + cx + d.
func local(b, c, d, p int64) int {
    for {
        a := mod(-d, p) // for p = 3 the cube root of -d modulo 3 is -d
        if p != 3 {
            a = mod(-b*inverse(3, p), p)
        }
        b, c, d = b+3*a, c+2*a*b+3*a*a, d+a*(c+a*(b+a))
        r := val(d, p)
        if b%p != 0 || c%p != 0 || d%p != 0 || 3*val(b, p) < r || 3*val(c, p) < 2*r {
            return quadratic(Disc(b, c, d), p) // step 5
        }
        if r%3 == 0 {
            q := power(p, r/3)
            b, c, d = b/q, c/(q*q), d/(q*q*q)
            continue
        }
        if p != 3 {
            return 2
        }
        if r%3 == 2 { // pass to the square of the root
            b, c, d = 2*c-b*b, c*c-2*b*d, -d*d
            r *= 2
        }
        q := power(p, r/3)
        return Exponent(p, []int64{d / (q * q * q), c / (q * q), b / q, 1})
    }
}
```

The function `Discriminant` factors $D$, calls `local` for the primes with $p^2 \mid D$, and multiplies. The tests compare it with @prop:nrmd-pure-cubic for all pure cubic fields with $m \leq 200$, and `Exponent` with the known discriminants of quadratic fields. They also compare `Exponent` with Hilbert's formula for the Galois extensions of Chapter 7, and find the nine fields of @ex:ldif-two-three.

::: check chk:ldif-finite
1. Give the bound of the theorem for quadratic fields and $S = \{2\}$. Which fields are there?
2. Use the algorithm for $x^3 - 9x - 6$.
3. Let $E$ be a cubic field that is ramified only at $5$. Show that $\lvert d_E \rvert$ is $5$ or $25$. Then exclude $\pm5$ and $-25$ with @eq:geon-lower and @thm:nrmd-stickelberger.
:::
