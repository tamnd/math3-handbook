---
title: Hurwitz's formula with wild ramification
---

In this section $k$ is a perfect field, and all curves are smooth and geometrically connected over $k$. Let $p$ be the characteristic of $k$, which may be $0$.

## The formula

Let $f : C \to D$ be a finite morphism of degree $n$. It is *separable* if the extension $K(C)/K(D)$ is separable. G7 compares the genera of $C$ and $D$ in characteristic $0$ (@thm:cdiv-hurwitz). Now we compare the sheaves of differentials.

::: theorem thm:rrcv-hurwitz (Hurwitz's formula) {lean="none: the statement uses the genus of a curve, which Mathlib does not have"}
Let $k$ be a perfect field, let $C$ and $D$ be smooth geometrically connected curves over $k$ of the genera $g_C$ and $g_D$, and let $f : C \to D$ be finite and separable of degree $n$.

1. The sequence
$$ 0 \to f^\ast\Omega_D \to \Omega_C \to \Omega_{C/D} \to 0 $$ {#eq:rrcv-hurwitz-sequence}
   is exact, and $\Omega_{C/D}$ has finite support.
2. Let $d_P$ be the length of $(\Omega_{C/D})_P$ over $\mathcal{O}_{C, P}$, and let $R = \sum_P d_PP$. Then $\Omega_C \cong f^\ast\Omega_D \otimes \mathcal{O}_C(R)$ and
$$ 2g_C - 2 = n(2g_D - 2) + \sum_{P \in C} d_P\deg P . $$ {#eq:rrcv-hurwitz}
:::

::: proof

1. The sequence is exact on the right for every morphism (@thm:smo-sequences). At the generic point of $C$ the first map is $K(C) \otimes_{K(D)} \Omega_{K(D)/k} \to \Omega_{K(C)/k}$. It is an isomorphism, because $K(C)/K(D)$ is finite and separable (@prop:smo-fields). So the kernel is $0$ at the generic point. It is a subsheaf of an invertible sheaf on an integral scheme, so it is $0$. The cokernel is $0$ at the generic point, so it has finite support.
2. The first map is a regular section of the invertible sheaf $\Omega_C \otimes (f^\ast\Omega_D)^\vee$. Its divisor of zeros is $R$. Now take degrees with @thm:rrcv-degree and @prop:rrcv-pullback.
:::

The divisor $R$ is the **ramification divisor of a separable map**. The number $d_P$ is the *exponent of the different* at $P$. It follows from @eq:rrcv-hurwitz that $g_C \geq g_D$.

*Separable is needed.* Let $p > 0$. The Frobenius map $\mathbb{P}^1 \to \mathbb{P}^1$, $t \mapsto t^p$, has degree $p$. Here $d(t^p) = 0$, so the first map in @eq:rrcv-hurwitz-sequence is $0$, and $\Omega_{C/D} = \Omega_C$ has no finite length. No divisor can repair the formula. On a curve of genus $2$ over $\mathbb{F}_3$ the map that raises all coordinates to the power $3$ goes from $C$ to $C$ and has degree $3$. The two sides are then $2$ and $6 + \deg R$.

## The exponent

::: proposition prop:rrcv-different (Exponent of the different) {lean="none: the statement is left to a later pass, with the results on curves that use it"}
In the situation of @thm:rrcv-hurwitz let $P$ be a point of $C$ with the ramification index $e$ over $Q = f(P)$. Let $\pi$ and $t$ generate the maximal ideals of $\mathcal{O}_{C, P}$ and $\mathcal{O}_{D, Q}$. Then $dt = h\,d\pi$ in $\Omega_{C, P}$, and $d_P$ is the order of $h$ at $P$. Moreover

- $d_P = e - 1$ if $e \neq 0$ in $k$;
- $d_P \geq e$ if $p$ divides $e$.

So $d_P = 0$ exactly if $e = 1$.
:::

::: proof
The residue field $\kappa(P)$ is separable over the perfect field $k$, so $\Omega_{\kappa(P)/k} = 0$. By the second sequence in @thm:smo-sequences the class of $d\pi$ generates $\Omega_{C} \otimes \kappa(P)$. By @thm:jrad-nakayama $d\pi$ is a basis of $\Omega_{C, P}$. In the same way $dt$ is a basis of $\Omega_{D, Q}$. So $(\Omega_{C/D})_P \cong \mathcal{O}_{C, P}/(h)$. Write $t = u\pi^e$ with a unit $u$, and $du = u'd\pi$. Then
$$ dt = (eu\pi^{e-1} + u'\pi^e)\,d\pi . $$ {#eq:rrcv-dt}
If $e \neq 0$ in $k$, the first term has the order $e - 1$ and the second has a larger order. If $p$ divides $e$, the first term is $0$.
:::

We say that $f$ has **wild ramification** at $P$ if $p > 0$ and $p$ divides $e_P$. If $e_P > 1$ is prime to $p$, the ramification is *tame*. In the wild case the ramification index does not determine $d_P$ (@fig:rrcv-wild).

::: figure fig:rrcv-wild {fig=g14-rrcv-wild width=0.95}
Two maps of degree $3$ near a point with $e = 3$. On the left $3 \neq 0$ in $k$, and the length of $\Omega_{C/D}$ is $2$. On the right $p = 3$, and the length is $2(m + 1)$, where $m$ is prime to $3$. The picture has $m = 1$.
:::

::: example ex:rrcv-artin-schreier (Artin-Schreier curves)
Let $p > 0$, and let $m \geq 1$ be prime to $p$. Let $X$ be the affine curve
$$ y^p - y = x^m . $$ {#eq:rrcv-artin-schreier}
The derivative of $y^p - y - x^m$ in $y$ is $-1$. So $x : X \to \mathbb{A}^1$ is finite and étale of degree $p$, and $X$ is smooth.

*One point at infinity.* Let $X'$ be a component of $X$, and let $C$ be the normalization of $\mathbb{P}^1$ in $K(X')$. This is a regular curve that contains $X'$. Let $P$ be a point of $C$ over $\infty$, with the ramification index $e$. Then $\operatorname{ord}_P(x) = -e$. So $y$ has a pole at $P$, and
$$ p\operatorname{ord}_P(y) = \operatorname{ord}_P(y^p - y) = m\operatorname{ord}_P(x) = -me . $$
Since $m$ is prime to $p$, the number $p$ divides $e$. But $e\deg P \leq [K(X') : k(x)] \leq p$ by @eq:rrcv-fibre. So $e = p$ and $\deg P = 1$, there is no other point over $\infty$, and $X' = X$. The same is true over the algebraic closure of $k$. So $X$ is geometrically connected. The curve $C = X \cup \{P\}$ is an **Artin-Schreier curve**, and
$$ \operatorname{ord}_P(x) = -p , \qquad \operatorname{ord}_P(y) = -m . $$ {#eq:rrcv-as-orders}

*The genus.* Since $x$ is étale on $X$, the form $dx$ has no zeros and no poles on $X$. So $\operatorname{ord}_P(dx) = 2g - 2$. The equation gives $-dy = mx^{m-1}dx$. Since $m \neq 0$ in $k$, the form $dy$ has the order $-m - 1$ at $P$, as in @eq:rrcv-dt. Hence $-m - 1 = -p(m - 1) + 2g - 2$, and
$$ g = \frac{(p - 1)(m - 1)}{2} . $$ {#eq:rrcv-as-genus}

*The different.* At $\infty$ the function $1/x$ is a coordinate of $\mathbb{P}^1$, and $d(1/x) = -x^{-2}dx$ has the order $2p + 2g - 2$ at $P$. So
$$ d_P = (p - 1)(m + 1) . $$ {#eq:rrcv-as-different}
Hurwitz's formula agrees: $2g - 2 = -2p + (p - 1)(m + 1)$.

| $(p, m)$ | $(2, 3)$ | $(2, 5)$ | $(3, 2)$ | $(3, 4)$ | $(5, 2)$ |
| --- | --- | --- | --- | --- | --- |
| genus $g$ | 1 | 2 | 1 | 3 | 2 |
| $e_P - 1$ | 1 | 1 | 2 | 2 | 4 |
| $d_P = \deg R$ | 4 | 6 | 6 | 10 | 12 |
:::

*Counting points.* Over $\mathbb{F}_9$ consider $y^3 + y = x^4$. Choose $c \in \mathbb{F}_9$ with $c^2 = -1$ and put $y = cz$. Then $y^3 + y = -c(z^3 - z)$. With $x = bw$, where $b^4 = -c$ in a larger field, this is $z^3 - z = w^4$. So over the algebraic closure the curve is the one with $(p, m) = (3, 4)$, and its genus is $3$. For $x \in \mathbb{F}_9$ the value $x^4$ is the norm of $x$ to $\mathbb{F}_3$, and $y^3 + y$ is the trace of $y$. The trace is onto, and each value has $3$ preimages. So there are $9 \cdot 3$ points with coordinates in $\mathbb{F}_9$, and with $P$ this makes $28$. The projective line has $10$. The program of this chapter counts them one by one.

```go file=examples/G14/curves/curves.go region=artinschreier
// ArtinSchreier returns the genus of the curve y^p - y = x^m and the exponent d of the different of x at the point P
// over infinity. At P the functions x and y have poles of the orders p and m. The genus is the number of gaps, and d
// is the order of d(1/x) at P.
func ArtinSchreier(p, m int) (genus, d int) {
    genus = len(gaps(p, m, p*m))
    return genus, (2*genus - 2) + 2*p
}

// Points counts the points of the curve y^p + cy = x^m over the field f, with the one point at infinity.
func (f *Field) Points(c, m int) int {
    count := 1
    for x := range f.Order {
        for y := range f.Order {
            if f.Add(f.Power(y, f.P), f.Mul(c, y)) == f.Power(x, m) {
                count++
            }
        }
    }
    return count
}
```

## The line

::: corollary cor:rrcv-line (The line has no covers) {lean="none: the statement is left to a later pass, with the results on curves that use it"}
Let $k$ be algebraically closed, $C$ a connected scheme and $f : C \to \mathbb{P}^1_k$ finite and étale. Then $f$ is an isomorphism.
:::

::: proof
The scheme $C$ is smooth and connected, so it is an integral smooth curve. An étale map is separable, and $\Omega_{C/\mathbb{P}^1} = 0$. So $2g_C - 2 = -2n$. Since $g_C \geq 0$, this gives $n = 1$.
:::

In characteristic $0$ the affine line has no connected finite étale cover of degree $n > 1$ either. For such a cover extends to a curve $C$ over $\mathbb{P}^1$, and all $d_P$ over $\infty$ are $e_P - 1$. Their sum is at most $n - 1$, and $-2 \leq -2n + n - 1$ gives $n \leq 1$. In characteristic $p$ this fails. The curves $X$ in @ex:rrcv-artin-schreier are connected étale covers of $\mathbb{A}^1$ of degree $p$, and their genera are unbounded.

::: corollary cor:rrcv-luroth (Images of the line) {lean="none: the statement is left to a later pass, with the function fields of curves"}
Let $k$ be a perfect field, $D$ a smooth geometrically connected curve over $k$, and $f : \mathbb{P}^1_k \to D$ a morphism that is not constant. Then $D \cong \mathbb{P}^1_k$.
:::

::: proof
By @lem:rrcv-finite $f$ is finite, so $K(D) \subseteq k(t)$ is a finite extension. Let $M$ be the subfield of all elements that are separable over $K(D)$. Then $k(t)/M$ is purely inseparable of some degree $q$, a power of $p$ (or $q = 1$). The power $q$ of each element of $k(t)$ lies in $M$. So $k(t^q) \subseteq M$, because $k$ is perfect. Both $M$ and $k(t^q)$ have the index $q$ in $k(t)$, so $M = k(t^q)$.

So $f$ factors through the map $t \mapsto t^q$ and a finite separable morphism $\mathbb{P}^1_k \to D$ of some degree $n$. By @eq:rrcv-hurwitz $-2 \geq n(2g_D - 2)$, so $g_D = 0$. The image of a rational point is a rational point of $D$. Now use @prop:rrcv-genus-zero.
:::

::: check chk:rrcv-hurwitz

1. Let $k$ have a characteristic other than $2$, and let $f : C \to \mathbb{P}^1$ be separable of degree $2$, with $C$ of genus $g$ and $k$ algebraically closed. How many branch points does $f$ have?
2. Answer the same question in characteristic $2$ for the curve $y^2 - y = x^5$ and the map $x$.
3. Let $f : C \to D$ be separable with $g_C = g_D = 2$. Find $\deg f$.
:::
