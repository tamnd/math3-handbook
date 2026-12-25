---
title: Computing with Witt vectors
---

We have two ways to add in $W_n(\mathbb{F}_q)$. One uses the polynomials $S_i$. The other goes through Teichmüller digits. The first one works for each ring $A$, the second one is faster.

## The polynomials

::: algorithm alg:lwit-polynomials (The polynomials for an operation)
1. given a prime $p$, a length $N$ and a polynomial $\Phi \in \mathbb{Z}[X, Y]$
2. for $n = 0, \dots, N - 1$: compute $r = \Phi(w_n(X_0, \dots, X_n), w_n(Y_0, \dots, Y_n)) - \sum_{i < n} p^i\Phi_i^{p^{n - i}}$
3. divide each coefficient of $r$ by $p^n$ and call the result $\Phi_n$; a remainder would contradict @thm:lwit-integral
4. output $\Phi_0, \dots, \Phi_{N - 1}$
:::

```go file=examples/T5/witt/witt.go region=polynomials
// Structure returns f_0, ..., f_(size-1) with w_n(f) = phi(w_n(X), w_n(Y)).
func Structure(p, size int, phi func(x, y Poly) Poly) ([]Poly, error) {
    var x, y, f []Poly
    for n := 0; n < size; n++ {
        x, y = append(x, X(n)), append(y, Y(n))
        r := phi(Ghost(p, n, x), Ghost(p, n, y))
        r.AddTo(Ghost(p, n, f), big.NewInt(-1)) // f has only n entries here
        q := big.NewInt(int64(pow(p, n)))
        for m, a := range r {
            b, rest := new(big.Int).QuoRem(a, q, new(big.Int))
            if rest.Sign() != 0 {
                return nil, fmt.Errorf("witt: %v is not divisible by %v", a, q)
            }
            r[m] = b
        }
        f = append(f, r)
    }
    return f, nil
}
```

Here `Ghost(p, n, f)` is $w_n(f_0, \dots, f_n)$, and a missing $f_n$ counts as $0$. How large are the results? Give the variables $X_i$ and $Y_i$ the weight $p^i$. The weight of a monomial is the sum of the weights of its factors.

::: proposition prop:lwit-weight (Weight and degree of $S_n$) {lean="none: the proof is long and is left to a later pass"}
All monomials of $S_n$ have the weight $p^n$. For $n \geq 1$ the coefficient of $X_0^{p^n - 1}Y_0$ in $S_n$ is $-1$. So $S_n$ has the degree $p^n$.
:::

::: proof
We use induction on $n$, and $S_0 = X_0 + Y_0$. The polynomials $w_n(X_0, \dots, X_n)$ and $w_n(Y_0, \dots, Y_n)$ have only monomials of weight $p^n$. The same holds for $S_i^{p^{n - i}}$ with $i < n$, since $S_i$ has the weight $p^i$. So it holds for $p^nS_n$.

For the coefficient put $X_i = Y_i = 0$ for $i \geq 1$, and compute modulo $Y_0^2$. By the first part $S_i$ becomes $c_iX_0^{p^i - 1}Y_0$ modulo $Y_0^2$ for $i \geq 1$. There is no term $X_0^{p^i}$, because $S_i(X; 0) = X_i$. For $1 \leq i < n$ the power $S_i^{p^{n - i}}$ is $0$ modulo $Y_0^2$. What remains of @eq:lwit-integral is
$$ X_0^{p^n} + p^nX_0^{p^n - 1}Y_0 + p^nc_nX_0^{p^n - 1}Y_0 \equiv X_0^{p^n} \pmod{Y_0^2} . $$
Hence $c_n = -1$. The variables have the weight at least $1$, so no monomial of weight $p^n$ has a degree larger than $p^n$.
:::

The degree grows by the factor $p$ in each step. The number of terms grows much faster, as @fig:lwit-growth shows. For $p = 5$ the polynomials $S_0, S_1, S_2$ have $2$, $6$ and $134$ terms. The coefficients grow too: the largest one in $S_3$ for $p = 3$ is $735103$ in absolute value.

::: figure fig:lwit-growth {fig=t5-lwit-growth width=0.8}
The number of terms of $S_n$ over $\mathbb{Z}$ on a logarithmic scale. For $p = 2$ and $n = 0, \dots, 5$ it is $2, 3, 8, 40, 454, 12576$. For $p = 3$ and $n = 0, \dots, 3$ it is $2, 4, 24, 640$. On such a scale a constant growth factor would give points on a line. Here the points bend upwards.
:::

## Teichmüller digits

Let $q = p^f$ and $\mathbb{F}_q = \mathbb{F}_p[z]/(\bar g)$ with a monic irreducible polynomial $\bar g$, and let $g \in \mathbb{Z}[z]$ be a monic lift. Then $\mathcal{O} = \mathbb{Z}_p[z]/(g)$ is the ring of integers of the unramified extension $K_f$, and $\mathcal{O}/p^n\mathcal{O}$ is a ring of polynomials with coefficients in $\mathbb{Z}/p^n$. By @cor:lwit-unramified it is $W_n(\mathbb{F}_q)$. The isomorphism is @eq:lwit-teichmuller-series.

::: algorithm alg:lwit-add (Sum in $W_n(\mathbb{F}_q)$ by digits)
1. given $x, y \in W_n(\mathbb{F}_q)$
2. compute $s = \sum_{i < n} [x_i^{1/p^i}]\,p^i + \sum_{i < n} [y_i^{1/p^i}]\,p^i$ in $\mathcal{O}/p^n\mathcal{O}$
3. for $i = 0, \dots, n - 1$: let $a_i$ be the class of $s$ modulo $p$, and replace $s$ by $(s - [a_i])/p$
4. output $(a_0, a_1^p, \dots, a_{n - 1}^{p^{n - 1}})$
:::

In step 3 the element $s$ is known modulo $p^{n - i}$ before the division and modulo $p^{n - i - 1}$ after it. This is enough for the digits that remain. The representative $[a]$ is found as in @thm:lcdv-teichmuller: take any lift and raise it $n - 1$ times to the power $q$. The root $x_i^{1/p^i}$ is a power of $x_i$, since the $f$-th power of the Frobenius map is the identity on $\mathbb{F}_q$.

```go file=examples/T5/witt/witt.go region=add
// Value is the element of O with the components x: the sum of the terms
// p^i * [x_i^(1/p^i)].
func (r *Ring) Value(x Vec) []int {
    s := make([]int, r.F)
    for i := r.N - 1; i >= 0; i-- {
        for j, c := range r.Teichmuller(r.frob(x[i], -i)) {
            s[j] = r.mod(r.P*s[j]+c, r.M)
        }
    }
    return s
}

// Components is the inverse of Value: it splits off one digit at a time.
func (r *Ring) Components(s []int) Vec {
    x := make(Vec, r.N)
    s = append([]int(nil), s...)
    for i := range x {
        a := make([]int, r.F)
        for j := range a {
            a[j] = s[j] % r.P
        }
        x[i] = r.frob(a, i)
        for j, c := range r.Teichmuller(a) {
            s[j] = r.mod(s[j]-c, r.M) / r.P
        }
    }
    return x
}
```

The sum is `Components` of the sum of two values, and the product is `Components` of their product. One sum needs $3n$ representatives. Each of them costs $n - 1$ powers with the exponent $q$, that is, about $n f\log_2 p$ squarings in $\mathcal{O}/p^n\mathcal{O}$. So the work grows only like a power of $n$, while the degree of $S_n$ is already $p^n$.

::: example ex:lwit-both-ways (One sum in two ways)
Let $p = 2$ and $\mathbb{F}_4 = \{0, 1, \omega, \omega^2\}$. We compute $(1, 0, 0) + (\omega, 0, 0)$ in $W_3(\mathbb{F}_4)$.

*By the polynomials.* We have $S_0 = 1 + \omega = \omega^2$ and $S_1 = -1 \cdot \omega = \omega$. If all variables except $X_0$ and $Y_0$ are $0$, then
$$ S_2 = - X_0^3Y_0 - 2X_0^2Y_0^2 - X_0Y_0^3 , $$ {#eq:lwit-s-two-short}
as you find in @exr:lwit-s-two. The value is $\omega + \omega^3 = \omega + 1 = \omega^2$. So the sum is $(\omega^2, \omega, \omega^2)$.

*By the digits.* In $\mathcal{O} = \mathbb{Z}_2[\omega]$ the sum of the values is $1 + \omega = -\omega^2$. Modulo $8$ this is $7\omega^2 = \omega^2 + 2\omega^2 + 4\omega^2$, and $\omega^2$ is a Teichmüller representative. The digits are $a_0 = a_1 = a_2 = \omega^2$. The components are $\omega^2$, $(\omega^2)^2 = \omega$ and $(\omega^2)^4 = \omega^2$.
:::

::: check chk:lwit-computing
1. In a monomial of $P_n$ take only the factors $X_i$. Which weight do they have together?
2. Do steps 2 to 4 of @alg:lwit-add for $(2, 0) + (2, 0)$ in $W_2(\mathbb{F}_3)$.
3. Why does the output of @alg:lwit-add not depend on the choice of the lift $g$?
:::
