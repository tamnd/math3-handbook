---
title: The weak Nullstellensatz
---

Let $P = k[x_1, \dots, x_n]$. For a point $a = (a_1, \dots, a_n) \in k^n$ put
$$ \mathfrak{m}_a = (x_1 - a_1, \dots, x_n - a_n) . $$ {#eq:nlst-point-ideal}
This is the ideal of all polynomials that vanish at $a$. Indeed, rewrite $f$ as a polynomial in the differences $x_i - a_i$. Its constant term is $f(a)$, and the other terms lie in $\mathfrak{m}_a$. So $\mathfrak{m}_a$ is the kernel of the evaluation $P \to k$ at $a$, and it is a maximal ideal with residue field $k$. This holds over every field. The point can be found again from the ideal, since $V(\mathfrak{m}_a) = \{a\}$.

**Hilbert's Nullstellensatz**, in its weak form, says that over an algebraically closed field there are no other maximal ideals.

::: theorem thm:nlst-weak (Weak Nullstellensatz)
Let $k$ be an algebraically closed field and $P = k[x_1, \dots, x_n]$.

1. The map $a \mapsto \mathfrak{m}_a$ is a bijection from $k^n$ to the set of maximal ideals of $P$.
2. Every proper ideal $J$ of $P$ has a zero, that is, $V(J) \neq \emptyset$.
3. Polynomials $f_1, \dots, f_m \in P$ have no common zero in $k^n$ exactly when there are $g_1, \dots, g_m \in P$ with $1 = g_1 f_1 + \dots + g_m f_m$.
:::

::: proof
1. Let $\mathfrak{m}$ be a maximal ideal of $P$. By part 1 of @prop:nlst-residue-fields, the map $k \to P/\mathfrak{m}$ is an isomorphism. So for each $i$ there is $a_i \in k$ with $x_i - a_i \in \mathfrak{m}$. Hence $\mathfrak{m}_a \subseteq \mathfrak{m}$, and the two are equal since $\mathfrak{m}_a$ is maximal. The point $a$ is unique, as $V(\mathfrak{m}_a) = \{a\}$.
2. The proper ideal $J$ lies in a maximal ideal, which is $\mathfrak{m}_a$ for some $a$. Every $f \in J$ lies in $\mathfrak{m}_a$, so $f(a) = 0$ and $a \in V(J)$.
3. A certificate excludes common zeros, as @sec:nlst-opening showed. If there is no common zero, the ideal $J = (f_1, \dots, f_m)$ has $V(J) = \emptyset$. By part 2 it is not proper, so $1 \in J$.
:::

::: figure fig:nlst-maximal {fig=a7-nlst-maximal width=0.85}
Points and maximal ideals of $k[x, y]$ for an algebraically closed field $k$. Each point $(a, b)$ of the plane, on the left, is matched with the ideal $(x - a, y - b)$ of the polynomials that vanish there, on the right. There are no other maximal ideals.
:::

@fig:nlst-maximal shows the bijection for the plane. A4 asked in @sec:noeth-varieties which ideals have a zero, and the theorem is the answer. It also completes the picture of $\operatorname{Spec} k[x, y]$ in @fig:prsp-spec-plane. Its closed points are the points of the plane.

## Other fields

For a field $k$ that is not algebraically closed, zeros appear in the algebraic closure $\overline{k}$ (A5, @thm:aclo-existence).

::: corollary cor:nlst-any-field (Zeros over the algebraic closure)
Let $k$ be any field, $\overline{k}$ an algebraic closure of $k$, and $P = k[x_1, \dots, x_n]$.

1. Every maximal ideal of $P$ is the set of all $f \in P$ with $f(a) = 0$, for some point $a \in \overline{k}^n$.
2. Every proper ideal of $P$ has a zero in $\overline{k}^n$.
3. If $f_1, \dots, f_m \in P$ have no common zero in $\overline{k}^n$, then $1 = g_1 f_1 + \dots + g_m f_m$ with $g_i \in P$.
:::

::: proof
1. Let $\mathfrak{m}$ be maximal. By @prop:nlst-residue-fields, $P/\mathfrak{m}$ is a finite extension of $k$. By A5, @thm:aclo-uniqueness, there is a homomorphism $\tau : P/\mathfrak{m} \to \overline{k}$ over $k$. Let $a_i$ be the image under $\tau$ of the class of $x_i$. Then $f(a_1, \dots, a_n)$ is the image of the class of $f$. As $\tau$ is injective, it is $0$ exactly when $f \in \mathfrak{m}$.
2. A proper ideal lies in a maximal ideal, so part 1 gives a zero.
3. By part 2 the ideal $(f_1, \dots, f_m)$ of $P$ is not proper.
:::

Part 3 has its coefficients in $k$, although the zeros are looked for in $\overline{k}$. If rational polynomials have no common complex zero, they have a certificate with rational coefficients.

::: example ex:nlst-real-plane (The maximal ideals of $\mathbb{R}[x, y]$)
By the corollary, a maximal ideal $\mathfrak{m}$ of $\mathbb{R}[x, y]$ is the set of the real polynomials that vanish at a point $a \in \mathbb{C}^2$. A real polynomial that vanishes at $a$ also vanishes at the conjugate point $\bar{a}$. So $a$ and $\bar{a}$ give the same ideal.

Conversely, let $a$ and $b$ give the same ideal $\mathfrak{m}$. Then $x \mapsto a_1$, $y \mapsto a_2$ and $x \mapsto b_1$, $y \mapsto b_2$ define two homomorphisms $\mathbb{R}[x, y]/\mathfrak{m} \to \mathbb{C}$ over $\mathbb{R}$. If the residue field is $\mathbb{R}$, they agree. Otherwise it is isomorphic to $\mathbb{C}$, whose only automorphisms over $\mathbb{R}$ are the identity and conjugation. So $b = a$ or $b = \bar{a}$.

Hence the maximal ideals of $\mathbb{R}[x, y]$ are the real points and the pairs $\{a, \bar{a}\}$ of conjugate complex points. The curve $x^2 + y^2 + 1 = 0$ has no points of the first kind. The pair $\{(i, 0), (-i, 0)\}$ lies on it and gives the maximal ideal $(x^2 + 1, y)$, which contains $x^2 + y^2 + 1$.
:::

## Searching for a certificate

If the degrees of the unknown $g_i$ are at most $N$, then @eq:nlst-certificate is a system of linear equations for their coefficients. There is one equation for each monomial on the right side. So we can search for a certificate with $N = 0, 1, 2, \dots$ in turn.

::: algorithm alg:nlst-certificate (A certificate of bounded degree)
Input: polynomials $f, g, h \in \mathbb{Q}[x_1, \dots, x_n]$ and a bound $N$. Output: polynomials $a, b$ of total degree at most $N$ with $h = af + bg$, or the answer that there are none. For $h = 1$ this is a certificate that $f$ and $g$ have no common zero.

```go file=examples/A7/nullstellensatz/nullstellensatz.go region=certificate
mons := Monomials(vars(f, g, h), N) // the monomials of total degree at most N
var cols []Poly                     // the products (monomial)*f, then (monomial)*g
for _, p := range []Poly{f, g} {
	for _, m := range mons {
		cols = append(cols, p.Shift(m))
	}
}
c, ok := solve(cols, h) // one linear equation for each monomial that occurs
if !ok {
	return nil, nil, false // no a and b of degree at most N
}
a, b = make(Poly), make(Poly)
for i, m := range mons {
	a.add(m, c[i])
	b.add(m, c[len(mons)+i])
}
return a, b, true
```
:::

The tests in `examples/A7/nullstellensatz` find $a = -1$ and $b = y$ for $xy - 1$ and $x$ with $N = 1$, which is @eq:nlst-first-certificate, and nothing with $N = 0$. By part 3 of the corollary the search ends for every pair without a common zero in $\overline{\mathbb{Q}}^n$. For a pair with a common zero it would run forever, unless a bound for $N$ is known. @sec:nlst-effective returns to this.

::: check chk:nlst-weak
1. Which point of $\mathbb{C}^2$ belongs to the maximal ideal $(x + y - 3, x - y - 1)$ of $\mathbb{C}[x, y]$?
2. Which points of $\mathbb{C}^2$ give the maximal ideal $(x^2 - 2, y^2 - 3)$ of $\mathbb{Q}[x, y]$?
3. Find generators of the maximal ideal of $\mathbb{R}[x, y]$ that belongs to the pair $(1 + i, i)$, $(1 - i, -i)$.
:::
