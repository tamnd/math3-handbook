---
title: The discriminant
---

The quadratic $ax^2 + bx + c$ has the discriminant $b^2 - 4ac$ of S15 (@def:qf-discriminant). If $\alpha_1, \alpha_2$ are its roots, then $\alpha_1 + \alpha_2 = -b/a$ and $\alpha_1\alpha_2 = c/a$, so
$$ a^2(\alpha_1 - \alpha_2)^2 = a^2\big((\alpha_1 + \alpha_2)^2 - 4\alpha_1\alpha_2\big) = b^2 - 4ac . $$
The discriminant is the square of the difference of the roots, scaled to clear the denominators. The same idea works in every degree.

::: definition def:cgal-discriminant (Discriminant of a polynomial)
Let $K$ be a field and $f = a\prod_{i=1}^n (x - \alpha_i) \in K[x]$ of degree $n \geq 1$, with its roots $\alpha_i$ in a splitting field. Put
$$ \delta = \prod_{1 \leq i < j \leq n} (\alpha_i - \alpha_j) . $$
The **discriminant of a polynomial** $f$ is $\Delta(f) = a^{2n-2}\delta^2$. We write $\Delta$ when $f$ is clear.
:::

::: lean def:cgal-discriminant
:::

The discriminant is 0 exactly when two roots coincide, that is, when $f$ is not separable. A permutation of the roots changes at most the sign of $\delta$, so $\delta^2$ is a symmetric polynomial in the roots. By @cor:splf-symmetric-roots it is a polynomial in the coefficients of $f/a$, and so $\Delta(f)$ lies in $K$. The factor $a^{2n-2}$ makes $\Delta(f)$ a polynomial with integer coefficients in the coefficients of $f$. For $n = 2$ it is $b^2 - 4ac$, by the computation above.

## Computing the discriminant

The roots are rarely known, so we need a formula in the coefficients. The derivative gives one.

::: proposition prop:cgal-cubic-formula (The discriminant from the derivative)
Let $f = a\prod_{i=1}^n (x - \alpha_i)$ with $n \geq 2$. Then
$$ \Delta(f) = (-1)^{n(n-1)/2}\, a^{n-2} \prod_{i=1}^n f'(\alpha_i) = (-1)^{n(n-1)/2}\, \frac{\operatorname{Res}(f, f')}{a} . $$
For the cubic $x^3 + px + q$ this gives $\Delta = -4p^3 - 27q^2$. For $ax^3 + bx^2 + cx + d$ it gives
$$ \Delta = b^2c^2 - 4ac^3 - 4b^3d - 27a^2d^2 + 18abcd . $$
:::

::: proof
By the product rule, $f'(\alpha_i) = a\prod_{j \neq i}(\alpha_i - \alpha_j)$. So $\prod_i f'(\alpha_i) = a^n \prod_{i \neq j}(\alpha_i - \alpha_j)$, a product over the ordered pairs. Each unordered pair $\{i, j\}$ with $i < j$ gives the two factors $(\alpha_i - \alpha_j)(\alpha_j - \alpha_i) = -(\alpha_i - \alpha_j)^2$. There are $n(n-1)/2$ pairs, so
$$ \prod_i f'(\alpha_i) = (-1)^{n(n-1)/2} a^n \delta^2 , $$
and multiplying by $a^{n-2}$ gives the first formula. By @def:splf-resultant, $\operatorname{Res}(f, f') = a^{n-1}\prod_i f'(\alpha_i)$, since $f'$ has degree $n - 1$ in characteristic 0. This gives the second formula.

For $x^3 + px + q$, @thm:kumm-cubic, part 2, computed $\delta^2 = -4p^3 - 27q^2$. For a general cubic, divide by $a$ and substitute $x = y - b/(3a)$. The shift does not change the differences of the roots, and the result is $y^3 + py + q$ with $p = (3ac - b^2)/(3a^2)$ and $q = (2b^3 - 9abc + 27a^2d)/(27a^3)$. Then $\Delta = a^4(-4p^3 - 27q^2)$, and expanding gives the formula.
:::

::: lean prop:cgal-cubic-formula
:::

The resultant is the determinant of the Sylvester matrix (@exr:splf-sylvester), so the second formula computes $\Delta$ by exact arithmetic, without the roots. This is how the package `galoisgroup` does it, with the function `Resultant` of the package `symmetric` of Chapter 2.

::: algorithm alg:cgal-discriminant (The discriminant from the resultant)
1. input a monic $f \in \mathbb{Z}[x]$ of degree $n \geq 2$
2. $r \gets \operatorname{Res}(f, f')$, by the Sylvester matrix
3. if $n(n-1)/2$ is odd, $r \gets -r$
4. return $r$
:::

```go file=examples/A5/galoisgroup/galoisgroup.go region=discriminant
n := f.Deg()
r := symmetric.Resultant(toRat(f), toRat(Derivative(f))) // prod f'(a_i)
if (n*(n-1)/2)%2 == 1 {
    r.Neg(r) // the sign (-1)^(n(n-1)/2)
}
```

::: example ex:cgal-cubic-discriminants (Six cubics)
The formula $-4p^3 - 27q^2$ gives:

| $f$ | $p$ | $q$ | $\Delta(f)$ |
| --- | --- | --- | --- |
| $x^3 - 3x + 1$ | $-3$ | $1$ | $108 - 27 = 81 = 9^2$ |
| $x^3 - 2$ | $0$ | $-2$ | $-108$ |
| $x^3 - 7x + 7$ | $-7$ | $7$ | $1372 - 1323 = 49 = 7^2$ |
| $x^3 - x - 1$ | $-1$ | $-1$ | $4 - 27 = -23$ |
| $x^3 + x + 1$ | $1$ | $1$ | $-4 - 27 = -31$ |

For $x^3 + x^2 - 2x - 1$, with $a = b = 1$, $c = -2$ and $d = -1$, the general formula gives $4 + 32 + 4 - 27 + 36 = 49$.
:::

## The sign of the discriminant

Over $\mathbb{R}$ the sign of $\Delta$ counts the real roots. Let $f \in \mathbb{R}[x]$ have distinct roots, with $s$ pairs of complex conjugate roots that are not real. In $\delta^2$, a factor $(\alpha_i - \alpha_j)^2$ with both roots real is positive. A conjugate pair $\beta, \overline\beta$ gives $(\beta - \overline\beta)^2 = (2i\operatorname{Im}\beta)^2 < 0$. The remaining factors come in conjugate pairs, such as $(\gamma - \beta)^2$ and $(\gamma - \overline\beta)^2$ for real $\gamma$, and each such pair has a positive product. So $\Delta$ has the sign $(-1)^s$.

A real cubic has $s = 0$ or $s = 1$. So $x^3 + px + q$ has three real roots when $-4p^3 - 27q^2 > 0$, and one when it is negative. The curve $4p^3 + 27q^2 = 0$ in the $(p, q)$ plane is a cusp, and it separates the two cases (@fig:cgal-discriminant).

::: figure fig:cgal-discriminant {fig=a5-cgal-discriminant width=0.8}
The sign of $\Delta = -4p^3 - 27q^2$ for the cubics $x^3 + px + q$. Inside the shaded cusp $\Delta > 0$ and there are three real roots; outside it $\Delta < 0$ and there is one. On the curve two roots coincide. The dots are four cubics of the chapter. The $q$ axis is drawn at half the scale of the $p$ axis.
:::

## The discriminant and the alternating group

The sign of $\delta$ carries more than the count of real roots. Number the roots of a separable $f \in K[x]$ as $\alpha_1, \dots, \alpha_n$, so that each $\sigma \in G = \operatorname{Gal}(f)$ is a permutation of $\{1, \dots, n\}$, with $\sigma(\alpha_i) = \alpha_{\sigma(i)}$.

::: theorem thm:cgal-discriminant-square (The discriminant decides the alternating group)
Let $K$ have characteristic 0, and let $f \in K[x]$ be separable of degree $n \geq 2$, with splitting field $L$ and group $G \leq S_n$. Then:

1. $\sigma(\delta) = \operatorname{sgn}(\sigma)\,\delta$ for every $\sigma \in G$;
2. $G \subseteq A_n$ exactly when $\Delta(f)$ is a square in $K$;
3. the fixed field of $G \cap A_n$ is $K(\delta) = K(\sqrt{\Delta(f)})$.
:::

::: proof
1. Apply $\sigma$ to the product: $\sigma(\delta) = \prod_{i < j}(\alpha_{\sigma(i)} - \alpha_{\sigma(j)})$. Each unordered pair of roots occurs once in it, in the order of $\delta$ when $\sigma(i) < \sigma(j)$ and in the other order when $\sigma(i) > \sigma(j)$. The second case is an inversion of the list $\sigma(1), \dots, \sigma(n)$, and it costs a factor $-1$. So $\sigma(\delta) = (-1)^{N(\sigma)}\delta$, where $N(\sigma)$ is the number of inversions, and this is $\operatorname{sgn}(\sigma)\,\delta$ by @def:permutation-sign.
2. The roots are distinct, so $\delta \neq 0$, and $\delta \neq -\delta$ in characteristic 0. By part 1, $\sigma$ fixes $\delta$ exactly when $\sigma$ is even. The fixed field of $G$ is $K$ (@thm:ftgt-galois-equiv), so $\delta \in K$ exactly when $G \subseteq A_n$. Since $a \in K^\times$, $\Delta = a^{2n-2}\delta^2$ is a square in $K$ exactly when $\delta^2$ is, and the square roots of $\delta^2$ in $L$ are $\pm\delta$. So $\Delta$ is a square in $K$ exactly when $\delta \in K$.
3. By part 1 the subgroup of $G$ that fixes $\delta$ is $G \cap A_n$. By the fundamental theorem (@thm:ftgt-fundamental) its fixed field is the field $K(\delta)$, and $K(\delta) = K(a^{n-1}\delta) = K(\sqrt\Delta)$.
:::

::: lean thm:cgal-discriminant-square
:::

So the subgroup $G \cap A_n$ has index 1 or 2 in $G$, and its fixed field is $K$ or the quadratic field $K(\sqrt\Delta)$. For the cubics of @ex:cgal-cubic-discriminants, the group of $x^3 - 3x + 1$ lies in $A_3$, and the group of $x^3 - 2$ does not. @sec:cgal-cubics finishes both.

The theorem also holds in characteristic $p \neq 2$ with the same proof, and it fails in characteristic 2, where $\delta = -\delta$.

::: check chk:cgal-discriminant
1. Compute the discriminant of $x^3 - 4x + 1$, and say how many real roots it has.
2. Compute $\Delta(x^2 + 1)$ from the roots $\pm i$ and from $b^2 - 4ac$.
3. Let $f = x^4 - 2$. Without the roots, show that $\Delta(f) = -2048$ by @prop:cgal-cubic-formula. (Use $f'(\alpha) = 4\alpha^3$, so $\prod f'(\alpha_i) = 4^4(\prod\alpha_i)^3$.) Does $\operatorname{Gal}(f)$ lie in $A_4$?
:::
