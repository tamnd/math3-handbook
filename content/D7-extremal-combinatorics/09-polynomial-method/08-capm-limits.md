---
title: What the method cannot do
---

## Three different sets

The upper bound $2.7552$ and the lower bound $2.2202$ for the limit $\gamma$ are far from each other. Can a more careful use of slice rank bring the upper bound down? There is a reason to doubt it. The proof does not use that the three points of a line come from the same set.

::: definition def:capm-three-colors (Tri-colored sum-free set)
Let $n \ge 1$. A [tri-colored sum-free set]{.idx} in $\mathbb{F}_3^n$ of size $N$ is a list of $N$ triples $(x_i, y_i, z_i)$ of points of $\mathbb{F}_3^n$ such that for all $i, j, k \in \{1, \dots, N\}$
$$ x_i + y_j + z_k = 0 \iff i = j = k . $$
:::

A cap $A$ gives such a list with the triples $(a, a, a)$ for $a \in A$, by @eq:capm-all-equal. So the largest size of such a list is at least $c(n)$. The upper bound is the same.

::: proposition prop:capm-three-colors (The same bound with three colors)
A tri-colored sum-free set in $\mathbb{F}_3^n$ has size at most $3 M(n) \le 3 \cdot 2.7552^n$.
:::

::: proof
With $T$ from @eq:capm-line-polynomial let $S(i, j, k) = T(x_i, y_j, z_k)$ on $\{1, \dots, N\}^3$. This function is 1 for $i = j = k$ and 0 otherwise. By @lem:capm-diagonal its slice rank is $N$. By @lem:capm-low-degree the polynomial $T$ is on $\mathbb{F}_3^n \times \mathbb{F}_3^n \times \mathbb{F}_3^n$ a sum of at most $3M(n)$ slices. We put in $x_i$, $y_j$ and $z_k$, and each slice becomes a slice in $i, j, k$. So $N \le 3 M(n)$.
:::

::: remark rem:capm-sharp (For three colors the base is right)
R. Kleinberg, W. Sawin and D. Speyer studied how large such lists can be [@kleinberg2018]. Together with a result of L. Pebody [@pebody2018] their work shows that the base cannot be improved. Let $\theta = 2.75510\ldots$ be the minimum of $u^{-2/3}(1 + u + u^2)$ for $0 < u \le 1$. For each $\delta > 0$ and all large $n$ there is a tri-colored sum-free set in $\mathbb{F}_3^n$ of size at least $(\theta - \delta)^n$. We state this without proof.
:::

So a proof that gives a smaller base for caps must use that the three sets are equal. The slice rank of the function $T$ on a cap is exactly $\lvert A \rvert$, but the way to bound it from above sees only the polynomial.

## Four points in progression

The method also fails for longer patterns. Let $p \ge 5$ be a prime. Four points $x, y, z, w \in \mathbb{F}_p^n$ in progression satisfy the two equations $x - 2y + z = 0$ and $y - 2z + w = 0$. A product as in @eq:capm-line-polynomial must check both equations in each coordinate. The factor for one coordinate is
$$ \big( 1 - (x_i - 2y_i + z_i)^{p-1} \big) \big( 1 - (y_i - 2z_i + w_i)^{p-1} \big) , $$
so the total degree is $2(p-1)n$. In four groups we have one of degree at most $\frac{(p-1)n}{2}$. But this is the mean degree of the monomials with exponents at most $p - 1$. By the symmetry $\alpha_i \mapsto p - 1 - \alpha_i$ at least half of all $p^n$ monomials have at most this degree. The bound is then at least $4 \cdot \frac{p^n}{2}$, which is more than the number of all points. It is the same problem as for sunflowers with four petals in @sec:capm-sunflowers.

::: pitfall pit:capm-method-and-truth (A limit of a method is not a lower bound)
@rem:capm-sharp does not say that there are caps with $2.75^n$ points. It says that one kind of proof cannot give a smaller base. The known caps are much smaller, and the true limit $\gamma$ may be near $2.23$, near $2.7551$ or between them.
:::

## The state of the question

@fig:capm-rates shows the bounds for $\gamma$ over the years. For a long time the upper bounds came from Fourier analysis. R. Meshulam proved in 1995 that $c(n) \le \frac{C \cdot 3^n}{n}$ with an absolute constant $C$ [@meshulam1995]. M. Bateman and N. Katz improved this in 2012 to $\frac{C \cdot 3^n}{n^{1 + \varepsilon}}$ with some fixed $\varepsilon > 0$ [@batemankatz2012]. Both bounds have the rate 3 in the limit, so they do not show $\gamma < 3$.

::: figure fig:capm-rates {fig=d7-capm-rates width=1}
Bounds for the limit $\gamma$ of the rates, by the year of the journal article. (a) The upper bound falls from $3$ to $2.7552$ in 2017. The gray area lies between the two bounds. (b) The lower bounds $2.2173$ of 2004, $2.2180$ of 2023 and $2.2202$ of 2024 on a finer scale. The hollow point is the claim $2.2203$ of a preprint of 2025. The claim $2.2304$ of 2026 is above the scale of (b).
:::

At the time of writing, the best lower bound in a refereed article is $2.2202$ [@romeraparedes2024]. A preprint by Y. Zhai and others of August 11, 2025 claims $2.2203$ [@zhai2025], again by a search with a language model. A preprint by P. Hametner and F. Tyrrell of June 10, 2026 claims that the rate of a single cap is never equal to $\gamma$ [@hametnertyrrell2026]. The reason is that some cap in a higher dimension always has a better rate. A preprint by Z. Lu of November 23, 2026 claims more, and its second version of December 16, 2026 gives $\gamma > 2.230431461$ [@lu2026]. These three preprints are not refereed at the time of writing, and we use none of them. The true value of $\gamma$ between $2.2202$ and $2.7552$ is not known.

For subsets of $\{1, \dots, N\}$ without three terms in progression the situation is different. The analog of a bound $N^{1 - \delta}$ is false there, because of the sets of Behrend (@eq:rmvl-behrend). D8 Additive Combinatorics treats this question. In D23 polynomials of low degree appear again, for points and lines in the plane and in space.

::: check chk:capm-limits
1. Write the condition of @def:capm-three-colors for $N = 2$ as a list of 8 statements. Find such a list of 2 triples for $n = 1$.
2. Why can the proof of @thm:capm-ellenberg-gijswijt not give the bound $2.7^n$ for all large $n$, if we change only the way to group the monomials?
3. Which bound for $c(n)^{1/n}$ follows from $c(n) \le \frac{C \cdot 3^n}{n}$?
:::
