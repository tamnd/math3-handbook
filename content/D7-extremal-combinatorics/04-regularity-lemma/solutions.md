---
title: Solutions
---

## Check yourself

::: answer chk:szrl-opening
1. $20^3 \cdot 0.5^3 = 1000$.
2. With the two copies as groups the two diagonal entries are $\frac{20 \cdot 19}{400} = 0.95$, and the other two are 0. With one group the only entry is $\frac{40 \cdot 19}{1600} = 0.475$. It is right for the whole matrix and wrong for each of the four blocks.
3. No. The cells $(v, v)$ are white, since a graph has no loops. For a group of $s$ vertices the entry is at most $\frac{s(s-1)}{s^2} = 1 - \frac{1}{s}$.
:::

::: answer chk:szrl-regular-pairs
1. $d(A, B) = \frac{4}{16} = \frac{1}{4}$. Let $X = \{a\}$ and $Y = \{b\}$ for an edge $ab$. Both sets contain a quarter of the vertices, and $d(X, Y) = 1$ differs from $\frac{1}{4}$ by $\frac{3}{4} > \frac{1}{4}$.
2. We have $\lvert A_i \rvert \, \lvert B_j \rvert \, d(A_i, B_j) = e(A_i, B_j)$. The sum over all $i$ and $j$ is $e(A, B)$, because each pair $(a, b)$ lies in exactly one product $A_i \times B_j$. Divide by $\lvert A \rvert \, \lvert B \rvert$.
3. Here $(d - \varepsilon) \lvert Y \rvert = 0.55 \cdot 200 = 110$ and $\lvert Y \rvert \ge 0.05 \cdot 1000 = 50$. By @lem:szrl-degrees fewer than 50 vertices have fewer than 110 neighbors in $Y$. A set with 40 vertices is too small, and the lemma says nothing.
:::

::: answer chk:szrl-energy
1. All four weights are $\frac{1}{4}$, so the energy is $\frac{1}{4} (0.04 + 0.36 + 0.36 + 0.04) = 0.2$. The density of the graph is $0.4$, and one part has the energy $0.16$.
2. A witness can have $X = V_i$ or $Y = V_j$. Then one of the sets $V_i \setminus X$ and $V_j \setminus Y$ is empty, and there are only two blocks. Both cannot happen, since $d(V_i, V_j)$ does not differ from itself.
3. By @eq:szrl-energy-pair for $A = B = V$ the difference $q(\mathcal{P}) - d(V, V)^2$ is a sum of terms with the factor $(d(V_i, V_j) - d(V, V))^2$. It is 0 if and only if all densities $d(V_i, V_j)$, with $i = j$ included, are equal to $d(V, V)$.
:::

::: answer chk:szrl-regularity
1. At most $\varepsilon^{-5} = 10^5$ steps.
2. The energy of every partition is at most the weighted mean of the densities, which is $d(V, V) = \frac{1}{2}$. The partition with one part has the energy $\frac{1}{4}$. So $s \varepsilon^5 \le \frac{1}{2} - \frac{1}{4}$.
3. All parts have $\frac{n}{200}$ vertices, so $\beta = 0.005$. Each pair has the weight $\frac{1}{k^2}$, so the partition is $0.01$-regular. By @prop:szrl-cleaning the share is at most $0.005 + 0.01 + 0.05 = 0.065$, or $6.5$ percent.
:::

::: answer chk:szrl-bounds
1. $k_1 = 2 \cdot 2^3 = 16$ and $k_2 = 16 \cdot 2^{17} = 2^{21} = 2\,097\,152$.
2. There are $n + (n - 1) + \dots + 1 = \frac{n(n+1)}{2}$ edges, so the density is $\frac{n+1}{2n}$. The limit is $\frac{1}{2}$.
3. The graph has 48 vertices, and each part has 4. A pair of parts has the weight $\left( \frac{4}{48} \right)^2 = \frac{1}{144}$, so the 12 ordered pairs have the weight $\frac{12}{144} = \frac{1}{12}$.
:::

::: answer chk:szrl-weak
1. $4^4 = 256$ parts and 4 rectangles.
2. Let $X_i = V_i \cap X$ and $Y_j = V_j \cap Y$. For an $\varepsilon$-regular pair $(V_i, V_j)$ the numbers $e(X_i, Y_j)$ and $d(V_i, V_j) \lvert X_i \rvert \lvert Y_j \rvert$ differ by at most $\varepsilon \lvert V_i \rvert \lvert V_j \rvert$. For large sets this is the definition. If $\lvert X_i \rvert < \varepsilon \lvert V_i \rvert$ or $\lvert Y_j \rvert < \varepsilon \lvert V_j \rvert$, both numbers lie between 0 and $\lvert X_i \rvert \lvert Y_j \rvert \le \varepsilon \lvert V_i \rvert \lvert V_j \rvert$. The sum of these errors is at most $\varepsilon n^2$. The other pairs have an error of at most $\lvert V_i \rvert \lvert V_j \rvert$ each, together at most $\varepsilon n^2$.
3. For $X = Y = V$ the sum is $\sum_{i,j} d(V_i, V_j) \lvert V_i \rvert \lvert V_j \rvert = \sum_{i, j} e(V_i, V_j) = e(V, V)$.
:::

::: answer chk:szrl-quasirandom
1. $\hom(K_2, G) = 2m$ and $\hom(K_3, G) = 6t$.
2. All three fail. Let $N = 2n$ be the number of vertices. For (a) let $X = Y$ be one side: $e(X, Y) = 0$, and $\frac{1}{2} n^2 = \frac{N^2}{8}$. For (c), two vertices of the same side have $n$ common neighbors, and two of different sides have none. So $\hom(C_4, K_{n,n}) = 2n^2 \cdot n^2 = \frac{N^4}{8}$, but (c) asks for $\frac{N^4}{16}$. For (e), the smallest eigenvalue is $-n = -\frac{N}{2}$.
3. In the sum of all degrees, $\sum_w d(w) = 2e(G_n) = pn^2 + o(n^2)$. Without this equation (d) gives only the sum of the squares of the degrees.
:::

::: answer chk:szrl-computing
1. Here $d = \frac{1}{k}$ and $d^2 b = \frac{1}{k}$. The $k$ terms with $u = v$ are $1 - \frac{1}{k}$, and the $k(k-1)$ others are $\frac{1}{k}$. So $\sigma(A, B) = (k - 1) + (k - 1) = 2(k-1)$.
2. For $\frac{\varepsilon^5}{4} \ge 0.02$, that is, $\varepsilon \ge 0.08^{1/5} \approx 0.604$.
3. Regularity does not depend on the order of the two sets, because $d(X, Y) = d(Y, X)$. So a pair that passes is regular in both orders. If $(X, Y)$ is a witness for $(V_i, V_j)$, then $(Y, X)$ is one for $(V_j, V_i)$, with the same growth of the energy.
:::

## Exercises

::: solution exr:szrl-three-densities
Each vertex has 3 neighbors, so $d(V, V) = \frac{24}{64} = \frac{3}{8}$. Between $A$ and $B$ there are the edges $15$, $26$, $37$, $48$ (difference 4), $45$ and $18$ (difference $\pm 1$ modulo 8). So $d(A, B) = \frac{6}{16} = \frac{3}{8}$. The four pairs $15$, $18$, $45$, $48$ are all edges, so $d(\{1, 4\}, \{5, 8\}) = 1$.

The two small sets contain half of the vertices of $A$ and of $B$, and the densities differ by $\frac{5}{8}$. So we need $\varepsilon \le \frac{1}{2}$ for the sizes and $\varepsilon < \frac{5}{8}$ for the difference. The pair is a witness for all $\varepsilon \le \frac{1}{2}$.
:::

::: solution exr:szrl-complement
1. For disjoint $X$ and $Y$ each of the $\lvert X \rvert \lvert Y \rvert$ pairs is an edge of exactly one of the two graphs. So the density in the complement is $\bar d(X, Y) = 1 - d(X, Y)$. Then $\lvert \bar d(X, Y) - \bar d(A, B) \rvert = \lvert d(X, Y) - d(A, B) \rvert$ for all $X \subseteq A$ and $Y \subseteq B$, and the same sets must be tested.
2. Let $V = \{1, 2\}$, and let $G$ have no edge. All densities are 0, so $(V, V)$ is $\varepsilon$-regular for each $\varepsilon > 0$. The complement is $K_2$ with $d(V, V) = \frac{2}{4} = \frac{1}{2}$. For $X = Y = \{1\}$ the density is 0. So $(V, V)$ is not $\varepsilon$-regular in the complement for any $\varepsilon < \frac{1}{2}$. The reason is that the pairs $(v, v)$ are edges in neither graph.
:::

::: solution exr:szrl-single-vertices
Each weight is $\frac{1}{n^2}$, and each density is 1 for an edge and 0 otherwise. There are $2m$ ordered pairs that are edges, so the energy is $\frac{2m}{n^2}$. The partition into single vertices refines every partition, so by @lem:szrl-energy-pair no energy is larger.

For the 4-cycle $\frac{2m}{n^2} = \frac{8}{16} = \frac{1}{2}$. One part has the density $\frac{1}{2}$ and the energy $\frac{1}{4}$. For the two pairs of opposite vertices the densities are $0, 1, 1, 0$, and the energy is $\frac{1}{4} \cdot 2 = \frac{1}{2}$. Single vertices have the energy $\frac{1}{2}$ too.
:::

::: solution exr:szrl-sparse-pair
Let $X \subseteq A$ and $Y \subseteq B$ with $\lvert X \rvert \ge \varepsilon \lvert A \rvert$ and $\lvert Y \rvert \ge \varepsilon \lvert B \rvert$. Then
$$ 0 \le d(X, Y) \le \frac{e(A, B)}{\lvert X \rvert \, \lvert Y \rvert} \le \frac{d(A, B)}{\varepsilon^2} \le \varepsilon . $$
Also $0 \le d(A, B) \le \varepsilon^3 \le \varepsilon$. Two numbers in $[0, \varepsilon]$ differ by at most $\varepsilon$.

For $d(A, B) \ge 1 - \varepsilon^3$ count the pairs $(x, y)$ that are not edges. Their share is $1 - d(A, B) \le \varepsilon^3$ for $(A, B)$ and $1 - d(X, Y)$ for $(X, Y)$. The same argument shows that both shares lie in $[0, \varepsilon]$.
:::

::: solution exr:szrl-slicing-constants
1. $d(A, B) = \rho^2 = \frac{1}{64} = \varepsilon^3$. By @exr:szrl-sparse-pair the pair is $\frac{1}{4}$-regular.
2. $A_0$ contains $\frac{1}{8} \cdot 2 = \frac{1}{4}$ of the vertices of $A'$, and $B_0$ contains a quarter of $B'$. So $d(A', B') = \frac{1}{16}$. The pair $(A_0, B_0)$ has the density 1 and is large enough for $\varepsilon = \frac{1}{4}$. As $1 - \frac{1}{16} > \frac{1}{4}$, it is a witness. The lemma with $\alpha = \frac{1}{2}$ promises only that $(A', B')$ is $\frac{1}{2}$-regular. So the parameter must really get worse.
3. Let $\rho = \varepsilon^{3/2} = s^{-3}$, and let $\lvert A \rvert = \lvert B \rvert$ be a number for which $\rho \lvert A \rvert$ and $\alpha \lvert A \rvert$ are integers. The density is $\rho^2 = \varepsilon^3$, so $(A, B)$ is $\varepsilon$-regular. Let $A' \supseteq A_0$ and $B' \supseteq B_0$ have the share $\alpha$. Then $A_0$ has the share $t = \frac{\rho}{\alpha} = \frac{\varepsilon^{3/2}}{\alpha} \le \frac{1}{2}$ in $A'$, and the same holds for $B_0$ in $B'$. The densities are $d(A_0, B_0) = 1$ and $d(A', B') = t^2$. They differ by $1 - t^2 \ge \frac{3}{4} > t$. So $(A', B')$ is not $t$-regular. The number $\varepsilon' = \frac{\varepsilon}{\alpha}$ of the lemma cannot be replaced by $\frac{\varepsilon^{3/2}}{\alpha}$.
:::

::: solution exr:szrl-random-pair
1. Let $X \subseteq A$ and $Y \subseteq B$ have at least $\varepsilon k$ vertices each. Then $d(X, Y)$ is the mean of $N = \lvert X \rvert \lvert Y \rvert \ge \varepsilon^2 k^2$ independent random variables with values 0 and 1 and the mean $p$. By @thm:hoeffding
$$ P \Big( \lvert d(X, Y) - p \rvert > \frac{\varepsilon}{2} \Big) \le 2 \exp \Big( -2N \cdot \frac{\varepsilon^2}{4} \Big) \le 2 e^{-\varepsilon^4 k^2/2} . $$
There are at most $2^k \cdot 2^k = 4^k$ pairs $(X, Y)$, and $(A, B)$ is one of them. So with a probability of at least $1 - 2 \cdot 4^k e^{-\varepsilon^4 k^2/2}$ all these densities lie between $p - \frac{\varepsilon}{2}$ and $p + \frac{\varepsilon}{2}$. Then any two of them differ by at most $\varepsilon$, and $(A, B)$ is $\varepsilon$-regular.
2. Here $\frac{\varepsilon^4 k^2}{2} = \frac{10^{-4} \cdot 7.84 \cdot 10^8}{2} = 39\,200$, and $k \log 4 < 28\,000 \cdot 1.3863 < 38\,817$. The probability of failure is at most $2 e^{-383}$, much less than $0.01$.
:::

::: solution exr:szrl-variance
1. The pair $(u, v)$ lies in $V_i \times V_j$ with the probability $w_{ij} = \lvert V_i \rvert \lvert V_j \rvert / n^2$. So $\mathbb{E}[Z_{\mathcal{P}}] = \sum_{i,j} w_{ij} \, d(V_i, V_j) = d(V, V)$ by @eq:szrl-density-mean, and $\mathbb{E}[Z_{\mathcal{P}}^2] = q(\mathcal{P})$. The variance is $\mathbb{E}[Z^2] - \mathbb{E}[Z]^2$.
2. Divide @eq:szrl-energy-pair by $n^2$ and add over all pairs of parts of $\mathcal{P}$. The result is $q(\mathcal{Q}) = q(\mathcal{P}) + \mathbb{E}[(Z_{\mathcal{Q}} - Z_{\mathcal{P}})^2]$. Subtract $d(V, V)^2$ on both sides and use part 1.
3. We have $\frac{2m}{n^2} = d(V, V) = \mathbb{E}[Z_{\mathcal{P}}]$, so $\frac{2m}{n^2} - q(\mathcal{P}) = \mathbb{E}[Z_{\mathcal{P}} (1 - Z_{\mathcal{P}})]$. All values of $Z_{\mathcal{P}}$ lie in $[0, 1]$, so this is 0 if and only if each density $d(V_i, V_j)$ is 0 or 1. The density $d(V_i, V_i)$ is less than 1, because the pairs $(v, v)$ are not edges. So there are no edges inside the parts, and between two different parts there are all edges or none. The graph $G$ arises from a graph on the set of the parts when each vertex is replaced by an independent set.
:::

::: solution exr:szrl-unequal-parts
1. A pair of two single vertices is $\varepsilon$-regular for each $\varepsilon > 0$. The other ordered pairs contain $W$. There are $1 + 2(k-1) = 2k - 1$ of them. For $k \ge \frac{2}{\varepsilon}$ we have $2k - 1 < 2k \le \varepsilon k^2$.
2. Let $w = \lvert W \rvert = n - (k - 1) \ge \frac{3n}{4}$, and let $W_1$ and $W_2$ be the parts of $W$ in the two copies. Each copy has $\frac{n}{2}$ vertices, so $\lvert W_1 \rvert \ge w - \frac{n}{2} \ge w - \frac{2}{3} w = \frac{w}{3}$, and in the same way $\lvert W_2 \rvert \ge \frac{w}{3}$. There is no edge between $W_1$ and $W_2$, so $d(W_1, W_2) = 0$. On the other hand
$$ d(W, W) = \frac{\lvert W_1 \rvert^2 + \lvert W_2 \rvert^2 - w}{w^2} \ge \frac{1}{2} - \frac{1}{w} \ge \frac{1}{2} - \frac{1}{30} = \frac{7}{15} > \frac{1}{3} . $$
So $(W, W)$ is not $\frac{1}{3}$-regular. Its weight is $\frac{w^2}{n^2} \ge \frac{9}{16} > \frac{1}{3}$, so $\mathcal{P}$ is not $\frac{1}{3}$-regular.

A count of pairs would accept this partition for large $k$, although it says nothing about the large part. For parts of different sizes the weights are necessary. In an equitable partition all pairs have nearly the same weight, and a count is enough.
:::

::: solution exr:szrl-sparse-graphs
1. If $2m \le \varepsilon^3 n^2$, then $d(V, V) \le \varepsilon^3$. By @exr:szrl-sparse-pair the pair $(V, V)$ is $\varepsilon$-regular, and it is the only pair of the partition $\{V\}$. For $m \le n^{1.9}$ we have $\frac{2m}{n^2} \le 2 n^{-0.1}$, and this is at most $\varepsilon^3$ if $n^{0.1} \ge \frac{2}{\varepsilon^3}$.
2. For $n \ge k$ each part has at least $\lfloor \frac{n}{k} \rfloor \ge \frac{n}{2k}$ vertices. So the density of each pair of different parts is at most
$$ \frac{m}{(n/2k)^2} \le 4k^2 \, n^{-0.1} . $$
For fixed $k$ and $\delta$ and large $n$ this is less than $\delta$, so the reduced graph has no edge. The lemma tells us only that the graph has few edges, which we knew before. The structure of a graph with $o(n^2)$ edges is invisible for densities.
:::

::: solution exr:szrl-four-cycles
1. Let $c(u, v)$ be the number of common neighbors and $d(w)$ the degree. By @eq:szrl-hom-c4 and two uses of the inequality of Cauchy and Schwarz
$$ \hom(C_4, G) = \sum_{u, v} c(u, v)^2 \ge \frac{1}{n^2} \Big( \sum_{u, v} c(u, v) \Big)^2 = \frac{1}{n^2} \Big( \sum_w d(w)^2 \Big)^2 \ge \frac{1}{n^2} \Big( \frac{(2m)^2}{n} \Big)^2 = \frac{(d n^2)^4}{n^4} = d^4 n^4 . $$
2. A map $u, x, v, y$ that is counted by $\hom(C_4, G)$ and not injective has $u = v$ or $x = y$, since adjacent vertices have different images. For $u = v$ there are at most $n$ choices for each of $u$, $x$ and $y$, so at most $n^3$ maps. The same holds for $x = y$. So at least $d^4 n^4 - 2n^3$ maps are injective.
3. Here $d = \frac{5000}{10^4} = \frac{1}{2}$. There are at least $\frac{10^8}{16} - 2 \cdot 10^6 = 4\,250\,000$ labeled 4-cycles. Each 4-cycle is counted 8 times, so there are at least $531\,250$ of them. In $K_{50,50}$ a 4-cycle is given by two vertices on each side. There are $\binom{50}{2}^2 = 1225^2 = 1\,500\,625$ of them.
:::

::: solution exr:szrl-paley-17
1. The nonzero squares are $1, 2, 4, 8, 9, 13, 15, 16$. The degree is 8. By @thm:srg-paley adjacent vertices have $\frac{17 - 5}{4} = 3$ common neighbors, and other pairs have $\frac{17 - 1}{4} = 4$. For fixed $u$ there are one vertex $v = u$, 8 neighbors and 8 other vertices. So $\hom(C_4, P(17)) = 17 \cdot (8^2 + 8 \cdot 3^2 + 8 \cdot 4^2) = 17 \cdot 264 = 4488$.
2. The eigenvalues are $8$, once, and $\frac{-1 \pm \sqrt{17}}{2}$, eight times each. The squares of the last two are $\frac{9 \mp \sqrt{17}}{2}$, and their fourth powers have the sum $\frac{2(81 + 17)}{4} = 49$. The sum of all fourth powers is $8^4 + 8 \cdot 49 = 4096 + 392 = 4488$.
3. The eigenvalues are $\frac{n-1}{2}$, once, and $\frac{-1 \pm \sqrt{n}}{2}$, with the multiplicity $\frac{n-1}{2}$ each. The squares of the last two are $\frac{n + 1 \mp 2 \sqrt{n}}{4}$, and their fourth powers have the sum
$$ \frac{2 \big( (n+1)^2 + 4n \big)}{16} = \frac{n^2 + 6n + 1}{8} . $$
Multiply by $\frac{n-1}{2}$ and add $\left( \frac{n-1}{2} \right)^4$. For $n = 17$ this is $4096 + \frac{16 \cdot 392}{16} = 4488$.
4. There are $\frac{17 \cdot 8}{2} = 68$ edges, each edge lies in 3 triangles, and each triangle has 3 edges. So there are 68 triangles. The number from (b) is $\frac{4913}{48} \approx 102$. For this small $n$ the error $o(n^3)$ is still large. The exact number of triangles of $P(n)$ is $\frac{1}{3} \cdot \frac{n(n-1)}{4} \cdot \frac{n-5}{4} = \frac{n(n-1)(n-5)}{48}$, and its quotient with $\frac{n^3}{48}$ tends to 1.
:::

::: solution exr:szrl-wrong-eigenvalues
1. Each degree is $\frac{n}{2} - 1$, so $2e(G_n) = \frac{n^2}{2} - n$.

(a) fails: let $X$ and $Y$ be the vertex sets of the two copies. Then $e(X, Y) = 0$, and $p \lvert X \rvert \lvert Y \rvert = \frac{n^2}{8}$.

(d) fails: two vertices in different copies have no common neighbor. There are $\frac{n^2}{2}$ such ordered pairs, and each contributes $\frac{n}{4}$. So the sum is at least $\frac{n^3}{8}$.

(e) fails: the eigenvalues of $K_s$ are $s - 1$, once, and $-1$. So $\lambda_1 = \lambda_2 = \frac{n}{2} - 1$. The first condition of (e) holds, but $\lambda_2$ is not $o(n)$.

(c) fails: the sum of the fourth powers is $2 \left( \frac{n}{2} - 1 \right)^4 + (n - 2) = \frac{n^4}{8} + o(n^4)$, and (c) asks for $\frac{n^4}{16}$.

2. Let $s = \frac{n}{3}$. We look for eigenvectors that are constant on each part, with the values $x_1, x_2, x_3$. At a vertex of part 1 the matrix gives $s (x_2 + x_3)$. For $x = (1, 1, 1)$ the eigenvalue is $2s = \frac{2n}{3}$. For each $x$ with $x_1 + x_2 + x_3 = 0$ it is $-s = -\frac{n}{3}$, and these vectors have the dimension 2. The $n - 3$ other eigenvalues are 0, with vectors that have the sum 0 on each part. So $\lambda_2 = 0$ for $n > 3$. The density is right, since $2 e(T_n) = n \cdot \frac{2n}{3}$. But for one part $X = Y$ we have $e(X, Y) = 0$ and $\frac{2}{3} \lvert X \rvert \lvert Y \rvert = \frac{2 n^2}{27}$. So the graphs are not quasirandom. In (e) the absolute values count, and $\lvert \lambda_n \rvert = \frac{n}{3}$ is not $o(n)$. The sum of the fourth powers is $\frac{16 + 1 + 1}{81} n^4$, more than the $\frac{16}{81} n^4$ of (c).
:::

::: solution exr:szrl-compute-energy
The program has a few lines:

```go
g, group := Hidden(p, 60, 7)
hidden, parts := make([][]int, len(p)), make([][]int, 1)
for v, i := range group {
    hidden[i] = append(hidden[i], v)
    parts[0] = append(parts[0], v)
}
fmt.Println(g.Energy(hidden))
for step := 0; step <= 6; step++ {
    fmt.Println(step, len(parts), g.Energy(parts))
    parts, _ = g.Greedy(parts, 0.02)
}
```

1. The density is $0.4257$, and the hidden groups have the energy $0.2653$. The steps give:

| step | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| parts | 1 | 4 | 5 | 7 | 9 | 11 | 13 |
| energy | 0.1812 | 0.2164 | 0.2360 | 0.2521 | 0.2551 | 0.2608 | 0.2641 |

After three steps the energy has $\frac{0.2521 - 0.1812}{0.2653 - 0.1812} \approx 84$ percent of the possible growth. The four largest parts then have 60, 56, 56 and 34 vertices.

2. For one group with the probability $0.5$ the density is $0.5032$, and the energies are:

| step | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| parts | 1 | 4 | 6 | 8 | 10 | 12 | 14 |
| energy | 0.2532 | 0.2550 | 0.2559 | 0.2566 | 0.2575 | 0.2582 | 0.2589 |

The energy grows by less than $0.002$ in each step, from the first step on. In part 1 the first step gives $0.035$. The program still finds something to cut, because $\eta = 0.02$ is a little too small for a random graph with 240 vertices. For the pair $(V, V)$ the quotient $\sigma(V, V) / n^3$ is $0.0240$. With $\eta = 0.03$ the pair passes the test, and the partition stays at one part.
:::

::: solution exr:szrl-lean-energy
Mathlib defines `P.energy G` as the sum of $d(A, B)^2$ over the ordered pairs of *different* parts, divided by the square of the number of parts. So the pairs $(V_i, V_i)$ are missing, and all pairs have the same weight. This fits to equitable partitions. The bound is `Finpartition.energy_le_one`.

For the energy of the text we estimate each square by 1 and add the weights.

```lean
import Mathlib

open Finset

variable {V : Type*} [DecidableEq V] [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj]
  (P : Finpartition (univ : Finset V))

/-- The energy of Mathlib is at most 1. -/
example : P.energy G ≤ 1 := P.energy_le_one G

/-- The energy of the text, with the weights `|A| |B| / n²`. -/
def textEnergy : ℚ :=
  ∑ A ∈ P.parts, ∑ B ∈ P.parts,
    (#A * #B / (Fintype.card V : ℚ) ^ 2) * G.edgeDensity A B ^ 2

theorem textEnergy_le_one [Nonempty V] : textEnergy G P ≤ 1 := by
  have hn : (Fintype.card V : ℚ) ≠ 0 := by
    exact_mod_cast Fintype.card_ne_zero
  have hsum : ∑ A ∈ P.parts, (#A : ℚ) = Fintype.card V := by
    rw [← Finset.card_univ]
    exact_mod_cast P.sum_card_parts
  calc textEnergy G P
      ≤ ∑ A ∈ P.parts, ∑ B ∈ P.parts, (#A * #B / (Fintype.card V : ℚ) ^ 2) := by
        refine sum_le_sum fun A _ => sum_le_sum fun B _ => ?_
        refine mul_le_of_le_one_right (by positivity) ?_
        exact pow_le_one₀ (G.edgeDensity_nonneg A B) (G.edgeDensity_le_one A B)
    _ = (∑ A ∈ P.parts, (#A : ℚ)) * (∑ B ∈ P.parts, (#B : ℚ)) /
          (Fintype.card V : ℚ) ^ 2 := by
        rw [sum_mul_sum, sum_div]
        exact sum_congr rfl fun A _ => (sum_div _ _ _).symm
    _ = 1 := by
        rw [hsum]
        field_simp
```
:::

::: solution exr:szrl-several-graphs
1. Let $q_t$ be the energy for the graph $G_t$, and let $Q(\mathcal{P}) = q_1(\mathcal{P}) + \dots + q_r(\mathcal{P})$. Then $0 \le Q(\mathcal{P}) \le r$. Start with $\{V\}$. If the partition $\mathcal{P}$ is not $\varepsilon$-regular for some $G_t$, take the refinement of @lem:szrl-energy-boost for this graph. The energy $q_t$ grows by more than $\varepsilon^5$, and the other energies do not fall, by @lem:szrl-energy-pair. So $Q$ grows by more than $\varepsilon^5$, and there are at most $S = \lfloor r \varepsilon^{-5} \rfloor$ steps. At the end the partition is $\varepsilon$-regular for all $G_t$. With $k_0 = 1$ and $k_{s+1} = k_s 2^{k_s + 1}$ the number of parts is at most $M(\varepsilon, r) = k_S$. The bound for the number of steps is $r$ times the bound for one graph.
2. Let $n = 2\ell$ be even, let $V$ be divided into $\ell$ fixed pairs of vertices, and join each two vertices with probability $\frac{1}{2}$, all choices independent.

*The partition with one part.* By @ex:szrl-random-graph with $\eta = \frac{1}{200}$, with a probability that tends to 1 all numbers $e(X, Y)$ differ from $\frac{1}{2} \lvert X \rvert \lvert Y \rvert$ by at most $\left( \frac{1}{200} + \frac{1}{n} \right) n^2$. For $\lvert X \rvert, \lvert Y \rvert \ge \frac{n}{4}$ the density $d(X, Y)$ differs from $\frac{1}{2}$ by at most $16 \left( \frac{1}{200} + \frac{1}{n} \right)$, and $d(V, V)$ by at most $\frac{1}{200} + \frac{1}{n}$. The sum is $\frac{17}{200} + \frac{17}{n} < \frac{1}{4}$ for large $n$. So $\{V\}$ is $\frac{1}{4}$-regular.

*The partition into pairs.* Let $A \ne B$ be two of the pairs of vertices. For $\varepsilon = \frac{1}{4}$ single vertices are large enough as sets $X$ and $Y$. If the four possible edges are not all present and not all missing, then there are $X$, $Y$ with density 0 and others with density 1. One of the two densities differs from $d(A, B)$ by at least $\frac{1}{2}$. So $(A, B)$ is $\frac{1}{4}$-regular with a probability of only $\frac{2}{16} = \frac{1}{8}$. Let $N = \binom{\ell}{2}$ be the number of the unordered pairs $\{A, B\}$. The expected number of regular ones is $\frac{N}{8}$. By the inequality of Markov at least $\frac{N}{2}$ of them are regular with a probability of at most $\frac{1}{4}$. So with a probability of at least $\frac{3}{4}$ more than $\frac{N}{2}$ of them are not regular. Their weight, in both orders, is more than
$$ 2 \cdot \frac{N}{2} \cdot \frac{4}{n^2} = \frac{\ell (\ell - 1)}{2} \cdot \frac{1}{\ell^2} = \frac{1}{2} \Big( 1 - \frac{1}{\ell} \Big) \ge \frac{1}{4} $$
for $\ell \ge 2$. For large $n$ both events happen together with a positive probability, so there is a graph $G_1$ with both properties.

Let $G_2$ be the graph with no edge on the same vertices. Every partition is regular for $G_2$. So the partitions $\{V\}$ for $G_1$ and the pairs for $G_2$ are allowed, but their common refinement is not $\frac{1}{4}$-regular for $G_1$.
:::

::: solution exr:szrl-equitable-refinement
1. Let $n \ge k_0$. Write the vertices in a row, part after part of $\mathcal{A}$, and cut the row into $k_0$ blocks as in the proof of @lem:szrl-equalize. A block that does not lie inside a part of $\mathcal{A}$ contains one of the at most $m_0 - 1$ places where a new part starts. So there are fewer than $m_0 \le \varepsilon k_0$ such blocks.
2. Let $\mathcal{P}_s$ be an equitable partition with $k = k_s \le n$ parts, and suppose that more than $\varepsilon k^2$ ordered pairs are not $\varepsilon$-regular. As in the proof of @thm:szrl-equitable their weight is more than $\frac{\varepsilon}{4}$, and @lem:szrl-energy-boost gives a refinement with at most $k \, 2^{k+1}$ parts and an energy larger by more than $\frac{\varepsilon^5}{4}$. Let $\mathcal{Q}$ be its common refinement with $\mathcal{A}$. By @lem:szrl-energy-pair the energy does not fall. The number of parts is at most $\ell = m_0 \, k \, 2^{k+1}$.
3. Let $c = \lceil 32 \varepsilon^{-5} \rceil$, $k_{s+1} = c \, m_0 \, k_s \, 2^{k_s + 1}$, $S = \lfloor 8 \varepsilon^{-5} \rfloor$ and $M = k_S$. Let $n \ge M$. Start with the partition of part 1. If $\mathcal{P}_s$ has more than $\varepsilon k_s^2$ irregular ordered pairs and $s < S$, apply @lem:szrl-equalize to $\mathcal{Q}$ with $K = k_{s+1} = c \ell \le M \le n$. The new partition $\mathcal{P}_{s+1}$ is equitable, and as in the text
$$ q(\mathcal{P}_{s+1}) > q(\mathcal{P}_s) + \frac{\varepsilon^5}{4} - \frac{4}{c} \ge q(\mathcal{P}_s) + \frac{\varepsilon^5}{8} . $$
By the proof of the lemma fewer than $\ell$ parts of $\mathcal{P}_{s+1}$ do not lie inside a part of $\mathcal{Q}$. All the others lie inside parts of $\mathcal{A}$. And $\ell = \frac{K}{c} \le \frac{\varepsilon^5}{32} K \le \varepsilon K$. So each partition $\mathcal{P}_s$ has the property about $\mathcal{A}$. If the process did not stop at some $s \le S$, then $\mathcal{P}_S$ would have a refinement with an energy of more than $S \frac{\varepsilon^5}{8} + \frac{\varepsilon^5}{4} > 1$, which is impossible. So it stops, with at most $M$ parts.
:::

::: solution exr:szrl-half-graph-count
1. Let $\varepsilon = \frac{1}{16}$. By the proof of @prop:szrl-half-graph
$$ \lvert I \rvert > n - 4 \varepsilon n - k = \frac{3n}{4} - k \ge \frac{3n}{4} - \frac{n}{8} = \frac{5n}{8} , $$
and the same holds for $J$. Both are subsets of $\{1, \dots, n\}$, so $\lvert I \cap J \rvert > \frac{5n}{4} - n = \frac{n}{4}$. For each $x \in I \cap J$ let $P$ be the part of $a_x$ and $Q$ the part of $b_x$. The proof shows that $(P, Q)$ is not $\frac{1}{16}$-regular. All $x$ with the same pair $(P, Q)$ satisfy $a_x \in P$, so there are at most $\lvert P \rvert$ of them. The partition is equitable, so $\lvert P \rvert \le \frac{2n}{k} + 1 \le \frac{2n}{k} + \frac{n}{8k} = \frac{17n}{8k}$. So the number of different pairs $(P, Q)$ is more than
$$ \frac{n}{4} \cdot \frac{8k}{17n} = \frac{2k}{17} > \frac{k}{9} . $$
2. Let $r = \frac{k}{2}$ and divide $\{1, \dots, n\}$ into $r$ intervals $T_1, \dots, T_r$ with $\frac{n}{r}$ numbers each, in increasing order. Let $A_i = \{a_x : x \in T_i\}$ and $B_i = \{b_x : x \in T_i\}$. These are $k$ parts of the same size. Pairs of two sets $A_i, A_j$ or two sets $B_i, B_j$ have no edges. For $i < j$ the pair $(A_i, B_j)$ has all edges, and for $i > j$ it has none. All these pairs are $\varepsilon$-regular for each $\varepsilon > 0$. The $r$ pairs $(A_i, B_i)$ are left, in both orders these are $k$ ordered pairs.
3. Take intervals $T_i$ whose lengths differ by at most 1. The irregular ordered pairs are among the $k$ pairs $(A_i, B_i)$ and $(B_i, A_i)$, and for large $n$ their weight is nearly $k \cdot \frac{1}{k^2} = \frac{1}{k}$. So the partition is $\varepsilon$-regular if $k > \frac{1}{\varepsilon}$ and $n$ is large. The smallest even number $k > \frac{1}{\varepsilon}$ is at most $\frac{1}{\varepsilon} + 2$. This is much less than the tower of @prop:szrl-tower. The half graph shows that irregular pairs are necessary, but not that many parts are necessary.
:::

::: solution exr:szrl-bipartite
Let $d_n = d(A_n, B_n) = p + o(1)$.

*(a) implies (b).* The sum of all $c(u, v)^2$ is the number of the quadruples $(u, v, x, y)$ with $u, v \in A_n$, $x, y \in B_n$ for which $ux$, $vx$, $uy$ and $vy$ are edges. Let $\delta_n n^2$ be the largest value in (a). As in the proof of @thm:szrl-quasirandom we replace the four conditions one after the other by the factor $p$. For fixed values of the two other vertices each replacement changes the sum by at most $\delta_n n^2$, and there are $n^2$ choices for these two vertices. So the sum is at most $p^4 n^4 + 4 \delta_n n^4$.

*(b) implies (c).* For $y \in B_n$ let $d(y)$ be its degree. Then
$$ \sum_{u, v} c(u, v) = \sum_{y \in B_n} d(y)^2 \ge \frac{1}{n} \, e(A_n, B_n)^2 = p^2 n^3 + o(n^3) . $$
With (b) it follows that
$$ \sum_{u, v} \big( c(u, v) - p^2 n \big)^2 \le p^4 n^4 - 2 p^2 n \cdot p^2 n^3 + p^4 n^4 + o(n^4) = o(n^4) . $$
There are $n^2$ pairs $(u, v)$, and the inequality of Cauchy and Schwarz gives (c).

*(c) implies (d).* We have $\sigma(A_n, B_n) \le \sum_{u, v} \lvert c(u, v) - p^2 n \rvert + n^2 \cdot \lvert p^2 - d_n^2 \rvert \, n = o(n^3)$. So for fixed $\varepsilon$ with $0 < \varepsilon \le 1$ and large $n$ it is at most $\frac{\varepsilon^5}{4} n^3$. By part 1 of @prop:szrl-codegree-test the pair is $\varepsilon$-regular. For $\varepsilon > 1$ every pair is.

*(d) implies (a).* Let $0 < \varepsilon \le 1$, and let $n$ be so large that the pair is $\varepsilon$-regular. Let $X \subseteq A_n$ and $Y \subseteq B_n$. If both sets have at least $\varepsilon n$ vertices, then $e(X, Y)$ and $d_n \lvert X \rvert \lvert Y \rvert$ differ by at most $\varepsilon \lvert X \rvert \lvert Y \rvert \le \varepsilon n^2$. If one set is smaller, both numbers lie between 0 and $\varepsilon n^2$. So the value in (a) is at most $\varepsilon n^2 + \lvert d_n - p \rvert n^2 \le 2 \varepsilon n^2$ for large $n$. This holds for each $\varepsilon$, so it is $o(n^2)$.
:::

::: solution exr:szrl-common-neighbors
1. A vertex $y \in B$ is a common neighbor of $\lvert N(y) \cap A \rvert^2$ ordered pairs $(u, v)$. By the inequality of Cauchy and Schwarz
$$ \sum_{u, v \in A} c(u, v) = \sum_{y \in B} \lvert N(y) \cap A \rvert^2 \ge \frac{1}{b} \, e(A, B)^2 = \frac{(dab)^2}{b} = d^2 a^2 b . $$
2. Let $S^+$ be the sum of the positive numbers among all $c(u, v) - d^2 b$, and $S^-$ the sum of the absolute values of the negative ones. The pairs with $c(u, v) \le (d^2 + \theta) b$ contribute at most $\theta b$ each to $S^+$. The at most $\theta a^2$ other pairs contribute at most $b$ each. So $S^+ \le 2 \theta a^2 b$. By part 1 $S^- \le S^+$. So $\sigma(A, B) = S^+ + S^- \le 4 \theta a^2 b = \frac{\varepsilon^5}{4} a^2 b$, and @prop:szrl-codegree-test says that $(A, B)$ is $\varepsilon$-regular.
3. For $u \in A$ let $Y_u = N(u) \cap B$. By @lem:szrl-degrees with $Y = B$ fewer than $2 \gamma a$ vertices $u$ do not satisfy $\big\lvert \lvert Y_u \rvert - db \big\rvert \le \gamma b$. They belong to fewer than $2 \gamma a^2$ ordered pairs $(u, v)$. Now let $u$ satisfy this inequality.

Let $\lvert Y_u \rvert \ge \gamma b$. By @lem:szrl-degrees with $Y = Y_u$ for all but fewer than $2 \gamma a$ vertices $v$ the number $c(u, v) = \lvert N(v) \cap Y_u \rvert$ differs from $d \lvert Y_u \rvert$ by at most $\gamma \lvert Y_u \rvert \le \gamma b$. And $d \lvert Y_u \rvert$ differs from $d^2 b$ by at most $d \gamma b \le \gamma b$. So $\lvert c(u, v) - d^2 b \rvert \le 2 \gamma b$.

Let $\lvert Y_u \rvert < \gamma b$. Then $0 \le c(u, v) \le \lvert Y_u \rvert < \gamma b$ for all $v$, and $0 \le d^2 b \le db \le \lvert Y_u \rvert + \gamma b < 2 \gamma b$. So the difference is at most $2 \gamma b$ for all $v$.

Together there are fewer than $2 \gamma a^2 + a \cdot 2 \gamma a = 4 \gamma a^2$ exceptions.
4. Let $N$ be the number of the ordered pairs with $c(u, v) > (d^2 + \theta) b$. If $N \le \theta a^2$, then $(A, B)$ is $\varepsilon$-regular by part 2. Let $N > \theta a^2$, and suppose that $(A, B)$ is $\gamma$-regular with $\gamma = \frac{\varepsilon^5}{64} = \frac{\theta}{4}$. By part 3 at most $4 \gamma a^2 = \theta a^2$ pairs have $c(u, v) > d^2 b + 2 \gamma b = \left( d^2 + \frac{\theta}{2} \right) b$. So $N \le \theta a^2$, a contradiction.
:::
