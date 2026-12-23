---
title: Sets with no progression
---

Three numbers $a, a + n, a + 2n$ with $n \ge 1$ form a progression of three terms. The middle one is the mean of the other two. How many of the numbers $1, \dots, 9$ can we choose if no three of them form a progression? Five is possible: $\{1, 2, 4, 8, 9\}$. Six is not. For $N = 1, 2, \dots, 9$ the largest sets have $1, 2, 2, 3, 4, 4, 4, 4, 5$ elements. We write $r_3(N)$ for this number, and $r_k(N)$ for progressions of $k$ terms.

@fig:fmr-opening shows $r_3(N)$ for $N \le 27$. For $N = 27$ the largest sets have $11$ elements. The share $r_3(N) / N$ falls from $1$ to $\frac{11}{27}$. Does it tend to $0$, or does it stay above some positive number for all $N$? The same question makes sense for each $k$.

## Two densities

To ask the question for infinite sets, we need the share of a set in the integers.

::: definition def:fmr-density (Upper densities)
Let $E \subseteq \mathbb{Z}$. The **upper density** of $E$ is
$$ \overline{d}(E) = \limsup_{N \to \infty} \frac{\lvert E \cap \{1, \dots, N\} \rvert}{N} . $$ {#eq:fmr-upper-density}
The **upper Banach density** of $E$ is
$$ d^*(E) = \lim_{N \to \infty} \; \max_{M \in \mathbb{Z}} \frac{\lvert E \cap [M, M + N) \rvert}{N} . $$ {#eq:fmr-banach-density}
:::

The maximum $s_N$ of $\lvert E \cap [M, M + N) \rvert$ over $M$ is subadditive: $s_{N + N'} \le s_N + s_{N'}$, since an interval of length $N + N'$ splits into two. By Fekete's lemma (@lem:bkh-fekete) the limit exists, and it is the infimum of the numbers $\frac{s_N}{N}$. In particular
$$ \overline{d}(E) \le d^*(E) \le 1 . $$ {#eq:fmr-two-densities}
The first density looks at the intervals that begin at $1$, and the second looks at all intervals.

::: example ex:fmr-blocks (Long blocks)
Let $E$ be the union of the intervals $[m^3, m^3 + m]$ with $m \ge 1$ (@fig:fmr-density). Each interval holds $m + 1$ integers. If $m^3 \le N < (m+1)^3$, then
$$ \lvert E \cap \{1, \dots, N\} \rvert \le \sum_{j=1}^{m} (j + 1) = \frac{m(m + 3)}{2} \le 2 m^2 \le 2 N^{2/3} . $$
So $\overline{d}(E) = 0$. But $E$ contains blocks of each length, so $d^*(E) = 1$.
:::

::: figure fig:fmr-density {fig=n16-fmr-density width=0.95}
The set of @ex:fmr-blocks up to $N = 400$. Top: the blocks. Bottom: the share of $E$ in $\{1, \dots, N\}$, and the share in the best interval of length $N$ for the whole set $E$, which is $1$.
:::

The set of @ex:fmr-blocks has progressions of each length, because it has blocks of each length. So the size of a set at a few places is enough here. We ask if it is always enough.

## The question of Erdős and Turán

In 1936 Erdős and Turán studied $r_3(N)$ [@erdosturan1936]. They conjectured that sets of integers of positive density contain progressions of each length, as Gowers reports [@gowers2001, Section 1]. Van der Waerden's theorem (@thm:prc-vdw) says that one color of each finite coloring contains long progressions, but it does not say which color. The conjecture says that the color with the largest density does. Roth proved it for three terms [@roth1953], and Szemerédi for all lengths [@szemeredi1975].

This chapter proves the theorem of Szemerédi in full: *a set $E$ of integers with $d^*(E) > 0$ contains progressions of each length* (@thm:fmr-szemeredi). By @eq:fmr-two-densities the hypothesis holds if $\overline{d}(E) > 0$. The proof is due to Furstenberg [@furstenberg1977]. It turns $E$ into a set $A$ of positive measure in a system, and a progression in $E$ into a point of $A$ that comes back to $A$ at the times $n, 2n, \dots, (k-1)n$. We need one $n$ for all these returns, and this is **multiple recurrence**. Poincaré's theorem (@thm:prc-poincare) is the case of one return.

::: pitfall pit:fmr-infinite (No infinite progression)
Positive density does not give an infinite progression. Take away from the positive integers one number of each progression $a, a + n, a + 2n, \dots$ with $a, n \ge 1$. There are countably many progressions. For the $i$-th one we can choose a number above $2^i$, and the rest still has density $1$.
:::

::: check chk:fmr-opening
1. Find a set of three elements in $\{1, 2, 3, 4\}$ without a progression of three terms. Why is $r_3(5) \ge 4$?
2. What are both densities of the even numbers? What are they for the negative integers?
3. Let $d^*(E) = 1$. Prove that $E$ contains blocks of each length.
:::
