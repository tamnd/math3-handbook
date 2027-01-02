---
title: A matrix of order $p$
---

Let $u = 1 + E_{12} \in \mathrm{GL}_2$, the matrix with the rows $(1, 1)$ and $(0, 1)$. We look at its powers in two characteristics, and we compare them with the powers of a diagonal matrix.

## The powers of $u$

Since $E_{12}^2 = 0$, we have $(1 + aE_{12})(1 + bE_{12}) = 1 + (a + b)E_{12}$. So $u^m = 1 + mE_{12}$ for each $m \in \mathbb{Z}$, where $m$ stands for $m \cdot 1 \in k$. The map $a \mapsto 1 + aE_{12}$ is an isomorphism of algebraic groups from $\mathbb{G}_a$ onto $U_2$, and it sends $m$ to $u^m$.

Let $\operatorname{char} k = p > 1$. Then $u^p = 1 + pE_{12} = 1$, and $u \neq 1$, so $u$ has order $p$. Its powers form the finite set $\{1 + aE_{12} : a \in \mathbb{F}_p\}$. A finite set of points is closed, so this set is its own closure, a closed subgroup with $p$ elements and dimension $0$.

Let $\operatorname{char} k = 0$. Then the elements $m \cdot 1$ with $m \in \mathbb{Z}$ are pairwise different, so $u$ has infinite order. A closed subset of the line $k$ other than $k$ is the zero set of a nonzero polynomial, so it is finite. So the closure of $\mathbb{Z} \cdot 1$ in $\mathbb{G}_a$ is $\mathbb{G}_a$, and the closure of the powers of $u$ is $U_2$, a connected group of dimension $1$.

## The powers of a diagonal matrix

Now let $s = \operatorname{diag}(2, 1)$, with $\operatorname{char} k \neq 2$, so that $s$ is invertible. Its powers are $\operatorname{diag}(2^m, 1)$. The map $a \mapsto \operatorname{diag}(a, 1)$ is an isomorphism from $\mathbb{G}_m$ onto a closed subgroup of $\mathrm{GL}_2$. In characteristic $0$ the numbers $2^m$ are pairwise different. A closed subset of $\mathbb{G}_m$ other than $\mathbb{G}_m$ is finite, so the closure of the powers of $s$ is a copy of $\mathbb{G}_m$. In characteristic $p > 2$ the element $2$ lies in $\mathbb{F}_p^\times$, so $s$ has a finite order $m$. This order divides $p - 1$, so $m \neq 0$ in $k$.

So both $u$ and $s$ have finite order in characteristic $p > 2$, and infinite order in characteristic $0$. The difference lies elsewhere. The closure of the powers of $u$ is $\mathbb{G}_a$ or a finite group of order $p$. The closure of the powers of $s$ is $\mathbb{G}_m$ or a finite group of an order $m$ with $m \neq 0$ in $k$. The matrix $u - 1$ is nilpotent, and $s$ is diagonalizable.

## The question

The words "diagonalizable" and "nilpotent" describe matrices, so they depend on an embedding in $\mathrm{GL}_n$. The same group $\mathbb{G}_a$ has other embeddings. In characteristic $0$ the map $t \mapsto 1 + tE_{12} + tE_{23} + \frac{t^2}{2}E_{13}$ is an injective homomorphism $\mathbb{G}_a \to \mathrm{GL}_3$, as you can check by a product of two such matrices. Again $1$ goes to a matrix $v$ with $v - 1$ nilpotent.

The question of this chapter is whether this always happens. Is "semisimple" or "unipotent" a property of an element of an algebraic group, which each homomorphism and each embedding keeps? Section 3.3 answers yes. Section 3.6 then explains the two closures of this section.

::: check chk:jdgr-opening
1. Let $\operatorname{char} k = 5$. Find the order of $u = 1 + E_{12}$ and the order of $\operatorname{diag}(2, 1)$.
2. Check that $t \mapsto 1 + tE_{12} + tE_{23} + \frac{t^2}{2}E_{13}$ is a homomorphism $\mathbb{G}_a \to \mathrm{GL}_3$ when $\operatorname{char} k = 0$.
3. Let $\operatorname{char} k = 3$. Find all powers of $-u$, where $u = 1 + E_{12}$, and the order of $-u$.
:::
