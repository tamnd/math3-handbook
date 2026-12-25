---
title: Polynomials over a field
---

Let $F$ be a field. A polynomial over $F$ is an expression $p(x) = a_0 + a_1 x + \dots + a_m x^m$ with coefficients $a_i$ in $F$. Two polynomials are equal when their coefficients are equal. The polynomials over $F$ form the set $F[x]$, with the usual sum and product. If $a_m \neq 0$, the degree of $p$ is $m$ and $a_m$ is its leading coefficient. The zero polynomial has no degree, and we give it the degree $-\infty$. A polynomial is monic when its leading coefficient is $1$.

Over a finite field, a polynomial is not the same as the function that it gives. Over $\mathbb{F}_2$, the polynomial $x^2 + x$ is not zero, but its value at $0$ and at $1$ is $0$. This is why we compare coefficients, not values.

The leading coefficient of $pq$ is the product of the leading coefficients of $p$ and $q$. A product of nonzero elements of a field is not zero, so
$$ \deg(pq) = \deg p + \deg q. $$
In particular $pq \neq 0$ when $p \neq 0$ and $q \neq 0$, and we can cancel: if $pq = pr$ and $p \neq 0$, then $q = r$.

## Division with remainder

::: proposition prop:minp-division (Division with remainder)
Let $a$ and $b$ be polynomials over $F$, with $b \neq 0$. There are unique polynomials $q$ and $r$ with
$$ a = qb + r, \qquad \deg r < \deg b. $$
:::

::: proof
Existence, by induction on the degree of $a$. If $\deg a < \deg b$, take $q = 0$ and $r = a$. Otherwise let $a$ have degree $m$ and leading coefficient $\alpha$, and let $b$ have degree $n \leq m$ and leading coefficient $\beta$. The polynomial $a_1 = a - (\alpha / \beta) x^{m - n} b$ has degree less than $m$, because the terms of degree $m$ cancel. By induction, $a_1 = q_1 b + r$ with $\deg r < \deg b$. Then $a = (q_1 + (\alpha / \beta) x^{m-n}) b + r$.

Uniqueness. If $qb + r = q'b + r'$, then $(q - q')b = r' - r$. The right side has degree less than $\deg b$. If $q \neq q'$, the left side has degree at least $\deg b$. So $q = q'$, and then $r = r'$.
:::

::: lean prop:minp-division
:::

The proof is long division, and it works over each field because it divides only by the leading coefficient $\beta \neq 0$ of $b$. We call $q$ the [quotient]{.idx} and $r$ the [remainder]{.idx}. We say that $b$ divides $a$, and write $b \mid a$, when the remainder is $0$.

::: algorithm alg:minp-divmod (Division with remainder)
1. set $q = 0$ and $r = a$
2. while $\deg r \geq \deg b$
3. | let $k = \deg r - \deg b$ and $c = (\text{leading coefficient of } r) / (\text{leading coefficient of } b)$
4. | add $c x^k$ to $q$, and subtract $c x^k b$ from $r$
5. return $q$ and $r$
:::

```go file=examples/A2/poly/poly.go region=divmod
r = FromRats(a)
n := b.Degree()
q = make(Poly, max(r.Degree()-n+1, 0))
for i := range q {
    q[i] = new(big.Rat)
}
inv := new(big.Rat).Inv(b[n])
for r.Degree() >= n {
    k := r.Degree() - n                  // the next term of q is c x^k
    c := new(big.Rat).Mul(r.Lead(), inv) // it cancels the leading term of r
    q[k] = c
    for i := 0; i <= n; i++ {
        r[i+k].Sub(r[i+k], new(big.Rat).Mul(c, b[i]))
    }
    r = r.trim()
}
return q.trim(), r
```

The package `examples/A2/poly` stores a polynomial as its list of rational coefficients, so the arithmetic is exact. For instance, it divides $x^4 + 1$ by $x^2 + x + 1$ and finds
$$ x^4 + 1 = (x^2 - x)(x^2 + x + 1) + (x + 1). $$
With $b = x - c$ the remainder is a constant, and setting $x = c$ shows that it is $a(c)$. So $x - c$ divides $a$ exactly when $a(c) = 0$: this is the factor theorem, now over any field. A nonzero polynomial of degree $m$ has at most $m$ roots in $F$, since each root splits off a factor of degree $1$.

## Greatest common divisors

::: definition def:minp-gcd (Greatest common divisor)
Let $a$ and $b$ be polynomials over $F$, not both zero. A [greatest common divisor]{.idx} of $a$ and $b$ is a monic polynomial $g$ that divides $a$ and $b$ and is divisible by each common divisor of $a$ and $b$. We write $g = \gcd(a, b)$. When $\gcd(a, b) = 1$, the polynomials $a$ and $b$ are coprime.
:::

::: lean def:minp-gcd
:::

Two monic polynomials that divide each other are equal. So there is at most one gcd. The next proposition shows that there is one, and that it is a combination of $a$ and $b$.

::: proposition prop:minp-bezout (Bézout)
Let $a$ and $b$ be polynomials over $F$, not both zero. Then $\gcd(a, b)$ exists, and there are polynomials $s$ and $t$ with
$$ sa + tb = \gcd(a, b). $$
It is the monic polynomial of least degree of the form $sa + tb$.
:::

::: proof
The set $I = \{sa + tb : s, t \in F[x]\}$ contains a nonzero polynomial. Let $g$ be a polynomial of least degree in $I \setminus \{0\}$, and divide it by its leading coefficient, so that $g$ is monic and still in $I$. Divide $a$ by $g$: $a = qg + r$ with $\deg r < \deg g$. Then $r = a - qg$ is in $I$, and its degree is less than that of $g$, so $r = 0$. Thus $g \mid a$, and in the same way $g \mid b$. If $d$ divides $a$ and $b$, then $d$ divides $sa + tb = g$. So $g$ is the gcd.
:::

::: lean prop:minp-bezout
:::

The proof gives no method to find $s$ and $t$. [[euclidean-algorithm|Euclid's algorithm]] does. Divide $a$ by $b$, then $b$ by the remainder, and go on until the remainder is $0$:
$$ r_0 = a, \quad r_1 = b, \quad r_{i-1} = q_i r_i + r_{i+1}. $$
A common divisor of $r_{i-1}$ and $r_i$ divides $r_{i+1}$, and a common divisor of $r_i$ and $r_{i+1}$ divides $r_{i-1}$. So all the pairs $(r_{i-1}, r_i)$ have the same common divisors, and the last nonzero remainder, made monic, is the gcd. The degrees fall at each step, so the algorithm stops after at most $\deg b + 1$ divisions (@fig:minp-euclid-steps). If we keep $r_i = s_i a + t_i b$ for each remainder, we get $s$ and $t$ at the end.

::: algorithm alg:minp-gcd (Extended Euclid's algorithm)
1. set $(r_0, s_0, t_0) = (a, 1, 0)$ and $(r_1, s_1, t_1) = (b, 0, 1)$
2. while $r_1 \neq 0$
3. | divide: $r_0 = q r_1 + r$
4. | replace $(r_0, r_1)$ by $(r_1, r)$, $(s_0, s_1)$ by $(s_1, s_0 - q s_1)$ and $(t_0, t_1)$ by $(t_1, t_0 - q t_1)$
5. let $c$ be the leading coefficient of $r_0$
6. return $g = r_0 / c$, $s = s_0 / c$ and $t = t_0 / c$
:::

```go file=examples/A2/poly/poly.go region=gcd
r0, r1 := FromRats(a), FromRats(b)
s0, s1 := New(1), Poly{} // invariant: r0 = s0 a + t0 b
t0, t1 := Poly{}, New(1) // and r1 = s1 a + t1 b
for !r1.IsZero() {
    q, r := DivMod(r0, r1)
    r0, r1 = r1, r
    s0, s1 = s1, Sub(s0, Mul(q, s1))
    t0, t1 = t1, Sub(t0, Mul(q, t1))
}
if r0.IsZero() {
    return Poly{}, Poly{}, Poly{}
}
c := new(big.Rat).Inv(r0.Lead()) // make the gcd monic
return Scale(c, r0), Scale(c, s0), Scale(c, t0)
```

::: figure fig:minp-euclid-steps {fig=a2-minp-euclid-steps width=0.85}
The degrees of the remainders in Euclid's algorithm. For $x^6 + 1$ and $x^5 + 2x^3 + x + 1$ over $\mathbb{Q}$, each step lowers the degree by one, and the gcd is $1$. For $x^3 - 1$ and $x^2 - 1$, the second remainder is $0$, and the gcd is $x - 1$.
:::

::: example ex:minp-gcd (A gcd and its Bézout coefficients)
Let $a = x^3 - 1$ and $b = x^2 - 1$ over $\mathbb{Q}$. The first division gives $x^3 - 1 = x(x^2 - 1) + (x - 1)$. The second gives $x^2 - 1 = (x + 1)(x - 1) + 0$. So $\gcd(a, b) = x - 1$, and the first line gives $x - 1 = 1 \cdot a - x \cdot b$: here $s = 1$ and $t = -x$.
:::

## Irreducible polynomials and factorization

::: definition def:minp-irreducible (Irreducible polynomial)
A polynomial $p$ over $F$ of degree at least $1$ is an **irreducible polynomial** over $F$ when it is not a product of two polynomials over $F$ of smaller degree.
:::

::: lean def:minp-irreducible
:::

Irreducibility depends on the field. Each polynomial of degree $1$ is irreducible. A polynomial of degree $2$ or $3$ that is not irreducible has a factor of degree $1$, so it is irreducible over $F$ exactly when it has no root in $F$.

::: example ex:minp-irreducible (The same polynomial over four fields)
1. Over $\mathbb{Q}$, $x^2 - 2$ is irreducible, because $\sqrt{2}$ is not rational. Over $\mathbb{R}$ it is $(x - \sqrt{2})(x + \sqrt{2})$.
2. Over $\mathbb{R}$, $x^2 + 1$ is irreducible, because it has no real root. Over $\mathbb{C}$ it is $(x - i)(x + i)$.
3. Over $\mathbb{F}_2$, $x^2 + 1 = (x + 1)^2$, because $2x = 0$. And $x^2 + x + 1$ is irreducible over $\mathbb{F}_2$: its values at $0$ and $1$ are both $1$.
4. Over $\mathbb{C}$, the irreducible polynomials are those of degree $1$, by the fundamental theorem of algebra. Over $\mathbb{R}$ they are those of degree $1$ and those of degree $2$ with no real root (@exr:minp-irreducible).
:::

Irreducible polynomials play the part of the primes of F1. The central step is the same as for integers.

::: lemma lem:minp-euclid (Euclid's lemma)
Let $p$ be irreducible. If $p$ divides $ab$, then $p$ divides $a$ or $p$ divides $b$.
:::

::: proof
The monic divisors of $p$ are $1$ and $p$ divided by its leading coefficient. If $p$ does not divide $a$, then $\gcd(p, a) = 1$, so $sp + ta = 1$ for some $s$ and $t$. Multiply by $b$: $b = spb + tab$. The polynomial $p$ divides both terms, so it divides $b$.
:::

::: lean lem:minp-euclid
:::

::: proposition prop:minp-unique-factorization (Unique factorization)
Each monic polynomial $a$ over $F$ of degree at least $1$ is a product $a = p_1 p_2 \cdots p_k$ of monic irreducible polynomials. The factors are unique up to their order.
:::

::: proof
Existence, by induction on the degree. If $a$ is irreducible, take $k = 1$. Otherwise $a = bc$ with $b$ and $c$ of smaller degree, which we can take monic. Factor $b$ and $c$, and join the lists.

Uniqueness, by induction on $k$. Let $p_1 \cdots p_k = p'_1 \cdots p'_l$. By @lem:minp-euclid, applied again and again, $p_1$ divides some $p'_j$. Both are monic and irreducible, so $p_1 = p'_j$. Cancel it, and apply the induction to the two shorter products.
:::

::: lean prop:minp-unique-factorization
:::

We group equal factors and write $a = p_1^{e_1} \cdots p_k^{e_k}$ with distinct monic irreducible $p_i$. Then the monic divisors of $a$ are the products $p_1^{d_1} \cdots p_k^{d_k}$ with $0 \leq d_i \leq e_i$, and $\gcd(a, b)$ takes for each $p_i$ the smaller exponent. When a polynomial is a product of factors of degree $1$, we say that it [splits]{.idx} over $F$. Each polynomial splits over $\mathbb{C}$.

::: check chk:minp-polynomials
Find $\gcd(x^4 - 1, x^3 + x^2 + x + 1)$ over $\mathbb{Q}$ by Euclid's algorithm. Is $x^3 + x + 1$ irreducible over $\mathbb{F}_2$?
:::
