---
title: Two larger theorems
---

This section states two theorems without proof. Both remove a hypothesis of the last two sections. A proof of both is in Chapter II, Section 8 of [@demailly2012].

The first one is about closures. Let $B$ be an analytic set in $\Omega$, and let $A$ be an analytic set in the smaller open set $\Omega \setminus B$. Is the closure of $A$ in $\Omega$ analytic?

::: theorem thm:aset-remmert-stein (Remmert and Stein) {lean="none: stated without proof"}
Let $B$ be an analytic set in an open set $\Omega \subseteq \mathbb{C}^n$, and let $A$ be an analytic set in $\Omega \setminus B$. If there is a number $p$ with $\dim B \le p$ and $\dim_x A > p$ for all $x \in A$, then the closure $\bar A$ of $A$ in $\Omega$ is an analytic set in $\Omega$.
:::

The theorem is from [@remmertstein1953]. Equal dimensions are not enough. Let $B = \{z = 0\}$ in $\mathbb{C}^2$ and $A = \{(z, w) : z \ne 0, \ w = e^{1/z}\}$. Both have dimension 1. For $w_0 \ne 0$ the numbers $z_m = (c + 2\pi im)^{-1}$ with $e^c = w_0$ give points $(z_m, w_0) \in A$, and $z_m \to 0$. Suppose that $\bar A$ is analytic, and let $f$ be one of its equations near $(0, w_0)$. For each $w$ near $w_0$ the function $f(\cdot, w)$ has zeros that converge to $0$, so $f(\cdot, w) = 0$. Hence $f = 0$ near $(0, w_0)$, and $\bar A$ contains a ball. But $\bar A \subseteq A \cup B$ has no interior. So $\bar A$ is not analytic.

With this theorem the proof of Chow's theorem is short.

*Second proof of @thm:aset-chow, from @thm:aset-remmert-stein.* Let $V \ne \emptyset$ and let $C \subseteq \mathbb{C}^{n + 1} \setminus \{0\}$ be its cone. At each point its dimension is at least 1, and $\{0\}$ has dimension $0$. So $C \cup \{0\}$ is analytic in $\mathbb{C}^{n + 1}$. Let $f_1 = \dots = f_m = 0$ be its equations in a ball around $0$, and let $f_i = \sum_j f_{ij}$ with homogeneous polynomials $f_{ij}$ of degree $j$. For $z \in C$ and all small $\lambda$ we have $\lambda z \in C$, so

$$ 0 = f_i(\lambda z) = \sum_j \lambda^j f_{ij}(z) . $$ {#eq:aset-homogeneous-parts}

Hence $f_{ij}(z) = 0$ for all $i$ and $j$. Conversely, if all $f_{ij}(z)$ are $0$, then $\lambda z \in C$ for small $\lambda \ne 0$, and so $z \in C$. By @thm:noeth-hilbert-basis finitely many of the $f_{ij}$ are enough.

This proof is shorter, but it uses a theorem that is harder than all of @sec:aset-chow. The first proof also gives equations that we can compute.

The second theorem is about images. In @thm:aset-finite the fibers are finite.

::: theorem thm:aset-remmert (Remmert's proper mapping theorem) {lean="none: stated without proof"}
Let $X$ be an analytic set in an open subset of $\mathbb{C}^N \times \mathbb{P}^M$, and let $D \subseteq \mathbb{C}^m$ be open. If $F : X \to D$ is a proper holomorphic map, then $F(X)$ is an analytic set in $D$.
:::

Here analytic means analytic in each of the coordinate charts, as for $\mathbb{P}^n$. The theorem holds for all complex spaces $X$, and this is the form in [@remmert1957]. For $M = 0$, that is, for $X \subseteq \mathbb{C}^N$, it says nothing new: a proper map has finite fibers there, by @prop:aset-compact. The new case has compact fibers of positive dimension. An example is the projection $\mathbb{P}^N \times D \to D$ and its restriction to an analytic set. There the theorem says that one can eliminate homogeneous variables.

::: example ex:aset-image (An image that is not analytic)
Let $F(z, w) = (z, zw)$ on $\mathbb{C}^2$. The image contains each $(x, y)$ with $x \ne 0$, namely $F(x, y/x)$, and it contains $0$. So
$$ F(\mathbb{C}^2) = \{(x, y) : x \ne 0\} \cup \{(0, 0)\} . $$ {#eq:aset-bad-image}
This set is not closed (@fig:aset-image), so it is not analytic. The map is not proper: the fiber over $0$ is the whole line $z = 0$. If we make the line compact, the defect disappears. Let $X$ be the set of all $((x, y), [s : t]) \in \mathbb{C}^2 \times \mathbb{P}^1$ with $xt = ys$, the *blow-up* of $\mathbb{C}^2$ at $0$. The projection $X \to \mathbb{C}^2$ is proper, since $\mathbb{P}^1$ is compact. Its image is $\mathbb{C}^2$. The map $F$ is this projection on the part $s \ne 0$, with $z = x$ and $w = t/s$. The missing points $(0, y)$ with $y \ne 0$ come from the one point $s = 0$ of $\mathbb{P}^1$.
:::

::: figure fig:aset-image {fig=n15-aset-image width=1.0 panels=2}
Real points of images under $F(z, w) = (z, zw)$. Left: the image of the polydisc $|z| < 1$, $|w| < 1$ is $|y| < |x| < 1$ with the point $0$. Right: the image of $\mathbb{C}^2$ is everything except the points $(0, y)$ with $y \ne 0$.
:::

::: check chk:aset-remmert
1. In $\mathbb{C}^3$ let $B = \{0\}$, and let $A$ be an analytic set in $\mathbb{C}^3 \setminus \{0\}$ of pure dimension 1. Is $\bar A$ analytic in $\mathbb{C}^3$?
2. Give an analytic set $A$ in $\mathbb{C} \setminus \{0\}$ whose closure in $\mathbb{C}$ is not analytic. Which hypothesis of @thm:aset-remmert-stein fails?
:::
