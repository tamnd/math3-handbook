---
title: Fractions in any ring
---

For a domain $R$ and a multiplicative set $S$ with $0 \notin S$, A4 built the ring of fractions $S^{-1}R$ inside $\operatorname{Frac} R$ (A4, @def:idom-ring-of-fractions). There $a/s = b/t$ exactly when $at = bs$. With zero divisors this rule is wrong. In $\mathbb{Z}/6$ take $S = \{1, 2, 4\}$, the powers of $2$. Once $2$ is a unit, $3/1 = 0/1$, as the opening showed, but $3 \cdot 1 \neq 0 \cdot 1$. The fraction $3/1$ dies because $2 \cdot 3 = 0$ with $2 \in S$. So the rule must allow a factor from $S$.

::: definition def:lclz-localization (Localization of a ring)
Let $A$ be a ring and $S$ a multiplicative set of $A$ (A4, @def:idom-multiplicative-set). On $A \times S$ put $(a, s) \sim (b, t)$ when
$$ u(at - bs) = 0 \quad \text{for some } u \in S . $$ {#eq:lclz-equivalence}
The **localization of a ring** $A$ at $S$ is the set $S^{-1}A$ of the classes $a/s$ of the pairs, with
$$ \frac{a}{s} + \frac{b}{t} = \frac{at + bs}{st} , \qquad \frac{a}{s} \cdot \frac{b}{t} = \frac{ab}{st} . $$
The map $\iota : A \to S^{-1}A$, $a \mapsto a/1$, is the canonical map.
:::

::: lean def:lclz-localization
:::

This is the localized module of A6 (@def:injf-localized-module) for $M = A$, with a product. The relation is transitive: if $u(at - bs) = 0$ and $v(bw - ct) = 0$, then
$$ uvt(aw - cs) = vw \cdot u(at - bs) + us \cdot v(bw - ct) = 0 , $$
and $uvt \in S$. A computation of the same form shows that the product does not depend on the choice of the pairs, and the ring axioms hold since they hold in $A$. The zero is $0/1$ and the one is $1/1$.

Two facts follow at once. First, $a/1 = 0$ exactly when $ua = 0$ for some $u \in S$, so
$$ \ker \iota = \{ a \in A : ua = 0 \text{ for some } u \in S \} . $$ {#eq:lclz-kernel}
So $\iota$ is injective when $S$ has no zero divisors, as in A4. Second, $S^{-1}A = 0$ exactly when $0 \in S$, since $1/1 = 0/1$ means $u = 0$ for some $u \in S$. For $\mathbb{Z}/6$ and $S = \{1, 2, 4\}$, @eq:lclz-kernel gives $\ker \iota = \{0, 3\}$.

Each $\iota(s)$ is a unit, with inverse $1/s$. The next theorem says that $S^{-1}A$ is the most economical ring with this property.

::: theorem thm:lclz-universal (The universal property)
Let $\varphi : A \to B$ be a ring map such that $\varphi(s)$ is a unit of $B$ for every $s \in S$. There is exactly one ring map $\psi : S^{-1}A \to B$ with $\psi \circ \iota = \varphi$, and $\psi(a/s) = \varphi(a)\varphi(s)^{-1}$.
:::

::: proof
If $\psi$ exists, then $\psi(a/s)\varphi(s) = \psi(a/s)\psi(s/1) = \psi(a/1) = \varphi(a)$, so $\psi$ is the given formula. It is well defined: if $u(at - bs) = 0$, then $\varphi(u)(\varphi(a)\varphi(t) - \varphi(b)\varphi(s)) = 0$. Since $\varphi(u)$, $\varphi(s)$ and $\varphi(t)$ are units, $\varphi(a)\varphi(s)^{-1} = \varphi(b)\varphi(t)^{-1}$. The formula respects sums and products, since $\varphi$ does.
:::

::: lean thm:lclz-universal
:::

So a ring with the universal property is $S^{-1}A$, up to a unique isomorphism. For example, the quotient map $\mathbb{Z}/6 \to \mathbb{Z}/3$ sends $2$ to a unit, so it factors through $S^{-1}(\mathbb{Z}/6)$, and @exr:lclz-z6 shows that the factor is an isomorphism.

::: algorithm alg:lclz-fraction (Fractions in a localization of $\mathbb{Z}/n$)
Input: $n \ge 1$ and elements $g_1, \dots, g_r$ of $\mathbb{Z}/n$. Output: the multiplicative set $S$ that they generate, and the kernel $K$ of $\iota$, which decides when two fractions are equal.

1. Start with $S = \{1\}$. While some product $sg_i$ with $s \in S$ is not in $S$, add it.
2. Put $a$ in $K$ when $sa = 0$ for some $s \in S$.
3. To compare $a/s$ and $b/t$, test whether $at - bs \in K$.
:::

Step 3 is @eq:lclz-equivalence: $u(at - bs) = 0$ for some $u \in S$ says that $at - bs \in K$. The loop of step 1 stops, since $S$ grows inside a finite set.

```go file=examples/A7/localize/localize.go region=fraction
r := &Ring{N: n, S: make([]bool, n), Killed: make([]bool, n)}
r.S[mod(1, n)] = true
for grew := true; grew; { // close S under products with the generators
    grew = false
    for s := 0; s < n; s++ {
        for _, g := range gens {
            if t := mod(s*g, n); r.S[s] && !r.S[t] {
                r.S[t], grew = true, true
            }
        }
    }
}
for a := 0; a < n; a++ {
    for s := 0; s < n; s++ {
        if r.S[s] && mod(s*a, n) == 0 {
            r.Killed[a] = true // a lies in the kernel of Z/n -> S^{-1}(Z/n)
        }
    }
}
```

The tests in `examples/A7/localize/localize_test.go` find that $\mathbb{Z}/6$ with $2$ inverted has $3$ classes, with $1/2 = 2$, and that $\mathbb{Z}/8$ with $2$ inverted has one class.

::: pitfall
The canonical map need not be injective, and $S^{-1}A$ may be $0$. A fraction $a/s$ is $0$ when some $u \in S$ kills $a$, not when $a = 0$. In $\mathbb{Z}/8$ with $S = \{1, 2, 4, 0\}$, every fraction is $0$.
:::

::: example ex:lclz-axes-away (Inverting a zero divisor)
Let $A = k[x, y]/(xy)$, the ring of the two axes, and $S = \{1, x, x^2, \dots\}$. Since $x \cdot y = 0$ with $x \in S$, @eq:lclz-kernel puts $y$ in the kernel. The map $A \to k[x, x^{-1}]$ that kills $y$ sends $x$ to a unit, so @thm:lclz-universal gives a map $S^{-1}A \to k[x, x^{-1}]$. It is onto. A fraction $a/x^n$ goes to $0$ only when $a \in (y)$, and then $xa = 0$, so the map is an isomorphism. Geometrically, inverting $x$ removes the points where $x$ vanishes. What is left of the two axes is the $x$-axis without the origin.
:::

::: check chk:lclz-opening
1. In $\mathbb{Z}/12$ let $S = \{1, 3, 9\}$. Find the kernel of $\iota$.
2. Is $\mathbb{Z} \to \mathbb{Z}[\tfrac12]$ injective? Why?
3. In $\mathbb{Z}/6$ with $S = \{1, 2, 4\}$, show that $1/2 = 2/1$.
:::
