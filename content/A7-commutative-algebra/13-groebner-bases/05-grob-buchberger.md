---
title: Buchberger's algorithm
---

How can we test a Gröbner basis, when $\operatorname{in}(I)$ involves infinitely many elements of $I$? A combination of generators has an unexpected leading monomial only if leading terms cancel. Buchberger showed that it suffices to test one cancellation for each pair of generators.

## S-polynomials

::: definition def:grob-s-polynomial (S-polynomial)
Fix a monomial order. Let $f, g \in P$ be nonzero, and let $L$ be the least common multiple of $\mathrm{LM}(f)$ and $\mathrm{LM}(g)$. The **S-polynomial** of $f$ and $g$ is
$$ S(f, g) = \frac{L}{\mathrm{LT}(f)}\, f - \frac{L}{\mathrm{LT}(g)}\, g . $$ {#eq:grob-s-polynomial}
:::

::: lean def:grob-s-polynomial
:::

Both products have the leading term $L$, with coefficient $1$. So $S(f, g)$ is $0$, or its leading monomial is smaller than $L$. It lies in $(f, g)$, and $S(g, f) = -S(f, g)$. For $f = x^3 - y^2$ and $g = xy^2 - x$ in grlex we have $L = x^3y^2$ and
$$ S(f, g) = y^2(x^3 - y^2) - x^2(xy^2 - x) = x^3 - y^4 , $$
as in @fig:grob-s-polynomial.

::: figure fig:grob-s-polynomial {fig=a7-grob-s-polynomial width=0.7}
The S-polynomial of $f = x^3 - y^2$ and $g = xy^2 - x$, with $x^ay^b$ at $(a, b)$. Multiplication by $y^2$ moves the two terms of $f$ up, and multiplication by $x^2$ moves the two terms of $g$ to the right. The leading terms meet at $L = x^3y^2$ and cancel. The points with a ring, $y^4$ and $x^3$, remain. The point $x^3$ is also a term of $f$.
:::

::: lemma lem:grob-cancellation (Cancellation)
Fix a monomial order, and let $x^\delta$ be a monomial.

1. Let $p_1, \dots, p_e \in P$ be nonzero with $\mathrm{LM}(p_j) = x^\delta$ for all $j$, and let $c_1, \dots, c_e \in k$. Suppose that $\sum_j c_j p_j$ is $0$ or has a leading monomial smaller than $x^\delta$. Then $\sum_j c_j p_j$ is a linear combination over $k$ of $S(p_1, p_e), \dots, S(p_{e - 1}, p_e)$. Each of these is $0$ or has a leading monomial smaller than $x^\delta$.
2. Let $f, g \in P$ be nonzero, and let $u, v$ be monomials with $u\,\mathrm{LM}(f) = v\,\mathrm{LM}(g) = x^\delta$. Then the least common multiple $L$ of $\mathrm{LM}(f)$ and $\mathrm{LM}(g)$ divides $x^\delta$, and $S(uf, vg) = (x^\delta/L)\, S(f, g)$.
:::

::: proof
*Part 1.* The least common multiple of $x^\delta$ and $x^\delta$ is $x^\delta$. So $S(p_j, p_e) = p_j/\mathrm{LC}(p_j) - p_e/\mathrm{LC}(p_e)$, and $x^\delta$ cancels. Put $d_j = c_j\,\mathrm{LC}(p_j)$. The coefficient of $x^\delta$ in $\sum_j c_j p_j$ is $d_1 + \dots + d_e$, and by hypothesis it is $0$. Hence
$$ \sum_{j < e} d_j\, S(p_j, p_e) = \sum_{j < e} c_j p_j - \Bigl(\sum_{j < e} d_j\Bigr) \frac{p_e}{\mathrm{LC}(p_e)} = \sum_{j < e} c_j p_j + \frac{d_e}{\mathrm{LC}(p_e)}\, p_e = \sum_{j \le e} c_j p_j . $$

*Part 2.* The monomial $x^\delta$ is a common multiple of $\mathrm{LM}(f)$ and $\mathrm{LM}(g)$, so $L$ divides it. Since $\mathrm{LT}(uf) = u\,\mathrm{LT}(f)$ and $\mathrm{LT}(vg) = v\,\mathrm{LT}(g)$,
$$ S(uf, vg) = \frac{x^\delta}{\mathrm{LT}(f)}\, f - \frac{x^\delta}{\mathrm{LT}(g)}\, g = \frac{x^\delta}{L}\, S(f, g) . $$
:::

::: lean lem:grob-cancellation
:::

## The criterion

::: theorem thm:grob-criterion (Buchberger's criterion)
Fix a monomial order. Let $g_1, \dots, g_s \in P$ be nonzero, and let $I = (g_1, \dots, g_s)$. The following are equivalent.

1. The set $\{g_1, \dots, g_s\}$ is a Gröbner basis of $I$.
2. For all $i < j$ the remainder of $S(g_i, g_j)$ on division by the list $g_1, \dots, g_s$ is $0$.
3. For all $i < j$ the polynomial $S(g_i, g_j)$ has a standard representation by $g_1, \dots, g_s$.
:::

::: proof
*(1) implies (2).* Since $S(g_i, g_j) \in I$, this is @cor:grob-membership.

*(2) implies (3).* A division with remainder $0$ gives a standard representation, by property 2 of @thm:grob-division.

*(3) implies (1).* Let $f \in I$ be nonzero. We show that some $\mathrm{LM}(g_i)$ divides $\mathrm{LM}(f)$. Write
$$ f = h_1 g_1 + \dots + h_s g_s , $$ {#eq:grob-representation}
and let $x^\delta$ be the largest of the monomials $\mathrm{LM}(h_i g_i)$ with $h_i \ne 0$. There are many such equations. By @prop:grob-well-ordered we can choose one for which $x^\delta$ is least. Then $\mathrm{LM}(f) \le x^\delta$. If they are equal, then $\mathrm{LM}(f) = \mathrm{LM}(h_i)\,\mathrm{LM}(g_i)$ for some $i$, and we are done.

Suppose that $\mathrm{LM}(f) < x^\delta$. We find an equation with a smaller largest monomial, which is a contradiction. Let $J$ be the set of $i$ with $\mathrm{LM}(h_i g_i) = x^\delta$. For $i \in J$ write $\mathrm{LT}(h_i) = c_i u_i$ with $c_i \in k$ and a monomial $u_i$, and put $p_i = u_i g_i$. Then $\mathrm{LM}(p_i) = x^\delta$, and
$$ f = \sum_{i \in J} c_i p_i + \sum_{i \in J} \bigl(h_i - \mathrm{LT}(h_i)\bigr) g_i + \sum_{i \notin J} h_i g_i . $$ {#eq:grob-split}
All products in the last two sums are $0$ or have leading monomials smaller than $x^\delta$. The same holds for $f$, and so for $\sum_{i \in J} c_i p_i$. Let $e$ be the largest index in $J$. By part 1 of @lem:grob-cancellation there are $b_j \in k$ with
$$ \sum_{i \in J} c_i p_i = \sum_{j \in J,\ j \ne e} b_j\, S(p_j, p_e) . $$
By part 2, $S(p_j, p_e) = v_j\, S(g_j, g_e)$ for a monomial $v_j$. By (3), $S(g_j, g_e) = \sum_l a_{jl}\, g_l$ is a standard representation. So for $a_{jl} \ne 0$
$$ \mathrm{LM}(v_j a_{jl} g_l) \le v_j\,\mathrm{LM}\bigl(S(g_j, g_e)\bigr) = \mathrm{LM}\bigl(S(p_j, p_e)\bigr) < x^\delta . $$
Replace the first sum in @eq:grob-split by $\sum_j \sum_l b_j v_j a_{jl}\, g_l$, and collect the multiples of each $g_l$. The result is an equation of the form @eq:grob-representation in which every product is $0$ or has a leading monomial smaller than $x^\delta$. This contradicts the choice of $x^\delta$.
:::

::: lean thm:grob-criterion
:::

We call this theorem **Buchberger's criterion**. It turns an infinite test into a finite one. Condition 3 is easier to use in proofs, because a standard representation remains one when the list grows.

As a first use, we prove the claim about the staircase. Let $g_1 = x^3 - y^2$, $g_2 = xy^2 - x$ and $g_3 = y^4 - y^2$, in grlex. Then
$$ S(g_1, g_2) = x^3 - y^4 = g_1 - g_3 , \qquad S(g_1, g_3) = x^3y^2 - y^6 = y^2 g_1 - y^2 g_3 , \qquad S(g_2, g_3) = 0 . $$
In the first two equations no product has a leading monomial above the one of the left side. So they are standard representations, and $\{g_1, g_2, g_3\}$ is a Gröbner basis.

## The algorithm

If some remainder is not $0$, we add it to the list. This is the algorithm of @fig:grob-flow.

::: figure fig:grob-flow {fig=a7-grob-flow width=0.75}
Buchberger's algorithm. A remainder $r \ne 0$ joins the list $G$ and brings new pairs. The algorithm ends when no pair is left.
:::

::: theorem thm:grob-algorithm (Buchberger's algorithm)
Fix a monomial order, and let $f_1, \dots, f_s \in P$. Let $G$ be the list of those $f_i$ that are not $0$. Go through all pairs of elements of $G$, in any order. For each pair compute the remainder $r$ of its S-polynomial on division by $G$. If $r \ne 0$, append $r$ to $G$, so that the pairs of $r$ with the earlier elements must be treated too. This procedure stops, and at the end $G$ is a Gröbner basis of $(f_1, \dots, f_s)$.
:::

::: proof
*It stops.* Let $r \ne 0$ be appended to $G$. No $\mathrm{LM}(g)$ with $g \in G$ divides $\mathrm{LM}(r)$, so $\mathrm{LM}(r)$ is not in the ideal generated by these $\mathrm{LM}(g)$. So this monomial ideal grows strictly with each new element. The ring $P$ is Noetherian (A4, @cor:noeth-polynomials), so ideals in $P$ satisfy the ascending chain condition. Hence only finitely many elements are appended, and there are only finitely many pairs.

*It is correct.* Every S-polynomial and every remainder lies in $I = (f_1, \dots, f_s)$, so $G$ generates $I$ all the time. Let $g, g'$ be a pair in the final list. When it was treated, the division gave $S(g, g') = \sum_i q_i g_i + r$ with elements $g_i$ of the list at that time. If $r = 0$, this is a standard representation. If $r \ne 0$, then $r$ is in the final list and $\mathrm{LM}(r) \le \mathrm{LM}(S(g, g'))$, so it is one too. By @thm:grob-criterion, $G$ is a Gröbner basis of $I$.
:::

::: lean thm:grob-algorithm
:::

**Buchberger's algorithm** in this form treats every pair. Some pairs can be skipped, for example when $\mathrm{LM}(g)$ and $\mathrm{LM}(g')$ have no common variable (@exr:grob-buchberger-thesis).

## Reduced bases

A Gröbner basis is not unique, since any further nonzero element of $I$ may be added. One of them is determined by $I$ and the order.

::: definition def:grob-reduced (Reduced Gröbner basis)
A Gröbner basis $G$ is a **reduced Gröbner basis** when $\mathrm{LC}(g) = 1$ for every $g \in G$, and no term of $g$ is divisible by $\mathrm{LM}(g')$ for any $g' \in G$ with $g' \ne g$.
:::

::: lean def:grob-reduced
:::

::: theorem thm:grob-reduced (Existence and uniqueness of the reduced basis)
Fix a monomial order. Every ideal $I$ of $P$ has exactly one reduced Gröbner basis.
:::

::: proof
Let $M$ be the set of monomials in $\operatorname{in}(I)$ that no other monomial of $\operatorname{in}(I)$ divides. Every monomial of $\operatorname{in}(I)$ has a divisor in $M$, namely a divisor in $\operatorname{in}(I)$ of least degree. So $M$ generates $\operatorname{in}(I)$. Conversely, a set of monomials that generates $\operatorname{in}(I)$ contains $M$, by A4, @lem:noeth-monomial-membership. So $M$ is finite, by Dickson's lemma. Write $M = \{m_1, \dots, m_s\}$.

*Existence.* Let $r_i$ be the remainder of $m_i$ modulo $I$, and let $g_i = m_i - r_i \in I$. No term of $r_i$ lies in $\operatorname{in}(I)$, but $m_i$ does. So $m_i$ occurs in $g_i$ with coefficient $1$, and $g_i \ne 0$. The leading monomial of $g_i$ lies in $\operatorname{in}(I)$, and $m_i$ is the only monomial of $g_i$ there. So $\mathrm{LT}(g_i) = m_i$, and $\{g_1, \dots, g_s\}$ is a Gröbner basis. It is reduced, because no $m_j$ divides a term of $r_i$, and no $m_j$ with $j \ne i$ divides $m_i$.

*Uniqueness.* Let $G$ be a reduced Gröbner basis of $I$. Its leading monomials generate $\operatorname{in}(I)$, so they include $m_1, \dots, m_s$. Every leading monomial of $G$ is a multiple of some $m_i$. By the definition no $\mathrm{LM}(g)$ is divisible by $\mathrm{LM}(g')$ for a different $g' \in G$. So $G$ has exactly $s$ elements, with the leading terms $m_1, \dots, m_s$. Let $g \in G$ have the leading term $m_i$, and write $g = m_i - r$. The terms of $r$ are smaller than $m_i$, so $m_i$ divides none of them. The other $m_j$ divide none of them, because $G$ is reduced. So no term of $r$ lies in $\operatorname{in}(I)$, and $m_i - r = g \in I$. By @prop:grob-unique-remainder, $r = r_i$ and $g = g_i$.
:::

::: lean thm:grob-reduced
:::

So two ideals are equal exactly when their reduced Gröbner bases in one order are equal. In particular $I = P$ exactly when the reduced basis is $\{1\}$.

::: algorithm alg:grob-buchberger (Reduced Gröbner basis)
Input: a list `fs` of polynomials with rational coefficients, with the terms of each in any order. Output of `Buchberger`: the Gröbner basis of @thm:grob-algorithm. Output of `Reduced`: the reduced basis, by the existence proof of @thm:grob-reduced, with the largest leading monomial first. The function `minimal` tests whether $\mathrm{LM}(g_i)$ is one of the $m_j$, and picks one element for each $m_j$.

```go file=examples/A7/groebner/groebner.go region=buchberger
// sorted returns a copy of f with its terms sorted by o.
func (o Order) sorted(f Poly) Poly {
    g := slices.Clone(f)
    slices.SortFunc(g, func(s, t Term) int { return o(t.E, s.E) })
    return g
}

// Buchberger returns a Gröbner basis of the ideal generated by fs. It sorts
// a copy of each generator, so the terms of fs may come in any order.
func (o Order) Buchberger(fs []Poly) []Poly {
    var g []Poly
    for _, f := range fs {
        if len(f) > 0 {
            g = append(g, o.sorted(f))
        }
    }
    for j := 1; j < len(g); j++ {
        for i := 0; i < j; i++ {
            if _, r := o.Divide(o.SPoly(g[i], g[j]), g); len(r) > 0 {
                g = append(g, r)
            }
        }
    }
    return g
}

// Reduced returns the reduced Gröbner basis of the ideal generated by fs.
func (o Order) Reduced(fs []Poly) []Poly {
    g := o.Buchberger(fs)
    var out []Poly
    for i := range g {
        if !minimal(g, i) {
            continue
        }
        m := Poly{{big.NewRat(1, 1), g[i][0].E}}
        _, r := o.Divide(m, g)
        out = append(out, o.sub(m, Term{m[0].C, make([]int, len(m[0].E))}, r))
    }
    slices.SortFunc(out, func(f, h Poly) int { return o(h[0].E, f[0].E) })
    return out
}
```
:::

## A run by hand

Let $I = (y - x^2, z - x^3)$ in $k[x, y, z]$ with lex, $x > y > z$. We write the generators with leading coefficient $1$, as $g_1 = x^2 - y$ and $g_2 = x^3 - z$. The first S-polynomial is
$$ S(g_1, g_2) = x(x^2 - y) - (x^3 - z) = -xy + z . $$
No leading monomial divides $xy$ or $z$, so the remainder is new, and up to sign it is $g_3 = xy - z$. The list of pairs grows from one to three. @fig:grob-buchberger shows the whole run. The new elements are $g_4 = xz - y^2$ and $g_5 = y^3 - z^2$, and all pairs with $g_5$ give the remainder $0$.

::: figure fig:grob-buchberger {fig=a7-grob-buchberger width=0.9}
Buchberger's algorithm for $g_1 = x^2 - y$ and $g_2 = x^3 - z$ in lex. The ten pairs, with S-polynomials and remainders. Accent rows add an element, which is the remainder with its sign chosen so that the leading coefficient is $1$.
:::

The leading monomials are $x^2, x^3, xy, xz, y^3$. Since $x^2$ divides $x^3$, we drop $g_2$. The other elements satisfy @def:grob-reduced, so the reduced Gröbner basis is
$$ x^2 - y, \qquad xy - z, \qquad xz - y^2, \qquad y^3 - z^2 . $$ {#eq:grob-cubic-lex}

::: check chk:grob-buchberger
1. Compute $S(f, g)$ for $f = 2x^2y - z$ and $g = 3xy^2 + 1$ in lex.
2. Check the rows $(2, 4)$ and $(3, 4)$ of @fig:grob-buchberger by hand.
3. Find the reduced Gröbner basis of $(2x + 4y,\ x + y)$ in lex. What does the algorithm do for polynomials of degree $1$?
:::
