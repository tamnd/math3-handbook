---
title: Schur's theorem
---

Ramsey theory is not only about graphs. In 1916 I. Schur studied the equation $x^m + y^m = z^m$ modulo a prime $p$ [@schur1916]. On the way he proved a statement about the equation $x + y = z$ in the positive integers. Ramsey's theorem was not known then, but today it gives a short proof.

## Sum-free sets

::: definition def:sum-free (Sum-free set)
A set $A$ of positive integers is **sum-free** if there are no $x, y \in A$ with $x + y \in A$. Here $x = y$ is allowed: a sum-free set never contains both $x$ and $2x$.
:::

::: lean def:sum-free
:::

The odd numbers form a sum-free set, since the sum of two odd numbers is even. The set $\{n + 1, \dots, 2n\}$ is sum-free, since the sum of two of its elements is at least $2n + 2$. The set $\{1, 2, 3\}$ is not sum-free, since $1 + 2 = 3$, and neither is $\{2, 4\}$, since $2 + 2 = 4$.

Color the integers $1, \dots, N$ with $r$ colors. Then each color class is sum-free exactly when no $x$, $y$ and $x + y$ have the same color. Can you split $\{1, \dots, N\}$ into $r$ sum-free sets? For $r = 2$ the split $\{1, 4\}$ and $\{2, 3\}$ works for $N = 4$. For $N = 5$, no split into two sum-free sets exists (@chk:ram-schur). Schur's theorem says that for each $r$, the answer is no when $N$ is large enough.

## The theorem

::: theorem thm:schur (Schur's theorem)
Let $r \ge 1$ and $N = R_r(3) - 1$. Then for each coloring of $\{1, \dots, N\}$ with $r$ colors, there are $x, y \in \{1, \dots, N\}$ such that $x$, $y$ and $x + y$ have the same color.
:::

::: proof
Let $c$ be a coloring of $\{1, \dots, N\}$ with $r$ colors. Take the complete graph on the $N + 1$ vertices $1, \dots, N + 1$. Give the edge $\{i, j\}$ the color $c(|i - j|)$. This is a coloring of the edges of $K_{N+1}$ with $r$ colors, since $|i - j|$ lies between 1 and $N$. As $N + 1 = R_r(3)$, there is a monochromatic triangle $\{i, j, k\}$, say with $i < j < k$. Put $x = j - i$, $y = k - j$ and $z = k - i$. Then $x + y = z$, and $x$, $y$, $z$ are the colors of the edges $\{i, j\}$, $\{j, k\}$ and $\{i, k\}$ under $c$. These three edges have the same color, so $c(x) = c(y) = c(z)$.
:::

::: lean thm:schur
:::

The proof turns a coloring of numbers into a coloring of edges by differences. A monochromatic triangle gives three differences, and the differences of three numbers always satisfy $x + y = z$.

In the language of sum-free sets: $\{1, \dots, N\}$ cannot be split into $r$ sum-free sets when $N \ge R_r(3) - 1$. With $r = 2$ this gives $N = R(3, 3) - 1 = 5$, the exact answer. With $r = 3$ it gives $N = 16$ from @prop:ram-r333.

## How far can you go?

Let $S(r)$ be the largest $N$ such that $\{1, \dots, N\}$ can be split into $r$ sum-free sets. By @thm:schur, $S(r) \le R_r(3) - 2$. The first values are $S(1) = 1$, $S(2) = 4$ and $S(3) = 13$. @fig:schur-coloring shows a split of $\{1, \dots, 13\}$ into three sum-free sets. No split of $\{1, \dots, 14\}$ exists.

::: figure fig:schur-coloring {fig=d1-schur-coloring width=0.95}
The numbers $1, \dots, 13$ in three colors, each class sum-free: $\{1, 4, 10, 13\}$, $\{2, 3, 11, 12\}$ and $\{5, 6, 7, 8, 9\}$. Each arc joins two numbers of one class with the sum 14. So the number 14 cannot join any of the three classes.
:::

::: example ex:ram-schur-check (Checking the three classes)
In the class $\{5, 6, 7, 8, 9\}$, each sum is at least 10, so it is sum-free. In $\{1, 4, 10, 13\}$, the differences of two elements are $3$, $9$, $12$, $6$, $9$ and $3$, and the doubles are $2$, $8$, $20$ and $26$. None of them lies in the class, so no $x + y$ in the class equals another element of it. The class $\{2, 3, 11, 12\}$ has the differences $1$, $9$, $10$, $8$, $9$, $1$ and the doubles $4$, $6$, $22$, $24$, again none in the class.
:::

The next values are $S(4) = 44$, found by L. D. Baumert in 1965 with a computer, and $S(5) = 160$. M. Heule proved $S(5) = 160$ in 2017 with a SAT solver, in a computation of 14 years of processor time [@heule2018]. The value $S(6)$ is unknown.

Schur used his theorem for congruences. For each $m$ and each large enough prime $p$, he proved that $x^m + y^m \equiv z^m \pmod p$ has a solution with $x$, $y$, $z$ not divisible by $p$. So Fermat's equation $x^m + y^m = z^m$ cannot be ruled out by working modulo a single prime.

::: check chk:ram-schur
1. Show that $\{1, \dots, 5\}$ cannot be split into two sum-free sets. (Start with the class of 1 and the class of 2.)
2. Use the Go function `Schur` or a hand check to confirm that $\{1, 4, 10, 13\}$ is sum-free.
3. Show that the set of the numbers $x$ with $x \equiv 1 \pmod 3$ is sum-free.
:::
