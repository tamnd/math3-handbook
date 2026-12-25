---
title: Counting monomials on a cone
---

Let $k$ be a field. A form of degree $n$ is a polynomial all of whose terms have degree $n$. In $k[x, y]$ the forms of degree $n$ have the basis $x^n, x^{n - 1}y, \dots, y^n$, so they make a space of dimension $n + 1$. In $r$ variables the dimension is $\binom{n + r - 1}{r - 1}$. A6, @prop:talg-hilbert-series, puts these numbers into one series:
$$ \sum_{n \ge 0} \binom{n + r - 1}{r - 1} t^n = \frac{1}{(1 - t)^r} . $$ {#eq:hsam-free-series}
The number $r$ can be read in two places. The series has a pole of order $r$ at $t = 1$, and the coefficients grow like a polynomial of degree $r - 1$.

## Forms on the cone

Now restrict the forms in $x, y, z$ to the cone $xz = y^2$ of @fig:hsam-opening. Two forms agree there, as elements of the ring $S = k[x, y, z]/(xz - y^2)$, when they differ by a multiple of $xz - y^2$. How many independent forms of degree $n$ are left?

The relation $y^2 = xz$ removes every square of $y$. So each class of degree $n$ is a combination of the monomials
$$ x^a z^b \ (a + b = n), \qquad x^a y z^b \ (a + b = n - 1) , $$ {#eq:hsam-cone-basis}
which are $n + 1$ and $n$ in number. To see that they are independent, send $x \mapsto u^2$, $y \mapsto uv$, $z \mapsto v^2$. This respects the relation, so it defines a ring map $S \to k[u, v]$. The monomials of @eq:hsam-cone-basis go to $u^{2a}v^{2b}$ and $u^{2a + 1}v^{2b + 1}$, which are the $2n + 1$ different monomials of degree $2n$ in $u, v$. So the forms of degree $n$ on the cone have dimension exactly $2n + 1$, for every $n \ge 0$.

The growth is linear, as for the plane, though the cone has more forms than the plane in each degree $n \ge 1$. The degree of the growth sees the dimension $2$ of the surface. The coefficient $2$ sees something else: the equation has degree $2$, and over an algebraically closed field a general line of the space meets the cone in two points.

## The plan

@sec:hsam-graded sets up graded rings, and attaches one to every local ring. @sec:hsam-hilbert proves that the counts are polynomials for large $n$. @sec:hsam-samuel carries the result to a Noetherian local ring $A$ through the lengths of the quotients $A/\mathfrak{m}^n$. @sec:hsam-three and @sec:hsam-dimension compare the degree of growth with the chains of primes. The last two sections study the elements that cut out the closed point, and the leading coefficient.

All rings are commutative with $1$. We write $\ell(M)$ for the length of a module, and $\ell_A(M)$ when the ring $A$ needs a name.

::: check chk:hsam-opening
1. List the monomials of @eq:hsam-cone-basis for $n = 2$, with their images in $k[u, v]$.
2. How many independent forms of degree $n$ are there on the plane $z = 0$ in space, and on the line $y = z = 0$?
3. The union of the two lines $xy = 0$ in the plane has the ring $k[x, y]/(xy)$. Count its forms of degree $n$.
:::
