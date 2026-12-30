---
title: Faces
---

Three lines in general position cut the plane into $7$ regions, but the picture has more parts: $3$ points, and $9$ open pieces of lines between them. This section counts the parts of each dimension.

Let $\mathcal{A}$ be an arrangement in $\mathbb{R}^n$ and $x \in L(\mathcal{A})$ of dimension $d$. As for the restriction in @def:har-deletion-restriction, choose $p \in x$ and a basis $w_1, \dots, w_d$ of the space of directions of $x$, and put $\varphi_x(y) = p + y_1 w_1 + \dots + y_d w_d$, a bijection from $\mathbb{R}^d$ onto $x$. The *restriction to $x$* is the arrangement
$$ \mathcal{A}^x = \{ \varphi_x^{-1}(K \cap x) : K \in \mathcal{A}, \ K \cap x \neq \emptyset, \ x \not\subseteq K \} $$
in $\mathbb{R}^d$. Let $\mathcal{A}_x$ be the set of the hyperplanes that contain $x$. Then $x = \bigcap \mathcal{A}_x$: if $x = \bigcap \mathcal{B}$, then $\mathcal{B} \subseteq \mathcal{A}_x$ and $x \subseteq \bigcap \mathcal{A}_x \subseteq \bigcap \mathcal{B}$. Now let $K \in \mathcal{A}$ with $K \cap x \neq \emptyset$ and $x \not\subseteq K$. If $a_K$ were in the span of the normal vectors of the hyperplanes in $\mathcal{A}_x$, then $f_K$ would be constant on $x$, and $K \cap x \neq \emptyset$ would give $x \subseteq K$. So adding $K$ to $\mathcal{A}_x$ raises the rank by $1$, and $K \cap x$ has the dimension $d - 1$ by @eq:har-dim. Then $\varphi_x^{-1}(K \cap x)$ is a hyperplane of $\mathbb{R}^d$. For $x = \mathbb{R}^n$ we get $\mathcal{A}$ again, and for $x = H \in \mathcal{A}$ we get the restriction $\mathcal{A}''$ at $H$.

::: definition def:zsl-face (Face) {lean="none: Mathlib has `AffineSubspace` but no faces of an arrangement; planned for Math3/D13/Ch13Zaslavsky.lean, which is not written yet"}
Let $\mathcal{A}$ be an arrangement in $\mathbb{R}^n$. A **face of an arrangement** $\mathcal{A}$ is a set $\varphi_x(D)$, where $x \in L(\mathcal{A})$ and $D$ is a region of $\mathcal{A}^x$. Its *dimension* is $\dim x$. The number of faces of dimension $k$ is $f_k(\mathcal{A})$.
:::

The faces of dimension $n$ are the regions. Another choice of $p$ and of the basis changes $\varphi_x$ by an affine bijection of $\mathbb{R}^d$, which maps segments onto segments and so keeps the faces.

Each point $z \in \mathbb{R}^n$ lies in exactly one face. Its *sign vector* $\sigma(z) \in \{+, 0, -\}^{\mathcal{A}}$ now also takes the value $0$. Let $x(z)$ be the intersection of the hyperplanes that contain $z$, with $x(z) = \mathbb{R}^n$ if there is none. Then the hyperplanes that contain $x(z)$ are exactly those that contain $z$. If $K \cap x = \emptyset$, then $f_K$ has one sign on the convex set $x$. If $K \cap x \neq \emptyset$ and $x \not\subseteq K$, then $K \cap x$ is a hyperplane of $x$. Apply @eq:zsl-same-sign to $\mathcal{A}^x$, with the equations $f_K \circ \varphi_x$. Then the faces in $x$ are the nonempty sets of points $z$ with a fixed sign vector whose zeros are exactly at the hyperplanes that contain $x$. Each point $z$ lies in such a set for $x = x(z)$ and for no other $x$. So the faces are the nonempty sets $\{ z : \sigma(z) = \tau \}$ for $\tau \in \{+, 0, -\}^{\mathcal{A}}$ (@fig:zsl-faces).

::: figure fig:zsl-faces {fig=d13-zsl-faces width=0.6}
The faces of three lines $H_1$, $H_2$, $H_3$ in general position, with $f_{H_k}(x) = n_k \cdot x - 0.8$ for unit vectors $n_1$, $n_2$, $n_3$ that point up, down to the left and down to the right. Each region and each point carries its sign vector $(\operatorname{sign} f_{H_1}, \operatorname{sign} f_{H_2}, \operatorname{sign} f_{H_3})$. All three signs are negative on the triangle. The $9$ open pieces of lines have one $0$ each and carry no label.
:::

To count the faces in $x$, we need the poset of $\mathcal{A}^x$. As above, each $y \in L(\mathcal{A})$ is $\bigcap \mathcal{A}_y$. So a nonempty set $\bigcap_{K \in \mathcal{B}} (K \cap x)$ is $\bigcap (\mathcal{B} \cup \mathcal{A}_x)$, an element $y \ge x$ of $L(\mathcal{A})$. Conversely, each $y \ge x$ is the intersection of $x$ with the $K \in \mathcal{A}_y \setminus \mathcal{A}_x$, and each of these $K$ meets $x$ and does not contain $x$. The map $\varphi_x$ keeps inclusion and dimension. Hence $L(\mathcal{A}^x)$ is isomorphic to the set $\{ y \in L(\mathcal{A}) : y \ge x \}$, and the isomorphism keeps dimensions.

::: theorem thm:zsl-faces (The number of faces) {lean="none: Mathlib has `IncidenceAlgebra.mu` but no faces of an arrangement; planned for Math3/D13/Ch13Zaslavsky.lean, which is not written yet"}
Let $\mathcal{A}$ be an arrangement in $\mathbb{R}^n$ and $0 \le k \le n$. Then
$$ f_k(\mathcal{A}) = \sum_{x \in L(\mathcal{A}), \ \dim x = k} \ \sum_{y \ge x} \lvert \mu(x, y) \rvert . $$ {#eq:zsl-faces}
:::

::: proof
A face $\varphi_x(D)$ consists of points $z$ with $x(z) = x$, so it determines $x$. Hence $f_k$ is the sum of $R(\mathcal{A}^x)$ over the $x \in L(\mathcal{A})$ of dimension $k$. Fix such an $x$. By the isomorphism above, $\mu$ of $L(\mathcal{A}^x)$ at the least element and the image of $y$ is $\mu(x, y)$, so @eq:zsl-mu-sum for $\mathcal{A}^x$ gives $R(\mathcal{A}^x) = \sum_{y \ge x} \lvert \mu(x, y) \rvert$.
:::

The interval $[x, y]$ of $L(\mathcal{A})$ is a geometric lattice of rank $\dim x - \dim y$ (@prop:har-geometric). So by part 3 of @thm:mfl-sign, $\lvert \mu(x, y) \rvert = (-1)^{\dim x - \dim y} \mu(x, y)$.

::: corollary cor:zsl-euler (Euler's relation) {lean="none: Mathlib has `IncidenceAlgebra.mu` but no faces of an arrangement; planned for Math3/D13/Ch13Zaslavsky.lean, which is not written yet"}
For each arrangement $\mathcal{A}$ in $\mathbb{R}^n$,
$$ \sum_{k=0}^{n} (-1)^k f_k(\mathcal{A}) = (-1)^n . $$ {#eq:zsl-euler}
:::

::: proof
By @eq:zsl-faces and the sign rule above,
$$ \sum_{k} (-1)^k f_k(\mathcal{A}) = \sum_{x \le y} (-1)^{\dim x} (-1)^{\dim x - \dim y} \mu(x, y) = \sum_{y} (-1)^{\dim y} \sum_{x \le y} \mu(x, y) . $$
By @eq:mob-recursion, the inner sum is $1$ for $y = \hat{0}$ and $0$ for $y \neq \hat{0}$. The least element $\hat{0} = \mathbb{R}^n$ has the dimension $n$.
:::

The empty arrangement has the one face $\mathbb{R}^n$, and the sum is $(-1)^n$, as the corollary says.

::: example ex:zsl-faces (Three lines)
For three lines in general position, $L(\mathcal{A})$ has $\mathbb{R}^2$, the three lines and the three points. A point $x$ has only $y = x$ above it, so $f_0(\mathcal{A}) = 3$. A line $x$ has $y = x$ and two points above it, all with $\lvert \mu(x, y) \rvert = 1$, so $f_1(\mathcal{A}) = 3 \cdot 3 = 9$. Finally $f_2(\mathcal{A}) = R(\mathcal{A}) = 7$, and $3 - 9 + 7 = 1 = (-1)^2$. The function `FVector` of `examples/D13/regions` lists the faces by their sign vectors and finds $(3, 9, 7)$.
:::

Stanley's notes state @thm:zsl-faces as their Theorem 2.6, with the same proof [@stanley2007, Theorem 2.6]. They use it for a second proof of @thm:zsl-zaslavsky by the Euler characteristic of a topological space. Here the logic runs the other way: @cor:zsl-euler follows from @thm:zsl-zaslavsky.

::: check chk:zsl-faces

1. Find $f_0(\mathcal{A})$, $f_1(\mathcal{A})$, $f_2(\mathcal{A})$ for three lines through one point, and check @eq:zsl-euler.
2. Find the faces of the arrangement of $m$ points on the line $\mathbb{R}$.
:::
