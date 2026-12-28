---
title: Functions with one pole
---

## A curve and its functions

Let $k$ be a field whose characteristic is not $2$ and not $5$. The affine curve $U$ with the equation $y^2 = x^5 + 1$ is smooth: a point where $2y$ and $5x^4$ are both $0$ has $x = y = 0$, and it does not lie on $U$. For large $x$ we use the coordinates $u = 1/x$ and $w = y/x^3$. The equation becomes
$$ w^2 = u + u^6 . $$ {#eq:rrcv-second-chart}
This affine curve $V$ is smooth too. For if $2w = 0$ and $1 + 6u^5 = 0$, then $u^5 = -1$ by the equation, since $u \neq 0$, and this gives $-5 = 0$. We glue $U$ and $V$ along the set where $x$ is not $0$, and we call the result $C$. Exactly one point of $C$ is not in $U$. It is the point $P$ with $u = w = 0$.

The function $x$ gives a morphism $C \to \mathbb{P}^1_k$. The functions on $U$ have the basis $1, y$ over $k[x]$, and the functions on $V$ have the basis $1, w$ over $k[u]$. So the morphism is finite, and $C$ is projective (@prop:sfin-ample-finite, @thm:lbd-ample).

*Orders at $P$.* The function $1 + u^5$ is not $0$ at $P$, and $u(1 + u^5) = w^2$. So $w$ generates the maximal ideal of the local ring $\mathcal{O}_{C, P}$, and $u$ has a zero of order $2$ at $P$. Hence $x = u^{-1}$ has a pole of order $2$, and $y = wu^{-3}$ has a pole of order $6 - 1 = 5$.

Let $L(nP) = H^0(C, \mathcal{O}_C(nP))$. These are the functions that are regular on $U$ and have at $P$ a pole of order at most $n$. Each function on $U$ is a unique combination of the functions $x^i$ and $x^iy$ with $i \geq 0$. Their pole orders are $2i$ and $5 + 2i$, and these numbers are all different. So the pole order of a combination is the largest pole order that occurs in it. We can now read off the dimensions (@fig:rrcv-gaps).

| $n$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| new function | $1$ | none | $x$ | none | $x^2$ | $y$ | $x^3$ |
| $\dim L(nP)$ | 1 | 1 | 2 | 2 | 3 | 4 | 5 |
| $n - 1$ | $-1$ | 0 | 1 | 2 | 3 | 4 | 5 |

No function has a pole of order $1$ or of order $3$ at $P$ and no other pole. These two numbers are the *gaps* at $P$. From $n = 3$ on the dimension is $n - 1$, and for smaller $n$ it is larger. What is the difference?

## What is missing

The sets $U$ and $V$ are affine, and so is $U \cap V$. By @thm:cech-compare the group $H^1(C, \mathcal{O}_C(nP))$ consists of the functions on $U \cap V$ modulo the sections over $U$ and over $V$. The functions on $U \cap V$ have the basis $x^i, x^iy$ with $i \in \mathbb{Z}$. The sections over $U$ are the combinations of those with $i \geq 0$. The sections of $\mathcal{O}_C(nP)$ over $V$ are the combinations of those with a pole of order at most $n$ at $P$. For $n \geq 0$ each $x^i$ belongs to one of the two sets. The $x^iy$ that belong to none have $i < 0$ and $5 + 2i > n$. So they are among
$$ \frac{y}{x} \quad \text{with the pole order } 3 , \qquad \frac{y}{x^2} \quad \text{with the pole order } 1 . $$ {#eq:rrcv-missing}
The missing pole orders are the gaps. For $n \geq 0$ the dimension $h^1(\mathcal{O}_C(nP))$ is the number of gaps that are larger than $n$, which is $2, 1, 1, 0, 0, \dots$ for $n = 0, 1, 2, 3, 4, \dots$. In particular $h^1(\mathcal{O}_C) = 2$. Compare with the table: in each column
$$ h^0(\mathcal{O}_C(nP)) - h^1(\mathcal{O}_C(nP)) = n + 1 - 2 . $$ {#eq:rrcv-opening-euler}
Each of the two numbers jumps in an irregular way, and their difference does not.

*The same numbers from forms.* On $U$ we have $2y\,dy = 5x^4\,dx$. So the form $\eta = dx/y$ has no pole on $U$ and no zero there. At $P$ the function $x$ is a unit times $w^{-2}$, and $2 \neq 0$ in $k$. So $dx$ has a pole of order $3$ at $P$, and $\eta$ has a zero of order $5 - 3 = 2$. A form that is regular on all of $C$ is $a\eta$, where $a$ is regular on $U$ and has a pole of order at most $2$ at $P$. So these forms have the basis
$$ \frac{dx}{y} , \qquad \frac{x\,dx}{y} , $$ {#eq:rrcv-opening-forms}
with zeros of the orders $2$ and $0$ at $P$. The regular forms with a zero of order at least $n$ at $P$ have the dimension $2, 1, 1, 0$ for $n = 0, 1, 2, 3$. This is $h^1(\mathcal{O}_C(nP))$ again, as duality says (@thm:sdua-residues).

## A singular point

Now take the curve $y^2 = x^5$ with the same second chart, whose equation is $w^2 = u$. The functions on the affine part are again the combinations of the $x^i$ and the $x^iy$ with $i \geq 0$, and at the point $P$ at infinity they have the same pole orders. So the whole table is the same, and $h^1(\mathcal{O}) = 2$.

But this curve is a line in disguise. Put $t = y/x^2$. Then $x = t^2$ and $y = t^5$, and the curve is the image of $\mathbb{P}^1$. On $\mathbb{P}^1$ there are no gaps, because $t^n$ has a pole of order $n$. The singular point at the origin costs two functions: $t$ and $t^3$ are regular on the line, and they are not in $k[t^2, t^5]$.

These observations lead to the questions of this chapter.

- What is the number that replaces $n$ for an arbitrary line bundle on an arbitrary curve (Section 6.2)?
- Why does the difference $h^0 - h^1$ depend only on this number, and what is $h^1$ (Section 6.3)?
- When do the sections of a line bundle give an embedding (Section 6.4)?
- How much does a singular point cost, and what do forms look like there (Section 6.5)?
- How do forms change under a map between curves, also when the characteristic divides the number of sheets (Section 6.6)?
- How large can $h^0$ be when $h^1$ is not $0$, and which curves are extreme (Section 6.7)?
- What remains true for bundles of higher rank (Section 6.8)?

::: check chk:rrcv-opening

1. Give a basis of $L(8P)$ on the curve $y^2 = x^5 + 1$.
2. Let $y^2 = x^7 + 1$, in a characteristic other than $2$ and $7$. What are the gaps at the point at infinity?
3. Where does the argument for $y^2 = x^5 + 1$ fail in characteristic $5$?
:::
