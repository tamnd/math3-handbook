---
title: Curves over finite fields
---

The index theorem is a statement about a surface. We now use it to count points on a curve. In this section $q$ is the number of elements of a finite field, $\Gamma$ is a graph, and we write $H^0$ for sections.

## The product of two curves

Let $C$ and $C'$ be smooth projective connected curves over the algebraically closed field $k$, and $X = C \times_k C'$. Then $X$ is a surface: it is smooth of dimension $2$ (@prop:smo-permanence) and projective (@prop:prj-segre). By Künneth's formula (@thm:cech-kunneth) $H^0(X, \mathcal{O}_X) = k \otimes_k k = k$, so $X$ is connected.

For closed points $P \in C$ and $P' \in C'$ let
$$ F_1 = C \times \{P'\} , \qquad F_2 = \{P\} \times C' . $$
These are fibres of the projections, so their classes in $\operatorname{Num} X$ do not depend on the points (@eq:rrsf-fibres). Two different fibres of one projection are disjoint, and $F_1$ meets $F_2$ in one point with a scheme of length $1$. Hence
$$ F_1^2 = F_2^2 = 0 , \qquad F_1 \cdot F_2 = 1 . $$ {#eq:rrsf-product-fibres}
For a divisor $D$ the numbers $D \cdot F_1$ and $D \cdot F_2$ are the degrees of $D$ over the two factors. If $D$ is the graph of a finite morphism $f : C \to C'$, then $D \cdot F_2 = 1$, and $D \cdot F_1 = \deg f$ is the number of points in $f^{-1}(P')$ with multiplicities.

The next statement is the **Castelnuovo-Severi inequality**.

::: proposition prop:rrsf-castelnuovo-severi (Castelnuovo and Severi) {lean="none: Mathlib has no intersection pairing on a surface"}
Let $D$ be a divisor on $X = C \times_k C'$ with $a = D \cdot F_1$ and $b = D \cdot F_2$. Then $D^2 \leq 2ab$. Equality holds if and only if $D \equiv bF_1 + aF_2$.
:::

::: proof
Let $D' = D - bF_1 - aF_2$. By @eq:rrsf-product-fibres $D' \cdot F_1 = a - a = 0$ and $D' \cdot F_2 = b - b = 0$. So $D'$ is orthogonal to $M = F_1 + F_2$, and $M^2 = 2 > 0$. By part 3 of @cor:rrsf-hodge-inequality $D'^2 \leq 0$, with equality only for $D' \equiv 0$. Now
$$ D'^2 = D^2 - 2(ab + ab) + 2ab = D^2 - 2ab . $$
:::

On the quadric each divisor has $D^2 = 2ab$, by @eq:rrsf-quadric. On $C \times C$ the diagonal $\Delta$ has $a = b = 1$. We will see that $\Delta^2 = 2 - 2g$, so for $g \geq 1$ the inequality is strict.

## The graph of the Frobenius map

Let $C$ be a smooth projective curve over the field $\mathbb{F}_q$ with $q$ elements, and let $C$ be geometrically integral. The set $C(\mathbb{F}_q)$ of points with values in $\mathbb{F}_q$ is finite, since $C$ is a closed subscheme of some $\mathbb{P}^n$. How many elements can it have?

Let $k$ be an algebraic closure of $\mathbb{F}_q$. Then $\overline{C} = C \times_{\mathbb{F}_q} \operatorname{Spec} k$ is a smooth projective connected curve over $k$. Let $\varphi : C \to C$ be the morphism that is the identity on the space and $s \mapsto s^q$ on functions. It is a morphism over $\mathbb{F}_q$, because $c^q = c$ for $c \in \mathbb{F}_q$. We call $F = \varphi \times \operatorname{id} : \overline{C} \to \overline{C}$ the *Frobenius morphism* of $\overline{C}$ over $k$. For $C \subset \mathbb{P}^n$ it sends a closed point $(x_0 : \dots : x_n)$ of $\overline{C}$ to $(x_0^q : \dots : x_n^q)$. This point is again on $\overline{C}$, because the equations have coefficients in $\mathbb{F}_q$.

::: lemma lem:rrsf-frobenius (The Frobenius morphism) {lean="none: Mathlib has no curves over a field as schemes with this map"}

1. The fixed closed points of $F$ are the points in $C(\mathbb{F}_q)$.
2. Let $P'$ be a closed point of $\overline{C}$ and $Q = F^{-1}(P')$. Then $F^\ast t$ is the $q$-th power of a generator of $\mathfrak{m}_Q$, for each generator $t$ of $\mathfrak{m}_{P'}$. So $F^\ast P' = qQ$ has the degree $q$.
:::

::: proof

1. Let $(x_0^q : \dots : x_n^q) = (x_0 : \dots : x_n)$, and let one coordinate be $1$. Then $x_i^q = x_i$ for all $i$. The polynomial $x^q - x$ has at most $q$ roots in $k$, so its roots are the elements of $\mathbb{F}_q$.
2. The map $F$ is bijective on closed points, because $x \mapsto x^q$ is an automorphism of $k$. Let $\operatorname{Spec} A \subset C$ be an affine open set that contains the image of $P'$. It contains the image of $Q$ too, because $\varphi$ is the identity on the space. On $A \otimes_{\mathbb{F}_q} k$ we have
   $$ F^\ast\Bigl(\sum_i s_i \otimes c_i\Bigr) = \sum_i s_i^q \otimes c_i = \Bigl(\sum_i s_i \otimes c_i^{1/q}\Bigr)^q . $$
   So $F^\ast f = \sigma(f)^q$, where $\sigma = \operatorname{id} \otimes (c \mapsto c^{1/q})$ is an automorphism of the ring $A \otimes_{\mathbb{F}_q} k$. A function $f$ vanishes at $P'$ if and only if $F^\ast f$, and hence $\sigma(f)$, vanishes at $Q$. So $\sigma$ maps the ideal of $P'$ onto the ideal of $Q$, and $\sigma(t)$ generates $\mathfrak{m}_Q$.
:::

Let $X = \overline{C} \times_k \overline{C}$, let $\Delta$ be the diagonal and $\Gamma$ the image of the closed immersion $(\operatorname{id}, F) : \overline{C} \to X$ (@fig:rrsf-frobenius). Both are curves on $X$ that are isomorphic to $\overline{C}$.

::: figure fig:rrsf-frobenius {fig=g14-rrsf-frobenius width=0.9}
The diagonal $\Delta$ and the graph $\Gamma$ of the Frobenius morphism on $\overline{C} \times \overline{C}$, for $q = 3$. The dots are the points of $C$ over $\mathbb{F}_3$. A horizontal fibre $F_1$ meets $\Gamma$ in one point with multiplicity $3$, and a vertical fibre $F_2$ meets $\Gamma$ once.
:::

## The bound

The next statement is the **Weil bound for curves over finite fields**.

::: theorem thm:rrsf-weil-bound (Weil bound) {lean="none: Mathlib has no such theorem for curves over finite fields"}
Let $C$ be a smooth projective geometrically integral curve of genus $g$ over $\mathbb{F}_q$, and let $N$ be the number of elements of $C(\mathbb{F}_q)$. Then
$$ |N - q - 1| \leq 2g\sqrt{q} . $$ {#eq:rrsf-weil-bound}
:::

The plan has four steps.

1. By adjunction $\Delta^2 = 2 - 2g$ and $\Gamma^2 = q(2 - 2g)$.
2. The curves $\Gamma$ and $\Delta$ cross in the points of $C(\mathbb{F}_q)$, each with multiplicity $1$. So $\Gamma \cdot \Delta = N$.
3. The inequality of Castelnuovo and Severi holds for all divisors $r\Delta + s\Gamma$. So a quadratic form in $r$ and $s$ has no negative values.
4. Its discriminant is at most $0$, and this is the bound.

::: proof
*Step 1.* The sheaf $\omega_X$ is $\mathrm{pr}_1^\ast\omega_{\overline{C}} \otimes \mathrm{pr}_2^\ast\omega_{\overline{C}}$ (@prop:smo-locally-free, @lem:smo-det). The degree of $\omega_{\overline{C}}$ is $2g - 2$, so $K \equiv (2g - 2)(F_1 + F_2)$ by @eq:rrsf-fibres. The genus of $\overline{C}$ is $g$, because the Euler characteristic does not change under an extension of the field (@prop:sfin-euler). We have
$$ \Delta \cdot F_1 = \Delta \cdot F_2 = 1 , \qquad \Gamma \cdot F_1 = q , \qquad \Gamma \cdot F_2 = 1 , $$
where $\Gamma \cdot F_1 = \deg F^\ast P' = q$ is part 2 of @lem:rrsf-frobenius. The adjunction formula gives
$$ 2g - 2 = \Delta^2 + 2(2g - 2) , \qquad 2g - 2 = \Gamma^2 + (q + 1)(2g - 2) . $$
So $\Delta^2 = 2 - 2g$ and $\Gamma^2 = q(2 - 2g)$.

*Step 2.* The numbers $\Gamma \cdot F_1$ and $\Delta \cdot F_1$ are different, so $\Gamma \neq \Delta$. The common closed points are the $(P, P)$ with $F(P) = P$. By part 1 of the lemma there are $N$ of them. Let $t$ generate $\mathfrak{m}_P$. The function $\mathrm{pr}_1^\ast t - \mathrm{pr}_2^\ast t$ is $0$ on $\Delta$. Its restriction to $\Gamma \cong \overline{C}$ is $t - F^\ast t = t - \sigma(t)^q$. Here $\sigma(t) \in \mathfrak{m}_P$ and $q \geq 2$, so this function generates $\mathfrak{m}_P$. Hence the scheme $\Gamma \cap \Delta$ has length $1$ at $(P, P)$, and $\Gamma \cdot \Delta = N$ by @prop:rrsf-local.

*Step 3.* For integers $r, s$ let $D = r\Delta + s\Gamma$. Then $D \cdot F_1 = r + qs$ and $D \cdot F_2 = r + s$. By @prop:rrsf-castelnuovo-severi
$$ (2 - 2g)r^2 + 2Nrs + q(2 - 2g)s^2 \leq 2(r + qs)(r + s) , $$
and this is the same as
$$ g r^2 + (q + 1 - N)rs + gqs^2 \geq 0 . $$ {#eq:rrsf-weil-form}

*Step 4.* Let $g = 0$. With $r = 1$ and $s = \pm 1$ we get $N = q + 1$. Let $g > 0$. The left side of @eq:rrsf-weil-form is at least $0$ for all rational $r, s$, because we can multiply by a common denominator, and then for all real $r, s$. So the discriminant $(q + 1 - N)^2 - 4g^2q$ is at most $0$.
:::

The number $q + 1$ is the number of points of the line. The curve $\Gamma$ also exists for each power of $q$: over $\mathbb{F}_{q^n}$ the number $N_n$ of points satisfies $|N_n - q^n - 1| \leq 2gq^{n/2}$. So $N_n > 0$ for large $n$.

## Counting

Let $p$ be an odd prime and $f \in \mathbb{F}_p[x]$ of odd degree without multiple roots in $k$. The curve $y^2 = f(x)$ gets one more point at infinity, as in Section 6.1. For each $x$ the equation has $2$, $1$ or $0$ solutions $y$. Euler's criterion decides: $f(x)^{(p-1)/2}$ is $1$, $0$ or $-1$ in $\mathbb{F}_p$.

```go file=examples/G14/surfaces/points.go region=points
// Symbol returns 1, 0 or -1 if a is a nonzero square, zero or no square modulo the odd prime p. It computes the power
// of a with the exponent (p-1)/2.
func Symbol(a, p int) int {
    power := 1
    for range (p - 1) / 2 {
        power = power * a % p
    }
    if power == p-1 {
        return -1
    }
    return power
}

// Points counts the points of y^2 = f(x) over the field with p elements, with one point at infinity. The degree of f
// is odd.
func Points(p int, f ...int) int {
    count := 1
    for x := range p {
        count += 1 + Symbol(Value(p, x, f...), p)
    }
    return count
}
```

::: example ex:rrsf-points (Small curves)

1. Take $y^2 = x^3 + x + 1$ over $\mathbb{F}_5$. The discriminant is $-16(4 + 27) = -496 \equiv 4$, so the curve is smooth, and $g = 1$. For $x = 0, 1, 2, 3, 4$ the right side is $1, 3, 1, 1, 4$. The squares are $0, 1, 4$. So there are $2 + 0 + 2 + 2 + 2 = 8$ points and the one at infinity, hence $N = 9$. The bound allows $2 \leq N \leq 10$, since $2\sqrt{5} = 4.47\dots$.
2. The program finds $N$ for more curves of genus $1$ (@fig:rrsf-weil).

   | $p$ | $5$ | $5$ | $7$ | $7$ | $11$ | $13$ | $13$ |
   |---|---|---|---|---|---|---|---|
   | $(a, b)$ in $y^2 = x^3 + ax + b$ | $(1, 1)$ | $(0, 1)$ | $(1, 1)$ | $(1, 0)$ | $(1, 1)$ | $(1, 1)$ | $(0, 1)$ |
   | $N$ | $9$ | $6$ | $5$ | $8$ | $14$ | $18$ | $12$ |
   | $N - p - 1$ | $3$ | $0$ | $-3$ | $0$ | $2$ | $4$ | $-2$ |

3. The curve $y^2 = x^5 + 1$ of @ex:rrcv-genus-two has the genus $2$ for $p \neq 2, 5$. Over $\mathbb{F}_3$, $\mathbb{F}_7$, $\mathbb{F}_{11}$ and $\mathbb{F}_{13}$ it has $4$, $8$, $8$ and $14$ points. For $p = 3, 7, 13$ the number $5$ is prime to $p - 1$. So $x \mapsto x^5$ is a bijection of $\mathbb{F}_p$, and $N = p + 1$. For $p = 11$ the values of $x^5$ are $0$, five times $1$ and five times $-1$. The equations $y^2 = 1, 2, 0$ have $2, 0, 1$ solutions, so $N = 2 + 0 + 5 + 1 = 8$.
4. The bound can be reached. The curve $y^3 + y = x^4$ over $\mathbb{F}_9$ has the genus $3$ and $28 = 9 + 1 + 2 \cdot 3 \cdot 3$ points (@ex:rrcv-artin-schreier).
:::

::: figure fig:rrsf-weil {fig=g14-rrsf-weil width=0.98}
The numbers of points of all smooth curves $y^2 = x^3 + ax + b$ over $\mathbb{F}_p$, for the primes $5 \leq p \leq 47$. They lie between the two dashed curves $p + 1 \pm 2\sqrt{p}$, and each whole number between them occurs.
:::

::: check chk:rrsf-weil

1. Let $f : C \to C$ be a morphism of degree $d$ on a curve of genus $1$, and $\Gamma_f$ its graph. Find $\Gamma_f^2$.
2. The curve $y^2 + y = x^3$ is a smooth cubic over $\mathbb{F}_4$. Count its points. Is the bound reached?
3. Where does the proof use $q \geq 2$ and where the index theorem?
4. What does the bound say about the number of points of a curve of genus $2$ over $\mathbb{F}_{17}$? And over $\mathbb{F}_{13}$?
:::
