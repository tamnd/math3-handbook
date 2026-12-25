---
title: Computing in K(α)
---

By @thm:fext-simple-structure, every element of $K(\alpha)$ is $f(\alpha)$ for one polynomial $f$ of degree less than $n = \deg m_\alpha$. So a computer can store an element as the list of the $n$ coefficients of $f$. This section gives the methods for products and inverses, and it attaches two numbers to each element, its norm and its trace.

## Products

To multiply $f(\alpha)$ and $g(\alpha)$, multiply the polynomials and divide by $m = m_\alpha$: if $fg = qm + r$ with $\deg r < n$, then $f(\alpha)g(\alpha) = r(\alpha)$, since $m(\alpha) = 0$.

::: algorithm alg:fext-arith (Arithmetic in K[x]/(m))
1. add $f$ and $g$ coefficient by coefficient, to get the sum
2. multiply $f$ and $g$ as polynomials
3. divide $fg$ by $m$ with remainder, to get $fg = qm + r$ with $\deg r < n$
4. return $r$ as the product
:::

In $\mathbb{Q}(\sqrt[3]{2})$, with $m = x^3 - 2$, the product of $1 + \theta$ and $1 - \theta + \theta^2$ is $1 + \theta^3 = 3$. The package `numfield` stores an element of an extension with several generators in the same way, as its coordinates in the basis of products of powers $x_1^{e_1} \cdots x_r^{e_r}$. To multiply two basis monomials it adds the exponents, and it replaces each power $x_k^{e}$ by its remainder modulo the polynomial $m_k$ of the generator $x_k$, one generator at a time.

```go file=examples/A5/numfield/numfield.go region=arith
// the coefficients of x^(e_i + e_j), one variable at a time
terms := map[int]*big.Rat{0: c}
stride := 1
for k, d := range a.deg {
    r := a.red[k][ei[k]+ej[k]]
    next := map[int]*big.Rat{}
    for pos, w := range terms {
        for s := 0; s <= r.Degree(); s++ {
            if r[s].Sign() == 0 {
                continue
            }
            q := pos + s*stride
            if next[q] == nil {
                next[q] = new(big.Rat)
            }
            next[q].Add(next[q], t.Mul(w, r[s]))
        }
    }
    terms = next
    stride *= d
}
```

## Inverses

The proof of A4, @prop:rquo-irreducible-maximal, is also a method, and A4 ran it over $\mathbb{F}_p$ as @alg:rquo-quotient-field. Over any field it reads the same. Let $f(\alpha) \neq 0$. Then $m$ does not divide $f$, and since $m$ is irreducible, $\gcd(m, f) = 1$. The [[extended-euclidean-algorithm|extended Euclidean algorithm]] gives $s$ and $t$ with $sm + tf = 1$. At $\alpha$ this says $t(\alpha)f(\alpha) = 1$.

::: algorithm alg:fext-inverse (The inverse in K[x]/(m))
1. run the extended Euclidean algorithm on $m$ and $f$, to get $d$, $s$ and $t$ with $sm + tf = d$ and $d$ monic
2. if $\deg d \geq 1$
3. | return "no inverse": $f(\alpha) = 0$, or $m$ is not irreducible
4. return the remainder of $t$ on division by $m$
:::

::: example ex:fext-inverse-cbrt2 (Two inverses in Q(∛2))
Let $\theta = \sqrt[3]{2}$. To invert $1 + \theta + \theta^2$, divide $x^3 - 2$ by $x^2 + x + 1$:
$$ x^3 - 2 = (x - 1)(x^2 + x + 1) - 1 . $$
So $(x - 1)(x^2 + x + 1) - (x^3 - 2) = 1$, and $t = x - 1$. This gives $(1 + \theta + \theta^2)^{-1} = \theta - 1$, which is @eq:fext-cbrt-inverse. To invert $1 + \theta$, divide $x^3 - 2$ by $x + 1$:
$$ x^3 - 2 = (x^2 - x + 1)(x + 1) - 3 . $$
So $(x^2 - x + 1)(x + 1) - (x^3 - 2) = 3$, and
$$ \frac{1}{1 + \sqrt[3]{2}} = \frac{1 - \sqrt[3]{2} + \sqrt[3]{4}}{3} . $$
:::

The function `InvEuclid` of the package does these steps with the polynomials of A2 and their exact rational coefficients.

```go file=examples/A5/numfield/numfield.go region=inverse
g := poly.FromRats(u)
d, _, t := poly.ExtGCD(a.mods[0], g)
if d.Degree() != 0 {
    return nil, ErrNotInvertible
}
return a.FromPoly(t), nil
```

## Multiplication by α is a linear map

For $\beta \in L$, multiplication by $\beta$ is a $K$-linear map
$$ \mu_\beta \colon L \to L, \qquad x \mapsto \beta x . $$
It is linear because $\beta(x + y) = \beta x + \beta y$ and $\beta(cx) = c(\beta x)$ for $c \in K$. A2 attached a minimal polynomial to every operator on a space of finite dimension (A2, @def:minp-minimal-polynomial). For $\mu_\alpha$, it is the minimal polynomial of the element.

::: proposition prop:fext-operator-minpoly (The minimal polynomial of an element as the minimal polynomial of an operator)
Let $L/K$ be a finite extension and $\alpha \in L$. Then $\alpha$ is algebraic over $K$, and the minimal polynomial $m_{\mu_\alpha}$ of the operator $\mu_\alpha$ is $m_\alpha$. On $K(\alpha)$, with the basis $1, \alpha, \dots, \alpha^{n-1}$, the matrix of $\mu_\alpha$ is the [[companion-matrix|companion matrix]] $C(m_\alpha)$, and its characteristic polynomial is $m_\alpha$.
:::

::: proof
For $f \in K[x]$, the operator $f(\mu_\alpha)$ is $\mu_{f(\alpha)}$, since $\mu_\alpha^k = \mu_{\alpha^k}$ and the map $\beta \mapsto \mu_\beta$ is $K$-linear. Now $\mu_{f(\alpha)}$ sends $1$ to $f(\alpha)$, so it is zero exactly when $f(\alpha) = 0$. So the polynomials that kill the operator are those with the root $\alpha$. The operator has a nonzero minimal polynomial because $L$ has finite dimension, so $\alpha$ is algebraic and the two monic generators agree. On $K(\alpha)$, the vector $1$ has the images $\alpha, \alpha^2, \dots$ under $\mu_\alpha$, so $1$ generates $K(\alpha)$ as a cyclic subspace, and the matrix in the basis $1, \alpha, \dots, \alpha^{n-1}$ is $C(m_\alpha)$ by A2, @thm:rcf-cyclic-companion.
:::

::: lean prop:fext-operator-minpoly
:::

For $\theta = \sqrt[3]{2}$, the images of $1, \theta, \theta^2$ are $\theta, \theta^2, 2$ (@fig:fext-companion), so
$$ \mu_\theta = \begin{pmatrix} 0 & 0 & 2 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{pmatrix}, \qquad \det(xI - \mu_\theta) = x^3 - 2 . $$

::: figure fig:fext-companion {fig=a5-fext-companion width=0.85}
Multiplication by $\theta = \sqrt[3]{2}$ on the basis $1, \theta, \theta^2$ of $\mathbb{Q}(\theta)$. Left: the basis vectors as points, with an arrow from each to its image: $1 \mapsto \theta$, $\theta \mapsto \theta^2$, and $\theta^2 \mapsto 2$, which is twice the first vector. Right: the matrix, whose columns are the images. It is the companion matrix of $x^3 - 2$.
:::

## Norm and trace

::: definition def:fext-norm-trace (Field norm and field trace)
Let $L/K$ be a finite extension and $\beta \in L$. The **field norm** of $\beta$ is $N_{L/K}(\beta) = \det \mu_\beta$, and the **field trace** of $\beta$ is $\operatorname{Tr}_{L/K}(\beta) = \operatorname{tr} \mu_\beta$. We also call $N_{L/K}$ the norm from $L$ to $K$.
:::

::: lean def:fext-norm-trace
:::

The determinant and the trace do not depend on the basis, so the norm and the trace are well defined, and they lie in $K$. When the fields are clear we write $N$ and $\operatorname{Tr}$.

::: proposition prop:fext-norm-multiplicative (Rules for the norm and the trace)
Let $L/K$ be a finite extension of degree $n$, let $\beta, \gamma \in L$ and $c \in K$.

1. $N(\beta\gamma) = N(\beta)N(\gamma)$ and $\operatorname{Tr}(\beta + \gamma) = \operatorname{Tr}(\beta) + \operatorname{Tr}(\gamma)$.
2. $N(c) = c^n$ and $\operatorname{Tr}(c) = nc$.
3. $N(\beta) \neq 0$ exactly when $\beta \neq 0$.
4. If $L = K(\alpha)$ and $m_\alpha = x^n + a_{n-1}x^{n-1} + \dots + a_0$, then $N(\alpha) = (-1)^n a_0$ and $\operatorname{Tr}(\alpha) = -a_{n-1}$.
:::

::: proof
1. $\mu_{\beta\gamma} = \mu_\beta \circ \mu_\gamma$ and $\mu_{\beta + \gamma} = \mu_\beta + \mu_\gamma$. The determinant is multiplicative and the trace is additive.
2. $\mu_c$ is $c$ times the identity of a space of dimension $n$.
3. If $\beta \neq 0$, then $\mu_{\beta^{-1}}$ is an inverse of $\mu_\beta$, so $\det \mu_\beta \neq 0$. And $\mu_0 = 0$.
4. By @prop:fext-operator-minpoly, the characteristic polynomial $\det(xI - \mu_\alpha)$ is $m_\alpha$. Its constant term is $\det(-\mu_\alpha) = (-1)^n N(\alpha)$, and its coefficient of $x^{n-1}$ is $-\operatorname{tr} \mu_\alpha$.
:::

::: lean prop:fext-norm-multiplicative
:::

::: example ex:fext-norms (Norms and traces)
1. In $\mathbb{Q}(\sqrt d)$ with $d$ not a square, the matrix of $\mu_{a + b\sqrt d}$ on the basis $1, \sqrt d$ has the columns $(a, b)$ and $(bd, a)$. So $N(a + b\sqrt d) = a^2 - db^2$, the [[ring-norm|norm]] of A4, and $\operatorname{Tr}(a + b\sqrt d) = 2a$.
2. In $\mathbb{Q}(\sqrt[3]{2})$, $m_\theta = x^3 - 2$ gives $N(\theta) = 2$ and $\operatorname{Tr}(\theta) = 0$. The element $1 + \theta$ has minimal polynomial $(x - 1)^3 - 2 = x^3 - 3x^2 + 3x - 3$, so $N(1 + \theta) = 3$ and $\operatorname{Tr}(1 + \theta) = 3$. The 3 in the denominator of @ex:fext-inverse-cbrt2 is this norm.
3. In $\mathbb{Q}(\sqrt 2, \sqrt 3)$, the norm of $1 + \sqrt 2 + \sqrt 3$ is $-8$, the product of the four numbers $1 \pm \sqrt 2 \pm \sqrt 3$. @exr:fext-norm-conjugates shows why the norm is such a product.
4. In $\mathbb{F}_4/\mathbb{F}_2$, $m_\alpha = x^2 + x + 1$ gives $N(\alpha) = 1$ and $\operatorname{Tr}(\alpha) = 1$.
:::

The norm explains the denominators of inverses. By the theorem of Cayley and Hamilton, the characteristic polynomial $\chi$ of $\mu_\beta$ kills it, and $\chi(0) = (-1)^n N(\beta)$. So $\beta^{-1}$ is a polynomial in $\beta$ divided by $N(\beta)$. The function `Inv` of the package uses the minimal polynomial of $\beta$ in the same way. The functions `Norm` and `Trace` build the matrix as below, and then compute its determinant and its trace with exact rationals.

::: algorithm alg:fext-norm-trace (Norm and trace by the matrix of multiplication)
1. for each basis vector $b_j$ of $L$ over $K$
2. | compute $\beta b_j$, and write its coordinates as the column $j$ of a matrix $M$
3. return $\det M$, by Gaussian elimination, and $\operatorname{tr} M$
:::

```go file=examples/A5/numfield/numfield.go region=matrix
for j := 0; j < a.dim; j++ {
    b := a.Zero()
    b[j].SetInt64(1)
    c := a.Mul(u, b)
    for i := range m {
        m[i][j] = c[i]
    }
}
```

The tests of the package check $N(1 + \sqrt[3]{2}) = 3$, $\operatorname{Tr}(\sqrt[3]{2}) = 0$ and $N(1 + \sqrt 2 + \sqrt 3) = -8$, and they check rule 1 of @prop:fext-norm-multiplicative on two sample elements of $\mathbb{Q}(\sqrt 2, \sqrt 3)$. They also check that $N(a + b\sqrt d) = a^2 - db^2$ for five values of $d$.

::: pitfall pit:fext-norm-depends (The norm depends on both fields)
The norm of $\sqrt 2$ from $\mathbb{Q}(\sqrt 2)$ to $\mathbb{Q}$ is $-2$, but from $\mathbb{Q}(\sqrt 2, \sqrt 3)$ to $\mathbb{Q}$ it is $4$, and from $\mathbb{Q}(\sqrt 2)$ to itself it is $\sqrt 2$. Always write the two fields of the norm when more than two fields are in play.
:::

::: check chk:fext-compute
1. In $\mathbb{Q}(\sqrt[3]{2})$, write $(1 + \theta)^2$ and $\theta^4$ in the basis $1, \theta, \theta^2$.
2. Compute $N(\theta^2)$ and $\operatorname{Tr}(\theta^2)$ for $\theta = \sqrt[3]{2}$.
3. In $\mathbb{Q}(i)$, compute $N(3 + 4i)$. Find an element $\beta$ with $\beta^2 = 3 + 4i$, and check that $N(\beta)^2 = N(3 + 4i)$.
:::
