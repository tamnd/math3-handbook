---
title: Colourings of numbers
---

A colouring of numbers is a placement into boxes, one box for each colour. Schur's theorem of D1 Chapter 14 says that a colouring of $1, 2, \dots, N$ with $r$ colours has $x$, $y$ and $x + y$ of one colour once $N \ge R_r(3) - 1$ (@thm:schur). Here $R_r(3)$ is the least $n$ such that every colouring of the edges of $K_n$ with $r$ colours has a triangle with three edges of one colour. The proof coloured the edge $\{i, j\}$ of a complete graph by the colour of $\lvert i - j \rvert$. This section runs that proof on a problem from 1978, with the pigeonhole principle doing every step.

## The trick of differences

@fig:php-schur shows the trick on a small case. The numbers 1 to 5 get two colours, and the edges of $K_6$ on the vertices $0, \dots, 5$ get the colours of their differences. The colouring of 1 to 5 has the sum $2 + 3 = 5$ in one colour, and the graph shows it as a triangle.

::: figure fig:php-schur {fig=d11-php-schur}
Left: the numbers 1 to 5 in two colours, with 1 and 4 in orange and 2, 3 and 5 in blue. Right: the complete graph on the vertices 0 to 5, where the edge $\{i, j\}$ has the colour of $\lvert i - j \rvert$, orange edges dashed. The thick triangle $0, 2, 5$ has the blue differences 2, 3 and 5, and $2 + 3 = 5$.
:::

A triangle $i < j < k$ with three edges of one colour gives the numbers $x = j - i$, $y = k - j$ and $z = k - i$ of one colour, and $x + y = z$ always. If $x = y$, the triangle gives $2x = z$. The graph forgets everything except the differences, and the differences of three numbers always form a sum.

## The society of 1978

::: proposition prop:php-society (IMO 1978, Problem 6)
An international society has its members from six different countries. The list of members has 1978 names, numbered $1, 2, \dots, 1978$. Then some member has a number that is the sum of the numbers of two members from his own country, or twice the number of one member from his own country [@imo1978].
:::

Colour each number from 1 to 1978 by the country of its member. We want $x$, $y$ and $x + y$ of one colour, with $x = y$ allowed. Make a complete graph on the 1979 vertices $0, 1, \dots, 1978$, and colour the edge $\{i, j\}$ by the country of the member $\lvert i - j \rvert$. By the trick of differences, a triangle with three edges of one colour solves the problem. So it is enough to find such a triangle among 1979 vertices with edges in 6 colours.

::: proof
We find a sequence of vertex sets, each inside the last, in which the edges avoid more and more colours.

Pick a vertex $v_1$. Its 1978 edges have 6 colours, so at least $\lceil 1978/6 \rceil = 330$ of them have one colour, say colour 1. Let $S_1$ be the 330 far ends of these edges. If an edge inside $S_1$ has colour 1, it makes a triangle of colour 1 with $v_1$, and we are done. So assume that the edges inside $S_1$ avoid colour 1.

Pick a vertex $v_2$ of $S_1$. Its 329 edges inside $S_1$ have 5 colours, so at least $\lceil 329/5 \rceil = 66$ of them have one colour, say colour 2. Let $S_2$ be their 66 far ends. An edge of colour 2 inside $S_2$ makes a triangle with $v_2$, so assume that the edges inside $S_2$ avoid colours 1 and 2.

Go on in the same way. From $S_2$, a vertex has 65 edges in 4 colours, and $\lceil 65/4 \rceil = 17$ of them share colour 3; they give $S_3$ with 17 vertices. From $S_3$, a vertex has 16 edges in 3 colours, and $\lceil 16/3 \rceil = 6$ share colour 4; they give $S_4$ with 6 vertices. From $S_4$, a vertex has 5 edges in 2 colours, and $\lceil 5/2 \rceil = 3$ share colour 5; they give $S_5$ with 3 vertices. The edges inside $S_5$ avoid colours 1 to 5, so all three have colour 6, and $S_5$ is a triangle of one colour. At each stage either a triangle of one colour appears, or we go on, and the last stage gives one.
:::

The proof is the proof of Ramsey's bound
$$ R_r(3) \le r \bigl(R_{r-1}(3) - 1\bigr) + 2 $$
from D1 (@eq:ram-triangle-colors), written out for six colours. From $R_1(3) = 3$ the bound gives the values 6, 17, 66, 327 and 1958 for $r = 2, \dots, 6$. So 1958 vertices are enough, that is, the members $1, \dots, 1957$. The society of 1978 had 21 members to spare.

Read backwards, the chain shows how many vertices each stage needs. The last stage needs 3 vertices. Then the stage before needs a vertex with $2 \cdot 2 + 1 = 5$ edges in 2 colours, so 6 vertices. The stage before that needs $3 \cdot 5 + 1 = 16$ edges in 3 colours, so 17 vertices, and so on. Each stage multiplies by the number of colours, so the count grows like $r!$, and @exr:php-schur-factorial makes this exact.

## How far the colours go

D1 defined $S(r)$, the largest $N$ such that $1, \dots, N$ can be coloured with $r$ colours and no $x$, $y$, $x + y$ of one colour. So $S(r) \le R_r(3) - 2$. For two colours, $S(2) = 4$: the colouring of @fig:php-schur fails at 5, and the colouring $\{1, 4\}$, $\{2, 3\}$ of 1 to 4 works. The known values are $S(3) = 13$, $S(4) = 44$ and $S(5) = 160$ [@heule2018]. The value $S(6)$ is unknown, so the problem of 1978 does not know its own sharp form.

Two ideas of the proof return often. First, a colouring of numbers gives a colouring of edges by differences. Second, a large set in one colour lets us drop that colour and go on with fewer colours, as in the proofs of Ramsey's theorem. In the problems of this kind, count first: the bound $R_6(3) \le 1958$ told us that the proof would work before we wrote it.

::: check chk:php-schur
1. Colour $1, \dots, 8$ with two colours, by the remainder of the number modulo 3 being 1 or not. Find $x$, $y$ and $x + y$ of one colour.
2. In the proof of @prop:php-society, why are the 329 edges at $v_2$ inside $S_1$ in at most 5 colours?
3. For three countries and members $1, \dots, N$, what $N$ does the chain of the proof need?
:::
