---
title: Examples
---

This section computes the dimension of some spaces met before. A fan of segments shows a space of dimension $1$ with no small clopen neighbourhoods, and the Sorgenfrey plane shows a space with $\operatorname{ind}$ only.

## Rationals, irrationals and their powers

The spaces $\mathbb{Q}$ and $\mathbb{P}$ have $\operatorname{ind} = 0$, by intervals with irrational ends for $\mathbb{Q}$ and with rational ends for $\mathbb{P}$. In the same way, cubes with irrational corners show $\operatorname{ind} \mathbb{Q}^n = 0$, and cubes with rational corners show $\operatorname{ind} \mathbb{P}^n = 0$ (@exr:indd-rational-plane). By @thm:indd-coincidence, $\operatorname{Ind}$ and $\dim$ of these spaces are $0$ too. A countable metric space also has dimension $0$ (@exr:indd-countable).

The space $\mathbb{R}^n$ has $\operatorname{ind} \mathbb{R}^n \le n$ by @ex:indd-cubes. The theorem that $\operatorname{ind} \mathbb{R}^n = n$ needs a new tool, and Section 5.9 looks at it.

## The Cantor fan

Let $v = (\frac12, 1)$ in the plane. The Cantor fan $F$ is the union of the segments from $v$ to the points $(c, 0)$ with $c \in C$ (@fig:indd-fan).

::: figure fig:indd-fan {fig=g27-indd-fan width=0.85}
The Cantor fan. Segments join the vertex $v$ to the points of the Cantor set on the bottom line; the picture shows the segments to the ends of the intervals of level $4$. A small open set around a point $p$ of a segment has a boundary that meets each nearby segment.
:::

::: example ex:indd-fan (The Cantor fan without its vertex)
Define $\varphi \colon C \times [0, 1) \to F \setminus \{ v \}$ by $\varphi(c, t) = ((1 - t) c + t/2, t)$. It is a continuous bijection with the continuous inverse $(x, y) \mapsto ((x - y/2)/(1 - y), y)$. So $F \setminus \{ v \}$ is homeomorphic to $C \times [0, 1)$.

$\operatorname{ind} (C \times [0, 1)) \le 1$. The sets $U \times J$, with $U$ clopen in $C$ and $J$ an open interval of $[0, 1)$, form a base. The closure of $U \times J$ is $U \times \overline{J}$, so its boundary is $U \times (\overline{J} \setminus J)$, which lies in $C \times \{ a, b \}$ for the two ends $a, b$ of $J$. The space $C \times \{ a, b \}$ is the union of two clopen copies of $C$, so it has a base of clopen sets and $\operatorname{ind} \le 0$. By @lem:indd-subspace the boundary has $\operatorname{ind} \le 0$.

No point has small clopen neighbourhoods. Let $W$ be clopen in $F \setminus \{ v \}$ and $p = \varphi(c, t) \in W$. The arc $\varphi(\{ c \} \times [0, 1))$ is connected, and it meets $W$ in a nonempty clopen set of the arc, so it lies in $W$. Its closure contains $(c, 0)$ and $v$, at distance more than $1$. So $W$ has diameter more than $1$, and $p$ has no clopen neighbourhood inside the ball $B(p, \frac12)$. So $\operatorname{ind} (F \setminus \{ v \}) = 1$, and by @thm:indd-coincidence also $\dim (F \setminus \{ v \}) = 1$.

At each point the space is a product of a zero-dimensional space and an interval. Compare Erdős space (@prop:indd-erdos): it also has $\operatorname{ind} = 1$ and no small clopen neighbourhoods at any point, but it contains no arc, since it is totally disconnected. The whole fan $F$ has dimension $1$ too (@exr:indd-fan-vertex).
:::

## The Sorgenfrey line and plane

The Sorgenfrey line $\mathbb{R}_{\ell}$ has the half-open intervals $[a, b)$ as a base (@ex:tsp-sorgenfrey). Each of them is clopen: its complement $(-\infty, a) \cup [b, \infty)$ is a union of half-open intervals. So $\mathbb{R}_{\ell}$ has a base of clopen sets, it is regular, and $\operatorname{ind} \mathbb{R}_{\ell} = 0$. It is a Lindelöf space (@prop:sax-sorgenfrey). So by @prop:indd-zero, parts 3 and 2, it is normal and $\operatorname{Ind} \mathbb{R}_{\ell} = \dim \mathbb{R}_{\ell} = 0$. It is not metrizable: it is separable and not second countable (@prop:sax-sorgenfrey), and a separable metric space is second countable (@thm:sax-second-countable).

::: example ex:indd-sorgenfrey-plane (The Sorgenfrey plane)
The Sorgenfrey plane $\mathbb{R}_{\ell}^2$ has the base of the rectangles $[a, b) \times [c, d)$. Each of them is clopen, since its complement is the union of the open sets $((-\infty, a) \cup [b, \infty)) \times \mathbb{R}$ and $\mathbb{R} \times ((-\infty, c) \cup [d, \infty))$. So $\operatorname{ind} \mathbb{R}_{\ell}^2 = 0$. The space is regular, and it is not normal (@prop:sax-sorgenfrey-plane). Sorgenfrey showed that $\mathbb{R}_{\ell} \times \mathbb{R}_{\ell}$ is not normal [@sorgenfrey1947]. So in this book $\operatorname{Ind} \mathbb{R}_{\ell}^2$ and $\dim \mathbb{R}_{\ell}^2$ are not defined. So the product of two normal spaces with $\operatorname{Ind} = 0$ need not even be normal.
:::

::: check chk:indd-examples
1. Show that $\varphi(c, t)$ lies on the segment from $(c, 0)$ to $v$.
2. Why does the boundary of $U \times J$ in $C \times [0, 1)$ have at most two "layers"?
3. Why is $[0, 1)$ closed in $\mathbb{R}_{\ell}$?
:::
