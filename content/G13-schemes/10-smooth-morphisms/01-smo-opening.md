---
title: A derivative without a limit
---

## A number with square zero

Let $A$ be a ring. In the dual numbers $A[\varepsilon]$ we have $\varepsilon^2 = 0$ (@def:aff-thickening). So $(a + \varepsilon)^m = a^m + ma^{m - 1}\varepsilon$, because all other terms of the binomial theorem contain $\varepsilon^2$. For a polynomial $f \in A[x]$ let $f'$ be the polynomial with $mx^{m - 1}$ in place of each $x^m$. Taking sums we get
$$ f(a + b\varepsilon) = f(a) + f'(a)\,b\,\varepsilon \qquad (a, b \in A) . $$ {#eq:smo-dual}
This is Taylor's formula, and here it is exact. It holds over every ring, also where $m = 0$ in $A$.

::: algorithm alg:smo-dual (The derivative by dual numbers)
*Input:* a polynomial $f = c_0 + c_1x + \dots + c_dx^d$ over $\mathbb{Z}/m$, and $a \in \mathbb{Z}/m$. *Output:* $f(a)$ and $f'(a)$.

1. Put $r = 0$ in $(\mathbb{Z}/m)[\varepsilon]$.
2. For $i = d, d - 1, \dots, 0$ replace $r$ by $r \cdot (a + \varepsilon) + c_i$.
3. Return the two parts of $r = f(a) + f'(a)\varepsilon$.
:::

*Why it is correct.* Steps 1 and 2 are Horner's rule for $f(a + \varepsilon)$, and @eq:smo-dual gives the result. No formula for the derivative occurs in the program.

```go file=examples/G13/smooth/smooth.go region=dual
// Dual is the number A + B e over Z/m, where e^2 = 0.
type Dual struct{ A, B int }

// Taylor returns f(a + e) for f = c[0] + c[1] x + c[2] x^2 + ... over Z/m. The numbers a and c[i] lie between 0 and m-1.
func Taylor(c []int, a, m int) Dual {
    var r Dual
    for i := len(c) - 1; i >= 0; i-- {
        r = Dual{(r.A*a + c[i]) % m, (r.A + r.B*a) % m} // r (a + e) + c[i]
    }
    return r
}
```

For the graph in @fig:smo-opening the program returns $f(2 + \varepsilon) = 3 + 4\varepsilon$ over $\mathbb{F}_5$.

## Tangent vectors of a curve

Let $k$ be a field, $g \in k[x, y]$, and $(a, b)$ a point with coordinates in $k$ on the curve $g = 0$. A morphism from $\operatorname{Spec} k[\varepsilon]$ to the curve that starts at $(a, b)$ is a solution $(a + u\varepsilon, b + v\varepsilon)$ of $g = 0$. By @eq:smo-dual for each variable this means
$$ \frac{\partial g}{\partial x}(a, b)\,u + \frac{\partial g}{\partial y}(a, b)\,v = 0 . $$ {#eq:smo-tangent}
So the tangent vectors at a point are a vector space, of dimension $1$ or $2$. The dimension is $2$ exactly when both derivatives vanish at the point.

::: example ex:smo-tangent-line (A curve with a tangent line at each point)
Let $g = y^2 - x^3 + x$. The derivatives are $1 - 3x^2$ and $2y$. Let the characteristic of $k$ be different from $2$, and suppose that both vanish at $(a, b)$. Then $b = 0$, so $a \in \{0, 1, -1\}$. But $1 - 3a^2$ is $1$ or $-2$ there, and it is not $0$. So the curve $y^2 = x^3 - x$ has a tangent line at each point with coordinates in $k$.

In characteristic $2$ the derivatives are $1 + x^2 = (1 + x)^2$ and $0$. They vanish at $(1, 0)$, and this point is on the curve. There each vector $(u, v)$ is a tangent vector.
:::

The coordinates are integers, so the curve lives over $\mathbb{Z}$, and we have one curve over each prime. The prime $2$ is different from the others. Our aim is a language in which this is a statement on one morphism $X \to \operatorname{Spec}\mathbb{Z}$. For this we need the derivatives of a function before we choose a point.

::: check chk:smo-opening
1. Compute $f(1 + \varepsilon)$ for $f = x^4 + x$ over $\mathbb{Z}/6$. What is $f'(1)$?
2. Let $k$ have characteristic $p$. For which $u$ is $(a + u\varepsilon)^p = a^p$?
3. Find the tangent vectors of $xy = 0$ at $(0, 0)$ and at $(1, 0)$.
4. The polynomials $x^5 - x$ and $0$ have the same values on $\mathbb{F}_5$. Do they have the same derivatives?
:::
