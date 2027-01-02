---
title: The ideal hole weights
---

The hole weights decide how the law $\pi$ divides its mass among the $n^2 + 1$ classes. In this section we find the weights that give each class the same share, and we prove the inequalities between these weights that @sec:jsv-congestion needs.

## Weights that balance the classes

::: definition def:jsv-ideal-weights (Ideal hole weights) {lean="none: planned for Math3/D15/Ch12Permanent.lean, as the quotient of the permanent by the permanent of a minor"}
For edge activities $\lambda$, the *ideal hole weights* are
$$
w^*(u, v) = \frac{\lambda(\mathcal{M})}{\lambda(\mathcal{M}(u, v))}
$$ {#eq:jsv-ideal-weights}
for all pairs $(u, v)$ of a row and a column.
:::

With $\lambda$ from a matrix $A > 0$, the number $w^*(u_i, v_j)$ is the permanent of $A$ divided by the permanent of the minor without the row $i$ and the column $j$. So to know $w^*$ is as hard as to know the permanent. The algorithm never knows $w^*$; it learns numbers close to $w^*$ in @sec:jsv-weights. This is the choice of Jerrum, Sinclair and Vigoda [@jerrumsinclairvigoda2000, eq. (1)].

::: proposition prop:jsv-ideal (Ideal weights balance the classes) {lean="none: planned for Math3/D15/Ch12Permanent.lean, as a sum over the classes of the states"}
Let $\lambda$ be edge activities and $w$ hole weights. For each pair $(u, v)$,
$$
\frac{\pi(\mathcal{M}(u, v))}{\pi(\mathcal{M})} = \frac{w(u, v)}{w^*(u, v)} .
$$ {#eq:jsv-class-ratio}
In particular, for $w = w^*$ each of the $n^2 + 1$ classes has the probability $1/(n^2 + 1)$, and $Z = (n^2 + 1) \, \lambda(\mathcal{M})$.
:::

::: proof
All states of $\mathcal{M}(u, v)$ have the same hole weight $w(u, v)$. So $\Lambda(\mathcal{M}(u, v)) = w(u, v) \, \lambda(\mathcal{M}(u, v))$, while $\Lambda(\mathcal{M}) = \lambda(\mathcal{M})$. The quotient of the two is
$$
\frac{w(u, v) \, \lambda(\mathcal{M}(u, v))}{\lambda(\mathcal{M})} = \frac{w(u, v)}{w^*(u, v)} ,
$$
and the factor $1/Z$ cancels. For $w = w^*$ each class has the weight $\lambda(\mathcal{M})$, so $Z = (n^2 + 1) \lambda(\mathcal{M})$, and each class has the probability $1/(n^2 + 1)$.
:::

The proof uses only sums of weights. So the proposition holds also for activities $\lambda \ge 0$, if $\lambda(\mathcal{M}) > 0$ and $\lambda(\mathcal{M}(u, v)) > 0$ for all pairs. The states of weight $0$ then have the probability $0$. Jerrum, Sinclair and Vigoda make the same remark: under the ideal weights, a sample of $\pi$ is a perfect matching with the probability $1/(n^2 + 1)$ [@jerrumsinclairvigoda2000, p. 9].

::: example ex:jsv-ideal-derangement (The classes of $J_3 - I$)
Let $A = J_3 - I$, the $3 \times 3$ matrix with zeros on the diagonal and ones elsewhere. We take the activities $\lambda(u_i, v_j) = a_{ij}$, so the pairs $(u_i, v_i)$ have the activity $0$. The states of positive weight are the matchings of the graph of $A$, which is $K_{3,3}$ without the perfect matching $\{u_1 v_1, u_2 v_2, u_3 v_3\}$.

The graph has the $2$ perfect matchings of the two cyclic permutations, so $\lambda(\mathcal{M}) = \operatorname{per} A = 2$, the number of the derangements of $3$ elements. Each minor of $A$ is a $2 \times 2$ matrix with exactly one zero or with zeros on a diagonal, so each minor has the permanent $1$. So each class $\mathcal{M}(u, v)$ has exactly one matching of positive weight, and $w^*(u, v) = 2$ for all $9$ pairs. Under these weights each of the $10$ classes has the probability $\frac1{10}$. @fig:jsv-classes shows the $11$ states.
:::

::: figure fig:jsv-classes {fig=d15-jsv-classes width=0.9}
The $10$ classes of states for the matrix $J_3 - I$, whose graph is $K_{3,3}$ without a perfect matching. The box $\mathcal{M}$ holds the $2$ perfect matchings. The grid holds the class $\mathcal{M}(u_i, v_j)$ at the place $(i, j)$; each class has exactly one matching, and its holes are the open dots. With $w^* = 2$ each class has the probability $\frac1{10}$.
:::

For the graph $H_1$ of @sec:canp-fails the classes are very unequal. We name its vertices as follows. The rows are $u, x_1, b_1, x_2$, the columns are $a_1, y_1, y_2, v$, and the hexagon is $a_1, x_1, y_1, b_1, y_2, x_2$ in this order. The edges are the $6$ edges of the hexagon, $u a_1$ and $b_1 v$. On $K_{4,4}$ we give these $8$ pairs the activity $1$ and the $8$ other pairs the activity $\frac1{24}$. @sec:jsv-annealing reaches these activities at its last phase. Then $\lambda(\mathcal{M}) = 140561/110592 \approx 1.271$, and the ideal weights run from about $0.598$ to about $28.02$. @fig:jsv-weights compares the shares of the classes under $w = 1$ and under $w = w^*$.

::: figure fig:jsv-weights {fig=d15-jsv-weights width=0.9}
The shares of the $17$ classes for the graph $H_1$ of @sec:canp-fails on $K_{4,4}$, with the activity $1$ on its $8$ edges and $\frac1{24}$ on the $8$ other pairs. The first bar is $\mathcal{M}$, and the dashed line is $\frac1{17}$. Left, with $w = 1$: the shares run from about $0.0035$ to about $0.163$, and $\mathcal{M}$ gets about $0.097$. Right, with $w = w^*$: each class gets exactly $\frac1{17}$. The program of the figure computes these shares exactly with fractions.
:::

::: pitfall pit:jsv-empty-classes (Empty classes)
Why do we work on $K_{n,n}$ and not on the graph itself? The graph $H_1$ has $1$ perfect matching and $10$ near-perfect matchings, but $7$ of its $16$ classes $\mathcal{M}(u, v)$ are empty. For an empty class, @eq:jsv-ideal-weights divides by $0$, and Jerrum, Sinclair and Vigoda leave $w(u, v)$ undefined there [@jerrumsinclairvigoda2000, p. 9]. On $K_{n,n}$ with positive activities no class is empty, so $w^*$ is defined everywhere. The positive activities on the pairs outside the graph are the price, and @sec:jsv-annealing makes them so small that they change the permanent very little.
:::

## Weights close to the ideal ones

The algorithm knows only approximations of $w^*$. The next corollary shows that they are good enough.

::: corollary cor:jsv-near-ideal (Near-ideal weights) {lean="none: planned for Math3/D15/Ch12Permanent.lean, from the class ratio of prop:jsv-ideal"}
Let $c \ge 1$, and suppose that $w^*(u, v)/c \le w(u, v) \le c \, w^*(u, v)$ for all pairs $(u, v)$. Then
$$
\pi(\mathcal{M}) \ge \frac{1}{1 + c n^2} , \qquad \pi(\mathcal{M}(u, v)) \ge \frac{1}{c (1 + c n^2)}
$$ {#eq:jsv-near-ideal}
for all pairs $(u, v)$. For $c = 2$ this gives $\pi(\mathcal{M}) \ge 1/(2n^2 + 1)$ and $\pi(\mathcal{M}(u, v)) \ge 1/(4n^2 + 2)$.
:::

::: proof
Write $t(u, v) = w(u, v)/w^*(u, v)$, which lies in $[1/c, c]$. The classes cover $\Omega$, so by @eq:jsv-class-ratio
$$
1 = \pi(\mathcal{M}) \Big(1 + \sum_{u, v} t(u, v)\Big) \le \pi(\mathcal{M}) (1 + c n^2) .
$$
This is the first bound. The second follows from $\pi(\mathcal{M}(u, v)) = t(u, v) \, \pi(\mathcal{M}) \ge \pi(\mathcal{M})/c$.
:::

The bounds are nearly sharp. The smallest share of a class $\mathcal{M}(u, v)$ occurs when $t(u, v) = 1/c$ and $t = c$ at all other pairs, and it is $1/(1 + c + c^2 (n^2 - 1))$. The program `TestNearIdeal` checks this for $c = 2$: for $n = 2$ the least shares are $\frac19$ for $\mathcal{M}$ and $\frac1{15}$ for a class $\mathcal{M}(u, v)$, and for $n = 3$ they are $\frac1{19}$ and $\frac1{35}$. Jerrum, Sinclair and Vigoda ask for the factor $2$ in their condition (2) [@jerrumsinclairvigoda2000, p. 9].

## Inequalities between the ideal weights

The congestion bound of @sec:jsv-congestion compares the weights of matchings with different holes. It needs the following inequalities. The second part is the place where the proof uses that the graph is bipartite.

::: lemma lem:jsv-injections (Inequalities for the ideal weights) {lean="none: planned for Math3/D15/Ch12Permanent.lean, by two injections on pairs of near-perfect matchings"}
Let $\lambda$ be edge activities, let $u, y$ be rows and let $v, z$ be columns.

1. $\lambda(u, v) \, \lambda(\mathcal{M}(u, v)) \le \lambda(\mathcal{M})$.
2. If $u \ne y$ and $v \ne z$, then $\lambda(u, v) \, \lambda(\mathcal{M}(u, z)) \, \lambda(\mathcal{M}(y, v)) \le \lambda(\mathcal{M}) \, \lambda(\mathcal{M}(y, z))$.

In terms of the ideal weights, this says:
$$
\begin{aligned}
&\text{(W1)} \quad \lambda(u, v) \le w^*(u, v) , \\
&\text{(W2)} \quad \lambda(u, v) \, w^*(y, z) \le w^*(u, z) \, w^*(y, v)
  \quad (u \ne y, \ v \ne z) , \\
&\text{(W3)} \quad \lambda(u, v) \, \lambda(y, z) \le w^*(u, z) \, w^*(y, v) .
\end{aligned}
$$ {#eq:jsv-w-inequalities}
Here (W3) holds for all rows $u, y$ and all columns $v, z$.
:::

::: proof
For the first part, the map $N \mapsto N + uv$ takes $\mathcal{M}(u, v)$ into $\mathcal{M}$. It is injective, since $N$ is $N + uv$ without the edge $uv$, and $\lambda(N + uv) = \lambda(u, v) \lambda(N)$. So
$$
\lambda(u, v) \lambda(\mathcal{M}(u, v)) = \sum_{N \in \mathcal{M}(u, v)} \lambda(N + uv) \le \lambda(\mathcal{M}) .
$$

For the second part, we give an injective map $(M_1, M_2) \mapsto (P, N)$ from $\mathcal{M}(u, z) \times \mathcal{M}(y, v)$ to $\mathcal{M} \times \mathcal{M}(y, z)$ with
$$
\lambda(P) \, \lambda(N) = \lambda(u, v) \, \lambda(M_1) \, \lambda(M_2) .
$$ {#eq:jsv-injection-weight}
Summing @eq:jsv-injection-weight over the pairs $(M_1, M_2)$ then gives the second part.

Let $M_1 \in \mathcal{M}(u, z)$ and $M_2 \in \mathcal{M}(y, v)$. Since $u \ne y$ and $v \ne z$, the vertices $u$ and $z$ are covered by $M_2$ and not by $M_1$, and the vertices $y$ and $v$ are covered by $M_1$ and not by $M_2$. Every other vertex is covered by both. So in $M_1 \oplus M_2$ the four vertices $u, z, y, v$ have the degree $1$, and all other vertices have the degree $0$ or $2$. The components of $M_1 \oplus M_2$ are therefore cycles and two paths, whose ends are the four vertices. On each path the edges of $M_1$ and $M_2$ alternate. A path starts with an edge of $M_2$ at $u$ or $z$, and with an edge of $M_1$ at $y$ or $v$.

A path from $u$ to $v$ is not possible. It would start with an edge of $M_2$ and end with an edge of $M_1$, so its length would be even. But it joins a row and a column of a bipartite graph, so its length is odd. So there are two cases.

Case 1: one path $P_1$ joins $u$ and $z$, and one path $P_2$ joins $y$ and $v$. The path $P_2$ starts and ends with edges of $M_1$. Put
$$
P = M_2 \oplus P_2 , \qquad N = (M_1 \oplus P_2) + uv .
$$
The exchange on $P_2$ gives $M_2$ the edges of $M_1$ at $y$ and $v$, so $P \in \mathcal{M}$. It takes these edges from $M_1$, so $M_1 \oplus P_2$ misses the rows $u, y$ and the columns $z, v$. Then the edge $uv$ covers $u$ and $v$, and $N \in \mathcal{M}(y, z)$.

Case 2: one path $Q_1$ joins $u$ and $y$, and one path joins $z$ and $v$. The path $Q_1$ starts with an edge of $M_2$ at $u$ and ends with an edge of $M_1$ at $y$. Put
$$
N = M_1 \oplus Q_1 , \qquad P = (M_2 \oplus Q_1) + uv .
$$
The exchange on $Q_1$ moves the hole of $M_1$ from the row $u$ to the row $y$, so $N \in \mathcal{M}(y, z)$. It moves the hole of $M_2$ from $y$ to $u$, so $M_2 \oplus Q_1 \in \mathcal{M}(u, v)$, and $P \in \mathcal{M}$.

In both cases the exchange moves edges between the two matchings and adds the edge $uv$. So @eq:jsv-injection-weight holds.

The map is injective. First, the image tells the case. The edge $uv$ is in neither $M_1$ nor $M_2$, since $u$ is a hole of $M_1$ and $v$ is a hole of $M_2$. So in case 1 the edge $uv$ is in $N$ and not in $P$, and in case 2 it is in $P$ and not in $N$. In case 1, $P \oplus (N - uv) = M_1 \oplus M_2$, and $P_2$ is its component at $y$; then $M_1 = (N - uv) \oplus P_2$ and $M_2 = P \oplus P_2$. In case 2, $(P - uv) \oplus N = M_1 \oplus M_2$, and $Q_1$ is its component at $y$; then $M_1 = N \oplus Q_1$ and $M_2 = (P - uv) \oplus Q_1$.

Now the inequalities for $w^*$. (W1) is the first part divided by $\lambda(\mathcal{M}(u, v))$. For (W2), divide the second part by $\lambda(\mathcal{M}) \, \lambda(\mathcal{M}(y, z))$:
$$
\frac{\lambda(u, v) \, w^*(y, z)}{w^*(u, z) \, w^*(y, v)} = \frac{\lambda(u, v) \, \lambda(\mathcal{M}(u, z)) \, \lambda(\mathcal{M}(y, v))}{\lambda(\mathcal{M}) \, \lambda(\mathcal{M}(y, z))} \le 1 .
$$
For (W3) with $u \ne y$ and $v \ne z$, use (W1) at $(y, z)$ and then (W2). If $u = y$, then (W3) says $\lambda(u, v) \lambda(u, z) \le w^*(u, z) w^*(u, v)$, which is (W1) twice. The case $v = z$ is the same.
:::

This is [@jerrumsinclairvigoda2000, Lemma 6 and Corollary 7]. Their proof of the second part is a little different: it adds the edge $uv$ to $M_1 \oplus M_2$ first and gets one odd path from $y$ to $z$, while our proof uses the two cases above. They state (W3) for distinct vertices only; the other cases come from (W1). They note that the proof fails for graphs that are not bipartite [@jerrumsinclairvigoda2000, footnote 4]. Then $M_1 \oplus M_2$ can contain an odd cycle, and the path from $u$ to $v$ is possible.

::: check chk:jsv-ideal

1. Let $A$ be the $3 \times 3$ tridiagonal matrix with ones on the diagonal and next to it, and zeros at $(1, 3)$ and $(3, 1)$. Its permanent is $3$. Find the ideal weights $w^*(u_1, v_1)$ and $w^*(u_1, v_2)$.
2. Suppose that $w = w^*$ at all pairs except one, where $w = 2 w^*$. Find $\pi(\mathcal{M})$.
3. Check (W1) and (W3) for $J_3 - I$ at $u = u_1$, $v = v_2$, $y = u_2$, $z = v_1$.
:::
