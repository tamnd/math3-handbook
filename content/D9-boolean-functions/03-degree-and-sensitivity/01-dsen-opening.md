---
title: Two sets in one cube
---

The cube $Q_3$ has the eight points of $\{-1, 1\}^3$ as its vertices, and an edge joins two points that differ in exactly one coordinate. Take the four points with an even number of coordinates $-1$:

$$ (1, 1, 1), \quad (-1, -1, 1), \quad (-1, 1, -1), \quad (1, -1, -1) . $$

No two of them are neighbours. A step along an edge changes one coordinate, so it changes the number of coordinates $-1$ by one, and its parity changes. So a set of four vertices can have no edge inside it.

Now take five vertices. Add a fifth point to these four. It has an odd number of coordinates $-1$, so all three of its neighbours are in the set. A better choice is the path of @fig:dsen-five:

$$ (-1, 1, 1), \quad (-1, -1, 1), \quad (1, -1, 1), \quad (1, -1, -1), \quad (1, 1, -1) . $$

Here each point has one or two neighbours in the set. Can you do better, with at most one neighbour for each point? No. Cut the cube into the two faces $x_3 = 1$ and $x_3 = -1$. Each face is a square with four vertices, and one of the faces holds at least three of the five points. Three vertices of a square always form a path of two edges, because the missing vertex is opposite to one of them. That middle vertex has two neighbours in the set.

So in dimension 3 the answer is 2. In dimension $n$, the points with an even number of coordinates $-1$ again form a set of $2^{n-1}$ vertices with no edge inside it. Add one more vertex, in the best way you can. How many neighbours in the set must some vertex have? Call the smallest possible value $h(n)$. We have proved $h(3) = 2$.

The question is old. In 1988 F. Chung, Z. Füredi, R. Graham and P. Seymour proved that $h(n)$ is at least $(\frac{1}{2} - o(1)) \log_2 n$. They also built a set of $2^{n-1} + 1$ vertices in which no vertex has more than $\lceil \sqrt{n} \rceil$ neighbours [@chungetal1988]; we take both facts from the account in [@huang2019]. So $h(n)$ lies between a multiple of $\log_2 n$ and $\lceil \sqrt{n} \rceil$, and for about thirty years nobody knew where. In 2019 Huang proved $h(n) \ge \sqrt{n}$ [@huang2019]. Since $h(n)$ is an integer, $h(n) = \lceil \sqrt{n} \rceil$.

Why does a question about sets of vertices belong in a book on Boolean functions? Here is the link, which @sec:dsen-equivalence proves. Let $f$ be a Boolean function on $n$ bits. Call a coordinate $i$ *sensitive* at a point $x$ if the change of $x_i$ changes the value $f(x)$. The sensitivity of $f$ is the largest number of sensitive coordinates at one point. In 1992 C. Gotsman and N. Linial proved that bounds for $h$ are the same as bounds that compare the sensitivity with the degree of $f$ [@gotsmanlinial1992]. The degree, in turn, is close to many other measures of $f$: the number of bits that a program must read, the size of a proof of the value, and more. Before Huang, nobody could bound these measures by a power of the sensitivity.

The chapter goes as follows. @sec:dsen-trees and @sec:dsen-sensitivity define the measures that count bits. @sec:dsen-degree studies the degree, and @sec:dsen-markov proves that the degree controls the block sensitivity, with a classical inequality for polynomials of one variable. @sec:dsen-signs builds Huang's matrix, @sec:dsen-huang proves his theorem, and @sec:dsen-equivalence returns to the functions.

::: check chk:dsen-opening

1. Find a set of five vertices of $Q_3$ in which one vertex has three neighbours in the set.
2. Show that in $Q_2$, a square, every set of three vertices has a vertex with two neighbours in the set. What is $h(2)$?
3. For $n = 16$, what is $\lceil \sqrt{n} \rceil$, and what is $\frac{1}{2} \log_2 n$?
:::
