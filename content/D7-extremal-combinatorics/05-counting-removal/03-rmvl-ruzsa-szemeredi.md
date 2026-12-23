---
title: The theorem of Ruzsa and Szemerédi
---

Now we can answer the opening question. A system with the six-point condition has at most $o(n^2)$ triples.

::: theorem thm:rmvl-ruzsa-szemeredi (Ruzsa and Szemerédi)
For each $\varepsilon > 0$ there is an $n_0$ such that $f(n; 6, 3) \le \varepsilon n^2$ for all $n \ge n_0$. In other words, $f(n; 6, 3) = o(n^2)$.
:::

This is the **Ruzsa-Szemerédi theorem**, also called the $(6, 3)$ theorem. The idea is this. The graph of the triples has at most $n^2$ triangles, which is few compared with $n^3$. But these triangles have no common edges, so each of them needs its own deletion.

::: proof
Let $S$ be a set of triples on $n$ points with the six-point condition. By @lem:rmvl-linear it has a linear subset $S'$ with $t \ge \lvert S \rvert - \frac{n}{4}$ triples. Let $G$ be the graph of the triples of $S'$. By @prop:rmvl-triangles its triangles are the $t$ triples of $S'$, and no two of them have a common edge. So $3t \le \binom{n}{2}$, and at least $t$ edges must be deleted from $G$ to destroy all triangles.

Let $\delta$ be the number of @thm:rmvl-triangle-removal for $\frac{\varepsilon}{2}$. If $n \ge \frac{1}{\delta}$, then $G$ has $t \le \frac{n^2}{6} \le \delta n^3$ triangles. So at most $\frac{\varepsilon}{2} n^2$ deletions are enough, and $t \le \frac{\varepsilon}{2} n^2$. For $n \ge \frac{1}{\varepsilon}$ also $\frac{n}{4} \le \frac{\varepsilon}{2} n^2$. So $\lvert S \rvert \le \varepsilon n^2$ for $n \ge n_0 = \max\left( \frac{1}{\delta}, \frac{1}{\varepsilon} \right)$.
:::

The proof used the removal lemma for a graph with a small number of triangles that is as hard as possible: no edge is in two triangles. For such a graph the number of deletions is equal to the number of triangles.

## The lower bound

How good is the bound $o(n^2)$? Let $r_3(n)$ be the size of the largest subset of $\{1, \dots, n\}$ with no three terms in progression. So $r_3(9) = 5$, for example by the set $\{1, 2, 6, 8, 9\}$. If we cut $\{1, \dots, a + b\}$ into the first $a$ and the last $b$ numbers, we see that
$$ r_3(a + b) \le r_3(a) + r_3(b) . $$ {#eq:rmvl-subadditive}

::: proposition prop:rmvl-lower (A lower bound from progressions)
For all $n \ge 3$ we have $f(n; 6, 3) \ge \dfrac{n \, r_3(n)}{64}$.
:::

::: proof
Let $m$ be the largest odd number with $3m \le n$. Then $n < 3(m + 2)$, so $n \le 3m + 5 \le 8m$. Let $q = \frac{m+1}{2}$, and let $A \subseteq \{1, \dots, q\}$ be a set with $r_3(q)$ members and no three terms in progression.

The set $A$ has no progression modulo $m$ either. For $x, y, z \in A$ both $x + y$ and $2z$ lie between 2 and $m + 1$. Their difference is less than $m$. So the congruence $x + y \equiv 2z \pmod m$ gives the equation $x + y = 2z$, and then $x = y = z$. By @prop:rmvl-construction there are $m \, r_3(q)$ triples on $3m \le n$ points with the six-point condition. As $n \le 3m + 5 \le 8q$, the inequality @eq:rmvl-subadditive gives $r_3(n) \le 8 \, r_3(q)$. So the number of triples is at least $\frac{n}{8} \cdot \frac{r_3(n)}{8}$.
:::

The two results together say that $\frac{n \, r_3(n)}{64} \le o(n^2)$, so $r_3(n) = o(n)$. This is a theorem of K. F. Roth of 1953 [@roth1953]. We have proved it with triangles in graphs. In @sec:rmvl-corners we get it a second time, from a theorem on points in the plane.

How large is $r_3(n)$? In 1946 F. A. Behrend constructed large sets without progressions [@behrend1946]. There is a constant $c > 0$ with
$$ r_3(n) \ge n \, e^{-c \sqrt{\log n}} \quad \text{for all } n \ge 1 . $$ {#eq:rmvl-behrend}
We state this without proof, since D8 is the home of Behrend's sets. The function $e^{c \sqrt{\log n}}$ grows more slowly than each power $n^{\gamma}$ with $\gamma > 0$. So $f(n; 6, 3) \ge n^{2 - \gamma}$ for each fixed $\gamma > 0$ and all large $n$, and the true order of $f(n; 6, 3)$ is not a power of $n$.

::: example ex:rmvl-power (No power of $\varepsilon$ is enough for removal)
Behrend's sets also show that $\delta$ in @thm:rmvl-triangle-removal cannot be a power of $\varepsilon$. Suppose that $\delta = \varepsilon^C$ worked for some $C \ge 1$ and all small $\varepsilon$. Let $m$ be a large odd number. By the proof of @prop:rmvl-lower and by @eq:rmvl-behrend there is a graph on $n = 3m$ vertices with $t \ge n^{2 - \gamma}$ edge-disjoint triangles and no others. Take $\gamma = \frac{1}{2C}$ and $\varepsilon = \frac{1}{2} n^{-\gamma}$. This graph needs $t > \varepsilon n^2$ deletions. But it has at most $n^2$ triangles, and
$$ \varepsilon^C n^3 = 2^{-C} \, n^{3 - 1/2} > n^2 $$
for large $n$. So the theorem would allow $\varepsilon n^2$ deletions, a contradiction.
:::

The best known upper bounds for $f(n; 6, 3)$ come from the best bounds in the removal lemma, and they are far from the lower bound. The survey of D. Conlon and J. Fox tells what is known [@conlonfox2013].

::: pitfall pit:rmvl-six (Six points, not seven)
The numbers 6 and 3 matter. If we forbid only that 4 points contain 2 triples, then two triples have at most one common point, and there are systems of about $\frac{n^2}{6}$ triples (Steiner triple systems). If we forbid that 7 points contain 4 triples, nobody knows whether the number of triples must be $o(n^2)$. @exr:rmvl-seven-four gives a lower bound.
:::

::: check chk:rmvl-ruzsa-szemeredi
1. In the proof of @thm:rmvl-ruzsa-szemeredi, why does $G$ need at least $t$ deletions?
2. Compute the lower bound of @prop:rmvl-lower for $n = 9$. Compare it with $f(9; 6, 3) = 6$.
3. Show that $r_3(n) \le \frac{2n + 2}{3}$ from $r_3(3) = 2$ and @eq:rmvl-subadditive.
:::
