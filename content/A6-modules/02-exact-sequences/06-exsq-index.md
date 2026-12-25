---
title: The index of a map
---

## Counting kernels and cokernels

For a linear map $f: V \to W$ of finite-dimensional spaces, $\dim \ker f - \dim \operatorname{coker} f = \dim V - \dim W$ (A2, @cor:quo-alternating-sum). For a homomorphism of abelian groups the dimensions have no meaning. But the orders of the kernel and the cokernel do, when they are finite, and their quotient takes the part of the left side.

::: definition def:exsq-index (Index of a map)
Let $f: M \to N$ be a homomorphism of modules whose kernel and cokernel are finite. The **index of a map** $f$ is the rational number
$$ i(f) = \frac{|\operatorname{coker} f|}{|\ker f|}. $$ {#eq:exsq-index}
:::

::: lean def:exsq-index
:::

::: example ex:exsq-index-n (Multiplication by n)
Let $n \neq 0$ and let $f: \mathbb{Z} \to \mathbb{Z}$ be $f(x) = nx$. Then $\ker f = 0$ and $\operatorname{coker} f = \mathbb{Z}/n$, so $i(f) = |n|$. On $\mathbb{Z}/6$, multiplication by $2$ has kernel $\{0, 3\}$ and image $\{0, 2, 4\}$, so its cokernel is $\mathbb{Z}/2$ and its index is $2/2 = 1$. @fig:exsq-index draws the two maps.
:::

::: figure fig:exsq-index {fig=a6-exsq-index width=0.9}
Left: multiplication by $3$ on $\mathbb{Z}$, with kernel $0$ and cokernel $\mathbb{Z}/3$, so the index is $3$. Right: multiplication by $2$ on $\mathbb{Z}/6$, with kernel $\{0, 3\}$ and image $\{0, 2, 4\}$, so the cokernel is $\mathbb{Z}/2$ and the index is $1$.
:::

## Orders along an exact sequence

::: lemma lem:exsq-alternating-product (Alternating product of orders) {lean="none: this library has only the case of a short exact sequence"}
Let $0 \to A_1 \to A_2 \to \cdots \to A_k \to 0$ be an exact sequence of finite modules. Then
$$ |A_1| \, |A_2|^{-1} \, |A_3| \cdots |A_k|^{(-1)^{k+1}} = 1. $$ {#eq:exsq-alternating-product}
:::

::: proof
For a short exact sequence $0 \to A \to B \to C \to 0$ the module $C$ is isomorphic to $B / A$, so $|B| = |A| \, |C|$ by Lagrange's theorem, and the claim holds. For a longer sequence, let $K_j$ be the image of $A_{j-1} \to A_j$, which is the kernel of $A_j \to A_{j+1}$, with $K_1 = 0$ and $K_{k+1} = 0$. The sequences $0 \to K_j \to A_j \to K_{j+1} \to 0$ are exact, so $|A_j| = |K_j| \, |K_{j+1}|$. In the alternating product each $|K_j|$ with $2 \le j \le k$ occurs once with exponent $1$ and once with exponent $-1$, so the product is $|K_1|^{\pm 1} |K_{k+1}|^{\pm 1} = 1$.
:::

The same proof, with sums of dimensions in place of products of orders, gives @cor:quo-alternating-sum of A2.

## The index of a composite

::: theorem thm:exsq-index-product (The index is multiplicative) {lean="none: the proof needs the six-term sequence of kernels and cokernels of a composite, a long argument that is not in Lean yet"}
Let $f: L \to M$ and $g: M \to N$ be homomorphisms of modules whose kernels and cokernels are finite. Then $gf$ has a finite kernel and cokernel, and $i(gf) = i(g) \, i(f)$.
:::

::: proof
We build an exact sequence
$$ 0 \to \ker f \to \ker gf \to \ker g \to \operatorname{coker} f \to \operatorname{coker} gf \to \operatorname{coker} g \to 0 $$ {#eq:exsq-six-term}
with the snake lemma. Take the rows $0 \to L \to L \oplus M \to M \to 0$ and $0 \to M \to M \oplus N \to N \to 0$, where the first maps are $x \mapsto (x, 0)$ and the second maps are $(x, y) \mapsto y$. The vertical maps are $f$ on the left, $g$ on the right, and in the middle
$$ \beta: L \oplus M \to M \oplus N, \qquad \beta(x, y) = (f(x) + y, \; g(y)). $$
Both squares commute: $\beta(x, 0) = (f(x), 0)$, and the second coordinate of $\beta(x, y)$ is $g(y)$. The rows are exact, so @thm:exsq-snake gives the exact sequence
$$ 0 \to \ker f \to \ker \beta \to \ker g \to \operatorname{coker} f \to \operatorname{coker} \beta \to \operatorname{coker} g \to 0. $$
The $0$ on the left is there because $L \to L \oplus M$ is one to one, and the $0$ on the right because $M \oplus N \to N$ is onto.

Now we identify the middle terms. If $\beta(x, y) = 0$, then $y = -f(x)$ and $g(f(x)) = 0$. So $x \mapsto (x, -f(x))$ is an isomorphism $\ker gf \to \ker \beta$. For the cokernel, let $\psi: M \oplus N \to N$ be $\psi(y, z) = z - g(y)$. It is onto, and $\psi(\beta(x, y)) = g(y) - gf(x) - g(y) = -gf(x)$, so $\psi$ maps $\operatorname{im} \beta$ into $\operatorname{im} gf$ and induces an onto map $\operatorname{coker} \beta \to \operatorname{coker} gf$. It is one to one: if $z - g(y) = gf(x)$, then $(y, z) = \beta(-x, y + f(x))$. So $\operatorname{coker} \beta \cong \operatorname{coker} gf$, and @eq:exsq-six-term is exact.

In @eq:exsq-six-term the module $\ker gf$ sits between the finite modules $\ker f$ and $\ker g$, so it is finite, and so is $\operatorname{coker} gf$. By @lem:exsq-alternating-product,
$$ |\ker f| \, |\ker g| \, |\operatorname{coker} gf| = |\ker gf| \, |\operatorname{coker} f| \, |\operatorname{coker} g|. $$
Divide both sides by $|\ker f| \, |\ker g| \, |\ker gf|$ to get $i(gf) = i(f) \, i(g)$.
:::

The test `TestIndex` of `examples/A6/exact` checks the theorem on one composite. Take $h: \mathbb{Z}/2 \to \mathbb{Z}/4$, $h(x) = 2x$, with index $2$, and the reduction $g: \mathbb{Z}/4 \to \mathbb{Z}/2$, with index $1/2$. Then $gh = 0$ on $\mathbb{Z}/2$, with kernel and cokernel of order $2$, and $i(gh) = 1 = 2 \cdot \tfrac12$.

## Maps of finite modules

::: proposition prop:exsq-index-endomorphism (Index on finite modules)
Let $f: M \to N$ be a homomorphism of finite modules. Then $i(f) = |N| / |M|$. In particular every endomorphism of a finite module has index $1$.
:::

::: proof
The sequence $0 \to \ker f \to M \xrightarrow{f} N \to \operatorname{coker} f \to 0$ is exact. By @lem:exsq-alternating-product, $|\ker f| \, |N| = |M| \, |\operatorname{coker} f|$.
:::

::: lean prop:exsq-index-endomorphism
:::

This is the analogue of $\dim \ker f - \dim \operatorname{coker} f = \dim V - \dim W$. The index does not see the map, only its source and target. Maps of infinite modules can have any index: the index of $n$ on $\mathbb{Z}$ is $|n|$. For a square integer matrix $A$ with $\det A \neq 0$, @exr:exsq-index-det shows that $i(A) = |\det A|$ on $\mathbb{Z}^n$, and then @thm:exsq-index-product gives $|\det AB| = |\det A| \, |\det B|$ again.

::: check chk:exsq-index
1. Find the index of multiplication by $4$ on $\mathbb{Z}/6$, and the index of the map $\mathbb{Z}/3 \to \mathbb{Z}/6$, $x \mapsto 2x$.
2. Find the index of $f: \mathbb{Z}^2 \to \mathbb{Z}$, $f(x, y) = 2x + 4y$. Is it defined?
3. Let $f: \mathbb{Z} \to \mathbb{Z} \oplus \mathbb{Z}/2$ be $f(x) = (3x, x \bmod 2)$. Find $\ker f$, $\operatorname{coker} f$ and $i(f)$.
:::
