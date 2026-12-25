---
title: The space L(D)
---

A divisor can serve as a list of permissions: at each point it says how bad a pole may be, or how high a zero must be.

## Definition and first properties

::: definition def:divl-space (The space L(D))
Let $D$ be a divisor on the compact Riemann surface $X$. The **Riemann-Roch space** of $D$ is
$$ L(D) = \{ f : f \text{ is a nonzero meromorphic function on } X \text{ with } \operatorname{div} f + D \geq 0 \} \cup \{ 0 \} . $$ {#eq:divl-space}
Its dimension as a complex vector space is written $l(D)$.
:::

::: lean def:divl-space
:::

Let $D = \sum_p n_p \, p$. A function $f \neq 0$ lies in $L(D)$ if $\operatorname{ord}_p f \geq - n_p$ for each $p$. Where $n_p > 0$, a pole of order at most $n_p$ is allowed. Where $n_p < 0$, a zero of order at least $- n_p$ is required. At all other points $f$ must be holomorphic. Since $\operatorname{ord}_p(f + g) \geq \min(\operatorname{ord}_p f, \operatorname{ord}_p g)$ when $f$, $g$ and $f + g$ are not $0$, $L(D)$ is a vector space. If $D \leq E$, then $L(D) \subseteq L(E)$. For $D = 0$ it consists of the holomorphic functions, so $L(0) = \mathbb{C}$ and $l(0) = 1$.

::: theorem thm:divl-dimension-bound (First bounds for l(D)) {lean="none: the proof needs that a principal divisor has degree 0, which rests on the degree of a holomorphic map that Mathlib does not have"}
Let $D$ and $E$ be divisors on the compact Riemann surface $X$.

1. If $D \sim E$, then $l(D) = l(E)$.
2. If $\deg D < 0$, then $L(D) = 0$.
3. For each point $p$, $L(D - p)$ is a subspace of $L(D)$, and $\dim L(D)/L(D - p) \leq 1$.
4. If $\deg D \geq 0$, then $l(D) \leq \deg D + 1$.
:::

::: proof
1. Let $D = E + \operatorname{div} h$. For $f \neq 0$ we have $\operatorname{div}(f h) + E = \operatorname{div} f + D$. So $f \mapsto f h$ maps $L(D)$ into $L(E)$, and division by $h$ is the inverse map.
2. If $f \in L(D)$ is not $0$, then $0 \leq \deg(\operatorname{div} f + D) = \deg D$ by @thm:divl-principal-degree.
3. Let $n = D(p)$ and let $z$ be a chart centred at $p$. Each $f \in L(D)$ is $c z^{-n} + (\text{higher powers of } z)$ near $p$, with a number $c = c(f)$ that may be $0$. The map $f \mapsto c(f)$ is linear, and its kernel is $L(D - p)$. So the quotient has dimension at most $1$.
4. Let $d = \deg D$, and choose any point $p$. By part 2, $L(D - (d + 1) p) = 0$. By part 3 each of the $d + 1$ steps from $D - (d + 1) p$ to $D$ adds at most $1$ to the dimension. So $l(D) \leq d + 1$, and in particular $L(D)$ has finite dimension.
:::

So $l(D)$ depends only on the class of $D$. The bound in part 4 is reached on the sphere. By @exr:divl-dimension-equality it is reached for no divisor of positive degree on any other surface.

## The sphere

::: proposition prop:divl-sphere-spaces (The spaces on the sphere) {lean="none: the spaces L(D) on the Riemann sphere need the sphere as a complex manifold, which Mathlib does not have"}
For $n \geq 0$ the space $L(n \infty)$ on $\mathbb{P}^1$ consists of the polynomials of degree at most $n$. For each divisor $D$ on $\mathbb{P}^1$ of degree $d \geq 0$, $l(D) = d + 1$.
:::

::: proof
A function in $L(n \infty)$ is rational without poles in $\mathbb{C}$, so it is a polynomial. Its order at $\infty$ is minus its degree. This proves the first statement, and $l(n \infty) = n + 1$. By @prop:divl-sphere-classes, $D \sim d \, \infty$. Now use part 1 of @thm:divl-dimension-bound.
:::

## The torus

::: proposition prop:divl-torus-spaces (The spaces on a torus) {lean="none: the proof needs the count of the zeros and the poles of an elliptic function, which Mathlib does not have"}
Let $X = \mathbb{C}/\Lambda$.

1. $L(0) = L([0]) = \mathbb{C}$. For $n \geq 2$ the functions $1, \wp, \wp', \dots, \wp^{(n - 2)}$ form a basis of $L(n [0])$. So $l(n [0]) = n$ for $n \geq 1$.
2. For each divisor $D$ of degree $n \geq 1$, $l(D) = n$. If $\deg D = 0$, then $l(D) = 1$ when $D$ is principal, and $l(D) = 0$ otherwise.
:::

::: proof
1. A function in $L([0])$ has at most one simple pole, so it is constant by @cor:ell-no-order-one. Let $n \geq 2$. The function $\wp^{(k)}$ has a pole of order $k + 2$ at $[0]$ and no other pole. So the $n$ functions lie in $L(n [0])$, and they are linearly independent, since their orders at $[0]$ are different. Let $f \in L(n [0])$ have a pole of order $m \geq 2$ at $[0]$. Subtracting a multiple of $\wp^{(m - 2)}$ lowers the order of the pole. After finitely many steps the pole has order at most $1$, and the rest is constant. So the functions span $L(n [0])$.
2. Let $n \geq 1$, and choose $b \in \mathbb{C}/\Lambda$ with $n b = S(D)$. Then $D - n [b]$ has degree $0$ and sum $0$, so $D \sim n [b]$ by @prop:divl-torus-classes. The map $f(z) \mapsto f(z + b)$ is an isomorphism $L(n [b]) \to L(n [0])$, so $l(D) = n$. Let $\deg D = 0$, and let $f \in L(D)$ be nonzero. Then $\operatorname{div} f + D$ is effective of degree $0$, so it is $0$, and $D = \operatorname{div}(1/f)$ is principal. In that case $l(D) = l(0) = 1$.
:::

On the torus $l(D) = \deg D$ for positive degree, one less than on the sphere.

## Hyperelliptic surfaces

Let $h$ be a polynomial of degree $2g + 1$ with distinct roots, $g \geq 1$, and let $X$ be the compact surface $y^2 = h(x)$ of genus $g$. It has one point $\infty$ over $x = \infty$. In the charts @eq:sdf-hyperelliptic-charts the function $v$ is a chart there, $u = 1/x$ has order $2$ and $y = v/u^{g + 1}$ has order $1 - 2(g + 1)$. So
$$ \operatorname{ord}_\infty x = -2 , \qquad \operatorname{ord}_\infty y = -(2g + 1) . $$ {#eq:divl-hyperelliptic-orders}

::: proposition prop:divl-hyperelliptic-basis (Functions with poles only at infinity) {lean="none: the proof needs the orders of x and y at the points of y² = h(x), read in charts that Mathlib does not have"}
Let $X$ be the surface $y^2 = h(x)$ with $\deg h = 2g + 1$. The meromorphic functions on $X$ without poles outside $\infty$ are the functions $a(x) + b(x) \, y$ with polynomials $a$ and $b$. For $n \geq 0$ the functions
$$ x^i y^j , \qquad i \geq 0 , \quad j \in \{ 0, 1 \} , \quad 2i + (2g + 1) j \leq n , $$ {#eq:divl-hyperelliptic-basis}
form a basis of $L(n \infty)$.
:::

::: proof
Let $\sigma(x, y) = (x, -y)$, which extends to a biholomorphic map of $X$ with $\sigma(\infty) = \infty$. Let $f$ be meromorphic without poles outside $\infty$. Then $A = \frac{1}{2} (f + f \circ \sigma)$ and $B = \frac{1}{2} (f - f \circ \sigma)$ have no poles outside $\infty$, $f = A + B$, $A \circ \sigma = A$ and $B \circ \sigma = - B$.

*The part $A$ is a polynomial in $x$.* For $t \in \mathbb{C}$ the points with $x = t$ are exchanged by $\sigma$, so $A$ has one value $a(t)$ on them. Where $h(t) \neq 0$, $x$ is a chart, so $a$ is holomorphic near $t$. Near a root $t_0$ of $h$ the function $a$ is bounded, since $A$ is continuous at the point over $t_0$ and $x$ is a branched covering, so that the points over $t$ tend to it for $t \to t_0$. By Riemann's theorem on removable singularities $a$ is holomorphic on $\mathbb{C}$. Since $A$ has at most a pole at $\infty$, $|a(t)| \leq C |t|^m$ for large $|t|$ with some $C$ and $m$. So $a$ is a polynomial, by Cauchy's inequalities.

*The part $B$ is $b(x) \, y$.* At a point with $y = 0$ we have $B = B \circ \sigma = - B$, so $B$ vanishes there, while $y$ has a simple zero. So $B/y$ has no poles outside $\infty$. It is invariant under $\sigma$, so it is a polynomial $b(x)$ by the first part.

*The basis.* By @eq:divl-hyperelliptic-orders $x^i$ has the even order $-2i$ at $\infty$ and $x^i y$ has the odd order $-2i - 2g - 1$. So the functions $x^i y^j$ with $j \leq 1$ have different orders at $\infty$. Hence the order of a linear combination is the least of the orders of its terms, and the combination lies in $L(n \infty)$ exactly when each of its terms does. The same fact shows that the functions are linearly independent.
:::

@fig:divl-pole-orders counts these functions for $g = 2$, that is, for $y^2 = x^5 - 1$. The possible pole orders at $\infty$ are $2i + 5j$, that is, $0, 2, 4, 5, 6, 7, \dots$, and the orders $1$ and $3$ do not occur. So
$$ l(n \infty) = 1, 1, 2, 2, 3, 4, 5 \qquad \text{for } n = 0, 1, \dots, 6 . $$ {#eq:divl-genus-two-dimensions}

::: figure fig:divl-pole-orders {fig=g6-divl-pole-orders width=0.85}
The functions $x^i y^j$ on $y^2 = x^5 - 1$ as points $(i, j)$, with the order $2i + 5j$ of the pole at $\infty$ next to each. The slanted line is $2i + 5j = 7$. The six points on it and to the left of it are the basis $1, x, x^2, x^3, y, xy$ of $L(7 \infty)$.
:::

For $n = 3$ the bound of @thm:divl-dimension-bound is $4$, but $l(3 \infty) = 2$. For $n \geq 2g - 1$ the basis @eq:divl-hyperelliptic-basis has $n + 1 - g$ elements, so the bound is too large by exactly $g$. @exr:divl-compute checks this for $g = 2$, and Chapter 6 explains it on every compact surface.

::: algorithm alg:divl-basis (A basis of $L(n \infty)$ on $y^2 = h(x)$)
Input: the genus $g \geq 1$ of the surface $y^2 = h(x)$ with $\deg h = 2g + 1$, and an integer $n$.

Output: the pairs $(i, j)$ for which the functions $x^i y^j$ form a basis of $L(n \infty)$, in order of increasing pole order $2i + (2g + 1) j$ at $\infty$.

1. For $m = 0, 1, \dots, n$: if $m$ is even, output $(m/2, 0)$.
2. If $m$ is odd and $m \geq 2g + 1$, output $((m - 2g - 1)/2, 1)$.
:::

::: lean alg:divl-basis
:::

In step 2 no pair is output for the odd $m < 2g + 1$. These are the $g$ numbers $1, 3, \dots, 2g - 1$, the gaps in the list of pole orders. The function `Basis` of the Go package `divisors` carries this out.

```go file=examples/G6/divisors/divisors.go region=basis
// Monomial is the function x^I y^J on a surface y^2 = h(x).
type Monomial struct{ I, J int }

// Pole returns the order of the pole of m at oo when deg h = 2g + 1.
func (m Monomial) Pole(g int) int { return 2*m.I + (2*g+1)*m.J }

// Basis returns the functions x^i y^j that form a basis of L(n oo) on
// y^2 = h(x) with deg h = 2g + 1, by increasing order of the pole.
func Basis(g, n int) []Monomial {
    var b []Monomial
    for m := 0; m <= n; m++ {
        if m%2 == 0 {
            b = append(b, Monomial{m / 2, 0})
        } else if m >= 2*g+1 {
            b = append(b, Monomial{(m - 2*g - 1) / 2, 1})
        }
    }
    return b
}
```

## Zeros by the norm

For a function $f = a(x) + b(x) \, y \neq 0$ the norm $N = f \cdot (f \circ \sigma) = a^2 - b^2 h$ is a polynomial in $x$. It locates the zeros of $f$. Suppose that $a$ and $b$ have no common root, and let $r$ be a root of $N$ of multiplicity $k$. If $b(r) = 0$, then $a(r)^2 = N(r) = 0$, which is excluded. So $b(r) \neq 0$, and $f$ vanishes over $x = r$ at the point $P = (r, - a(r)/b(r))$ and nowhere else. If $h(r) \neq 0$, then $f(\sigma(P)) \neq 0$ and $x - r$ has order $1$ at $P$, so $\operatorname{ord}_P f = \operatorname{ord}_P N(x) = k$. If $h(r) = 0$, then $\sigma(P) = P$ and $x - r$ has order $2$ at $P$, so $2 \operatorname{ord}_P f = 2k$ and again $\operatorname{ord}_P f = k$. In both cases $P$ is a zero of order $k$.

::: algorithm alg:divl-divisor (The divisor of a function) {lean="none: this library has only the orders of functions of x, not the case a + b y"}
Input: a rational function $p/q$ on $\mathbb{P}^1$ with nonzero polynomials $p$ and $q$, or a function $a(x) + b(x) \, y \neq 0$ on $y^2 = h(x)$, where $\deg h = 2g + 1$ and $h$ has distinct roots. All coefficients are rational.

Output: the divisor, as a list of points with orders.

1. For $p/q$: divide $p$ and $q$ by their greatest common divisor. Output the roots of $p$ with their multiplicities, the roots of $q$ with the negative multiplicities, and $\infty$ with the order $\deg q - \deg p$.
2. For $a + b y$: let $G$ be the greatest common divisor of $a$ and $b$, and $a = G a_1$, $b = G b_1$.
3. For each root $r$ of $G$ of multiplicity $m$: if $h(r) \neq 0$, add $m$ to the orders at both points $(r, \pm \sqrt{h(r)})$. If $h(r) = 0$, add $2m$ to the order at $(r, 0)$.
4. For each root $r$ of $N_1 = a_1^2 - b_1^2 h$ of multiplicity $k$: add $k$ to the order at $(r, - a_1(r)/b_1(r))$.
5. Output the points of steps 3 and 4 with their orders, and $\infty$ with the order $- \max(2 \deg a, \, 2 \deg b + 2g + 1)$, where a zero polynomial is left out of the maximum.
:::

The program computes the greatest common divisors and the multiplicities exactly, and only the roots numerically. For example, $f = x - 1 + y$ on $y^2 = x^5 - 1$ has the norm
$$ (x - 1)^2 - x^5 + 1 = - (x - 1)(x^4 + x^3 + x^2 + 2) . $$
So $f$ has simple zeros at $Q_0 = (1, 0)$ and at the four points $(r, 1 - r)$ with $r^4 + r^3 + r^2 + 2 = 0$, and a pole of order $5$ at $\infty$.

::: check chk:divl-spaces
1. Find bases of $L(2 [0])$ and of $L(\infty - [1])$ on $\mathbb{P}^1$.
2. On a torus let $a \neq 0$. Find a function that spans the space $L([a] + [-a] - 2 [0])$.
3. On $y^2 = x^5 - 1$ find $l(2 \infty - P_+)$ and $l(2 \infty - P_+ - P_-)$.
:::
