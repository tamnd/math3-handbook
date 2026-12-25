---
title: Separable polynomials
---

A polynomial whose roots are distinct has as many roots as its degree, and those are the polynomials for which the counts of Chapter 2 come out exact. They get a name.

## Separable polynomials and elements

::: definition def:sepn-separable (Separable)
Let $K$ be a field.

1. A polynomial $f \in K[x]$ of degree at least 1 is a **separable polynomial** when it has no multiple root in a splitting field. Otherwise $f$ is an **inseparable polynomial**.
2. Let $L/K$ be an extension. An element $\alpha \in L$ that is algebraic over $K$ is a **separable element** over $K$ when its minimal polynomial $m_\alpha$ over $K$ is separable.
3. An algebraic extension $L/K$ is a **separable extension** when every element of $L$ is separable over $K$.
:::

::: lean def:sepn-separable
:::

By @thm:sepn-multiple-root, $f$ is separable exactly when $\gcd(f, f') = 1$, and this does not depend on the splitting field. The polynomial $x^2 - 2$ is separable over $\mathbb{Q}$. The polynomial $(x - 1)^2$ is not, over any field. Some older books call a polynomial separable when each of its irreducible factors has distinct roots, so that $(x - 1)^2$ would pass. We follow Mathlib, where `Polynomial.Separable f` says that $f$ and $f'$ are coprime.

For an irreducible polynomial the gcd test becomes a test on $f'$ by itself.

::: theorem thm:sepn-char-zero (Irreducible polynomials and the derivative)
Let $f \in K[x]$ be irreducible.

1. $f$ is separable exactly when $f' \neq 0$.
2. If $K$ has characteristic 0, then $f$ is separable. So every algebraic extension of a field of characteristic 0 is separable.
:::

::: proof
1. The gcd $d$ of $f$ and $f'$ divides $f$. Since $f$ is irreducible, $d$ is 1 or $f$ divided by its leading coefficient. If $f' \neq 0$, then $\deg f' < \deg f$, so $f$ does not divide $f'$, and $d = 1$. If $f' = 0$, then $d = \gcd(f, 0)$ has the degree of $f$, which is at least 1. By @thm:sepn-multiple-root, $f$ is separable in the first case and not in the second.

2. Let $f = a_nx^n + \dots + a_0$ with $n \geq 1$ and $a_n \neq 0$. The coefficient of $x^{n-1}$ in $f'$ is $na_n$, which is not 0 in characteristic 0. So $f' \neq 0$, and part 1 applies. For an algebraic extension, each minimal polynomial is irreducible and so separable.
:::

::: lean thm:sepn-char-zero
:::

So over $\mathbb{Q}$, $\mathbb{R}$ and $\mathbb{C}$ every irreducible polynomial has distinct roots, and every algebraic extension is separable. The hypothesis "irreducible" matters: $x^2$ is not separable over $\mathbb{Q}$.

## Characteristic $p$

In characteristic $p$, part 1 of @thm:sepn-char-zero still holds, but $f' = 0$ can happen. The next proposition says exactly when.

::: proposition prop:sepn-inseparable-form (The form of an inseparable polynomial)
Let $K$ have characteristic $p > 0$ and $f \in K[x]$.

1. $f' = 0$ exactly when $f = g(x^p)$ for some $g \in K[x]$, that is, when only powers $x^{kp}$ occur in $f$.
2. An irreducible inseparable $f$ has the form $g(x^p)$.
:::

::: proof
1. The coefficient of $x^{i-1}$ in $f'$ is $ia_i$. In a field of characteristic $p$, $i \cdot 1 = 0$ exactly when $p \mid i$. So $ia_i = 0$ exactly when $a_i = 0$ or $p \mid i$. All these coefficients vanish exactly when $a_i = 0$ for every $i$ prime to $p$.

2. By @thm:sepn-char-zero, an irreducible inseparable $f$ has $f' = 0$, and part 1 applies.
:::

::: lean prop:sepn-inseparable-form
:::

Over $\mathbb{F}_p$ itself such an $f$ is never irreducible, as the next section shows. We need a larger field. Let $K = \mathbb{F}_p(t)$ be the field of fractions of $\mathbb{F}_p[t]$, the rational functions in a variable $t$ (A4, @thm:idom-fraction-field).

::: example ex:sepn-xp-t (An irreducible inseparable polynomial)
Let $K = \mathbb{F}_p(t)$ and $f = x^p - t \in K[x]$. Then $f' = px^{p-1} = 0$.

Let $\beta$ be a root of $f$ in a splitting field $L$, so $\beta^p = t$. By @prop:idom-frobenius-hom the $p$-th power is a ring homomorphism of $L[x]$, so
$$ x^p - t = x^p - \beta^p = (x - \beta)^p . $$
So $f$ has the single root $\beta$, of multiplicity $p$.

The polynomial $f$ is irreducible. A monic factor of $f$ in $K[x]$ is also a monic factor of $(x - \beta)^p$ in $L[x]$. By unique factorization in $L[x]$ it is $(x - \beta)^k$ for some $k$. Suppose $1 \leq k \leq p - 1$. The coefficient of $x^{k-1}$ in $(x - \beta)^k$ is $-k\beta$, and it lies in $K$. Since $k \cdot 1 \neq 0$ in $K$, we get $\beta \in K$. Write $\beta = a/b$ with $a, b \in \mathbb{F}_p[t]$ and $b \neq 0$. Then $tb^p = a^p$. Its degrees in $t$ give $1 + p\deg b = p\deg a$, which is false modulo $p$. So no such $k$ exists, and $f$ is irreducible.
:::

@fig:sepn-inseparable sets this beside characteristic 0. Over $\mathbb{C}$, the polynomial $x^5 - 2$ has five distinct roots on a circle. Over $\mathbb{F}_5(t)$, the five roots of $x^5 - t$ collapse into one.

::: figure fig:sepn-inseparable {fig=a5-sepn-inseparable width=0.9}
Left: the five roots of $x^5 - 2$ in $\mathbb{C}$, distinct and spread on a circle, as for every irreducible polynomial in characteristic 0. Right: over $K = \mathbb{F}_5(t)$, the polynomial $x^5 - t$ is irreducible and equals $(x - \beta)^5$, with one root $\beta$ of multiplicity 5.
:::

The element $\beta$ of the example is algebraic over $K$ of degree $p$, and it is not separable. So $K(\beta)/K$ is an extension of degree $p$ that is not separable. This cannot happen over $\mathbb{Q}$, by @thm:sepn-char-zero.

## Square-free factorization

The gcd with the derivative does more than detect multiple roots. Repeated, it sorts the factors of $f$ by their multiplicities. Over $\mathbb{Q}$, write
$$ f = c\,a_1a_2^2a_3^3\cdots a_k^k , $$
where the $a_i$ are monic, have distinct roots, and have no common root with each other. This is the square-free factorization of $f$. Each $a_i$ is the product of the irreducible factors of $f$ of multiplicity $i$, but we find it without factoring.

By @thm:sepn-multiple-root, part 4, $g = \gcd(f, f') = a_2a_3^2\cdots a_k^{k-1}$. So $b = f/g$ has each root of $f$ once. Yun's algorithm then peels off $a_1$, $a_2$, ... one at a time.

::: algorithm alg:sepn-squarefree (Square-free factorization)
1. $g \gets \gcd(f, f')$, $b \gets f/g$, $c \gets f'/g$, $d \gets c - b'$
2. while $\deg b > 0$:
3. | $a \gets \gcd(b, d)$ and append $a$ to the list
4. | $b \gets b/a$, $c \gets d/a$, $d \gets c - b'$
5. return the list $a_1, a_2, \dots$
:::

```go file=examples/A5/separable/separable.go region=yun
g := poly.GCD(f, Derivative(f)) // the multiple part of f
b, _ := poly.DivMod(f, g)       // each root once
c, _ := poly.DivMod(Derivative(f), g)
d := poly.Sub(c, Derivative(b))
for b.Degree() > 0 {
    a := poly.GCD(b, d) // the roots of multiplicity len(out) + 1
    out = append(out, a)
    b, _ = poly.DivMod(b, a)
    c, _ = poly.DivMod(d, a)
    d = poly.Sub(c, Derivative(b))
}
```

```go file=examples/A5/separable/separable.go region=yunfp
c := fpoly.GCD(f, DerivativeFp(f))
w, _ := f.DivMod(c) // the factors of multiplicity prime to p, once each
for i := 1; w.Deg() > 0; i++ {
    y := fpoly.GCD(w, c)
    if z, _ := w.DivMod(y); z.Deg() > 0 {
        out[i] = z // the factors of multiplicity exactly i
    }
    w = y
    c, _ = c.DivMod(y)
}
if c.Deg() > 0 { // now c' = 0, so c = h(x^p) = h(x)^p
    for k, g := range SquareFreeFp(PthRoot(c)) {
        out[k*p] = g
    }
}
```

For example, over $\mathbb{F}_5$ the polynomial $x^5 - 2$ has derivative 0. The loop finds nothing, the $p$-th root is $x - 2$, and the result is $x^5 - 2 = (x - 2)^5$.

::: check chk:sepn-separable
1. Is $x^4 + 1$ separable over $\mathbb{Q}$? Is $x^4 + x^2 + 1$ irreducible over $\mathbb{Q}$, and is it separable?
2. Over $\mathbb{F}_3(t)$, which of $x^3 - t$, $x^6 - t$ and $x^3 - x - t$ have derivative 0?
3. Why does the argument of @ex:sepn-xp-t fail for $x^p - t^p$?
:::
