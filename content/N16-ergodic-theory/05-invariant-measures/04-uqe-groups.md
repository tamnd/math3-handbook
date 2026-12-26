---
title: Rotations of compact groups
---

A compact metric group is a [[topological-group|topological group]] whose topology is compact and is given by a metric. We write it as a product with the unit $e$. The torus is an example, with the sum as the product.

::: definition def:uqe-group-rotation (Group rotation)
Let $G$ be a compact metric group and $a \in G$. The **group rotation** by $a$ is the map $R_a(x) = ax$ of $G$.
:::

It is a homeomorphism with the inverse $R_{a^{-1}}$.

::: lemma lem:uqe-closure (Positive powers are enough)
Let $G$ be a compact metric group and $a \in G$. The closure $H$ of $\{ a^n : n \ge 1 \}$ is an abelian subgroup of $G$.
:::

::: proof
Limits of products are products of limits, so $H$ is closed under products, and any two elements of $H$ commute. By compactness there are $n_1 < n_2 < \dots$ such that $a^{n_j}$ converges to some $h$. We may take $n_{j+1} - n_j \ge 2$. Then $a^{n_{j+1} - n_j} \to h h^{-1} = e$ and $a^{n_{j+1} - n_j - 1} \to a^{-1}$. All these exponents are positive, so $H$ contains $e$ and $a^{-1}$, and thus each power $a^n$ with $n \in \mathbb{Z}$. If $h' = \lim a^{m_j}$ is any element of $H$, then $h'^{-1} = \lim a^{-m_j}$ lies in $H$ too.
:::

N6 states without proof that each compact group has a [[haar-measure|Haar measure]] (@thm:rmk-haar). In the next theorem it comes from the rotation.

::: theorem thm:uqe-group-rotation (Rotations of a compact group)
Let $G$ be a compact metric group and $a \in G$. The following are equivalent.

1. The powers $a^n$ with $n \ge 1$ are dense in $G$.
2. The rotation $R_a$ is uniquely ergodic.
3. There is a Borel probability measure on $G$ that each left translation $x \mapsto gx$ keeps and for which $R_a$ is ergodic.

In this case $G$ is abelian, and the only element of $M(G, R_a)$ is the Haar measure $m$ of $G$ with $m(G) = 1$.
:::

::: proof
*From 1 to the rest.* By @lem:uqe-closure $G$ is abelian. Let $\mu \in M(G, R_a)$, which exists by @prop:uqe-set. Let $g \in G$ and $f \in C(G)$. By 1 there are $n_j \ge 1$ with $a^{n_j} \to g$. The integral of $f(a^{n_j} x)$ is $\int f \, d\mu$, and $f(a^{n_j} x) \to f(gx)$ for each $x$. By dominated convergence $f(gx)$ has the same integral, and by @prop:mps-integral the translation by $g$ keeps $\mu$. So $\mu$ is a Haar measure of $G$ as in @def:rmk-haar.

Now let $\mu, \nu \in M(G, R_a)$. We integrate $f(xy) = f(yx)$ for $\mu$ in $x$ and for $\nu$ in $y$, in both orders (@thm:fub-fubini). Since translations keep both measures, one order gives $\int f \, d\nu$ and the other one $\int f \, d\mu$. So $\mu = \nu$. This proves 2 and the last statement. By @thm:uqe-extreme the one element of $M(G, R_a)$ is ergodic, and 3 holds.

*From 2 to 1.* Suppose that the closure $H$ of the powers is not $G$, and let $g \in G \setminus H$. Since $H$ is a subgroup, $H$ and $Hg$ are disjoint. Both are compact, and $R_a$ sends each of them into itself. So $R_a$ has two invariant measures, by @prop:uqe-set.

*From 3 to 1.* Let $m$ be as in 3. A nonempty open set $U$ has $m(U) > 0$, since $G$ is the union of finitely many translates $gU$ with the same measure. By @thm:uqe-generic some $x \in G$ is generic for $m$. Then the points $a^n x$ with $n \ge 0$ meet each such $U$: if not, a continuous $f \ge 0$ that is $0$ outside $U$ and not identically $0$ has the averages $0$ and $\int f \, dm > 0$. So the points $a^n x$ are dense, and so are the powers $a^n = (a^n x) x^{-1}$. They lie in $H$, so $H = G$.
:::

In case 1 each orbit of $R_a$ is dense. So for rotations of compact groups the words [[minimal-set|minimal]], ergodic for Haar measure, and uniquely ergodic mean the same.

::: example ex:uqe-torus (Rotations of the torus)
Let $R_\alpha x = x + \alpha$ on $\mathbb{T}^d$. If $f \in L^2(m)$ has the Fourier coefficients $c_k$, then those of $f \circ R_\alpha$ are $e^{2\pi i k \cdot \alpha} c_k$. So $R_\alpha$ is ergodic for $m$ exactly if $k \cdot \alpha$ is no integer for each $k \in \mathbb{Z}^d$ with $k \ne 0$. By @thm:uqe-group-rotation this is also the condition for unique ergodicity. For $\alpha = (\sqrt2, \sqrt3)$ it holds: if $k_1 \sqrt2 + k_2 \sqrt3$ is an integer, its square shows that $2 k_1 k_2 \sqrt6$ is an integer, so $k_1$ or $k_2$ is $0$, and then both are.
:::

## Counting with carries

We let a counter in base $k$ have infinitely many digits and write the digit of the ones first. So $x = x_0x_1x_2\ldots \in \Sigma_k$ stands for $x_0 + x_1 k + x_2 k^2 + \dots$. Let $r_n(x) = x_0 + x_1 k + \dots + x_{n-1} k^{n-1}$ in $\mathbb{Z} / k^n\mathbb{Z}$. The sequences $(r_n)$ that we get are those with $r_{n+1} \equiv r_n \bmod k^n$ for each $n \ge 1$. They form a closed subgroup of the product of these finite groups, which is a compact metric group. The map $x \mapsto (r_n(x))_n$ is one-to-one and continuous on the compact space $\Sigma_k$, so it is a homeomorphism onto this subgroup. It makes $\Sigma_k$ a compact abelian group, with addition with carries to the right.

::: definition def:uqe-odometer (Odometer)
Let $k \ge 2$. The **odometer** in base $k$ is the rotation $\tau(x) = x + 1$ of the group $\Sigma_k$, where $1$ stands for the sequence $1000\ldots$
:::

In digits, $\tau$ replaces the first digit $x_j \ne k - 1$ by $x_j + 1$ and each digit before it by $0$ (@fig:uqe-odometer). If all digits are $k - 1$, then $\tau(x) = 000\ldots$

::: figure fig:uqe-odometer {fig=n16-uqe-odometer width=0.95}
The odometer in base $2$ on the first three digits. Left: the eight cylinders as leaves of a tree, with the first digit at the root. The arrows show $\tau$, black with a carry. Right: $\tau$ as a map of $[0, 1)$, where $x$ is drawn at $\sum x_i 2^{-i-1}$. It exchanges intervals.
:::

::: proposition prop:uqe-odometer (The odometer is uniquely ergodic)
The odometer in base $k$ is minimal and uniquely ergodic. Its measure $m$ has $m([w]) = k^{-l}$ for each word $w$ of length $l$.
:::

::: proof
The numbers $1, 2, \dots, k^l$ have all residues modulo $k^l$, so the multiples of $1$ meet each cylinder of length $l$. Hence they are dense, and we use @thm:uqe-group-rotation. The map $\tau$ permutes the $k^l$ cylinders of length $l$ in one cycle, since $r_l(\tau(x)) = r_l(x) + 1$. So they all have the same measure.
:::

::: example ex:uqe-trailing-zeros (Trailing zeros)
In base $2$ the number of zeros at the end of $n$ is the number $v(n)$ of zeros at the start of $n \cdot 1 \in \Sigma_2$. The $x$ that begin with exactly $j$ zeros form a cylinder of length $j + 1$, and its indicator is continuous. So the share of the $n \le N$ with $v(n) = j$ tends to $2^{-j-1}$.

The function $v$ is unbounded, and @thm:erg-unique-uniform does not give its mean. But there are $\lfloor N / 2^j \rfloor$ multiples of $2^j$ up to $N$, so $\sum_{n \le N} v(n) = \sum_{j \ge 1} \lfloor N / 2^j \rfloor$. This lies between $N - \log_2 N - 1$ and $N$. So the mean of $v$ tends to $1$. For $N = 1000$ the mean is $0.994$.
:::

::: check chk:uqe-groups
1. Let $G$ be the group of the six permutations of three things. Why is no rotation of $G$ ergodic for the measure with the mass $\frac16$ at each point?
2. Compute $\tau(x)$ for $x = 2201\ldots$ in base $3$. Which point is sent to $000\ldots$?
3. Is the rotation of $\mathbb{T}^2$ by $(\sqrt2, \sqrt2 + \frac12)$ uniquely ergodic?
:::
