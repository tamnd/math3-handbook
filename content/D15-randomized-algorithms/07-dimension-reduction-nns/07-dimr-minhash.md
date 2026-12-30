---
title: Sets and angles
---

Two more families measure closeness in other ways. Let $U$ be a finite set, and let $A, B \subseteq U$ be nonempty. Their **Jaccard similarity** is
$$ J(A, B) = \frac{\lvert A \cap B \rvert}{\lvert A \cup B \rvert} . $$
It is $1$ for equal sets and $0$ for disjoint sets. Documents are often compared as the sets of their words, or of their runs of a few words. Broder and his coauthors used such sets to remove near copies of documents from the index of the search engine AltaVista, as Charikar reports [@charikar2002].

Draw an order of $U$ uniformly among the $\lvert U \rvert!$ orders. Let $h(A)$ be the element of $A$ that comes first in the order. This hash is **MinHash**, due to Broder [@broder1997].

::: proposition prop:dimr-minhash (MinHash) {lean="none: planned for Math3/D15/Ch07DimensionReduction.lean, which is not written yet"}
For nonempty $A, B \subseteq U$, $\mathbb{P}(h(A) = h(B)) = J(A, B)$.
:::

::: proof
Let $m$ be the element of $A \cup B$ that comes first in the order. If $m \in A \cap B$, then $m$ comes first in $A$ and in $B$, so $h(A) = h(B) = m$. If $m \in A$ and $m \notin B$, then $h(A) = m$, while $h(B) \in B$ is not $m$; the case $m \in B \setminus A$ is the same. So $h(A) = h(B)$ exactly when $m \in A \cap B$.

The element $m$ is uniform on $A \cup B$. Indeed, let $u, v \in A \cup B$, and let $\tau$ swap $u$ and $v$ in each order. Then $\tau$ is a bijection of the orders, and it maps the orders with $m = u$ onto those with $m = v$. All orders have the same probability, so $\mathbb{P}(m = u) = \mathbb{P}(m = v)$. Hence $\mathbb{P}(m \in A \cap B) = \lvert A \cap B \rvert/\lvert A \cup B \rvert$.
:::

So MinHash is $(r, cr, 1 - r, 1 - cr)$-sensitive for the distance $1 - J$, when $cr < 1$. This distance is a metric. It is symmetric, and $1 - J(A, B) = 0$ exactly when $A = B$. For the triangle inequality, take nonempty $A, B, C \subseteq U$ and one random order for all three. If $h(A) \ne h(C)$, then $h(A) \ne h(B)$ or $h(B) \ne h(C)$. So by @prop:dimr-minhash and @thm:union-bound, $1 - J(A, C) \le (1 - J(A, B)) + (1 - J(B, C))$. @fig:dimr-minhash shows one order.

::: figure fig:dimr-minhash {fig=d15-dimr-minhash width=0.85}
MinHash for $A = \{1, 2, 3, 4, 5\}$ and $B = \{4, 5, 6, 7, 8\}$ in $U = \{1, \dots, 10\}$, with the order $10, 2, 7, 9, 4, 1, 8, 3, 6, 5$. The first element of $A$ is $2$, and the first element of $B$ is $7$. The first element of $A \cup B$ is $2$, which is not in $A \cap B$, so the hashes differ. Here $J(A, B) = 2/8$.
:::

::: example ex:dimr-minhash-six (All orders of eight elements)
Let $U = \{1, \dots, 8\}$, $A = \{1, \dots, 6\}$ and $B = \{3, \dots, 8\}$. Then $A \cap B = \{3, 4, 5, 6\}$, $A \cup B = U$, and $J(A, B) = 1/2$. Our program goes through all $8! = 40320$ orders and finds $h(A) = h(B)$ for $20160$ of them, as @prop:dimr-minhash says.
:::

The share of collisions over many orders estimates $J$. We drew $1000$ pairs of sets in $\{1, \dots, 100\}$, with unions of $10$ to $40$ elements, and $500$ random orders for each pair, with the seed $(2026, 1000)$. The share of collisions differed from $J(A, B)$ by $0.0134$ on average and by at most $0.0769$. A random order of a large $U$ is costly; Andoni and Indyk point to the work of Broder, Charikar, Frieze and Mitzenmacher on smaller families of orders that do as well [@andoniindyk2008].

For vectors, closeness is often the angle. Let $x, y \in \mathbb{R}^d$ be nonzero, with the angle $\theta \in [0, \pi]$ given by $\cos\theta = \langle x, y \rangle/(\lVert x \rVert \lVert y \rVert)$. Let $g$ be a vector of $d$ independent standard normal numbers, and let $h_g(x) = 1$ if $\langle g, x \rangle \ge 0$ and $h_g(x) = 0$ otherwise. This hash is **SimHash**; Charikar introduced it, building on Goemans and Williamson [@charikar2002].

::: proposition prop:dimr-simhash (SimHash) {lean="none: planned for Math3/D15/Ch07DimensionReduction.lean, which is not written yet"}
For nonzero $x, y \in \mathbb{R}^d$ with the angle $\theta$, $\mathbb{P}(h_g(x) \ne h_g(y)) = \theta/\pi$.
:::

::: proof
By part 1 of @prop:lind-gaussian-linear with the $1 \times d$ matrix $x^{\mathsf T}$, $\langle g, x \rangle \sim \mathcal{N}(0, \lVert x \rVert^2)$, so $\langle g, x \rangle = 0$ has probability $0$, and the same holds for $y$. If $y = \lambda x$ with $\lambda > 0$, then $\theta = 0$ and the signs always agree. If $\lambda < 0$, then $\theta = \pi$ and the signs differ unless $\langle g, x \rangle = 0$, so with probability $1$.

Otherwise $x$ and $y$ span a plane. Let $e_1 = x/\lVert x \rVert$, and let $e_2$ be the unit vector of this plane with $\langle e_1, e_2 \rangle = 0$ and $y/\lVert y \rVert = \cos\theta \, e_1 + \sin\theta \, e_2$. The vector $W = (\langle g, e_1 \rangle, \langle g, e_2 \rangle)$ is $Ag$ for the $2 \times d$ matrix $A$ with the rows $e_1$ and $e_2$. Since $AA^{\mathsf T} = I_2$, part 1 of @prop:lind-gaussian-linear gives $W \sim \mathcal{N}(0, I_2)$. By @prop:lind-uncorrelated-independent its coordinates are independent and standard normal. Write $W = R(\cos\Phi, \sin\Phi)$ in polar coordinates. By @ex:jd-polar-normal, $\Phi$ is uniform on $(0, 2\pi)$. Now
$$ \langle g, x \rangle = \lVert x \rVert R \cos\Phi ,
    \qquad \langle g, y \rangle
    = \lVert y \rVert R \cos(\Phi - \theta) . $$
So $h_g(x) = 1$ when $\Phi$ lies in a half circle of angles, and $h_g(y) = 1$ when $\Phi$ lies in the same half circle turned by $\theta$. Up to their end points, the two half circles differ on two arcs of length $\theta$ each. So the signs differ with probability $2\theta/(2\pi) = \theta/\pi$.
:::

@fig:dimr-simhash shows the two half circles. For $x$ and $y$ at $60$ degrees in $\mathbb{R}^{50}$, $100000$ draws of $g$ with the seed $(2026, 60)$ gave different hashes in a share of $0.3340$ of the draws ($95\%$ interval $\pm 0.003$), against $1/3$. The estimate $\pi$ times the share of different hashes gives the angle (@exr:dimr-angle-estimate).

::: figure fig:dimr-simhash {fig=d15-dimr-simhash width=0.6}
SimHash in the plane of $x$ and $y$, at the angle $\theta$. A random direction $g$ gives $h_g(x) = 1$ when $g$ lies in the half plane of $x$, and $h_g(y) = 1$ in the half plane of $y$. The hashes differ when $g$ lies in one of the two shaded sectors of angle $\theta$.
:::

::: check chk:dimr-minhash

1. What is $J(\{1, 2\}, \{2, 3\})$?
2. With what probability do two orthogonal vectors get different SimHash values?
:::
