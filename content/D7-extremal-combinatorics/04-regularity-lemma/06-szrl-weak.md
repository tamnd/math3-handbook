---
title: A weak form with few parts
---

The tower comes from a strong demand: almost every single pair of parts must be regular. Often less is enough. For example, to find the largest cut of a dense graph with a small error, we only need to know $e(X, Y)$ for all pairs of large sets $X, Y \subseteq V$. The next lemma gives this with a number of parts that is not a tower.

## Sums over all pairs of sets

A partition $\mathcal{P} = \{V_1, \dots, V_k\}$ predicts the number $e(X, Y)$. If each block were an even gray, then $V_i \cap X$ and $V_j \cap Y$ would have $d(V_i, V_j) \, \lvert V_i \cap X \rvert \, \lvert V_j \cap Y \rvert$ pairs that are edges. So the prediction is
$$ e_{\mathcal{P}}(X, Y) = \sum_{i=1}^k \sum_{j=1}^k d(V_i, V_j) \, \lvert V_i \cap X \rvert \, \lvert V_j \cap Y \rvert . $$ {#eq:szrl-prediction}

::: theorem thm:szrl-weak (Weak regularity lemma of Frieze and Kannan)
Let $0 < \varepsilon \le 1$. Every graph with $n \ge 1$ vertices has a partition $\mathcal{P}$ of its vertex set $V$ into at most $4^{1/\varepsilon^2}$ parts such that
$$ \lvert e(X, Y) - e_{\mathcal{P}}(X, Y) \rvert \le \varepsilon n^2 $$
for all sets $X, Y \subseteq V$ at the same time.
:::

::: proof
Plan: the energy grows again, but now a single bad pair $(X, Y)$ is a witness for the whole partition. We cut all parts by $X$ and by $Y$, so the number of parts grows only by the factor 4, and the energy grows by $\varepsilon^2$.

Let $\mathcal{P}$ be a partition, and let $X, Y \subseteq V$ with $\lvert e(X, Y) - e_{\mathcal{P}}(X, Y) \rvert > \varepsilon n^2$. Let $\mathcal{Q}$ consist of the nonempty sets among
$$ V_i \cap X \cap Y, \quad (V_i \cap X) \setminus Y, \quad (V_i \cap Y) \setminus X, \quad V_i \setminus (X \cup Y) , $$
for all $i$. For vertices $u, v$ let $p(u, v) = d(V_i, V_j)$ if $u \in V_i$ and $v \in V_j$, and let $p'(u, v)$ be the same number for the parts of $\mathcal{Q}$. Then $e_{\mathcal{P}}(X, Y)$ is the sum of $p(u, v)$ over all $(u, v) \in X \times Y$. Since $X$ and $Y$ are unions of parts of $\mathcal{Q}$, the sum of $p'(u, v)$ over $X \times Y$ is $e(X, Y)$. By @lem:szrl-energy-pair, applied to all pairs of parts of $\mathcal{P}$,
$$ q(\mathcal{Q}) - q(\mathcal{P}) = \frac{1}{n^2} \sum_{u, v \in V} \big( p'(u, v) - p(u, v) \big)^2 . $$ {#eq:szrl-energy-distance}
We keep only the terms with $(u, v) \in X \times Y$ and use the inequality of Cauchy and Schwarz (@thm:cauchy-schwarz):
$$ q(\mathcal{Q}) - q(\mathcal{P}) \ge \frac{1}{n^2} \cdot \frac{\big( e(X, Y) - e_{\mathcal{P}}(X, Y) \big)^2}{\lvert X \rvert \, \lvert Y \rvert} > \frac{1}{n^2} \cdot \frac{\varepsilon^2 n^4}{n^2} = \varepsilon^2 . $$

Start with the partition into one part and repeat this step as long as there is a bad pair $(X, Y)$. After $s$ steps the energy is at least $s \varepsilon^2$. It is at most 1, so $s \le \frac{1}{\varepsilon^2}$. The process stops with a partition without a bad pair. It has at most $4^s \le 4^{1/\varepsilon^2}$ parts.
:::

This is the **weak regularity lemma**. For $\varepsilon = \frac{1}{4}$ there are at most 16 steps, and at most $4^{16} = 4\,294\,967\,296$ parts. This is still a large number, but it can be written down. The bound of @prop:szrl-tower for the same $\varepsilon$ is a tower with more than 1000 floors.

## A sum of few rectangles

The parts of $\mathcal{P}$ in the proof are made from at most $\frac{2}{\varepsilon^2}$ sets $X$ and $Y$. We can use these sets directly and avoid the partition. A *rectangle* is a function on $V \times V$ that has a constant value $c$ on $X \times Y$ and the value 0 outside.

::: proposition prop:szrl-rectangles (A sum of few rectangles)
Let $0 < \varepsilon \le 1$, and let $G$ be a graph with $n \ge 1$ vertices. There are $s \le \frac{1}{\varepsilon^2}$ real numbers $c_1, \dots, c_s$ and sets $X_1, Y_1, \dots, X_s, Y_s \subseteq V$ such that
$$ \Big\lvert e(X, Y) - \sum_{t=1}^s c_t \, \lvert X \cap X_t \rvert \, \lvert Y \cap Y_t \rvert \Big\rvert \le \varepsilon n^2 \quad \text{for all } X, Y \subseteq V . $$
:::

::: proof
For a real function $f$ on $V \times V$ let $f(X, Y)$ be the sum of its values on $X \times Y$, and let $\lVert f \rVert^2$ be the sum of all $f(u, v)^2$. Let $f_0(u, v) = 1$ if $uv$ is an edge and $0$ otherwise. Then $\lVert f_0 \rVert^2 \le n^2$. Suppose that $\lvert f_t(X, Y) \rvert > \varepsilon n^2$ for some sets $X$ and $Y$. Let $c = \frac{f_t(X, Y)}{\lvert X \rvert \, \lvert Y \rvert}$ be the mean of $f_t$ on $X \times Y$, and let $f_{t+1}$ be $f_t$ minus the rectangle with the value $c$ on $X \times Y$. Then
$$ \lVert f_{t+1} \rVert^2 = \lVert f_t \rVert^2 - 2c \, f_t(X, Y) + c^2 \lvert X \rvert \, \lvert Y \rvert = \lVert f_t \rVert^2 - \frac{f_t(X, Y)^2}{\lvert X \rvert \, \lvert Y \rvert} < \lVert f_t \rVert^2 - \varepsilon^2 n^2 . $$
So there are at most $\frac{1}{\varepsilon^2}$ steps. At the end $\lvert f_s(X, Y) \rvert \le \varepsilon n^2$ for all $X$ and $Y$, and $f_0 - f_s$ is the sum of the $s$ rectangles.
:::

@fig:szrl-weak shows the first five steps for the graph of the opening. The rectangles overlap, so five of them give more than five shades.

::: figure fig:szrl-weak {fig=d7-szrl-weak width=1}
The graph of @fig:szrl-opening and its approximation by five rectangles. (a) The matrix, with the vertices in the order of their groups. (b) The sum of the five rectangles, darker for larger values. In each step the program looks for sets $X$ and $Y$ with a large $\lvert f_t(X, Y) \rvert$ by a search that improves $X$ and $Y$ in turn. (c) The sum $\lVert f_t \rVert^2 / n^2$ after $t$ steps. It starts at $0.472$, the density of the graph.
:::

::: pitfall pit:szrl-weak-is-weak (What the weak lemma does not say)
The error $\varepsilon n^2$ is small compared with the whole matrix, but not compared with a single block. If $\mathcal{P}$ has $k$ parts and $k > \frac{1}{\sqrt{\varepsilon}}$, then a block has about $\frac{n^2}{k^2} < \varepsilon n^2$ cells. The lemma says nothing about such a block. In particular its pairs do not have to be regular, and the weak lemma does not give the removal lemma by the proof of @sec:szrl-regularity.
:::

::: check chk:szrl-weak
1. How many parts and how many rectangles do @thm:szrl-weak and @prop:szrl-rectangles give for $\varepsilon = \frac{1}{2}$?
2. Let $\mathcal{P}$ be an $\varepsilon$-regular partition. Show that $\lvert e(X, Y) - e_{\mathcal{P}}(X, Y) \rvert \le 2 \varepsilon n^2$ for all $X, Y \subseteq V$.
3. Why is $e_{\mathcal{P}}(V, V) = e(V, V)$ for each partition $\mathcal{P}$?
:::
