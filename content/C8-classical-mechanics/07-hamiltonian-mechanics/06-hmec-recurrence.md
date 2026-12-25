---
title: Poincaré's recurrence theorem
---

A bounded region has room for only finitely many disjoint sets of the same positive volume. A map that keeps the volume moves a cube to such sets. So two of the images must meet, and from this it follows that a state comes back. The argument solves no equation of motion.

## The theorem

Volumes in this section are contents of Jordan measurable sets in $\mathbb{R}^d$ (@def:jordan-measurable). We write $\Phi^k$ for the $k$-th iterate of $\Phi$. The next theorem is **Poincaré's recurrence theorem**.

::: theorem thm:hmec-poincare-recurrence (Poincaré's recurrence theorem)
Let $D \subseteq \mathbb{R}^d$ be open and bounded. Let $\Phi \colon D \to D$ be injective and of class $C^1$ with $\lvert \det D\Phi\rvert = 1$ on $D$. Let $U \subseteq D$ be open and not empty.

1. Let $V$ be the volume of a box that contains $D$, and let $K \subseteq U$ be a closed cube of side $a > 0$. Then there are $x \in K$ and $k$ with $1 \le k \le V/a^d$ and $\Phi^k(x) \in K$.
2. There are $y \in U$ and numbers $k_1 < k_2 < \cdots$ with $\Phi^{k_i}(y) \to y$. In particular, $\Phi^k(y) \in U$ for infinitely many $k$.
:::

::: proof
1. By @thm:inverse-function, $\Phi$ is a diffeomorphism onto an open set. So by @thm:change-of-variables each of the sets $K, \Phi(K), \Phi^2(K), \dots$ is compact and Jordan measurable with the volume $a^d$. Let $N$ be the integer part of $V/a^d$. If $K, \Phi(K), \dots, \Phi^N(K)$ were pairwise disjoint, their union would have the volume $(N + 1)a^d > V$ by @prop:volume-additive. This is impossible, since they lie in a box of volume $V$. So $\Phi^i(x') = \Phi^j(x)$ for some $x, x' \in K$ and $0 \le i < j \le N$. Since $\Phi^i$ is injective, $\Phi^{j-i}(x) = x' \in K$. Take $k = j - i$.
2. Let $K_0 \subseteq U$ be a closed ball of positive radius and $k_0 = 0$. Suppose that we have a closed ball $K_{i-1}$ of positive radius and a number $k_{i-1}$. The map $\Phi^m$ with $m = k_{i-1} + 1$ satisfies the hypotheses of the theorem. So part 1, for a cube in the interior of $K_{i-1}$, gives a point $x$ and a multiple $k_i \ge m > k_{i-1}$ of $m$, such that $x$ and $\Phi^{k_i}(x)$ are in the interior of $K_{i-1}$. By continuity there is a closed ball $K_i$ about $x$, of positive radius at most $1/i$, with $K_i \subseteq K_{i-1}$ and $\Phi^{k_i}(K_i) \subseteq K_{i-1}$.

    The balls $K_i$ are nested and compact, so they have a common point $y$. For $i \ge 2$ both $y$ and $\Phi^{k_i}(y)$ lie in $K_{i-1}$, so their distance is at most $2/(i - 1)$. Hence $\Phi^{k_i}(y) \to y$. As $y \in U$ and $U$ is open, $\Phi^{k_i}(y) \in U$ for all large $i$.
:::

::: lean thm:hmec-poincare-recurrence
:::

Since $U$ is any open set, the points $y$ of part 2 are dense in $D$. The theorem does not say that all points return. Poincaré said more: the points that come back to $U$ only finitely often are exceptional [@poincare1890, §8]. That statement needs a measure of sets that need not be Jordan measurable, and N6 has it.

The proof uses only the volume, the bound $V$, and that $\Phi$ is continuous and injective. So it also works on a torus or a cylinder, with the volume of a region that contains $D$ in place of the box.

::: example ex:hmec-torus (A translation of the torus)
On the square torus $\mathbb{R}^2/\mathbb{Z}^2$ of area $1$ let $\Phi(x, y) = (x + \sqrt2 - 1,\ y + \sqrt3 - 1)$. A disk of radius $0.07$ has the area $0.0154$, and $1/0.0154$ lies between $64$ and $65$. So by the argument of part 1 the disk meets one of its first $64$ images. In fact it meets its image number $34$ for the first time, as panel (a) of @fig:hmec-recurrence shows. For the map $\Phi(x, y) = (2x + y, x + y)$ of the torus, a disk is drawn out, but its area stays the same. So it also meets one of its first $64$ images.
:::

::: figure fig:hmec-recurrence {fig=c8-hmec-recurrence panels=2 width=1.0}
A disk of radius $0.07$ in the square torus, where opposite sides are the same. (a) Its images $1$ to $34$ under the translation of @ex:hmec-torus. The images $1$ to $33$ do not meet the disk, and the image $34$ (dark) does. (b) Its images $1$ and $2$ under $(x, y) \mapsto (2x + y, x + y)$. Each has the area of the disk.
:::

## Energy regions

::: corollary cor:hmec-recurrence-energy (Recurrence at bounded energy)
Let $H$ be a smooth function on an open set $P \subseteq \mathbb{R}^{2n}$, without $t$. Suppose that the set $D = \{ z \in P : H(z) < E \}$ is not empty and lies in a compact subset of $P$. Then each motion that starts in $D$ is defined for all times. For each $\tau > 0$ and each open set $U \subseteq D$ that is not empty, there is a state $y \in U$ with $\Phi_{k\tau}(y) \in U$ for infinitely many $k$.
:::

::: proof
The function $H$ is constant along each motion, so a motion that starts in $D$ stays in $D$. By @thm:exu-blowup a motion that ends at a finite time leaves every compact subset of $P$. So the flow is defined on $D$ for all times, and $\Phi_\tau$ maps $D$ into $D$. It is injective, and its determinant is $1$ by @thm:hmec-liouville, since @eq:hmec-symplectic-matrix gives $(\det X)^2 = 1$, and $\det X$ is continuous in the time and is $1$ at the start. Now @thm:hmec-poincare-recurrence applies.
:::

::: lean cor:hmec-recurrence-energy
:::

Both hypotheses matter. For the free point $H = \frac12p^2$ on the line, the sets $\{H < E\}$ are not bounded, and a state with $p > 0$ never comes back. For the damped pendulum the volume shrinks, and a small open set away from the states of rest can leave for good.

## A gas in a box

Put $100$ molecules in the left half of a box, and take the wall in the middle away. The gas fills the box. We do not see it go back. But the molecules form a Hamiltonian system. Suppose that the walls are described by a smooth potential energy that grows without bound near the walls, and that the forces between the molecules have a potential energy that is smooth and bounded below. Then the positions of a given energy are bounded away from the walls, and the momenta are bounded. So the corollary applies: near each state with all molecules on the left, there is a state that comes back near itself infinitely often.

There is no contradiction, because the theorem gives no useful time. Its bound $V/a^d$ is a count of small cubes in a space of $600$ dimensions. A model shows the size of such numbers. Suppose that once in each second every molecule is on the left with probability $\frac12$, independently of the others. Then all are on the left once in $2^{100} \approx 1.27 \times 10^{30}$ seconds on average, or about $4 \times 10^{22}$ years. This number belongs to the model of coin tosses. The theorem does not give it.

::: check chk:hmec-recurrence
1. Does the recurrence theorem apply to the translation $x \mapsto x + 1$ of the line? Which hypothesis fails?
2. The map $\Phi(x) = x/2$ sends the interval $(-1, 1)$ into itself and is injective. Show that no point of $U = (\frac12, 1)$ comes back to $U$. Which hypothesis fails?
3. In part 1 let $D$ lie in a unit square of the plane and let $K$ have the side $0.1$. How large can the first $k$ be?
:::
