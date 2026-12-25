---
title: Other uses
---

## Sum-free sets

A set $A$ of positive whole numbers is [[sum-free-set|sum-free]] if there are no $x, y, z \in A$ with $x + y = z$ (@def:sum-free). Here $x = y$ is allowed. So $\{1, 2\}$ is not sum-free. Schur's theorem (@thm:schur) says that we cannot cover $[n]$ with few sum-free sets if $n$ is large. How many sum-free subsets does $[n]$ have?

::: example ex:hcon-sum-free-three (Subsets of $[3]$)
The set $[3]$ has 8 subsets. The sets $\{1, 2\}$ and $\{1, 2, 3\}$ are not sum-free because of $1 + 1 = 2$. The set $\{1, 3\}$ is sum-free, since $1 + 1 = 2$, $1 + 3 = 4$ and $3 + 3 = 6$ are not members. In the same way $\{2, 3\}$ is sum-free, and so are the empty set and the three sets with one member. So there are 6 sum-free subsets.
:::

A set of odd numbers is sum-free, since a sum of two odd numbers is even. There are $\lceil n/2 \rceil$ odd numbers in $[n]$. So there are at least $2^{\lceil n/2 \rceil}$ sum-free subsets. A sum-free set $A \subseteq [n]$ with largest member $z$ contains at most one of $x$ and $z - x$ for each $x < z$, and it does not contain $z/2$. So it has at most $\lceil n/2 \rceil$ members. We need a form of this for sets with a few sums.

::: lemma lem:hcon-many-sums (Many sums)
Let $0 < \varepsilon \le \frac12$ and $n \ge 4/\varepsilon$. Let $A \subseteq [n]$ have at least $\big( \frac12 + \varepsilon \big) n$ members. Then there are at least $\frac18 \varepsilon^2 n^2$ triples of members $x, y, z$ of $A$ with $x < y$ and $x + y = z$.
:::

::: proof
Let $z$ be one of the $\lceil \varepsilon n / 2 \rceil$ largest members of $A$, and let $B$ be the set of the members of $A$ that are smaller than $z$. Then
$$ \lvert B \rvert \ge \lvert A \rvert - \lceil \tfrac{\varepsilon n}{2} \rceil \ge \Big( \frac12 + \frac \varepsilon 2 \Big) n - 1 . $$
The sets $B$ and $\{z - x : x \in B\}$ are subsets of $[z-1]$ and have the same size. So they have at least $2 \lvert B \rvert - (z - 1) \ge (1 + \varepsilon) n - 2 - (n - 1) = \varepsilon n - 1$ common members $x$. For such an $x$ both $x$ and $z - x$ are in $A$. We leave out $x = z/2$, and at least $\varepsilon n - 2 \ge \frac12 \varepsilon n$ values $x$ remain. They form at least $\frac14 \varepsilon n$ pairs $\{x, z - x\}$. There are at least $\frac12 \varepsilon n$ choices of $z$, and this gives the claim.
:::

::: theorem thm:hcon-sum-free (The number of sum-free sets)
The number of sum-free subsets of $[n]$ is $2^{n/2 + o(n)}$ as $n \to \infty$.
:::

::: proof
The odd numbers give the lower bound $2^{n/2}$. For the upper bound let $0 < \varepsilon \le \frac12$ and $c = \frac18 \varepsilon^2$. Let $\mathcal{H}$ be the 3-uniform hypergraph with the vertex set $[n]$ whose edges are the sets $\{x, y, x+y\}$ with $x < y$ and $x + y \le n$. Each sum-free subset of $[n]$ is an independent set of $\mathcal{H}$.

We need the degrees. A number $v$ lies in at most $\frac n2$ edges as the sum and in at most $n$ edges as one of the two terms. So $\Delta_1(\mathcal{H}) \le 2n$. If an edge contains the numbers $u < v$, then its third member is $v - u$ or $u + v$. So $\Delta_2(\mathcal{H}) \le 2$, and $\Delta_3(\mathcal{H}) \le 1$.

We use @cor:hcon-iterate with $k = 3$, $N = n$ and
$$ E = c n^2 , \qquad r = \Big\lfloor \frac{c n}{2} \Big\rfloor , \qquad b = \lceil \sqrt n\, \rceil , $$
for $n \ge 2/c$. Then $\frac Er \ge 2n$. The three conditions in @eq:hcon-iterate-condition hold, because
$$ 2n \le \frac Er , \qquad 2 \le \frac bn \cdot 2n \qquad \text{and} \qquad 1 \le \Big( \frac bn \Big)^2 \cdot 2n . $$
So each sum-free set $I \subseteq [n]$ has a subset $S$ with $I \subseteq f(S)$ such that $f(S)$ contains fewer than $c n^2$ edges. By @lem:hcon-many-sums we have $\lvert f(S) \rvert < \big( \frac12 + \varepsilon \big) n$, since $n \ge \frac 2c = \frac{16}{\varepsilon^2} \ge \frac4\varepsilon$. From $b \le 2 \sqrt n$ and $r \ge \frac{cn}{4}$ we get
$$ \lvert S \rvert \le 2^{12} \cdot 2 \cdot \frac{bn}{r} \le \frac{2^{16}}{c} \sqrt n . $$
By @eq:hcon-number-of-containers the number of sum-free subsets is at most
$$ (n+1)^{2^{16} \sqrt n / c} \cdot 2^{(1/2 + \varepsilon) n} \le 2^{(1/2 + 2 \varepsilon) n} $$
for all large $n$. This holds for each $\varepsilon \in (0, \frac12]$.
:::

For $n = 5$ one question is enough to see two containers (@fig:hcon-sum-free).

::: figure fig:hcon-sum-free {fig=d7-hcon-sum-free width=1}
The 16 sum-free subsets of $[5]$ under two containers. The question is "is 1 a member?" If the answer is "yes", then 2 is excluded, because $1 + 1 = 2$. So the 5 sum-free sets with 1 lie in $\{1, 3, 4, 5\}$. The other 11 lie in $\{2, 3, 4, 5\}$. Both containers have sums, such as $1 + 3 = 4$ and $2 + 3 = 5$.
:::

In fact there are at most $C\, 2^{n/2}$ sum-free subsets of $[n]$, for a constant $C$. P. Cameron and P. Erdős conjectured this, and B. Green [@green2004] and A. Sapozhenko proved it. The proof of Green also begins with a short list of containers, which he found with Fourier analysis.

## More results

We state some other results without proofs. The survey [@baloghmorris2018] has more of them, with references.

*Maximal graphs.* Let $n$ be a multiple of 4. By the graphs in the proof of @prop:hcon-many-maximal there are at least $2^{n^2/8}$ maximal triangle-free graphs on $[n]$. J. Balogh and Š. Petříčková proved with containers that there are at most $2^{n^2/8 + o(n^2)}$ of them. So the simple construction is nearly the best one.

*Lists of colors.* Each vertex of a hypergraph has a list of $q$ allowed colors, and we choose a color from each list such that no edge has only one color. The *list chromatic number* is the smallest $q$ for which this is possible for all lists with $q$ colors. Let $k \ge 2$, and let $\mathcal{H}$ be a $k$-uniform hypergraph with average degree $d$ and $\Delta_2(\mathcal{H}) = 1$. D. Saxton and A. Thomason proved that its list chromatic number is at least
$$ \Big( \frac{1}{(k-1)^2} + o(1) \Big) \log_k d \qquad (d \to \infty) $$
[@saxtonthomason2015]. For ordinary colorings no such bound is true: a bipartite graph with large average degree has chromatic number 2. For this question they developed their form of the method. The union bound goes over the containers of the color classes.

*Points without three on a line.* Take $n$ points in the plane with no four on a line. P. Erdős asked how many of them we can always choose such that no three are on a line. J. Balogh and J. Solymosi found sets of $n$ points for which this number is at most $n^{5/6 + o(1)}$. The vertices of their hypergraph are the points of the grid $[m]^3$, and its edges are the triples of points on a common line. They take a random subset of the grid, delete a few points, and project the rest to the plane.

*Progressions.* Let $r_k(n)$ be the largest size of a subset of $[n]$ without an arithmetic progression with $k$ terms. By a theorem of J. Balogh, H. Liu and M. Sharifzadeh, for each $k \ge 3$ there are a constant $C$ and infinitely many $n$ such that at most $2^{C r_k(n)}$ subsets of $[n]$ have no such progression. The number $2^{r_k(n)}$ is a lower bound for all $n$. The surprise is that the proof needs no good bound for $r_k(n)$.

*Progressions in random sets.* Let $k \ge 3$ and $\delta > 0$. For $p \ge C n^{-1/(k-1)}$ a random subset of $[n]$ with density $p$ has the following property with probability tending to 1: each part of it with at least $\delta p n$ members contains a progression with $k$ terms. This is due to Conlon and Gowers [@conlongowers2016] and to Schacht [@schacht2016]. It is a form of Szemerédi's theorem for sparse random sets. For $k = 3$ @exr:hcon-random-progressions proves it from @cor:rmvl-roth.

::: check chk:hcon-applications
1. Which container in @fig:hcon-sum-free holds the set $\{2, 3\}$? Find all sums of two members of this container that lie in it.
2. Show that $\{\lfloor n/2 \rfloor + 1, \dots, n\}$ is sum-free. How many members does it have?
3. Why does the hypergraph in the proof of @thm:hcon-sum-free leave out the sums $x + x = z$?
:::
