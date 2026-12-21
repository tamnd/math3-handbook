---
title: The rings of this book
---

The rings of this page run through the book. Each chapter meets them before it states a theorem, and each theorem is checked on them. This page gives each ring with a picture of its spectrum, its dimension and the chapters that use it. When a ring has few units, nilpotents or idempotents, the page lists them. @fig:a7-spectra draws the spectra of the rings of numbers, and @fig:a7-curves draws the real points of the rings of curves and surfaces. The Go package `examples/A7/rings` checks the numbers of this page: the units, nilpotents and idempotents of $\mathbb{Z}/n$, the fibres of the quadratic rings, the Hilbert functions, the lengths and the $p$-adic roots.

::: figure fig:a7-spectra {fig=a7-front-spectra width=0.95}
The spectra of the rings of numbers. Each dot is a maximal ideal, and the label $(0)$ marks the generic point of a domain. Top row: $\operatorname{Spec} \mathbb{Z}$, then $\operatorname{Spec} \mathbb{Z}/12$ with its two points, and the map $\operatorname{Spec} \mathbb{Z}[i] \to \operatorname{Spec} \mathbb{Z}$ with its fibres over 2, 3 and 5. A ring around a dot marks a point that counts twice: the local ring of $\mathbb{Z}/12$ at $(2)$ is $\mathbb{Z}/4$, and $(2) = (1 + i)^2$ in $\mathbb{Z}[i]$. Bottom row: $\operatorname{Spec} \mathbb{Z}[x]$ as Mumford drew it, with the fibres over 2, 3, 5 and 7, the generic fibre over $(0)$ dashed, and the line $V(x)$. Last come the spectra of $\mathbb{Z}_{(p)}$, $\mathbb{Z}_p$ and $k[[x]]$, each with one closed point and one generic point.
:::

::: figure fig:a7-curves {fig=a7-front-curves width=0.95}
The real points of six rings of curves and surfaces. (a) The node $y^2 = x^3 + x^2$, which crosses itself at the origin. (b) The cusp $y^2 = x^3$. (c) The two axes $xy = 0$. (d) The ideal $(x^2, xy)$: its zeros are the $y$-axis, and the ring marks the embedded point at the origin. (e) The cone $xz = y^2$, a double cone with its vertex at the origin. (f) The twisted cubic $(t, t^2, t^3)$ in space, with its shadow, the parabola $y = x^2$, dashed in the plane $z = 0$.
:::

## The integers $\mathbb{Z}$

The primes of $\mathbb{Z}$ are $(0)$ and the ideals $(p)$ with $p$ a prime number. The ideals $(p)$ are the closed points, and $(0)$ is the generic point: its closure is the whole spectrum. The longest chains of primes are $(0) \subset (p)$, so $\dim \mathbb{Z} = 1$. The units are $\pm 1$, the only nilpotent is 0, and the only idempotents are 0 and 1. Every chapter uses $\mathbb{Z}$.

## The rings $\mathbb{Z}/n$ and $\mathbb{Z}/12$

The primes of $\mathbb{Z}/n$ are the ideals $(p)$ with $p$ a prime that divides $n$, and each of them is maximal, so $\dim \mathbb{Z}/n = 0$. If $n$ has $r$ distinct prime factors, then $\mathbb{Z}/n$ has $2^r$ idempotents. The nilpotents are the multiples of the product of these primes, so there are $n/\operatorname{rad}(n)$ of them. Here $\operatorname{rad}(n)$ is the product of the distinct primes that divide $n$.

$\mathbb{Z}/12$ is the first ring with nilpotents and idempotents other than 0 and 1. Its six ideals are $(d)$ for $d = 1, 2, 3, 4, 6, 12$, and its two primes are $(2)$ and $(3)$. The units are 1, 5, 7 and 11, the nilpotents are 0 and 6, and the idempotents are 0, 1, 4 and 9. The idempotent 9 is 1 modulo 4 and 0 modulo 3, and it splits $\mathbb{Z}/12 \cong \mathbb{Z}/4 \times \mathbb{Z}/3$. The point $(2)$ counts twice, since its local ring $\mathbb{Z}/4$ has the nilpotent 2. Chapters 1 to 4 use these rings, and Chapter 3 splits every Artinian ring in the same way.

## The polynomial ring $\mathbb{Z}[x]$

$\mathbb{Z}[x]$ has dimension 2, with the chain $(0) \subset (p) \subset (p, x)$. Its primes are of three kinds. The first is $(0)$. The second is a principal ideal $(p)$ with $p$ prime, or $(f)$ with $f$ irreducible of positive degree. The third is a maximal ideal $(p, f)$, where $f$ is monic and irreducible modulo $p$. The primes that contain $p$ form the fibre over $p$, a copy of $\operatorname{Spec} \mathbb{F}_p[x]$. The primes that meet $\mathbb{Z}$ only in 0 form the generic fibre, a copy of $\operatorname{Spec} \mathbb{Q}[x]$. The units are $\pm 1$. Chapters 1, 6 and 7 use $\mathbb{Z}[x]$.

## The plane $k[x, y]$, the node, the cusp and the two axes

Let $k$ be an algebraically closed field of characteristic 0. $k[x, y]$ has dimension 2, and its units are the nonzero constants. Its maximal ideals are the ideals $(x - a, y - b)$, one for each point of the plane. Its other primes are $(0)$ and the ideals $(f)$ with $f$ irreducible.

The node is $A = k[x, y]/(y^2 - x^3 - x^2)$. It is a domain of dimension 1. At the origin the lowest terms of the equation are $y^2 - x^2 = (y - x)(y + x)$, so the curve has two tangent lines there. The cusp is $A = k[x, y]/(y^2 - x^3)$, a domain of dimension 1. The map $x \mapsto t^2$, $y \mapsto t^3$ makes it the ring $k[t^2, t^3]$, and its integral closure is $k[t]$. For the node and for the cusp, with $\mathfrak{m} = (x, y)$, the length of $A/\mathfrak{m}^n$ is $2n - 1$. Chapter 9 reads from this that the multiplicity at the origin is 2. The two axes are $A = k[x, y]/(xy)$, a ring of dimension 1 that is not a domain. Its minimal primes are $(x)$ and $(y)$, and its two components meet at the origin. The length of $A/\mathfrak{m}^n$ is again $2n - 1$.

The node is used in Chapters 9, 11 and 13, and the cusp in Chapters 5, 6, 9, 11 and 13. The two axes are used in Chapters 1, 2, 4, 9 and 12.

## The cone $xz = y^2$

The cone is $A = k[x, y, z]/(xz - y^2)$, a domain of dimension 2. The map $x \mapsto s^2$, $y \mapsto st$, $z \mapsto t^2$ makes it the ring $k[s^2, st, t^2]$. The forms of degree $n$ in $A$ have the basis $s^{2n}, s^{2n - 1}t, \dots, t^{2n}$, so the Hilbert function is $2n + 1$. The prime $(x, y)$ is the ideal of a line on the cone. It has height 1, and it is not principal. At the vertex $\mathfrak{m}/\mathfrak{m}^2$ has dimension 3, more than the dimension 2 of the cone, so the vertex is singular. The gradient $(z, -2y, x)$ of $xz - y^2$ vanishes only at the vertex, so every other point is smooth. Chapters 4, 9 and 11 use the cone.

## The twisted cubic

The twisted cubic is the curve $(t, t^2, t^3)$ in space. Its ideal in $k[x, y, z]$ is $(y - x^2, z - x^3)$, and its ring is $k[t]$, of dimension 1. Its closure in projective space is the set of points $(w : x : y : z) = (s^3 : s^2t : st^2 : t^3)$, and the curve in space is the part where $w = 1$. The homogeneous ideal of this closure in $k[w, x, y, z]$ is generated by the $2 \times 2$ minors of
$$\begin{pmatrix} w & x & y \\ x & y & z \end{pmatrix},$$
namely $wy - x^2$, $wz - xy$ and $xz - y^2$. The quotient ring is $k[s^3, s^2t, st^2, t^3]$, and its forms of degree $n$ are the forms of degree $3n$ in $s$ and $t$. So its Hilbert function is $3n + 1$. The homogeneous ideal has height 2, and Chapter 7 shows that no two of its elements generate it. Chapters 7, 9, 11 and 13 use the twisted cubic.

## The ring $k[x, y]/(x^2, xy)$

Let $A = k[x, y]/(x^2, xy)$. Its nilradical is $(x)$, and here $(x)$ is the line $kx$, since $x^2 = xy = 0$. So $\operatorname{Spec} A$ is the $y$-axis, and $\dim A = 1$. The ideal has the primary decomposition $(x^2, xy) = (x) \cap (x^2, y)$. The prime $(x)$ is minimal and $(x, y)$ is embedded, so the origin is an embedded point on the $y$-axis. The units are $c + \lambda x$ with $c \neq 0$, the nilpotents are $\lambda x$, and the idempotents are 0 and 1. The Hilbert function is $1, 2, 1, 1, 1, \dots$: in degree 1 the forms $x$ and $y$, and in each higher degree only $y^n$. Chapters 1, 2, 3, 4 and 9 use this ring.

## The Gaussian integers $\mathbb{Z}[i]$

$\mathbb{Z}[i]$ is a principal ideal domain of dimension 1, and its units are $\pm 1$ and $\pm i$. The fibre of $\operatorname{Spec} \mathbb{Z}[i] \to \operatorname{Spec} \mathbb{Z}$ over $p$ comes from the roots of $x^2 + 1$ modulo $p$. Over 2 there is one point $(1 + i)$, and $(2) = (1 + i)^2$. Over a prime $p \equiv 3 \pmod 4$ there is one point $(p)$. Over a prime $p \equiv 1 \pmod 4$ there are two points, as $(2 + i)$ and $(2 - i)$ over 5. Chapters 2, 5 and 10 use $\mathbb{Z}[i]$.

## The ring $\mathbb{Z}[\sqrt{-5}]$

$\mathbb{Z}[\sqrt{-5}]$ is a Dedekind domain of dimension 1, and its units are $\pm 1$. The norm $a^2 + 5b^2$ takes no value 2 or 3, so $2$, $3$ and $1 \pm \sqrt{-5}$ are irreducible, and $6 = 2 \cdot 3 = (1 + \sqrt{-5})(1 - \sqrt{-5})$ has two factorizations. The ideals factor in one way: $(2) = (2, 1 + \sqrt{-5})^2$ and $(3) = (3, 1 + \sqrt{-5})(3, 1 - \sqrt{-5})$. Over 5 there is one point $(\sqrt{-5})$, and over 7 two points. The ideal $(2, 1 + \sqrt{-5})$ is not principal, and the class group is $\mathbb{Z}/2$. Chapters 2, 5 and 10 use this ring.

## The ring $\mathbb{Z}[(1 + \sqrt{-3})/2]$

Let $\omega = (1 + \sqrt{-3})/2$, a root of $x^2 - x + 1$. The ring $\mathbb{Z}[\omega]$ is the integral closure of $\mathbb{Z}$ in $\mathbb{Q}(\sqrt{-3})$, and it is larger than $\mathbb{Z}[\sqrt{-3}]$. It is a principal ideal domain of dimension 1. Its units are the six powers of $\omega$, the sixth roots of unity. The prime 2 stays prime, $(3) = (\sqrt{-3})^2$, and $7 = (2 + \omega)(3 - \omega)$ splits into two points. Chapter 5 opens with this ring.

## The local rings $\mathbb{Z}_{(p)}$, $\mathbb{Z}_p$ and $k[[x]]$

$\mathbb{Z}_{(p)}$ is the ring of fractions $a/b$ with $p \nmid b$. It is a discrete valuation ring of dimension 1, with two primes, $(0)$ and $(p)$. Its units are the fractions $a/b$ with $p \nmid a$ and $p \nmid b$. Chapters 2, 10 and 11 use it.

The ring $\mathbb{Z}_p$ of $p$-adic integers is the completion of $\mathbb{Z}_{(p)}$. It is again a discrete valuation ring with the two primes $(0)$ and $(p)$, and its units are the $p$-adic integers not divisible by $p$. Modulo $5$, $5^2$, $5^3$, $5^4$, $5^5$ and $5^6$, the equation $x^2 = -1$ has the solutions 2, 7, 57, 182, 2057 and 14557, and each of them lifts the one before. Hensel's method of Section 8.8 continues the chain, so $-1$ is a square in $\mathbb{Z}_5$. Chapter 8 uses $\mathbb{Z}_p$.

The ring $k[[x]]$ of power series over a field is a discrete valuation ring with the two primes $(0)$ and $(x)$. A series is a unit exactly when its constant term is not 0. For example, $1/(1 - x - x^2) = 1 + x + 2x^2 + 3x^3 + 5x^4 + 8x^5 + \cdots$ has the Fibonacci numbers as coefficients. Chapters 8, 10 and 11 use $k[[x]]$.
