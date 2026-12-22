---
title: The points of a ring
---

Start with the ring $\mathbb{C}[x]$. Every ideal of $\mathbb{C}[x]$ is principal (A4, @cor:ufd-polynomial-field), and an irreducible polynomial over $\mathbb{C}$ has degree $1$. So the prime ideals of $\mathbb{C}[x]$ (A4, @def:rquo-prime-ideal) are the ideal $(0)$ and the ideals $(x - a)$ for $a \in \mathbb{C}$. The ideal $(x - a)$ is the kernel of the evaluation $f \mapsto f(a)$, so it is maximal, and the image of $f$ in $\mathbb{C}[x]/(x - a) \cong \mathbb{C}$ is the number $f(a)$. So the point $a$ is the ideal $(x - a)$, and the value of $f$ at it is the class of $f$ modulo the ideal.

The ring $\mathbb{Z}$ behaves in the same way. Its prime ideals are $(0)$ and $(p)$ for the prime numbers $p$, and $\mathbb{Z}/(p) = \mathbb{F}_p$. The value of an integer $n$ at $(p)$ is $n \bmod p$. So $n$ vanishes at $(p)$ exactly when $p$ divides $n$, and $12$ vanishes at $(2)$ and $(3)$ and nowhere else. At the point $(0)$ the value of $n$ is $n$ itself, in $\mathbb{Z} \subseteq \mathbb{Q}$, and only $0$ vanishes there. The values of one integer live in different fields, the $\mathbb{F}_p$ and $\mathbb{Q}$.

Why keep the point $(0)$, which is not maximal? A ring map $\varphi : A \to B$ pulls a prime ideal of $B$ back to a prime ideal of $A$ (A4, @exr:rquo-preimage-prime), but it need not pull a maximal ideal back to a maximal ideal. The inclusion $\mathbb{Z} \to \mathbb{Q}$ pulls the maximal ideal $(0)$ of $\mathbb{Q}$ back to $(0)$. So we take all prime ideals as points. Then every ring map gives a map of points in the other direction.

::: definition def:prsp-spectrum (Prime spectrum)
Let $A$ be a commutative ring. The **prime spectrum** of $A$ is the set $\operatorname{Spec} A$ of the prime ideals of $A$. We call its elements the points of $\operatorname{Spec} A$, and we write them as $\mathfrak{p}$, $\mathfrak{q}$, or $\mathfrak{m}$ for a maximal ideal. The value of $f \in A$ at $\mathfrak{p}$ is the image $f(\mathfrak{p})$ of $f$ in the domain $A/\mathfrak{p}$, read inside the field of fractions of $A/\mathfrak{p}$. The element $f$ vanishes at $\mathfrak{p}$ when $f(\mathfrak{p}) = 0$, that is, when $f \in \mathfrak{p}$.
:::

::: lean def:prsp-spectrum
:::

The field of fractions of $A/\mathfrak{p}$ is the residue field at $\mathfrak{p}$. At a maximal ideal $\mathfrak{m}$ it is the field $A/\mathfrak{m}$ itself (A4, @thm:rquo-prime-maximal). In this chapter all rings are commutative with $1$. The zero ring has no prime ideals, so its spectrum is empty. Every other ring has a maximal ideal (A4, @prop:rquo-maximal-exists), so its spectrum is not empty.

@fig:prsp-spec-z draws $\operatorname{Spec}\mathbb{Z}$ as a line of dots, one for each prime number, with one more point $(0)$ spread out over the line. @fig:prsp-spec-cx draws $\operatorname{Spec}\mathbb{C}[x]$ as the complex line with the extra point $(0)$. Section 1.4 shows why $(0)$ stands apart: the closure of the point $(0)$ is the whole spectrum, so we call it the generic point. For now, notice that $f$ vanishes at $(0)$ only when $f = 0$.

::: figure fig:prsp-spec-z {fig=a7-prsp-spec-z width=0.9}
$\operatorname{Spec}\mathbb{Z}$: a closed point $(p)$ for each prime number, and the generic point $(0)$, drawn as a cloud over the whole line. The integer $12$ vanishes at the two marked points $(2)$ and $(3)$.
:::

::: figure fig:prsp-spec-cx {fig=a7-prsp-spec-cx width=0.8}
$\operatorname{Spec}\mathbb{C}[x]$: a closed point $(x - a)$ for each $a \in \mathbb{C}$, drawn as the plane of complex numbers, and the generic point $(0)$. The polynomial $x^2 + 1$ vanishes at the two marked points $(x - i)$ and $(x + i)$.
:::

An element is not always fixed by its values. This is the first difference from functions.

::: example ex:prsp-dual-numbers (A ring with one point)
Let $k$ be a field and $A = k[x]/(x^2)$. Write $\varepsilon$ for the class of $x$. A prime ideal $\mathfrak{p}$ contains $\varepsilon^2 = 0$, so it contains $\varepsilon$. The ideal $(\varepsilon)$ is maximal, since $A/(\varepsilon) \cong k$. So $\operatorname{Spec} A$ is the single point $(\varepsilon)$, and the value of $a + b\varepsilon$ there is $a \in k$. The element $\varepsilon$ has the value $0$ at every point, but $\varepsilon \neq 0$. Section 1.2 shows that the elements with all values $0$ are exactly the nilpotent elements.
:::

## The points of $\mathbb{Z}[x]$

Now take $A = \mathbb{Z}[x]$. Here are some prime ideals; @exr:prsp-dim-zx proves that the list is complete.

- The ideal $(0)$, since $\mathbb{Z}[x]$ is a domain.
- The ideal $(p)$ for each prime number $p$, since $\mathbb{Z}[x]/(p) \cong \mathbb{F}_p[x]$ is a domain.
- The ideal $(f)$ for each irreducible $f \in \mathbb{Z}[x]$ of positive degree, as $(x)$ or $(x^2 + 1)$. Since $\mathbb{Z}[x]$ is a unique factorization domain, an irreducible element generates a prime ideal.
- The ideal $(p, f)$, for a prime number $p$ and a monic $f \in \mathbb{Z}[x]$ whose reduction $\bar{f}$ modulo $p$ is irreducible. Here $\mathbb{Z}[x]/(p, f) \cong \mathbb{F}_p[x]/(\bar{f})$ is a field with $p^{\deg f}$ elements, so $(p, f)$ is maximal.

The primes that contain a prime number $p$ are, by the correspondence theorem (A4, @thm:rquo-correspondence), the preimages of the primes of $\mathbb{Z}[x]/(p) \cong \mathbb{F}_p[x]$. These are $(p)$ and the ideals $(p, f)$. Mumford draws them as a vertical line over the point $(p)$ of $\operatorname{Spec}\mathbb{Z}$, the fibre over $p$, as in @fig:prsp-opening. On this line $(p)$ is the generic point and the ideals $(p, f)$ are the closed points.

A polynomial $g \in \mathbb{Z}[x]$ of positive degree gives a curve, the set of the primes that contain $g$. If $p$ does not divide every coefficient of $g$, the curve meets the fibre over $p$ in the points $(p, f)$ with $\bar{f}$ an irreducible factor of $\bar{g}$. Take $g = x^2 + 1$.

- Modulo $2$, $x^2 + 1 = (x + 1)^2$, so the curve meets the fibre over $2$ in the one point $(2, x + 1)$, and the square makes it tangent to the fibre there.
- Modulo $3$, $x^2 + 1$ has no root, so it is irreducible, and the curve meets the fibre in the one point $(3, x^2 + 1)$, with residue field $\mathbb{F}_9$.
- Modulo $5$, $x^2 + 1 = (x - 2)(x - 3)$, and the curve meets the fibre in the two points $(5, x - 2)$ and $(5, x - 3)$.
- Modulo $7$, $x^2 + 1$ has no root, and the curve meets the fibre in the one point $(7, x^2 + 1)$.

These are the three ways in which a prime behaves in the Gaussian integers, since $\mathbb{Z}[x]/(x^2 + 1) \cong \mathbb{Z}[i]$. The prime $2$ ramifies, $3$ and $7$ stay prime, and $5 = (2 + i)(2 - i)$ splits. Chapter 10 returns to this.

For small $p$ a search over the monic polynomials factors $\bar{g}$ and finds these points.

::: algorithm alg:prsp-fibre-zx (The points of a curve in a fibre of $\operatorname{Spec}\mathbb{Z}[x]$)
Input: a polynomial $g \in \mathbb{Z}[x]$ and a prime number $p$. Output: the closed points $(p, f)$ that contain $g$, each with the multiplicity of $\bar{f}$ in $\bar{g}$, or the answer that $p$ divides every coefficient of $g$.

1. Reduce the coefficients of $g$ modulo $p$ to get $h$. If $h = 0$, report that every point of the fibre contains $g$, and stop.
2. Multiply $h$ by the inverse of its leading coefficient, so that $h$ is monic.
3. For $d = 1, 2, \dots$ while $2d \le \deg h$, and for each monic $f$ of degree $d$ over $\mathbb{F}_p$: divide $h$ by $f$ as often as the remainder is $0$, and record $f$ with that number if it is positive.
4. If $\deg h > 0$ at the end, record $h$ with multiplicity $1$.
:::

Each recorded $f$ is irreducible, since all factors of smaller degree have left $h$ when the search reaches $f$. In the same way the $h$ of step 4 has no factor of degree at most $\frac12\deg h$, so it is irreducible. The search tries at most $p + p^2 + \dots + p^{n/2}$ divisors for $\deg g = n$.

```go file=examples/A7/spec/spec.go region=fibre-zx
h := reduce(f, p)
if h.Deg() < 0 {
    return nil, false // f is 0 modulo p
}
c := inverse(h[h.Deg()], p)
for i := range h {
    h[i] = h[i] * c % p // make h monic; a unit does not change the ideal (p, f)
}
var out []Factor
for d := 1; 2*d <= h.Deg(); d++ {
    for k := 0; k < pow(p, d); k++ {
        g := monic(d, k, p) // every monic g of degree d, in turn
        m := 0
        for {
            q, r := divmod(h, g, p)
            if r.Deg() >= 0 {
                break
            }
            h, m = q, m+1
        }
        if m > 0 { // g has no factor of smaller degree left in h, so g is irreducible
            out = append(out, Factor{G: g, Mult: m})
        }
    }
}
if h.Deg() > 0 { // what is left has no factor of degree at most half its own, so it is irreducible
    out = append(out, Factor{G: h, Mult: 1})
}
return out, true
```

The tests in `examples/A7/spec/spec_test.go` run this for $x^2 + 1$ and $p = 2, 3, 5, 7, 13$. It writes coefficients in $\{0, \dots, p - 1\}$, so it prints $x + 3$ for $x - 2$ modulo $5$.

::: check chk:prsp-opening
1. At which points of $\operatorname{Spec}\mathbb{Z}$ does $60$ vanish? What is its value at $(7)$?
2. List the points of $\operatorname{Spec}\mathbb{Z}[x]$ in the fibre over $13$ that lie on the curve of $x^2 + 1$.
3. Is $(x^2 + 1)$ a point of $\operatorname{Spec}\mathbb{R}[x]$? Is it a point of $\operatorname{Spec}\mathbb{C}[x]$?
:::
