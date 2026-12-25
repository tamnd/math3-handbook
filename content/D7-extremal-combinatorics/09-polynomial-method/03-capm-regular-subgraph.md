---
title: Regular subgraphs
---

## Zeros of systems of low degree

A homogeneous system of linear equations with more variables than equations has a nonzero solution. The next theorem says that this is also true modulo a prime for equations of higher degree, if each equation is counted with its degree. We set $\deg 0 = 0$ here.

::: theorem thm:capm-chevalley (Chevalley)
Let $p$ be a prime, and let $f_1, \dots, f_k \in \mathbb{F}_p[x_1, \dots, x_m]$ be polynomials with $f_i(0) = 0$ for all $i$ and
$$ \deg f_1 + \dots + \deg f_k < m . $$
Then there is a point $s \ne 0$ in $\mathbb{F}_p^m$ with $f_1(s) = \dots = f_k(s) = 0$.
:::

::: proof
By Fermat's little theorem $a^{p-1} = 1$ for each $a \ne 0$ in $\mathbb{F}_p$, and $0^{p-1} = 0$. So $1 - a^{p-1}$ is 1 for $a = 0$ and 0 for all other $a$. Let
$$ P(x) = \prod_{i=1}^{k} \big( 1 - f_i(x)^{p-1} \big) - \prod_{j=1}^{m} \big( 1 - x_j^{p-1} \big) . $$
The first product is 1 at the common zeros of the $f_i$ and 0 at all other points. The second product is 1 at the origin and 0 at all other points. Hence $P(0) = 1 - 1 = 0$, and it remains to find a point $s$ with $P(s) \ne 0$. Such a point is not 0, so the second product is 0 there. Then the first product is not 0, and $s$ is a common zero.

The first product has total degree at most $(p-1)(\deg f_1 + \dots + \deg f_k) < (p-1) m$. So $P$ has total degree $(p-1) m$, and the coefficient of $x_1^{p-1} \cdots x_m^{p-1}$ is $-(-1)^m \ne 0$. We use @thm:capm-nullstellensatz with $t_j = p - 1$ and $S_j = \mathbb{F}_p$. This set has $p > t_j$ elements, so the point $s$ exists.
:::

The condition $f_i(0) = 0$ is needed: the equations $x_1 = 0$ and $x_1 + 1 = 0$ in three variables have no common solution. The bound on the degrees is needed too. For $p = 3$ the polynomial $x_1^2 + x_2^2$ has degree 2 in two variables, and its only zero is the origin.

## Degree zero or three

When does a graph contain a 3-regular subgraph, that is, a nonempty subgraph in which each vertex has degree 3? A large average degree is certainly needed, but it is not clear how to choose the edges. We let an equation modulo 3 choose them.

In this section a graph is finite and has no loops, but two vertices may be joined by several edges. The degree of a vertex is the number of edges at it.

::: theorem thm:capm-regular-subgraph (Alon, Friedland and Kalai)
Let $G$ be a finite graph without loops, with multiple edges allowed. Let its average degree be larger than 4 and its largest degree be at most 5. Then $G$ contains a 3-regular subgraph.
:::

The idea is to give each edge $e$ a variable $x_e$ in $\mathbb{F}_3$ and to keep the edges with $x_e \ne 0$. The number $x_e^2$ is 1 for these edges and 0 for the others. So the sum of the $x_e^2$ at a vertex is its new degree, modulo 3.

::: proof
Let $G$ have $n$ vertices and $m$ edges. The average degree is $\frac{2m}{n} > 4$, so $m > 2n$. For each vertex $v$ let
$$ f_v = \sum_{e \ni v} x_e^2 \in \mathbb{F}_3[x_e : e \text{ is an edge}] , $$
where the sum is over all edges at $v$. These are $n$ polynomials in $m$ variables with $f_v(0) = 0$. Each has degree at most 2, so the sum of the degrees is at most $2n < m$. By @thm:capm-chevalley with $p = 3$ there is a common zero $s \ne 0$.

Let $H$ be the set of the edges $e$ with $s_e \ne 0$. It is not empty. For each vertex $v$ the number of edges of $H$ at $v$ is $\sum_{e \ni v} s_e^2 = 0$ in $\mathbb{F}_3$, so it is divisible by 3. It is at most 5, so it is 0 or 3. The vertices with three edges in $H$ and the edges of $H$ form a 3-regular subgraph.
:::

The average degree is used only for $2n < m$, and the largest degree only to exclude the degree 6 and larger multiples of 3. The proof uses no structure of $G$, and it does not say how to find the subgraph quickly.

::: corollary cor:capm-four-regular (One more edge)
Let $G$ be a finite graph without loops in which each vertex has degree 4, and add one edge between two different vertices. The new graph contains a 3-regular subgraph.
:::

::: proof
Two vertices have degree 5 now and the others degree 4. So the average degree is larger than 4, and the largest degree is 5.
:::

@fig:capm-regular shows an example. The new edge does not have to lie in the 3-regular subgraph.

::: figure fig:capm-regular {fig=d7-capm-regular width=1}
The vertices are $0, \dots, 6$, and $i$ is joined to $i + 1$ and $i + 2$ modulo 7. This graph is 4-regular. The edge between $0$ and $3$ is added. The six thick edges join each two of the vertices 0, 1, 2, 3. So they form a 3-regular subgraph with four vertices, and the vertices 4, 5, 6 are left out.
:::

::: pitfall pit:capm-average-four (Average degree 4 is not enough)
Take three vertices and join each two of them by two edges. Each vertex has degree 4. A 3-regular subgraph on 3 vertices would have $\frac{3 \cdot 3}{2}$ edges, which is not a whole number. On 2 vertices there are only 2 edges. So this graph has no 3-regular subgraph, and the bound 4 on the average degree in @thm:capm-regular-subgraph cannot be replaced by a smaller one or by "at least 4".
:::

::: remark rem:capm-other-primes (Other primes)
The same proof with $x_e^{p-1}$ in place of $x_e^2$ works for each prime $p$. A finite graph without loops with average degree above $2p - 2$ and largest degree at most $2p - 1$ contains a $p$-regular subgraph. N. Alon, S. Friedland and G. Kalai proved this also for all powers of primes [@alonfriedland1984]. Then one needs a theorem of J. Olson in place of @thm:capm-chevalley, and @exr:capm-olson proves it with polynomials.
:::

## The number of solutions {#sec:capm-link-t5 link=T5}

@thm:capm-chevalley gives one more zero than the trivial one. The [[chevalley-warning-theorem|theorem of Chevalley and Warning]] in T5 says more: the number of common zeros is divisible by $p$, also over larger finite fields and without the condition $f_i(0) = 0$ (@thm:lpos-chevalley-warning). If $f_i(0) = 0$ for all $i$, then this number is at least 1, so it is at least $p$. T5 uses it to show that over $\mathbb{F}_q((t))$ each homogeneous polynomial of degree $d$ in more than $d^2$ variables has a nonzero solution.

::: check chk:capm-regular-subgraph
1. How many equations and how many variables does the proof of @thm:capm-regular-subgraph have for the graph of @fig:capm-regular?
2. Why do we use $x_e^2$ and not $x_e$?
3. Let a graph have average degree above 4 and largest degree 6. What does the proof still give?
:::
