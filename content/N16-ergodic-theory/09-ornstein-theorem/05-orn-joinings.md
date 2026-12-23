---
title: Joinings
---

The idea of $\bar d$, two processes side by side, works for any two systems. It turns the search for a factor map into the search for a point in a compact space.

::: definition def:orn-joining (Joining)
Let $(X, \mathcal{B}, \mu, T)$ and $(Y, \mathcal{C}, \nu, S)$ be systems. A **joining of systems** is a probability measure $\lambda$ on $X \times Y$ that is invariant under $T \times S$, with $\lambda(B \times Y) = \mu(B)$ and $\lambda(X \times C) = \nu(C)$ for all $B \in \mathcal{B}$ and $C \in \mathcal{C}$. We write $J(\mu, \nu)$ for the set of the joinings and $J_e(\mu, \nu)$ for the set of the joinings that are ergodic for $T \times S$.
:::

So a joining is a coupling that respects the time. There are two extreme cases, at the left and right of @fig:orn-joining.

*Independent.* The product $\mu \times \nu$ is a joining. A point of $X$ says nothing about the point of $Y$.

*On a graph.* Let $\varphi$ be a factor map from $X$ to $Y$. The measure $\lambda_\varphi = (\mathrm{id} \times \varphi)_*\mu$ is a joining, and $\lambda_\varphi(B \times C) = \mu(B \cap \varphi^{-1}C)$. Here the point of $X$ determines the point of $Y$. Conversely, let $\lambda$ be a joining and $\varphi$ a measurable map with $y = \varphi(x)$ for $\lambda$-almost all $(x, y)$. Then $\varphi$ is a factor map and $\lambda = \lambda_\varphi$ (@exr:orn-graph). If also $x = \psi(y)$ almost surely, then $\varphi$ is an isomorphism with the inverse $\psi$.

So we look for an isomorphism as a joining that lies on a graph from both sides.

::: figure fig:orn-joining {fig=n16-orn-joining width=0.95 panels=3}
Three joinings of the shift of $(\frac12, \frac12)$ with itself. Each axis shows the number with the binary digits $x_0, x_1, \dots$ or $y_0, y_1, \dots$. Left: the product. Right: the graph of the identity. Middle: at each place $x_i = y_i$ with probability $0.9$, independently. Squares with less than a thousandth of the largest mass stay white.
:::

## The space of the joinings

From now on the systems are shifts on $X = A^{\mathbb{Z}}$ and $Y = B^{\mathbb{Z}}$ with finite alphabets and invariant measures $\mu$ and $\nu$. A joining is then an invariant measure of the shift on $(A \times B)^{\mathbb{Z}}$. The set $J(\mu, \nu)$ contains $\mu \times \nu$, and it is convex. The conditions on the images are equations for the measures of cylinders, and cylinders are open and closed. So $J(\mu, \nu)$ is closed in the compact metric space of @prop:uqe-set, and it is a compact metric space.

::: proposition prop:orn-ergodic-joinings (Ergodic joinings)
Let $\mu$ and $\nu$ be ergodic measures of the shifts on $A^{\mathbb{Z}}$ and $B^{\mathbb{Z}}$.

1. The ergodic joinings are the extreme points of $J(\mu, \nu)$.
2. $J_e(\mu, \nu)$ is the intersection of countably many open subsets of $J(\mu, \nu)$.
3. If $\nu$ is weakly mixing, then $\mu \times \nu$ is an ergodic joining.
:::

::: proof
*Part 1.* An ergodic joining is an extreme point of the set of all invariant measures, by @thm:uqe-extreme. So it is one of the smaller set $J(\mu, \nu)$. Now let $\lambda$ be a joining that is not ergodic, and let $E$ be an invariant set with $0 < \lambda(E) < 1$. Then $\lambda = \lambda(E)\lambda_1 + (1 - \lambda(E))\lambda_2$, where $\lambda_1$ and $\lambda_2$ are the invariant measures $\lambda(\,\cdot \mid E)$ and $\lambda(\,\cdot \mid E^c)$. Their images on $A^{\mathbb{Z}}$ are invariant and have $\mu$ as a mean with the same weights. Since $\mu$ is ergodic, it is extreme, and both images are $\mu$. In the same way both images on $B^{\mathbb{Z}}$ are $\nu$. So $\lambda_1 \ne \lambda_2$ are joinings, and $\lambda$ is not extreme.

*Part 2.* Let $C_1, C_2, \dots$ be the cylinders of $(A \times B)^{\mathbb{Z}}$. For a joining $\lambda$ let
$$ I_{j,n}(\lambda) = \int \Big( \frac1n \sum_{k=0}^{n-1} 1_{C_j} \circ \sigma^k - \lambda(C_j) \Big)^2 d\lambda = \frac{1}{n^2} \sum_{k, l = 0}^{n-1} \lambda(\sigma^{-k}C_j \cap \sigma^{-l}C_j) - \lambda(C_j)^2 . $$
This is a continuous function of $\lambda$. By @thm:bkh-von-neumann, as $n \to \infty$ it tends to $\lVert P 1_{C_j} - \lambda(C_j) \rVert^2$, where $P$ is the projection of $L^2(\lambda)$ onto the invariant functions. If $\lambda$ is ergodic, these limits are $0$. If they are all $0$, then $Pf = \int f \, d\lambda$ for all $f$ in the span of the $1_{C_j}$. This span is dense in $L^2(\lambda)$, so each invariant function is constant and $\lambda$ is ergodic. Conversely, the mean of $kn$ terms is the mean of the $k$ functions $\frac1n \sum_{m<n} 1_{C_j} \circ \sigma^{m + in}$ with $0 \le i < k$. By the triangle inequality $I_{j,kn}(\lambda) \le I_{j,n}(\lambda)$, and $k \to \infty$ shows that the limit is at most $I_{j,n}(\lambda)$ for each $n$. So the limit is $0$ if these numbers come arbitrarily near to $0$. Hence $J_e(\mu, \nu)$ is the intersection over $j, m \ge 1$ of the open sets $\bigcup_{n \ge 1} \{ \lambda : I_{j,n}(\lambda) < \frac1m \}$.

*Part 3.* This is the step from (1) to (4) in @thm:wmx-forms.
:::

Bernoulli shifts are mixing by @thm:wmx-mixing-examples, and so weakly mixing. Part 3 therefore holds for $\nu = q^{\mathbb{Z}}$ with any law $q$.

## Entropy on this space

When processes converge weakly, the entropy of the limit can be larger than the limit of the entropies (@exr:kse-not-continuous). It cannot be smaller.

::: lemma lem:orn-usc (Entropy is upper semicontinuous)
Let $C$ be a finite alphabet, and let $\lambda_j \to \lambda$ weakly for invariant measures of the shift on $C^{\mathbb{Z}}$. Then $\limsup_j h_{\lambda_j}(\sigma) \le h_\lambda(\sigma)$.
:::

::: proof
Let $\xi$ be the partition by the symbol at $0$. By @thm:kse-kolmogorov-sinai and part 1 of @prop:kse-rate, $h_\lambda(\sigma)$ is the infimum of the numbers $\frac1n H_\lambda(\xi_0^{n-1})$ with $n \ge 1$. For fixed $n$ the number $H_\lambda(\xi_0^{n-1})$ is a continuous function of the measures of finitely many cylinders, so it is continuous in $\lambda$. Hence $\limsup_j h_{\lambda_j}(\sigma) \le \frac1n H_\lambda(\xi_0^{n-1})$ for each $n$. Take the infimum over $n$.
:::

So the joinings with $h_\lambda(\sigma) \ge c$ form a closed set for each $c$. A joining has at least the entropy of each side, because each side is a factor, and at most $h_\mu(\sigma) + h_\nu(\sigma)$. The product attains the upper bound. A joining on a graph has the entropy $h_\mu(\sigma)$, the least possible.

::: check chk:orn-joinings
1. Let $X$ and $Y$ be systems with one point each. What is $J(\mu, \nu)$?
2. Let $T$ be an ergodic system on a standard space without atoms. Name infinitely many joinings of $T$ with itself.
3. Compute the entropy of the middle joining of @fig:orn-joining in bits.
:::
