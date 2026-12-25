---
title: Random matrices do it
---

How do we find a matrix with a small constant $\delta_{2k}$? For a given matrix the constant is hard to compute. But we can prove that nearly all matrices of a random kind are good. The proof has three steps: one vector, then one subspace, then all sets of $k$ columns.

In this section $A$ is a real $m \times N$ matrix whose entries are independent normal variables with the mean $0$ and the variance $\frac1m$.

## One vector

Fix $x \in \mathbb{R}^N$ with $\lVert x \rVert = 1$. Each entry of $Ax$ is a sum $\sum_j a_{ij} x_j$ of independent normal variables, so it is normal with the mean $0$ and the variance $\frac1m \sum_j x_j^2 = \frac1m$. Therefore $\lVert Ax \rVert^2$ is the mean of $m$ independent squares of standard normal variables, and its expectation is $1$.

::: lemma lem:cpsr-concentration (Concentration) {lean="none: the concentration of the norm of a Gaussian vector needs the moment generating function of the chi-squared law and a Chernoff bound, which Mathlib does not combine"}
Let $\lVert x \rVert = 1$ and $0 < t < 1$. Then
$$ \mathbb{P}\big( \big| \lVert Ax \rVert^2 - 1 \big| \ge t \big) \le 2 \exp\Big( -m \Big( \frac{t^2}{4} - \frac{t^3}{6} \Big) \Big) . $$ {#eq:cpsr-concentration}
:::

The proof is Chernoff's method (@thm:chernoff-bound). For a standard normal variable $g$ the moment generating function of $g^2$ is $(1 - 2\lambda)^{-1/2}$ for $\lambda < \frac12$. One multiplies $m$ of these and chooses a good $\lambda$ for each of the two sides (@exr:cpsr-concentration). @fig:cpsr-concentration compares the bound with an experiment.

::: figure fig:cpsr-concentration {fig=c6-cpsr-concentration width=0.95}
Left: a histogram of $\lVert Ax \rVert^2$ for one unit vector $x$ and $10\,000$ random matrices with $m = 64$ rows. Right: the share of matrices with $\big| \lVert Ax \rVert^2 - 1 \big| \ge t$ (solid) and the bound of the lemma (dashed), on a logarithmic scale.
:::

At $t = 0.4$ the share is $0.026$ and the bound is $0.306$. The bound is not sharp, but it falls exponentially in $m$, and this is what we need.

## One subspace

For a set $S$ of $s$ columns we must control all unit vectors with the support in $S$ at once, and there are infinitely many. But $\lVert Ax \rVert$ changes little when $x$ changes little. So a finite net is enough.

::: lemma lem:cpsr-net (Nets on the sphere) {lean="none: the net on the sphere needs a volume comparison of balls in R^s for a maximal separated set, which Mathlib does not give in this form"}
Let $0 < \rho \le 1$. There is a set $Q$ of at most $\big( 1 + \frac2\rho \big)^s$ points of the unit sphere of $\mathbb{R}^s$, such that each point of the sphere has a distance less than $\rho$ from a point of $Q$.
:::

The set $Q$ is a net in the sense of @def:cpt-epsilon-net. For the proof one takes as many points as possible with distances of at least $\rho$ between any two. The balls of radius $\frac\rho2$ around them are disjoint, and they lie in a ball of radius $1 + \frac\rho2$. A comparison of the volumes gives the number (@exr:cpsr-net). @fig:cpsr-net shows the plane case.

::: figure fig:cpsr-net {fig=c6-cpsr-net width=0.5}
A net with $\rho = \frac12$ on the unit circle. Its $12$ points have distances of at least $\rho$, so the circles of radius $\frac\rho2$ around them do not overlap. All of them lie in the dashed circle of radius $1 + \frac\rho2$. The lemma allows $25$ points.
:::

::: lemma lem:cpsr-subspace (From the net to the subspace) {lean="none: the bound on the operator norm from the values on a net needs the spectral theorem for a symmetric matrix and a nearest net point, which has no short proof from Mathlib"}
Let $B$ be a symmetric $s \times s$ matrix, and let $Q$ be a net as in @lem:cpsr-net with $\rho = \frac14$. If $|\langle q, Bq \rangle| \le \frac\delta2$ for all $q \in Q$, then $\lVert B \rVert \le \delta$.
:::

::: proof
By the spectral theorem there is a unit vector $u$ with $|\langle u, Bu \rangle| = \lVert B \rVert$. Choose $q \in Q$ with $\lVert u - q \rVert < \frac14$. Then
$$ \langle u, Bu \rangle = \langle q, Bq \rangle + \langle u - q, Bu \rangle + \langle q, B(u - q) \rangle , $$
so $\lVert B \rVert \le \frac\delta2 + 2 \cdot \frac14 \lVert B \rVert$. Hence $\frac12 \lVert B \rVert \le \frac\delta2$.
:::

## All sets of columns

::: theorem thm:cpsr-gaussian (Normal matrices have small isometry constants) {lean="none: the isometry constants of Gaussian matrices need the concentration lemma, the nets and a union bound over all supports, which the Lean files do not state"}
Let $1 \le s \le N$, $0 < \delta < 1$ and $0 < \eta < 1$. If
$$ m \ge \frac{24}{\delta^2} \Big( s \log \frac{9eN}{s} + \log \frac2\eta \Big) , $$ {#eq:cpsr-rows}
then $\delta_s \le \delta$ with probability at least $1 - \eta$.
:::

::: proof
Let $S$ be a set of $s$ indices, and let $B = A_S^{\mathsf T} A_S - I$. For a vector $x$ with the support in $S$ and $\lVert x \rVert = 1$ we have $\langle x_S, B x_S \rangle = \lVert Ax \rVert^2 - 1$. So $\delta_s \le \delta$ means that $\lVert B \rVert \le \delta$ for every $S$.

Take a net $Q$ with $\rho = \frac14$ on the unit sphere of $\mathbb{R}^s$. It has at most $9^s$ points. For one point, @lem:cpsr-concentration with $t = \frac\delta2$ bounds the probability of $|\langle q, Bq \rangle| > \frac\delta2$ by
$$ 2 \exp\Big( -m \Big( \frac{\delta^2}{16} - \frac{\delta^3}{48} \Big) \Big) \le 2 \exp\Big( - \frac{m \delta^2}{24} \Big) , $$ {#eq:cpsr-one-point}
because $\frac{\delta^3}{48} \le \frac{\delta^2}{48}$. If the bound holds at all points of $Q$, then $\lVert B \rVert \le \delta$ by @lem:cpsr-subspace.

There are $\binom Ns$ sets $S$, and $\binom Ns \le \frac{N^s}{s!} \le \big( \frac{eN}{s} \big)^s$, since $e^s \ge \frac{s^s}{s!}$. By the union bound (@thm:union-bound),
$$ \mathbb{P}(\delta_s > \delta) \le \Big( \frac{eN}{s} \Big)^s \cdot 9^s \cdot 2 \exp\Big( -\frac{m\delta^2}{24} \Big) . $$
By @eq:cpsr-rows we have $\frac{m \delta^2}{24} \ge s \log \frac{9eN}{s} + \log \frac2\eta$, and the right side is at most $\eta$.
:::

With $s = 2k$ and $\delta < \frac13$ this meets the hypothesis of the milestone. Fix $\delta$ and $\eta$, and let $2k \le N$. Then $m \ge C k \log \frac Nk$ random measurements are enough for all $k$-sparse vectors, with probability at least $1 - \eta$. The constant $C$ depends only on $\delta$ and $\eta$. The number of measurements is proportional to the number $k$ of the unknown values, and the length $N$ enters only through its logarithm.

::: example ex:cpsr-rows (What the proof asks for, and what is needed)
Let $N = 256$, $k = 8$ and $\eta = 0.01$. For $\delta = \frac13$ the condition @eq:cpsr-rows with $s = 16$ asks for $m \ge 21\,777$. This is $85$ times $N$, and the theorem says nothing about our $64 \times 256$ matrix. Even with the best condition $\delta = \frac{1}{\sqrt2}$ of @sec:cpsr-stable it asks for $4840$ rows.

For large $N$ the theorem becomes useful. Let $N = 10^6$, $k = 10$ and $\delta = \frac13$. Then it asks for $61\,698$ rows, which is $6$ percent of $N$.

An experiment asks an easier question. For each $m$ we draw $200$ pairs of a random matrix and a random vector with $8$ nonzero entries, as in @ex:cpsr-vector, and count how often basis pursuit finds the vector.

| $m$ | 16 | 24 | 32 | 40 | 48 | 56 | 64 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| vectors found, of $200$ | 0 | 2 | 43 | 140 | 195 | 200 | 200 |

With $m = 56$, which is $7k$, all vectors come back (@fig:cpsr-experiment).
:::

::: figure fig:cpsr-experiment {fig=c6-cpsr-experiment width=0.7}
The share of $200$ random vectors with $8$ nonzero entries in $\mathbb{R}^{256}$ that basis pursuit finds from $m$ random measurements.
:::

There are three reasons for the large difference. The bounds for the net and for the union are generous. The theorem speaks about all vectors, and the experiment about random ones. And a small isometry constant is sufficient for the null space property but not necessary. The form $k \log \frac Nk$ is right, as the next section shows, but the constant from the proof is not.

## Other random matrices

Normal variables are not essential. A machine with two states can use random signs.

::: proposition prop:cpsr-signs (Random signs) {lean="none: the concentration for random signs needs a bound on the moment generating function of a Rademacher chaos, which Mathlib does not have"}
Let the entries of $A$ be independent, with the values $\frac{1}{\sqrt m}$ and $-\frac{1}{\sqrt m}$, each with the probability $\frac12$. Let $\lVert x \rVert = 1$ and $0 < t \le \frac12$. Then
$$ \mathbb{P}\big( \big| \lVert Ax \rVert^2 - 1 \big| \ge t \big) \le 2 \exp\Big( - \frac{m t^2}{6} \Big) . $$ {#eq:cpsr-signs}
Consequently @thm:cpsr-gaussian holds for these matrices too, with the same condition @eq:cpsr-rows.
:::

The second claim follows from the first one: with $t = \frac\delta2$ the bound is $2 \exp(-\frac{m\delta^2}{24})$, the right side of @eq:cpsr-one-point, and the rest of the proof uses nothing else about the entries. For the first claim let $Z = \sum_j x_j \varepsilon_j$ with independent random signs $\varepsilon_j$. The even moments of $Z$ are at most those of a standard normal variable, and this gives the upper tail. For the lower tail one needs only $\mathbb{E} Z^2 = 1$ and $\mathbb{E} Z^4 \le 3$ (@exr:cpsr-signs) [@achlioptas2003].

## Signals that are sparse in another basis

A photograph is not sparse as a list of gray values, but its wavelet coefficients are nearly sparse. Let $f = Bx$ with an orthogonal matrix $B$ and a $k$-sparse vector $x$. We measure $f$ by a random matrix $A$. The data are $y = Af = (AB) x$, so the matrix of the problem for $x$ is $AB$.

If the entries of $A$ are independent normal variables with the same variance, then so are the entries of $AB$. The rows of $AB$ are independent, and in each row the products with the orthonormal columns of $B$ are jointly normal and uncorrelated, hence independent. So @thm:cpsr-gaussian holds for $AB$ with the same number of rows.

This has a practical side. The machine that measures need not know in which basis the signal is sparse. The basis enters only in the computation afterwards. If someone finds a better basis next year, the old data can be used again.

::: check chk:cpsr-random
1. Why is $\mathbb{E} \lVert Ax \rVert^2 = \lVert x \rVert^2$ for both kinds of random matrices?
2. By how much does the right side of @eq:cpsr-rows grow if we replace $\eta = 0.01$ by $\eta = 10^{-6}$, for $\delta = \frac13$?
3. We measure $f = Bx$ by the first $m$ rows of $B^{\mathsf T}$. Which sparse vectors $x$ are lost?
:::
