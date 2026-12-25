---
title: Number fields
---

The numbers $a + b\sqrt{-26}$ with rational $a$ and $b$ form a field of dimension $2$ over $\mathbb{Q}$. Equations of higher degree lead to fields of higher dimension.

::: definition def:nfld-number-field (Number field)
A **number field** is a field $K$ that contains $\mathbb{Q}$ and has finite dimension as a vector space over $\mathbb{Q}$. The dimension $n = [K : \mathbb{Q}]$ is the degree of $K$.
:::

::: lean def:nfld-number-field
:::

A number field of degree $2$ is a *quadratic field*, and one of degree $3$ is a *cubic field*. By A5, @thm:fext-finite-algebraic, every element $\alpha$ of $K$ is algebraic over $\mathbb{Q}$, and the degree of its minimal polynomial $m_\alpha$ divides $n$. In a cubic field this degree is $1$ or $3$, so each element outside $\mathbb{Q}$ generates the field.

The definition does not put $K$ inside the complex numbers. This matters: the field $\mathbb{Q}[x]/(x^3 - 2)$ sits in $\mathbb{C}$ in three ways, and no way is better than the others. When we write $\mathbb{Q}(\sqrt[3]{2})$ or $\mathbb{Q}(i)$, we name one such copy.

## One generator is enough

Since $\mathbb{Q}$ has characteristic $0$, every finite extension of $\mathbb{Q}$ is separable (A5, @thm:sepn-char-zero). So the primitive element theorem applies to each number field $K$ (A5, @thm:sepn-primitive-element), and $K = \mathbb{Q}(\theta)$ for some $\theta \in K$. Let $f = m_\theta$, of degree $n$. By A5, @thm:fext-simple-structure, the numbers $1, \theta, \dots, \theta^{n-1}$ form a basis of $K$ over $\mathbb{Q}$, and
$$ \mathbb{Q}[x]/(f) \cong K, \qquad u(x) + (f) \mapsto u(\theta) . $$ {#eq:nfld-presentation}
So a number field is given by one irreducible polynomial. The table shows four fields that return in this book.

| Field | $f(x)$ | $n$ | A basis over $\mathbb{Q}$ |
| --- | --- | --- | --- |
| $\mathbb{Q}(\sqrt 2)$ | $x^2 - 2$ | 2 | $1, \sqrt 2$ |
| $\mathbb{Q}(i)$ | $x^2 + 1$ | 2 | $1, i$ |
| $\mathbb{Q}(\sqrt[3]{2})$ | $x^3 - 2$ | 3 | $1, \sqrt[3]{2}, \sqrt[3]{4}$ |
| $\mathbb{Q}(\zeta_5)$ | $x^4 + x^3 + x^2 + x + 1$ | 4 | $1, \zeta_5, \zeta_5^2, \zeta_5^3$ |

Here $\zeta_5 = e^{2\pi i/5}$, and the last polynomial is irreducible by A5, @thm:cycl-irreducible. As sets of points the four fields look different. The numbers $a + b\sqrt 2$ lie on the real line and are dense in it, and the numbers $a + bi$ are dense in the plane. The field $\mathbb{Q}(\sqrt[3]{2})$ lies on the real line too, but its two other copies in $\mathbb{C}$ do not. @sec:nfld-embeddings draws the pictures that show all copies at once.

::: example ex:nfld-sqrt23 (A field with two square roots)
The field $\mathbb{Q}(\sqrt 2, \sqrt 3)$ has degree $4$, and $\theta = \sqrt 2 + \sqrt 3$ generates it. From $\theta^2 = 5 + 2\sqrt 6$ we get $(\theta^2 - 5)^2 = 24$, so $\theta$ is a root of
$$ f(x) = x^4 - 10x^2 + 1 . $$
This is the minimal polynomial of $\theta$ (A5, @ex:fext-minpoly-sqrt23). The old generators are polynomials in the new one: $\theta^3 = 11\sqrt 2 + 9\sqrt 3$, so
$$ \sqrt 2 = \tfrac12(\theta^3 - 9\theta), \qquad \sqrt 3 = \tfrac12(11\theta - \theta^3) . $$
:::

## Computing in a number field

By @eq:nfld-presentation a program stores an element of $K$ as a polynomial $u$ of degree less than $n$ with rational coefficients. The product is a product of polynomials, reduced modulo $f$. The inverse comes from the Euclidean algorithm for $f$ and $u$.

::: algorithm alg:nfld-arithmetic (Arithmetic in $\mathbb{Q}(\theta) = \mathbb{Q}[x]/(f)$)
Input: $f$ monic and irreducible of degree $n$, and $u, v \in \mathbb{Q}[x]$ of degree less than $n$.

1. product: multiply $u$ and $v$, and return the remainder of $uv$ on division by $f$
2. inverse, for $u \neq 0$: set $(r_0, t_0) = (f, 0)$ and $(r_1, t_1) = (u, 1)$
3. | while $r_1$ is not constant: let $q$ and $r$ be the quotient and the remainder of $r_0$ by $r_1$, and replace $(r_0, t_0), (r_1, t_1)$ by $(r_1, t_1), (r, t_0 - qt_1)$
4. | return $t_1/r_1$
5. minimal polynomial: write $1, u, u^2, \dots$ as vectors in $\mathbb{Q}^n$, find the least $k$ with $u^k = \sum_{i < k} c_iu^i$, and return $x^k - \sum_{i < k} c_ix^i$
:::

::: lean alg:nfld-arithmetic
:::

At each moment $r_0 - t_0u$ and $r_1 - t_1u$ are multiples of $f$. This holds at the start, and step 3 keeps it. The remainders have falling degrees, and their greatest common divisor is $\gcd(f, u) = 1$, since $f$ is irreducible and $u$ has smaller degree. So the loop ends with a constant $r_1 \neq 0$, and then $t_1u = r_1$ in $K$. Step 5 stops at some $k \leq n$, and it returns the monic polynomial of least degree with the root $u(\theta)$, which is the minimal polynomial (A5, @prop:fext-minpoly-unique).

```go file=examples/T2/nfld/nfld.go region=inverse
// Inverse returns the inverse of u. At each step r0 - t0*u and r1 - t1*u are
// multiples of F, and the degree of r1 falls until r1 is a constant c != 0.
func (k Field) Inverse(u Poly) (Poly, error) {
    r0, r1 := k.F, u
    t0, t1 := Poly(nil), NewPoly(1)
    for len(r1) > 1 {
        q, r := r0.DivMod(r1)
        r0, r1 = r1, r
        t0, t1 = t1, t0.AddMul(big.NewRat(-1, 1), q.Mul(t1))
    }
    if len(r1) == 0 {
        return nil, errors.New("nfld: u is 0, or F is not irreducible")
    }
    return Poly(nil).AddMul(new(big.Rat).Inv(r1[0]), t1), nil
}
```

::: example ex:nfld-cbrt10-inverse (An inverse with a denominator)
Let $\theta = \sqrt[3]{10}$ and $u = \theta - 1$. Here one division is enough: $x^3 - 10 = (x - 1)(x^2 + x + 1) - 9$. So $(\theta - 1)(\theta^2 + \theta + 1) = 9$, and
$$ \frac{1}{\theta - 1} = \frac{1 + \theta + \theta^2}{9} . $$
Three times this number is $b = (1 + \theta + \theta^2)/3 = 3/(\theta - 1)$. It returns in the next section with a surprise.
:::

::: check chk:nfld-fields
1. Does a cubic field contain $\sqrt 2$?
2. Compute $\theta^5$ in $\mathbb{Q}(\theta) = \mathbb{Q}[x]/(x^3 - 2)$, and the inverse of $\theta$.
3. What does step 5 of @alg:nfld-arithmetic return for $u = 2$?
:::
