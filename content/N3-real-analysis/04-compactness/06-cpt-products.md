---
title: The finite intersection property and products
---

An open cover of a space $K$ is a family of open sets whose union is $K$. Their complements are closed sets whose intersection is empty. So compactness, a statement about open sets and unions, can be restated with closed sets and intersections. The restatement gives the compact form of nested intervals that Chapter 3 promised.

::: definition def:cpt-fip (Finite intersection property)
A family $(F_i)_{i \in I}$ of sets has the **finite intersection property** when each finite subfamily has a nonempty intersection: $F_{i_1} \cap \dots \cap F_{i_n} \ne \emptyset$ for all $i_1, \dots, i_n \in I$.
:::

::: lean def:cpt-fip
:::

The closed sets $[n, \infty)$ of $\mathbb{R}$, with $n \ge 1$, have the finite intersection property, since a finite intersection of them is the one with the largest $n$. Their intersection is empty. In $(0, 1]$ the closed sets $(0, 1/n]$ behave in the same way. Both spaces fail to be compact, and the next proposition says that this is the reason.

::: proposition prop:cpt-fip (Compactness by closed sets)
A metric space $K$ is compact exactly when each family of closed sets of $K$ with the finite intersection property has a nonempty intersection.
:::

::: proof
Let $K$ be compact, and let $(F_i)$ be a family of closed sets of $K$ with the finite intersection property. Suppose that $\bigcap_i F_i$ is empty. The sets $U_i = K \setminus F_i$ are open, and their union is $K \setminus \bigcap_i F_i = K$. A finite subcover $U_{i_1}, \dots, U_{i_n}$ gives $F_{i_1} \cap \dots \cap F_{i_n} = K \setminus (U_{i_1} \cup \dots \cup U_{i_n}) = \emptyset$. This contradicts the finite intersection property.

Conversely, let $(U_i)$ be an open cover of $K$ without a finite subcover. The sets $F_i = K \setminus U_i$ are closed. A finite intersection $F_{i_1} \cap \dots \cap F_{i_n}$ is the complement of $U_{i_1} \cup \dots \cup U_{i_n}$, which is not all of $K$, so it is nonempty. But $\bigcap_i F_i = K \setminus \bigcup_i U_i$ is empty. So the condition fails.
:::

::: lean prop:cpt-fip
:::

A nested sequence of nonempty sets has the finite intersection property, since a finite intersection of them is the smallest one among them. This gives the compact form of nested intervals.

::: corollary cor:cpt-nested-compact (Nested compact sets)
Let $K_1 \supseteq K_2 \supseteq K_3 \supseteq \cdots$ be nonempty compact sets of a metric space $X$. Then $\bigcap_n K_n$ is nonempty and compact.
:::

::: proof
Each $K_n$ is closed in $X$ by @prop:cpt-closed-bounded, so it is a closed set of the compact space $K_1$. The sets are nested and nonempty, so they have the finite intersection property. By @prop:cpt-fip, applied to the space $K_1$, their intersection is nonempty. The intersection is closed and lies in $K_1$, so it is compact by @prop:cpt-closed-subset.
:::

::: lean cor:cpt-nested-compact
:::

Compare this with Cantor's intersection theorem (@thm:cmpl-cantor-intersection). That theorem needs a complete space and diameters that tend to $0$, and it gives exactly one common point. Here compactness of the sets replaces both conditions, and the intersection can be large, as in @fig:cpt-fip. For closed bounded intervals $K_n = [a_n, b_n]$ the corollary gives the nested interval property of N1 (@prop:reals-nested-intervals) in full, without a condition on the lengths.

::: figure fig:cpt-fip {fig=n3-cpt-fip width=1}
Nested compact sets $K_1 \supseteq K_2 \supseteq K_3 \supseteq \cdots$ in the plane, each a closed elliptic disc, shaded darker as $n$ grows. Their diameters do not tend to $0$. The intersection, drawn in colour, is a whole elliptic disc and not one point.
:::

## Products of two spaces

Let $X$ and $Y$ be metric spaces, and give $X \times Y$ one of the product metrics $d_1$, $d_2$ or $d_\infty$ of @def:ms-product-metric. By @eq:ms-product-comparison the three metrics have the same convergent sequences. For $d_\infty$, the sequence $(x_n, y_n)$ converges to $(x, y)$ exactly when $x_n \to x$ in $X$ and $y_n \to y$ in $Y$, since $d_\infty$ is the larger of the two distances.

::: proposition prop:cpt-product-two (Products of two compact spaces)
If $X$ and $Y$ are compact metric spaces, then $X \times Y$ is compact for each of the three product metrics.
:::

::: proof
We show that $X \times Y$ is sequentially compact, and use @thm:cpt-sequential-equivalence. Let $(x_n, y_n)$ be a sequence in $X \times Y$. Since $X$ is sequentially compact, a subsequence $(x_{n_k})$ converges in $X$. Since $Y$ is sequentially compact, the sequence $(y_{n_k})$ has a subsequence $(y_{n_{k_j}})$ that converges in $Y$. The sequence $(x_{n_{k_j}})$ is a subsequence of a convergent sequence, so it still converges. So $(x_{n_{k_j}}, y_{n_{k_j}})$ converges in $X \times Y$.
:::

::: lean prop:cpt-product-two
:::

By induction, a product of finitely many compact spaces is compact. This gives a third proof that the cubes $[-R, R]^m$ of $\mathbb{R}^m$ are compact, as products of $m$ compact intervals.

## Countable products

For infinitely many factors, the product metrics $d_1$, $d_2$ and $d_\infty$ can take infinite values. A sum with weights that decrease fast avoids this.

::: theorem thm:cpt-countable-product (Countable products of compact spaces)
For each $n \ge 1$ let $(X_n, d_n)$ be a metric space, and let $X$ be the set of the sequences $x = (x_1, x_2, \dots)$ with $x_n \in X_n$ for each $n$. Put
$$ d(x, y) = \sum_{n=1}^{\infty} 2^{-n} \min\big(d_n(x_n, y_n), 1\big) . $$ {#eq:cpt-product-metric}

1. The function $d$ is a metric on $X$. A sequence $(x^{(k)})$ of $X$ converges to $x$ for $d$ exactly when $x^{(k)}_n \to x_n$ in $X_n$ for each $n$.
2. If each $X_n$ is compact, then $X$ is compact.
:::

::: proof
*Part 1.* The terms of the series are at most $2^{-n}$, so it converges, and $d(x, y) \le 1$. Each function $\min(d_n, 1)$ is a metric on $X_n$ by @exr:ms-truncated-metric. So the terms of the series are symmetric and satisfy the triangle inequality, and so does the sum. The sum is $0$ only when each term is $0$, that is, when $x = y$.

If $d(x^{(k)}, x) \to 0$, then $\min(d_n(x^{(k)}_n, x_n), 1) \le 2^n d(x^{(k)}, x) \to 0$, so $x^{(k)}_n \to x_n$ for each $n$. Conversely, suppose that each term converges, and let $\varepsilon > 0$. Choose $N$ with $2^{-N} < \varepsilon/2$, so that the terms with $n > N$ add up to less than $\varepsilon/2$. For each $n \le N$ there is a $k_n$ with $d_n(x^{(k)}_n, x_n) < \varepsilon/2$ for $k \ge k_n$. For $k \ge \max(k_1, \dots, k_N)$ the first $N$ terms add up to less than $\tfrac{\varepsilon}{2} \sum_{n \le N} 2^{-n} < \varepsilon/2$. So $d(x^{(k)}, x) < \varepsilon$.

*Part 2.* Let $(x^{(k)})$ be a sequence in $X$. We find a subsequence along which each coordinate converges. Since $X_1$ is sequentially compact, there is an infinite set $N_1$ of indices along which the first coordinates $x^{(k)}_1$ converge. Since $X_2$ is sequentially compact, there is an infinite set $N_2 \subseteq N_1$ along which the second coordinates converge as well. Going on, we get infinite sets $N_1 \supseteq N_2 \supseteq \cdots$, where along $N_n$ the coordinates $1, \dots, n$ converge.

Now take the diagonal. Choose $k_1 \in N_1$, and $k_{j+1} \in N_{j+1}$ with $k_{j+1} > k_j$. For a fixed $n$, the indices $k_j$ with $j \ge n$ lie in $N_n$ and increase. So the sequence $(x^{(k_j)}_n)_{j \ge n}$ is a subsequence of the convergent sequence of $n$-th coordinates along $N_n$, and it converges. By part 1, $(x^{(k_j)})$ converges in $X$. So $X$ is sequentially compact, and compact by @thm:cpt-sequential-equivalence.
:::

The proof of part 2 is the diagonal argument of Cantor in a new use. In F1 it built a sequence of digits that differs from each sequence of a list (@thm:cantor-diagonal). Here it builds one subsequence that serves all coordinates at once. The finite-dimensional proof of @prop:cpt-rm-sequential passed to a new subsequence for each coordinate and stopped after $m$ steps. The diagonal does all the infinitely many steps in one sequence.

::: example ex:cpt-products (Compact products)
1. The set $\{0, 1\}^{\mathbb{N}}$ of the infinite sequences of 0s and 1s, with $d(\sigma, \tau) = \sum_n 2^{-n} |\sigma_n - \tau_n|$, is compact. Each factor $\{0, 1\}$ is finite, so compact. Two sequences that agree in their first $n$ terms are at distance at most $2^{-n}$. @sec:cpt-cantor-set finds a copy of this space inside $[0, 1]$.
2. The set $[0, 1]^{\mathbb{N}}$ of all sequences with terms in $[0, 1]$ is compact for the metric @eq:cpt-product-metric. It does not lie in $\ell^2$, and in it the unit vectors $e^{(n)}$ converge to $0$, since each coordinate does.
3. The Hilbert cube is the product of the intervals $[0, 1/n]$. On it, the metric @eq:cpt-product-metric and the metric $d_2$ of $\ell^2$ have the same convergent sequences (@exr:cpt-hilbert-diagonal). This gives a second proof of @prop:cpt-hilbert-cube.
:::

The theorem of Tychonoff in G1 says that any product of compact spaces is compact, for a suitable notion of open sets on the product. With uncountably many factors there is no metric, and the proof needs the axiom of choice in place of the diagonal.

::: check chk:cpt-products
1. Show that the closed sets $F_n = \{ x \in \ell^2 : d_2(x, 0) \le 1, \ x_1 = \dots = x_n = 0 \}$ are nested and nonempty. What is their intersection?
2. In $\ell^2$, let $G_n = \{ e^{(k)} : k \ge n \}$. Show that the sets $G_n$ are closed, bounded, nested and nonempty, and that their intersection is empty. Why does this not contradict @cor:cpt-nested-compact?
3. In $\{0, 1\}^{\mathbb{N}}$, what is the distance between the sequences $0, 0, 0, \dots$ and $1, 1, 1, \dots$? Between $\sigma$ and the sequence that differs from $\sigma$ only in place $n$?
:::
