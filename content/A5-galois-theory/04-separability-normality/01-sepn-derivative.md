---
title: Multiple roots and the derivative
---

In N1 the derivative of $x^n$ is $nx^{n-1}$, found as a limit of difference quotients. For a polynomial the answer is a formula in the coefficients, and the formula makes sense over any field. We take it as the definition.

## The formal derivative

::: definition def:sepn-formal-derivative (Formal derivative)
Let $K$ be a field and $f = a_0 + a_1x + a_2x^2 + \dots + a_nx^n \in K[x]$. The **formal derivative** of $f$ is
$$ f' = a_1 + 2a_2x + 3a_3x^2 + \dots + na_nx^{n-1} \in K[x] . $$
Here $ia_i$ means $a_i + \dots + a_i$ with $i$ terms, the product of $a_i$ with the element $i \cdot 1$ of $K$.
:::

::: lean def:sepn-formal-derivative
:::

Over $\mathbb{R}$ this is the derivative of N1, by the power rule and linearity. A4, Chapter 6 used the same definition and wrote $Df$ (@lem:irrt-squarefree). The formal derivative needs no limits, so it works over $\mathbb{F}_p$, where limits mean nothing.

::: proposition prop:sepn-derivative-rules (Rules for the formal derivative)
Let $f, g \in K[x]$, $c \in K$ and $n \geq 1$. Then

1. $(f + g)' = f' + g'$ and $(cf)' = cf'$;
2. $(fg)' = f'g + fg'$;
3. $(f^n)' = nf^{n-1}f'$;
4. $f' = 0$ when $f$ is constant.
:::

::: proof
Parts 1 and 4 come from the definition, coefficient by coefficient. Both sides of part 2 are linear in $f$ for fixed $g$, and linear in $g$ for fixed $f$. So it is enough to check part 2 for $f = x^i$ and $g = x^j$. The left side is $(i + j)x^{i+j-1}$. The right side is $ix^{i-1}x^j + x^ijx^{j-1}$, the same. Part 3 follows from part 2 by induction on $n$: $(f^{n+1})' = (f^n)'f + f^nf' = nf^{n-1}f'f + f^nf' = (n + 1)f^nf'$.
:::

::: lean prop:sepn-derivative-rules
:::

Some rules from calculus survive and some do not. The degree of $f'$ is $\deg f - 1$ in characteristic 0, since the leading coefficient $na_n$ is not 0. In characteristic $p$ the factor $n$ can vanish.

::: pitfall pit:sepn-derivative-zero (A nonconstant polynomial with derivative 0)
Over $\mathbb{F}_p$ the derivative of $x^p$ is $px^{p-1} = 0$. So $f' = 0$ does not force $f$ to be constant. Over $\mathbb{F}_5$, the polynomial $x^5 + x + 1$ has derivative 1, a drop in degree by 4. Over $\mathbb{F}_3$, the polynomial $2x^6 + x^3 + 1$ has derivative $12x^5 + 3x^2 = 0$. A calculus argument that ends with "$f' = 0$, so $f$ is constant" fails here.
:::

## Multiple roots

Let $f \in K[x]$ be nonzero, let $L$ be an extension of $K$, and let $\alpha \in L$ be a root of $f$. By the factor theorem $x - \alpha$ divides $f$ in $L[x]$. The largest $m$ with $(x - \alpha)^m \mid f$ is the [[root-multiplicity|multiplicity]] of $\alpha$, as in S17. A root of multiplicity at least 2 is a **multiple root**, and a root of multiplicity 1 is a simple root. Then $f = (x - \alpha)^mg$ with $g \in L[x]$ and $g(\alpha) \neq 0$.

::: theorem thm:sepn-multiple-root (Multiple roots and the derivative)
Let $f \in K[x]$ be nonzero.

1. A root $\alpha$ of $f$ in an extension $L$ is a multiple root exactly when $f'(\alpha) = 0$.
2. The monic gcd $d = \gcd(f, f')$ is the same whether it is computed in $K[x]$ or in $L[x]$, for every extension $L$ of $K$.
3. $f$ has a multiple root in some extension of $K$ exactly when $d \neq 1$. The multiple roots of $f$ are then the roots of $d$.
4. If $K$ has characteristic 0, a root of $f$ of multiplicity $m$ is a root of $f'$ of multiplicity $m - 1$.
:::

::: proof
1. Write $f = (x - \alpha)^mg$ with $g(\alpha) \neq 0$. By @prop:sepn-derivative-rules,
$$ f' = m(x - \alpha)^{m-1}g + (x - \alpha)^mg' = (x - \alpha)^{m-1}\bigl(mg + (x - \alpha)g'\bigr) . $$
If $m = 1$ then $f'(\alpha) = g(\alpha) \neq 0$. If $m \geq 2$ the factor $(x - \alpha)^{m-1}$ gives $f'(\alpha) = 0$.

2. Euclid's algorithm (@thm:pdiv-euclid) divides with remainder. A division of two polynomials in $K[x]$ gives the same quotient and remainder in $L[x]$, since the remainder is unique. So the algorithm runs the same in $K[x]$ and in $L[x]$, and ends with the same monic gcd.

3. By @thm:splf-existence there is an extension $L$ over which $f$ splits. If $\alpha$ is a multiple root in some extension, then $x - \alpha$ divides $f$ and $f'$ by part 1, so it divides $d$, and $d \neq 1$. If $d \neq 1$, then $d$ divides $f$, so $d$ splits over $L$ (@prop:splf-split-factors). Each root of $d$ is a root of $f$ and of $f'$, hence a multiple root by part 1. The same argument shows that the multiple roots are exactly the roots of $d$.

4. In the formula for $f'$, the second factor has the value $m\,g(\alpha)$ at $\alpha$. In characteristic 0 this is not 0. So $(x - \alpha)^{m-1}$ divides $f'$ and $(x - \alpha)^m$ does not.
:::

::: lean thm:sepn-multiple-root
:::

Part 2 is what makes the theorem useful. To find out whether $f$ has multiple roots, we never leave $K[x]$: Euclid's algorithm on $f$ and $f'$ answers the question with no root in hand.

::: example ex:sepn-gcd (The multiple roots of a quintic)
Let $f = x^5 - x^4 - 2x^3 + 2x^2 + x - 1$, so $f' = 5x^4 - 4x^3 - 6x^2 + 4x + 1$. Division gives
$$ f = \Bigl(\tfrac15x - \tfrac{1}{25}\Bigr)f' - \tfrac{24}{25}(x^3 - x^2 - x + 1) , $$
and the next division has remainder 0, since $f' = (5x + 1)(x^3 - x^2 - x + 1)$. So $\gcd(f, f') = x^3 - x^2 - x + 1 = (x - 1)^2(x + 1)$. The multiple roots of $f$ are 1 and $-1$. By part 4 they have multiplicities 3 and 2, and indeed $f = (x - 1)^3(x + 1)^2$. @fig:sepn-gcd shows the degrees along the way.
:::

::: figure fig:sepn-gcd {fig=a5-sepn-gcd width=0.95}
Euclid's algorithm on $f$ and $f'$, drawn as bars of height the degree. Left: for $f = (x - 1)^3(x + 1)^2$ the degrees are 5, 4, 3, and the shaded remainder $r_1$ of degree 3 is a multiple of the gcd $(x - 1)^2(x + 1)$. Right: for $f = x^3 - 2$ the degrees are 3, 2, 0. The last nonzero remainder is a constant, so the gcd is 1 and the roots are distinct.
:::

On the right of the figure, $x^3 - 2$ and $3x^2$ have gcd 1. So the three cube roots of 2 in $\mathbb{C}$ are distinct, which we knew from $\sqrt[3]{2}$, $\omega\sqrt[3]{2}$ and $\omega^2\sqrt[3]{2}$. Over a field of characteristic 3 the answer changes: there $f' = 3x^2 = 0$, and $\gcd(f, 0) = f$.

::: check chk:sepn-derivative
1. Compute the formal derivative of $x^7 + 3x^3 + x$ over $\mathbb{F}_7$ and over $\mathbb{F}_3$.
2. Use the gcd with the derivative to decide whether $x^3 - 3x - 2$ has a multiple root over $\mathbb{Q}$.
3. Over $\mathbb{F}_2$, the polynomial $x^2 + 1$ is $(x + 1)^2$. What is its derivative, and what does part 1 of @thm:sepn-multiple-root say at the root 1?
:::
