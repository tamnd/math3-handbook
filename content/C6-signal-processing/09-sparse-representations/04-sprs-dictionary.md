---
title: Dictionaries, spark and coherence
---

A record can hold a few clicks and a few tones together. Neither the samples nor the Fourier basis gives a short description of it. The $2m$ vectors of both bases together do.

::: definition def:sprs-dictionary (Dictionary)
A dictionary of $\mathbb{K}^m$ is a matrix $A = (a_1 \ \dots \ a_N)$ whose columns have norm $1$ and span $\mathbb{K}^m$. It is a **redundant dictionary** if $N > m$. A representation of $y \in \mathbb{K}^m$ is a vector $x \in \mathbb{K}^N$ with $Ax = y$. The sparsest representations are the solutions of the problem
$$ \text{minimize } \lVert x \rVert_0 \quad \text{subject to} \quad Ax = y . $$ {#eq:sprs-l0}
:::

The columns of a dictionary are also called its *atoms*. For $N > m$ the null space of $A$ has the dimension $N - m > 0$, so each $y$ has infinitely many representations. For example, let the columns be $(1, 0)$, $(0, 1)$ and $\frac{1}{\sqrt2}(1, 1)$. The vector $(2, 2)$ has the representations $(2, 2, 0)$, $(0, 0, 2\sqrt2)$ and $(1, 1, \sqrt2)$, among others. The second one is the sparsest.

::: remark rem:sprs-frame (Dictionaries and frames)
A finite family that spans $\mathbb{K}^m$ is a frame in the sense of Section 6.4. The theory of frames computes one good representation of each $y$ by a linear formula, with the canonical dual frame. That representation has the smallest Euclidean norm, and it is seldom sparse.
:::

## When is a sparse representation unique?

Two representations $x$ and $z$ of the same $y$ differ by a vector of the null space. So the question is how sparse a nonzero vector of the null space can be.

::: definition def:sprs-spark (Spark)
Let $A$ be an $m \times N$ matrix with $N > m$. The **spark of a matrix** $A$ is the smallest number of linearly dependent columns of $A$. In other words, it is the smallest $\lVert v \rVert_0$ of a vector $v \ne 0$ with $Av = 0$. We write $\operatorname{spark}(A)$ for it.
:::

Any $m + 1$ columns are dependent, so $\operatorname{spark}(A) \le m + 1$. If no column is $0$, then $\operatorname{spark}(A) \ge 2$, and the value is $2$ exactly when two columns are parallel. The rank is the largest number of independent columns that we can choose. For the spark, each choice of fewer columns must be independent. To find it from the definition we would test all sets of columns, and there are too many of them. The next number needs only the products of pairs.

::: definition def:sprs-coherence (Mutual coherence)
The **mutual coherence** of a dictionary $A$ is
$$ \mu(A) = \max_{i \ne j} |\langle a_i, a_j \rangle| . $$ {#eq:sprs-coherence}
:::

We write $\mu$ when the dictionary is fixed. By the Cauchy-Schwarz inequality (@thm:cauchy-schwarz), $0 \le \mu \le 1$. For $N > m$ we have $\mu > 0$, since $\mathbb{K}^m$ holds at most $m$ orthonormal vectors. The products of all pairs are the entries of $A^* A$, so $\mu$ costs about $mN^2$ operations. In the example with three columns, $\operatorname{spark}(A) = 3$ and $\mu = \frac{1}{\sqrt2}$.

::: lemma lem:sprs-null-vector (Vectors of the null space are spread out)
Let $A$ be a dictionary with coherence $\mu$, and let $Av = 0$. Then for each $i$
$$ |v_i| \le \frac{\mu}{1 + \mu} \, \lVert v \rVert_1 . $$ {#eq:sprs-null-vector}
:::

::: proof
Since $\langle a_i, a_i \rangle = 1$,
$$ 0 = \langle a_i, Av \rangle = v_i + \sum_{j \ne i} \langle a_i, a_j \rangle v_j . $$
So $|v_i| \le \mu \sum_{j \ne i} |v_j| = \mu (\lVert v \rVert_1 - |v_i|)$. Solve this for $|v_i|$.
:::

::: theorem thm:sprs-uniqueness (Unique sparse representations)
Let $A$ be a redundant dictionary with coherence $\mu$.

1. If $\lVert x \rVert_0 < \frac12 \operatorname{spark}(A)$ and $y = Ax$, then every other representation $z$ of $y$ has $\lVert z \rVert_0 > \lVert x \rVert_0$.
2. If $2k \ge \operatorname{spark}(A)$, then two different $k$-sparse vectors have the same image under $A$.
3. $\operatorname{spark}(A) \ge 1 + \frac1\mu$.

So a representation with fewer than $\frac12 \big( 1 + \frac1\mu \big)$ nonzero entries is the only sparsest one.
:::

::: proof
Part 1. Let $Az = Ax$ and $z \ne x$. Then $z - x$ is a nonzero vector of the null space, so
$$ \operatorname{spark}(A) \le \lVert z - x \rVert_0 \le \lVert z \rVert_0 + \lVert x \rVert_0 < \lVert z \rVert_0 + \tfrac12 \operatorname{spark}(A) . $$
Hence $\lVert z \rVert_0 > \frac12 \operatorname{spark}(A) > \lVert x \rVert_0$.

Part 2. Let $Av = 0$ with $v \ne 0$ and $\lVert v \rVert_0 = \operatorname{spark}(A) \le 2k$. Split the support of $v$ into two disjoint sets with at most $k$ elements each, and let $v = x - z$ with $x$ and $z$ supported on these two sets. Then $x \ne z$ and $Ax = Az$.

Part 3. Let $v \ne 0$ with $Av = 0$ and $s = \lVert v \rVert_0 = \operatorname{spark}(A)$. Add @eq:sprs-null-vector over the $s$ indices of the support: $\lVert v \rVert_1 \le \frac{s \mu}{1 + \mu} \lVert v \rVert_1$. So $s \ge \frac{1 + \mu}{\mu}$. The last claim follows from parts 1 and 3.
:::

So a small coherence is good. How small can it be? In a space of fixed dimension many unit vectors cannot be nearly orthogonal in pairs.

::: proposition prop:sprs-welch (Welch bound)
A dictionary with $N \ge 2$ columns in $\mathbb{K}^m$ satisfies the **Welch bound**
$$ \mu(A) \ge \sqrt{\frac{N - m}{m (N - 1)}} . $$ {#eq:sprs-welch}
:::

The idea is to compute the trace of $G^2$ for the matrix $G = A^*A$ in two ways. Its entries give at most $N + N(N - 1)\mu^2$. The matrix has at most $m$ nonzero eigenvalues with the sum $N$, which gives at least $\frac{N^2}{m}$. @exr:sprs-welch asks for the details.

Three unit vectors in the plane at angles of $120$ degrees have $\mu = \frac12$, and @eq:sprs-welch gives $\sqrt{\frac{1}{2 \cdot 2}} = \frac12$. So the bound can be attained. For $m = 64$ and $N = 128$ it is $\sqrt{\frac{1}{127}} = 0.0887$.

::: example ex:sprs-spikes-cosines (Spikes and cosines)
Let the columns be the unit vectors $e_0, \dots, e_{m-1}$ of $\mathbb{R}^m$ and the vectors
$$ c_k(n) = \sqrt{\tfrac2m} \cos\!\Big( \frac{\pi k (n + \frac12)}{m} \Big) \quad (1 \le k < m) , \qquad c_0(n) = \tfrac{1}{\sqrt m} . $$ {#eq:sprs-cosines}
The vectors $c_k$ form an orthonormal basis of $\mathbb{R}^m$, the cosine basis that Section 8.3 uses for pictures. So the only products that matter are $\langle e_n, c_k \rangle = c_k(n)$. The largest size is $\mu = \sqrt{\frac2m} \cos \frac{\pi}{2m}$, at $n = 0$ and $k = 1$ among other places. @fig:sprs-coherence shows $m = 16$, where $\mu = 0.35185$.

For $m = 64$, $\mu = 0.17672$ and $\frac12 (1 + \frac1\mu) = 3.33$. So a representation with at most $3$ nonzero entries is the only sparsest one.
:::

::: figure fig:sprs-coherence {fig=c6-sprs-coherence width=0.62}
The sizes $|\langle e_n, c_k \rangle|$ for the spikes and the cosines in $\mathbb{R}^{16}$. A dark cell is a large product. No product exceeds $0.352$.
:::

::: check chk:sprs-dictionary
1. A dictionary contains $a$ and $-a$. What are its coherence and its spark?
2. Why can @eq:sprs-l0 have a solution that is not unique although the spark is $m + 1$?
3. A dictionary has $\mu = 0.1$. Up to which $k$ does @thm:sprs-uniqueness promise uniqueness?
4. Can $\mathbb{R}^{10}$ have a dictionary with $100$ columns and $\mu = 0.2$?
:::
