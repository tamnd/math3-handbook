---
title: Arrangements
---

This section fixes the words for finite sets of hyperplanes over a field. In the whole chapter $\mathbb{K}$ is a field and $n \ge 0$ is an integer. Elimination, the rank of a matrix and the results of A1 on linear systems hold over every field (@sec:other-fields). The proofs of A1 on bases, dimension and determinants also use only the rules of a field. We use all these results over $\mathbb{K}$.

## Hyperplanes

For $a, x \in \mathbb{K}^n$ write $a \cdot x = a_1 x_1 + \dots + a_n x_n$. An *affine subspace* of $\mathbb{K}^n$ is a set $v + V = \{ v + w : w \in V \}$, where $v \in \mathbb{K}^n$ and $V$ is a subspace. The set determines $V$, as the set of the differences of its points, and its *dimension* is $\dim V$. Let $A$ be an $m \times n$ matrix of rank $\rho$, and let $A x = b$ have a solution. By @thm:solution-structure and @thm:rank-nullity, the solutions form an affine subspace of dimension $n - \rho$.

A *hyperplane* of $\mathbb{K}^n$ is a set $H = \{ x \in \mathbb{K}^n : a \cdot x = b \}$ with $a \neq 0$ and $b \in \mathbb{K}$, and $a$ is a *normal vector* of $H$. Let $u_1, \dots, u_n$ be the standard basis of $\mathbb{K}^n$. If $a_i \neq 0$, then $(b / a_i) u_i \in H$, so $H$ is an affine subspace of dimension $n - 1$. The whole space $\mathbb{K}^n$ is not a hyperplane, since $a \neq 0$. For $n = 0$ the space $\mathbb{K}^0 = \{0\}$ has no hyperplane. For $n = 1$ the hyperplanes are the points $\{b / a\}$ of $\mathbb{K}$.

::: lemma lem:har-same-hyperplane (Two hyperplanes) {lean="none: Mathlib has `AffineSubspace` but no hyperplanes given by one equation; planned for Math3/D13/Ch12Arrangements.lean, which is not written yet"}
Let $H = \{ a \cdot x = b \}$ and $H' = \{ a' \cdot x = b' \}$ be hyperplanes of $\mathbb{K}^n$.

1. If $H \subseteq H'$, then $(a', b') = c \, (a, b)$ for some $c \neq 0$ in $\mathbb{K}$, and $H = H'$.
2. If $H \cap H' = \emptyset$, then $a' = c \, a$ for some $c \neq 0$.
3. If $a'$ is not a multiple of $a$, then $H \cap H'$ is an affine subspace of dimension $n - 2$.
:::

::: proof
Let $A$ be the $2 \times n$ matrix with the rows $a$ and $a'$, so that $H \cap H'$ is the solution set of $A x = (b, b')$. The rank of $A$ is $1$ or $2$.

1. Here $H \cap H' = H$ is nonempty of dimension $n - 1 = n - \operatorname{rank} A$, so $\operatorname{rank} A = 1$. By @thm:row-rank-column-rank the row space has dimension $1$, so $a' = c \, a$ with $c \neq 0$. For $x \in H$ we get $b' = a' \cdot x = c \, (a \cdot x) = c \, b$. Then $a' \cdot x = b'$ says $c \, (a \cdot x - b) = 0$, so $H' = H$.
2. If $\operatorname{rank} A = 2$, then $[A \mid (b, b')]$ has rank $2$ too, since it has two rows. By @cor:consistency the system has a solution. So an empty intersection forces $\operatorname{rank} A = 1$, and $a' = c \, a$ as in part 1.
3. Here $\operatorname{rank} A = 2$, the system has a solution as in part 2, and the solutions have dimension $n - 2$.
:::

So a hyperplane determines its equation up to a nonzero factor. Two hyperplanes are *parallel* if their normal vectors are multiples of each other. Let $H$ and $H'$ be parallel with a common point $x$. Then $a' = c \, a$ gives $b' = a' \cdot x = c \, b$, so $H = H'$. So two different hyperplanes are either parallel with no common point, or they meet in an affine subspace of dimension $n - 2$, by part 3 of the lemma.

## Arrangements

::: definition def:har-arrangement (Hyperplane arrangement) {lean="none: Mathlib has `AffineSubspace` and `Module.finrank` but no hyperplane arrangements; planned for Math3/D13/Ch12Arrangements.lean, which is not written yet"}
A **hyperplane arrangement** in $\mathbb{K}^n$ is a finite set $\mathcal{A}$ of hyperplanes of $\mathbb{K}^n$. For each $H \in \mathcal{A}$ fix an equation $a_H \cdot x = b_H$. For $\mathcal{B} \subseteq \mathcal{A}$ let $\bigcap \mathcal{B}$ be the intersection of the hyperplanes in $\mathcal{B}$, with $\bigcap \emptyset = \mathbb{K}^n$, and let $\operatorname{rank} \mathcal{B}$ be the dimension of the span of the vectors $a_H$ with $H \in \mathcal{B}$. The *rank* of $\mathcal{A}$ is $\operatorname{rank} \mathcal{A}$. A set $\mathcal{B} \subseteq \mathcal{A}$ is *central* if $\bigcap \mathcal{B} \neq \emptyset$. The arrangement $\mathcal{A}$ is a **central arrangement** if $\mathcal{A}$ is central, and an **essential arrangement** if $\operatorname{rank} \mathcal{A} = n$.
:::

By @lem:har-same-hyperplane, the rank does not depend on the chosen equations. Let $A_{\mathcal{B}}$ be the matrix with the rows $a_H$ for $H \in \mathcal{B}$, and let $b_{\mathcal{B}}$ be the column of the numbers $b_H$. Then $\bigcap \mathcal{B}$ is the solution set of $A_{\mathcal{B}} x = b_{\mathcal{B}}$, and $\operatorname{rank} \mathcal{B} = \operatorname{rank} A_{\mathcal{B}}$ by @thm:row-rank-column-rank. By @cor:consistency, $\mathcal{B}$ is central exactly when $\operatorname{rank} [A_{\mathcal{B}} \mid b_{\mathcal{B}}] = \operatorname{rank} A_{\mathcal{B}}$, and then
$$ \dim \bigcap \mathcal{B} = n - \operatorname{rank} \mathcal{B} . $$ {#eq:har-dim}

The *empty arrangement* $\emptyset$ in $\mathbb{K}^n$ has the rank $0$. It is central, since $\bigcap \emptyset = \mathbb{K}^n$, and it is essential only for $n = 0$. The only arrangement in $\mathbb{K}^0$ is the empty one. An arrangement in $\mathbb{K}^1$ is a finite set of points. It is central when it has at most one point, and essential when it is not empty.

The three lines of case 1 in @sec:har-opening form an essential arrangement that is not central. In case 2 the arrangement is central and essential, and in case 3 it is essential and not central. In case 4 it has the rank $1$, so it is neither central nor essential. The *coordinate hyperplanes* $x_i = 0$ for $1 \le i \le n$ form a central and essential arrangement in $\mathbb{K}^n$.

## General position and products

::: definition def:har-general-position (General position) {lean="none: Mathlib has `AffineIndependent` but no arrangements in general position; planned for Math3/D13/Ch12Arrangements.lean, which is not written yet"}
An arrangement $\mathcal{A}$ in $\mathbb{K}^n$ is an **arrangement in general position** if each $\mathcal{B} \subseteq \mathcal{A}$ with $\lvert \mathcal{B} \rvert \le n$ has $\bigcap \mathcal{B} \neq \emptyset$ of dimension $n - \lvert \mathcal{B} \rvert$, and each $\mathcal{B} \subseteq \mathcal{A}$ with $\lvert \mathcal{B} \rvert \ge n + 1$ has $\bigcap \mathcal{B} = \emptyset$.
:::

By @eq:har-dim, the first condition says that each $n$ or fewer normal vectors of $\mathcal{A}$ are linearly independent. Such a set $\mathcal{B}$ is then central by @cor:consistency, since $[A_{\mathcal{B}} \mid b_{\mathcal{B}}]$ has only $\lvert \mathcal{B} \rvert$ rows. The empty arrangement and each arrangement with one hyperplane are in general position. Lines in the plane are in general position when no two are parallel and no three pass through one point, as in case 1 of @sec:har-opening. For $m \ge 1$ the lines $y = kx + k^2$ in $\mathbb{R}^2$ with $k = 1, \dots, m$ are an example. The lines for $k \neq l$ meet in the point $(-(k + l), -kl)$, and a third line $y = jx + j^2$ passes through it only if $(j - k)(j - l) = 0$.

Let $\mathcal{A}$ be an arrangement in $\mathbb{K}^n$ and $\mathcal{B}$ an arrangement in $\mathbb{K}^{n'}$. Their *product* $\mathcal{A} \times \mathcal{B}$ is the arrangement in $\mathbb{K}^{n + n'}$ of the hyperplanes $H \times \mathbb{K}^{n'}$ for $H \in \mathcal{A}$ and $\mathbb{K}^n \times H'$ for $H' \in \mathcal{B}$. For example, the coordinate hyperplanes of $\mathbb{K}^n$ form the product of $n$ copies of the arrangement $\{\{0\}\}$ in $\mathbb{K}^1$.

## Making an arrangement essential

An arrangement of rank $r < n$ has a direction along which nothing changes. In case 4 of @sec:har-opening the three lines $x = 0$, $x = 1$, $x = 2$ do not depend on $y$, and the arrangement is the three points $0, 1, 2$ of the line $\mathbb{R}$, times $\mathbb{R}$. The next proposition does this for every arrangement and every field.

::: proposition prop:har-essential (The essential form) {lean="none: Mathlib has `Submodule.IsCompl` and `Module.finrank` but no arrangements; planned for Math3/D13/Ch12Arrangements.lean, which is not written yet"}
Let $\mathcal{A}$ be an arrangement in $\mathbb{K}^n$ of rank $r$, and let $W = \{ w \in \mathbb{K}^n : a_H \cdot w = 0 \text{ for all } H \in \mathcal{A} \}$. Then $\dim W = n - r$. Let $U$ be a subspace with $U + W = \mathbb{K}^n$ and $U \cap W = \{0\}$, and let $\varphi : \mathbb{K}^r \to U$ be a linear bijection. For $H \in \mathcal{A}$ put $H^{e} = \varphi^{-1}(H \cap U)$.

1. Each $H^{e}$ is a hyperplane of $\mathbb{K}^r$, and $H \mapsto H^{e}$ is injective. So $\mathcal{A}^{e} = \{ H^{e} : H \in \mathcal{A} \}$ is an arrangement in $\mathbb{K}^r$ with $\lvert \mathcal{A} \rvert$ hyperplanes.
2. The arrangement $\mathcal{A}^{e}$ is essential.
3. For $\mathcal{B} \subseteq \mathcal{A}$ let $\mathcal{B}^{e} = \{ H^{e} : H \in \mathcal{B} \}$. Then $\bigcap \mathcal{B} \neq \emptyset$ exactly when $\bigcap \mathcal{B}^{e} \neq \emptyset$, and then $\dim \bigcap \mathcal{B}^{e} = \dim \bigcap \mathcal{B} - (n - r)$. The map $x \mapsto \varphi^{-1}(x \cap U)$ is a bijection from the nonempty sets $\bigcap \mathcal{B}$ onto the nonempty sets $\bigcap \mathcal{B}^{e}$, and $x \subseteq y$ exactly when $\varphi^{-1}(x \cap U) \subseteq \varphi^{-1}(y \cap U)$.
:::

Such a $U$ exists. Extend a basis of $W$ to a basis of $\mathbb{K}^n$ (@thm:basis-exists), and let $U$ be the span of the added vectors. We call $\mathcal{A}^{e}$ an *essential form* of $\mathcal{A}$.

::: proof
The space $W$ is the null space of $A_{\mathcal{A}}$, which has the rank $r$, so $\dim W = n - r$ by @thm:rank-nullity. By @thm:dimension-of-sum, $\dim U = r$.

Step 1. Let $x = \bigcap \mathcal{B}$ be nonempty. By @thm:solution-structure, $x = v + V$, where $V$ is the null space of $A_{\mathcal{B}}$, and $W \subseteq V$. So $x + W = x$. Each $y \in x$ is $y = u + w$ with $u \in U$ and $w \in W$, and $u = y - w \in x$. Hence $x \cap U \neq \emptyset$ and $x = (x \cap U) + W$. In particular $x$ is determined by $x \cap U$, and $x \subseteq y$ exactly when $x \cap U \subseteq y \cap U$, for nonempty sets $x$ and $y$ of this kind.

Step 2. Take $u \in x \cap U$. Then $x \cap U = u + (V \cap U)$. Each $v' \in V$ is $u' + w'$ with $u' \in U$, $w' \in W$, and $u' = v' - w' \in V$. So $V = (V \cap U) + W$ with $(V \cap U) \cap W = \{0\}$, and $\dim (V \cap U) = \dim V - (n - r)$ by @thm:dimension-of-sum. The bijection $\varphi^{-1}$ keeps dimensions.

Step 3. Since $\varphi$ is a bijection onto $U$, we get $\varphi^{-1}(\bigcap \mathcal{B} \cap U) = \bigcap \mathcal{B}^{e}$. With steps 1 and 2 this proves part 3.

Step 4. For $H \in \mathcal{A}$ we have $H^{e} = \{ y \in \mathbb{K}^r : a_H \cdot \varphi(y) = b_H \} = \{ y : a'_H \cdot y = b_H \}$, where $a'_H = (a_H \cdot \varphi(u_1), \dots, a_H \cdot \varphi(u_r))$ with the standard basis $u_1, \dots, u_r$ of $\mathbb{K}^r$. By step 2, $H^{e}$ has dimension $r - 1$. If $a'_H = 0$, the set would be empty or all of $\mathbb{K}^r$, so $a'_H \neq 0$ and $H^{e}$ is a hyperplane. By step 1, $H^{e}$ determines $H$. This proves part 1.

Step 5. The map $f(a) = (a \cdot \varphi(u_1), \dots, a \cdot \varphi(u_r))$ is linear, and it maps the span $S$ of the vectors $a_H$ onto the span of the vectors $a'_H$. Let $a \in S$ with $f(a) = 0$. Then $a \cdot u = 0$ for $u \in U$, and $a \cdot w = 0$ for $w \in W$, since $a$ is a combination of the $a_H$. So $a \cdot y = 0$ for all $y \in U + W = \mathbb{K}^n$, and $a = 0$. Hence $f$ is injective on $S$, the vectors $a'_H$ span a space of dimension $r$, and $\mathcal{A}^{e}$ is essential.
:::

The essential form depends on $U$ and $\varphi$, but by part 3 its order of intersections does not. For case 4 of @sec:har-opening, take $U = \{ (s, 0) \}$ and $\varphi(s) = (s, 0)$. Then $\mathcal{A}^{e}$ is the set of the points $0, 1, 2$ of $\mathbb{R}$. If $r = n$, then $W = \{0\}$ and $U = \mathbb{K}^n$. If $\mathcal{A}$ is empty, then $r = 0$ and $\mathcal{A}^{e}$ is the empty arrangement in $\mathbb{K}^0$.

::: check chk:har-arrangements

1. Find the rank of $\{ \{0\}, \{1\} \}$ in $\mathbb{K}^1$. Is it central? Is it essential?
2. Which of the equations $x + y = 1$, $2x + 2y = 2$ and $x + y = 2$ define the same line of $\mathbb{Q}^2$? How many lines does the arrangement of the three equations have?
3. Let $\mathcal{A}$ consist of $x_1 = x_2$ and $x_2 = x_3$ in $\mathbb{K}^3$. Find $W$, a subspace $U$ and an essential form of $\mathcal{A}$.
:::
