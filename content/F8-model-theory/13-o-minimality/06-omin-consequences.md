---
title: What the cells give
---

Once a set is a finite union of cells, many questions about it become finite. This section has three of them: the number of its pieces, a common bound for a whole family, and the passage to other structures.

## Components

::: corollary cor:omin-components (Components)
Let $X \subseteq M^n$ be definable and nonempty. Then $X$ is a disjoint union of finitely many nonempty definably connected definable sets $X_1, \dots, X_r$ that are open and closed in $X$. Each definably connected subset of $X$ lies in one of them, so they are unique.
:::

::: proof
Write $X$ as a disjoint union of cells $C_1, \dots, C_k$. For each $i$ let $P_i$ be the union of all sets $Q$ with $C_i \subseteq Q \subseteq X$ that are definably connected and unions of some of the cells. By @lem:omin-open-cell the set $C_i$ is one of these $Q$, and by @lem:omin-connected $P_i$ is again one. If $P_i \cap P_j \neq \emptyset$, then $P_i \cup P_j$ is definably connected, so $P_i = P_j$. Let $X_1, \dots, X_r$ be the different sets among the $P_i$.

We show that $P_i$ is closed in $X$. Let $a \in X$ lie in the closure of $P_i$, and let $C_j$ be the cell with $a \in C_j$. Then $P_i \cup \{a\}$ is definably connected, and so is $P_i \cup C_j$, because both contain $a$. Hence $C_j \subseteq P_i$. So all $X_l$ are closed in $X$. The complement of $X_l$ in $X$ is a finite union of closed sets, so $X_l$ is open in $X$.

If $Y \subseteq X$ is definably connected and meets $X_l$, then $Y \cap X_l$ is open and closed in $Y$, so $Y \subseteq X_l$.
:::

The sets $X_1, \dots, X_r$ are the *definably connected components* of $X$. The curve $y^2 = x^3 - x$ in $\mathbb{R}^2$ has two of them, an oval over $[-1, 0]$ and a branch over $[1, \infty)$. The hyperbola $xy = 1$ has two.

## A bound for a whole family

::: corollary cor:omin-uniform (Uniform bounds)
Let $Z \subseteq M^{m+n}$ be definable, and let $\mathcal{D}$ be a decomposition of $M^{m+n}$ that is compatible with $Z$. For each $x \in M^m$ the nonempty sets among the fibers $C_x$ with $C \in \mathcal{D}$ form a decomposition of $M^n$ that is compatible with $Z_x$.

So there is a number $N$ such that for each $x \in M^m$ the set $Z_x$ is a union of at most $N$ cells and has at most $N$ definably connected components. For $n = 1$ each $Z_x$ is a union of at most $N$ points and intervals.
:::

::: proof
Use induction on $n$. For $n = 0$ the point $x$ lies in exactly one cell of $M^m$, and $M^0$ is the decomposition. For $n \geq 1$ the cells of $\mathcal{D}$ stand over the cells $C$ of a decomposition of $M^{m+n-1}$. By induction the nonempty sets $C_x$ form a decomposition of $M^{n-1}$. If $f_1 < \dots < f_k$ are the functions on $C$, then the functions $f_i(x, \cdot)$ on $C_x$ are definable, continuous and in the same order. The fibers over $x$ of the graphs and bands of the $f_i$ are the graphs and bands of the $f_i(x, \cdot)$. So we have a decomposition of $M^n$. Let $N$ be the number of the cells in $\mathcal{D}$ that lie in $Z$. Each cell is definably connected, so it lies in one component.
:::

@fig:omin-fibers shows a family of finite sets. The set $Z_x$ consists of the real roots of $y^3 - 3y - x$.

::: figure fig:omin-fibers {fig=f8-omin-fibers width=0.75}
The curve $x = y^3 - 3y$ as a family of finite sets over the first axis. The number of points in the fiber is $1$, $2$, $3$, $2$, $1$ over the five cells $(-\infty, -2)$, $\{-2\}$, $(-2, 2)$, $\{2\}$, $(2, \infty)$. The picture leaves out the bands between the arcs, which are cells too.
:::

The bound can be used to write "$Z_x$ is infinite" as a formula. For $n = 1$ the set $Z_x$ is infinite if and only if it contains an interval. By @lem:omin-finiteness a definable family cannot contain finite sets of all sizes. In the structure $(\mathbb{Z}, <)$, which is not dense, the family of the sets $\{z : a < z < b\}$ does contain finite sets of all sizes.

## Structures with the same sentences

The definition of o-minimality speaks about sets with parameters from one structure. Two structures with the same sentences have different parameters. The uniform bound closes this gap.

::: corollary cor:omin-elementary (O-minimality is a property of the theory)
Let $\mathfrak{M}$ be o-minimal, and let $\mathfrak{N}$ be a structure for the same language with $\mathfrak{N} \equiv \mathfrak{M}$. Then $\mathfrak{N}$ is o-minimal.
:::

::: proof
The order of $\mathfrak{N}$ is dense and has no endpoints, since sentences say this. Let $\varphi(x, y)$ be a formula without parameters, where $x$ is a tuple of $m$ variables and $y$ is one variable. By @cor:omin-uniform there is $K \geq 1$ such that for each $a \in M^m$ the set $\varphi(\mathfrak{M}, a) = \{y : \mathfrak{M} \models \varphi(a, y)\}$ is a union of at most $K$ points and intervals. Together these have at most $2K$ points and ends in $M$. So the following holds in $\mathfrak{M}$.

For all $x$ there are $z_1, \dots, z_{2K}$ such that for all $y$ and $y'$ that are different from all $z_i$ and satisfy $y < z_i \leftrightarrow y' < z_i$ for all $i$, we have $\varphi(x, y) \leftrightarrow \varphi(x, y')$.

This is a sentence, so it holds in $\mathfrak{N}$. Let $b \in N^m$, and take $z_1, \dots, z_{2K} \in N$ for $x = b$. These points cut $N$ into finitely many intervals, and each interval lies in $\varphi(\mathfrak{N}, b)$ or misses it. So $\varphi(\mathfrak{N}, b)$ is a finite union of points and intervals.
:::

A complete theory with a dense order is called o-minimal if one model of it, and then each, is o-minimal. The theories $\operatorname{DLO}$, $\operatorname{DOAG}$ and $\operatorname{RCF}$ are examples. For these three we knew already that every model is o-minimal, by elimination of quantifiers. For a structure such as the real field with the exponential function the corollary is the only general way: o-minimality is proved for the real numbers and then holds in every structure with the same sentences.

::: example ex:omin-nonstandard (A field with infinite elements)
Let $R$ be a real closed field that contains $\mathbb{R}$ and an element larger than all real numbers. The set $\mathbb{R} \subseteq R$ has an upper bound and no supremum: if $s$ is an upper bound, so is $s - 1$. By @prop:omin-supremum the set $\mathbb{R}$ is not definable in $R$. The same argument shows that the set of the elements between two integers is not definable. Such sets show how much weaker definable connectedness is than connectedness, since $\mathbb{R}$ together with all $x \in R$ below some real number is open and closed in $R$.
:::

::: check chk:omin-consequences

1. How many definably connected components has the complement of the unit circle in $\mathbb{R}^2$?
2. For $c \in \mathbb{R}$ let $Z_c$ be the set of all $y$ with $y^4 - 2y^2 = c$. Find the largest number of points in a set $Z_c$, and all numbers that occur.
3. Why is it not sufficient in the proof of @cor:omin-elementary that each set $\varphi(\mathfrak{M}, a)$ is a finite union of points and intervals?
:::
