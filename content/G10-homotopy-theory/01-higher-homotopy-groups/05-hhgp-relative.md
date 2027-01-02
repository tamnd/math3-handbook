---
title: Relative groups and the exact sequence of a pair
---

The disc $D^2$ with its boundary circle is the first example. The identity of $D^2$ is a map of a disc whose boundary stays in $S^1$, and it cannot be pushed into $S^1$ with the boundary fixed. Maps of this kind form relative homotopy groups. They fit with $\pi_n(A)$ and $\pi_n(X)$ into one long exact sequence, as relative homology does.

## Relative groups

Let $n \ge 1$. We identify $I^{n-1}$ with the face $I^{n-1} \times 0$ of $I^n$, where $s_n = 0$. Let $J^{n-1}$ be the closure of $\partial I^n \setminus I^{n-1}$, so $J^{n-1} = \partial I^{n-1} \times I \cup I^{n-1} \times 1$. For $n = 1$, $I^0$ is the point $0$ and $J^0$ is the point $1$. Let $A \subseteq X$ and $x_0 \in A$. A map of triples $f \colon (I^n, \partial I^n, J^{n-1}) \to (X, A, x_0)$ is a map with $f(\partial I^n) \subseteq A$ and $f(J^{n-1}) = x_0$. A homotopy of such maps is a homotopy through maps of triples. @fig:hhgp-relative shows the faces for $n = 2$ and $n = 3$.

::: figure fig:hhgp-relative {fig=g10-hhgp-relative width=0.85}
(a) The square $I^2$ for a relative class in $\pi_2(X, A, x_0)$. The bottom edge $I^1 \times 0$ goes into $A$, and the other three edges form $J^1$, which goes to $x_0$. (b) The cube $I^3$ for $\pi_3(X, A, x_0)$. The bottom face $I^2 \times 0$ goes into $A$. The other five faces form $J^2$, and they go to the point $x_0$. Dashed edges lie behind the cube.
:::

::: definition def:hhgp-relative (Relative homotopy groups) {lean="none: Mathlib has no relative homotopy groups"}
For $n \ge 1$ the **relative homotopy group** $\pi_n(X, A, x_0)$ is the set of homotopy classes of maps of triples $(I^n, \partial I^n, J^{n-1}) \to (X, A, x_0)$. For $n \ge 2$ it has the sum @eq:hhgp-sum. For $n = 1$ it is a pointed set, with the class of the constant map as its base point.
:::

For $n \ge 2$ the sum uses $s_1$, and $s_1$ is not the last coordinate. So the face $s_n = 0$ of $f + g$ goes into $A$, and the rest of the boundary goes to $x_0$. The proof of part 1 of @prop:hhgp-abelian works without change: each homotopy there keeps the points with $s_n = 0$ at $s_n = 0$ and the points of $J^{n-1}$ in $J^{n-1}$. So $\pi_n(X, A, x_0)$ is a group for $n \ge 2$. For $n \ge 3$ the coordinates $s_1$ and $s_2$ are both free, and the proof of part 2 shows that the group is abelian. If $A = x_0$, then $\pi_n(X, x_0, x_0) = \pi_n(X, x_0)$.

A map of triples $(X, A, x_0) \to (Y, B, y_0)$ induces maps on the relative groups, and homomorphisms for $n \ge 2$, as in @prop:hhgp-induced.

## The compression criterion

A relative class is $0$ when its map can be pushed into $A$.

::: proposition prop:hhgp-compression-criterion (Compression criterion) {lean="none: Mathlib has no relative homotopy groups"}
Let $n \ge 1$. A map of triples $f \colon (I^n, \partial I^n, J^{n-1}) \to (X, A, x_0)$ represents the base point of $\pi_n(X, A, x_0)$ exactly when $f$ is homotopic rel $\partial I^n$ to a map into $A$.
:::

::: proof
Let $c$ be the center of $I^n$, and write $s = (s', s_n)$ and $c = (c', \frac12)$.

Suppose that $f$ is homotopic rel $\partial I^n$ to a map $g$ with $g(I^n) \subseteq A$. A homotopy rel $\partial I^n$ is a homotopy of maps of triples, so $[f] = [g]$. Let $P = (c', -1)$, a point below the cube. The ray from $P$ through $s$ leaves the cube through a point $\rho(s) = P + \lambda(s)(s - P)$ of $J^{n-1}$, where
$$ \lambda(s) = \min \Bigl( \frac{2}{s_n + 1} , \, \frac{1}{2 \| s' - c' \|_\infty} \Bigr) , $$
with the second term left out when $s' = c'$. The first term is at most $2$, so $\lambda$ is continuous, and $\lambda(s) = 1$ for $s \in J^{n-1}$. So $\rho \colon I^n \to J^{n-1}$ is a retraction. The maps $g((1 - u) s + u \rho(s))$ are maps of triples, since $g$ takes all its values in $A$ and the points of $J^{n-1}$ stay fixed. They form a homotopy from $g$ to $g \circ \rho$, which is constant with the value $x_0$.

Conversely let $F \colon I^n \times I \to X$ be a homotopy of maps of triples from $f$ to the constant map. Then $F$ sends $\partial I^n \times I$ and $I^n \times 1$ into $A$. For $s \in I^n$ let $r = \| s - c \|_\infty$ and put
$$ k(s) = \begin{cases} (c + 2(s - c), \, 1) & \text{if } r \le \frac14 , \\ \bigl( c + \frac{s - c}{2r}, \, \frac{1}{2r} - 1 \bigr) & \text{if } r \ge \frac14 . \end{cases} $$
The two lines agree at $r = \frac14$. The map $k$ sends $I^n$ into $\partial I^n \times I \cup I^n \times 1$, and $k(s) = (s, 0)$ for $s \in \partial I^n$, where $r = \frac12$. Let $k_u = (1 - u)(s, 0) + u \, k(s)$ in the convex set $I^n \times I$. Then $F \circ k_u$ is a homotopy rel $\partial I^n$ from $f$ to $F \circ k$, and $F \circ k$ takes its values in $A$.
:::

## The exact sequence of a pair

Let $i \colon (A, x_0) \to (X, x_0)$ and $j \colon (X, x_0, x_0) \to (X, A, x_0)$ be the inclusions. The boundary map $\partial \colon \pi_n(X, A, x_0) \to \pi_{n-1}(A, x_0)$ restricts a map to the face $I^{n-1}$. The restriction sends $\partial I^{n-1} \subseteq J^{n-1}$ to $x_0$, so it is a map of cubes. For $n = 1$, $\partial [f]$ is the path component of $f(0)$ in $A$. A homotopy of maps of triples restricts to a homotopy in $A$, so $\partial$ is well defined, and for $n \ge 2$ it is a homomorphism, since the sum uses $s_1$.

The last three sets of the sequence below are only pointed sets. A sequence of pointed sets $K \xrightarrow{a} L \xrightarrow{b} M$ is exact at $L$ if the image of $a$ is the set of points that $b$ sends to the base point of $M$. For groups this is the usual exactness.

::: theorem thm:hhgp-pair-sequence (The exact sequence of a pair) {lean="none: Mathlib has no relative homotopy groups"}
The sequence
$$ \begin{gathered} \cdots \to \pi_n(A, x_0) \xrightarrow{i_*} \pi_n(X, x_0) \xrightarrow{j_*} \pi_n(X, A, x_0) \xrightarrow{\partial} \pi_{n-1}(A, x_0) \to \cdots \\ \cdots \to \pi_1(X, A, x_0) \xrightarrow{\partial} \pi_0(A, x_0) \xrightarrow{i_*} \pi_0(X, x_0) \end{gathered} $$ {#eq:hhgp-pair-sequence}
is exact at each term except the last. At $\pi_1(X, A, x_0)$ this means that the classes with $\partial [f]$ equal to the component of $x_0$ are the classes $j_*[g]$. At $\pi_0(A, x_0)$ it means that the components of $A$ that lie in the component of $x_0$ in $X$ are the components $\partial [f]$.
:::

The sequence ends at $\pi_0(X, x_0)$, and the theorem says nothing there. The map $i_*$ to $\pi_0(X)$ is onto exactly when each path component of $X$ meets $A$, which is an extra condition. For example, let $X$ be a space of two points and $A$ one of them: the map $i_* \colon \pi_0(A) \to \pi_0(X)$ is not onto.

::: proof
*Plan.* There are three kinds of terms. At $\pi_n(X)$ the compression criterion does the work. At $\pi_n(X, A)$ a null homotopy of the bottom face is glued below the cube. At $\pi_{n-1}(A)$ a null homotopy in $X$ is read as a map of triples.

*At $\pi_n(X, x_0)$, $n \ge 1$.* A map of cubes into $A$ is a map into $A$, so $j_* i_* = 0$ by @prop:hhgp-compression-criterion. If $j_*[f] = 0$, the criterion gives a homotopy rel $\partial I^n$ from $f$ to a map $g$ into $A$. This is a homotopy of maps of cubes, so $[f] = i_*[g]$.

*At $\pi_n(X, A, x_0)$, $n \ge 1$.* If $f(\partial I^n) = x_0$, then $f$ is constant on $I^{n-1}$, so $\partial j_* = 0$. Now let $\partial [f]$ be the base point. For $n \ge 2$ there is a homotopy $G \colon I^{n-1} \times I \to A$ of maps of cubes from $f|_{I^{n-1}}$ to the constant map. For $n = 1$ let $G$ be a path in $A$ from $f(0)$ to $x_0$. Let $f'$ on $I^{n-1} \times [-1, 1]$ be $G(s', -s_n)$ for $s_n \le 0$ and $f(s', s_n)$ for $s_n \ge 0$. It sends the whole boundary of $I^{n-1} \times [-1, 1]$ to $x_0$, so $g(s', s_n) = f'(s', 2 s_n - 1)$ is a map of cubes. The maps $f_\tau(s', s_n) = f'(s', (1 + \tau) s_n - \tau)$ for $\tau \in I$ are maps of triples: on the face $s_n = 0$ the value is $G(s', \tau) \in A$, and on $J^{n-1}$ it is $x_0$. They form a homotopy from $f$ to $g$, so $[f] = j_*[g]$.

*At $\pi_{n-1}(A, x_0)$, $n \ge 1$.* For a map of triples $f$, the map $(s', t) \mapsto f(s', t)$ is a homotopy in $X$ from $f|_{I^{n-1}}$ to the constant map, and it keeps $\partial I^{n-1}$ at $x_0$. For $n = 1$ it is a path in $X$ from $f(0)$ to $x_0$. So $i_* \partial = 0$. Conversely let $h \colon I^{n-1} \to A$ be a map of cubes, and let $H \colon I^{n-1} \times I \to X$ be a homotopy of maps of cubes from $h$ to the constant map. For $n = 1$ let $H$ be a path in $X$ from the point $h \in A$ to $x_0$. Read $H$ as a map $I^n \to X$. It sends the face $s_n = 0$ to $h$, into $A$, and $J^{n-1}$ to $x_0$. So it is a map of triples with $\partial [H] = [h]$.
:::

## Connected spaces and pairs

::: definition def:hhgp-n-connected ($n$-connected spaces and pairs) {lean="none: math3-lean has no tie to this label yet"}
Let $n \ge 0$.

1. A nonempty space $X$ is an **n-connected space** if $\pi_i(X, x_0)$ has one element for $0 \le i \le n$ and each $x_0 \in X$.
2. A pair $(X, A)$ is $n$-connected if each path component of $X$ meets $A$, and $\pi_i(X, A, x_0)$ has one element for $1 \le i \le n$ and every $x_0 \in A$.
:::

An $n$-connected space is path-connected and, for $n \ge 1$, simply connected. By @prop:hhgp-spheres, $S^n$ is $(n - 1)$-connected. For $n = 0$ part 2 asks only that each path component of $X$ meets $A$, which says that $i_* \colon \pi_0(A) \to \pi_0(X)$ is onto.

The words "every $x_0$" matter when $A$ is not path-connected. Let $X$ be the union of two disjoint circles $C_1$ and $C_2$, and let $A = C_1 \cup \{ p \}$ with $p \in C_2$. For $x_0 \in C_1$ each map of triples lies in $C_1 \subseteq A$, so $\pi_i(X, A, x_0)$ is one point for all $i$, by the compression criterion. At $p$ a loop around $C_2$ is a map of triples, and it is not homotopic rel its ends to a map into $A \cap C_2 = \{ p \}$. So $\pi_1(X, A, p)$ has two or more elements.

With "every $x_0$" the exact sequence gives the expected consequence. Let $(X, A)$ be $n$-connected with $n \ge 1$. Exactness at $\pi_0(A, x_0)$ for each $x_0 \in A$ says that only the component of $x_0$ goes to the component of $x_0$ in $X$. So $i_*$ is a bijection on $\pi_0$. For $1 \le i < n$ it is an isomorphism on $\pi_i$, and for $i = n$ it is onto.

## The cone

Let $C X = (X \times I) / (X \times 1)$ be the cone of G5, with $X$ as the subspace $X \times 0$.

::: example ex:hhgp-cone (The cone)
For $x_0 \in X$ and $n \ge 1$, $\partial \colon \pi_n(C X, X, x_0) \to \pi_{n-1}(X, x_0)$ is a bijection, and an isomorphism for $n \ge 2$.

The cone is contractible by @prop:htpy-cone-contractible, so $\pi_n(C X, x_0) = 0$ for all $n \ge 0$ by @prop:hhgp-homotopy-invariance. For $n \ge 2$ the exact sequence $0 \to \pi_n(C X, X) \to \pi_{n-1}(X) \to 0$ makes $\partial$ an isomorphism. For $n = 1$ exactness at $\pi_0(X)$ shows that $\partial$ is onto. It is injective: let $f$ and $g$ be paths in $C X$ from points of $X$ to $x_0$, with $f(0)$ and $g(0)$ joined by a path $\delta$ in $X$. The cone is simply connected, so $f \simeq_p \delta \cdot g$ by @prop:fgrp-path-laws. The paths $\delta(u + (1 - u) t)$ followed by $g$ form a homotopy of maps of triples from $\delta \cdot g$ to $g$, after a reparametrization. So $[f] = [g]$.

By @thm:svk-every-group each group $G$ is $\pi_1(X_G)$ for a CW complex $X_G$ of dimension at most $2$. So $G \cong \pi_2(C X_G, X_G)$, and each group is a relative $\pi_2$. In particular $\pi_2(X, A)$ need not be abelian.
:::

::: check chk:hhgp-relative
1. Show that $\pi_1(X, A, x_0)$ is the set of homotopy classes of paths that start in $A$ and end at $x_0$, with the start allowed to move in $A$.
2. Use @thm:hhgp-pair-sequence to compute $\pi_n(D^2, S^1)$ for all $n \ge 1$ from Section 1.4.
3. Show that $\pi_n(X, X, x_0)$ has one element for each $n \ge 1$.
:::
