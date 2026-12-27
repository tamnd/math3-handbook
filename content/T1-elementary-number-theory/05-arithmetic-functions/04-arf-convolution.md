---
title: Dirichlet convolution
---

The sums over divisors of @sec:arf-multiplicative have a common shape. Each pairs a divisor $d$ of $n$ with the complementary divisor $n/d$. This section turns that shape into a product of functions.

::: definition def:arf-convolution (Dirichlet convolution)
The Dirichlet convolution of two arithmetic functions $f$ and $g$ is the arithmetic function
$$
(f * g)(n) = \sum_{d \mid n} f(d) \, g(n/d) = \sum_{de = n} f(d) \, g(e) ,
$$
where the second sum runs over the pairs of positive integers $(d, e)$ with $de = n$.
:::

::: lean def:arf-convolution
:::

This product $f * g$ is the **Dirichlet convolution**, or the Dirichlet product, of $f$ and $g$. The pairs $(d, e)$ with $de = n$ are the lattice points on the hyperbola $xy = n$ in the first quadrant, as in @fig:arf-convolution. There are $\tau(n)$ of them.

::: figure fig:arf-convolution {fig=t1-arf-convolution width=0.5}
The six pairs $(d, e)$ with $de = 12$ on the hyperbola $xy = 12$. The value $(f * g)(12)$ adds $f(d) g(e)$ over these points.
:::

::: example ex:arf-convolution-examples (Old functions as products)
With $f * \mathbf{1}(n) = \sum_{d \mid n} f(d)$, the functions of @sec:arf-functions become products:
$$
\tau = \mathbf{1} * \mathbf{1}, \qquad \sigma = \mathrm{id} * \mathbf{1}, \qquad \sigma_k = \mathrm{id}_k * \mathbf{1}, \qquad \mathrm{id} = \varphi * \mathbf{1} .
$$
Here $\mathrm{id}_k(n) = n^k$, and the last identity is @thm:ord-sum-phi. Also $f * \varepsilon = f$ for every $f$, since only the pair $(n, 1)$ has $\varepsilon(e) \neq 0$.
:::

::: proposition prop:arf-convolution-rules (Rules of the product)
For arithmetic functions $f$, $g$ and $h$:

1. $f * g = g * f$;
2. $(f * g) * h = f * (g * h)$;
3. $f * \varepsilon = f$;
4. $f * (g + h) = f * g + f * h$.
:::

::: proof
The first sum of @def:arf-convolution is symmetric in the two factors of the pair $(d, e)$, which gives part 1. For part 2, both sides at $n$ are equal to
$$
\sum_{abc = n} f(a) \, g(b) \, h(c) ,
$$
the sum over the triples of positive integers with product $n$. On the left, group the triples by $d = ab$; on the right, group them by $e = bc$. Part 3 is in @ex:arf-convolution-examples, and part 4 follows from the distributive law in each term.
:::

::: lean prop:arf-convolution-rules
:::

So the arithmetic functions with $+$ and $*$ form a commutative ring with the unit $\varepsilon$. The next question is which functions have an inverse in this ring.

::: theorem thm:arf-convolution-group (Dirichlet inverses)
An arithmetic function $f$ has a Dirichlet inverse, a function $g$ with $f * g = \varepsilon$, if and only if $f(1) \neq 0$. The inverse is unique, and it is given by $g(1) = 1/f(1)$ and, for $n > 1$,
$$
g(n) = -\frac{1}{f(1)} \sum_{d \mid n, \, d > 1} f(d) \, g(n/d) .
$$
:::

::: proof
If $f * g = \varepsilon$, then $f(1) g(1) = \varepsilon(1) = 1$, so $f(1) \neq 0$. Conversely let $f(1) \neq 0$. The equation $(f * g)(n) = \varepsilon(n)$ reads
$$
f(1) \, g(n) + \sum_{d \mid n, \, d > 1} f(d) \, g(n/d) = \varepsilon(n) .
$$
For $n = 1$ it gives $g(1) = 1/f(1)$. For $n > 1$ the sum uses $g$ only at the numbers $n/d < n$, so the formula of the theorem defines $g(n)$ in turn for $n = 2, 3, \dots$, and it is the only choice. Hence $g$ exists and is unique.
:::

::: lean thm:arf-convolution-group
:::

We write $f^{-1}$ for the inverse. With @prop:arf-convolution-rules, the theorem says that the functions with $f(1) \neq 0$ form an abelian group under $*$. The functions with $f(1) = 1$ form a subgroup, and so do the multiplicative functions.

::: proposition prop:arf-convolution-multiplicative (Products of multiplicative functions)
If $f$ and $g$ are multiplicative, then $f * g$ and $f^{-1}$ are multiplicative.
:::

::: proof
Let $h = f * g$. Then $h(1) = 1$. Let $\gcd(m, n) = 1$. By @lem:arf-divisor-split, the divisors $d$ of $mn$ are the products $d_1 d_2$ with $d_1 \mid m$ and $d_2 \mid n$, each once, and then $mn/d = (m/d_1)(n/d_2)$ is a product of coprime factors too. So
$$
h(mn) = \sum_{d_1 \mid m} \sum_{d_2 \mid n} f(d_1) f(d_2) \, g(m/d_1) \, g(n/d_2) = h(m) \, h(n) .
$$
For the inverse, let $k$ be the multiplicative function with $k(p^a) = f^{-1}(p^a)$ at each prime power. Then $f * k$ is multiplicative by the first part. At a prime power its value only uses $f$ and $k$ at powers of the same prime, where $k$ agrees with $f^{-1}$. So $f * k$ agrees with $\varepsilon$ at all prime powers. Both are multiplicative, so $f * k = \varepsilon$, and $k = f^{-1}$ by uniqueness.
:::

::: lean prop:arf-convolution-multiplicative
:::

This proposition contains @thm:arf-multiplicative-sum, the case $g = \mathbf{1}$. It also gives a fast check of identities: two multiplicative functions are equal as soon as they agree at the prime powers.

## Computing products and inverses

To tabulate $f * g$ on $1, \dots, N$, loop over the pairs $(d, e)$ with $de \leq N$ and add $f(d) g(e)$ to the entry $de$. The inverse follows the proof of @thm:arf-convolution-group: compute $g(1), g(2), \dots$ in turn, and add each new value into the sums that need it.

::: algorithm alg:arf-convolution (Dirichlet product and inverse)
1. given $f$ and $g$ on $1, \dots, N$; set $h(m) = 0$ for all $m$
2. for $d = 1, \dots, N$ and for $e = 1, \dots, \lfloor N/d \rfloor$
3. | add $f(d) \, g(e)$ to $h(de)$
4. return $h = f * g$
5. for the inverse: set $s(m) = 0$ for all $m$ and $g(1) = 1/f(1)$
6. for $e = 1, \dots, N$
7. | if $e > 1$, put $g(e) = -s(e)/f(1)$
8. | for $d = 2, \dots, \lfloor N/e \rfloor$, add $f(d) \, g(e)$ to $s(de)$
:::

When step 7 runs, $s(e)$ already holds $\sum f(d) g(e/d)$ over the divisors $d > 1$ of $e$, since each $g(e/d)$ with $e/d < e$ was computed earlier. The number of pairs $(d, e)$ with $de \leq N$ is $\sum_{d \leq N} \lfloor N/d \rfloor$, about $N \log N$ by @sec:arf-averages. The package `arith` implements both parts, and its tests check $\mu * \mathbf{1} = \varepsilon$, $\varphi * \mathbf{1} = \mathrm{id}$ and $\mathrm{id} * \mathbf{1} = \sigma$ up to $10^5$.

```go file=examples/T1/arith/conv.go region=conv
    for d := 1; d <= n; d++ {
        for e := 1; d*e <= n; e++ {
            h[d*e] += f[d] * g[e]
        }
    }
```

::: check chk:arf-convolution
1. Compute $(\mathrm{id} * \mathrm{id})(12)$, and show that $\mathrm{id} * \mathrm{id} = \mathrm{id} \cdot \tau$, the pointwise product.
2. Find the Dirichlet inverse of $\mathbf{1}$ at $n = 1, \dots, 6$ with the formula of @thm:arf-convolution-group.
3. Show that $f * g$ need not be multiplicative when only $f$ is.
:::
