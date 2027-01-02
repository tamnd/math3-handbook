---
title: Exercises
---

::: exercise exr:jdtq-one-slide {level=1}
Let $T = \cdot\,\cdot\,1\,3 \mid \cdot\,2\,3 \mid 1\,4$, of shape $(4, 3, 2)/(2, 1)$. Do the forward slide into each of its two inner corners. Which of the two slides meets a tie? Rectify both results, and compare them with $P(w(T))$.
:::

::: exercise exr:jdtq-border-strip {level=1}
Rectify $\cdot\,\cdot\,3 \mid 1\,2\,4$, of shape $(3, 3)/(2)$, by slides. Compare the result with the insertion tableau of its reading word.
:::

::: exercise exr:jdtq-reading-word {level=1}
Find the reading word of $T = 1\,1\,3 \mid 2\,4 \mid 5$. Insert it letter by letter, and check that the result is $T$.
:::

::: exercise exr:jdtq-row-product {level=1}
Compute $1\,2\,4 \cdot 1\,3$ by insertion. Then write down the skew tableau $1\,2\,4 \ast 1\,3$ and rectify it by slides.
:::

::: exercise exr:jdtq-ev-21 {level=1}
List the eight tableaux of shape $(2, 1)$ with entries at most $3$, and compute $\operatorname{ev}_3$ of each. Check that $\operatorname{ev}_3$ is an involution and that it reverses the weight.
:::

::: exercise exr:jdtq-class-2132 {level=2}
Find all words that are Knuth equivalent to $2\,1\,3\,2$, and find their insertion tableau. Check that the size of the class is the number of standard tableaux of the shape of this tableau.
:::

::: exercise exr:jdtq-reverse-knuth {level=2}
Show that a reverse slide does not change the Knuth class of the reading word. Deduce that $\operatorname{Rect}(S) = U$ if the skew tableau $S$ comes from the tableau $U$ by reverse slides.
:::

::: exercise exr:jdtq-not-commutative {level=2}
Show that $R_m$ is not commutative for $m \ge 2$. Let $\lambda$, $\mu$ and $\nu$ be partitions, and let $V$ be a tableau of shape $\nu$. Show that the number of pairs $(T, U)$ of shapes $\lambda$ and $\mu$ with $T \cdot U = V$ equals the number of pairs $(U', T')$ of shapes $\mu$ and $\lambda$ with $U' \cdot T' = V$. Check this for $V = 1\,1 \mid 2$, $\lambda = (1)$ and $\mu = (1, 1)$.
:::

::: exercise exr:jdtq-class-size {level=2}
Let $T$ be a tableau of shape $\lambda$. Show that the Knuth class of $w(T)$ has exactly $f^\lambda$ words.
:::

::: exercise exr:jdtq-center {level=2}
Show that the class $[2\,1]$ commutes with every element of $\operatorname{Pl}_2$. Which tableau does it match?
:::

::: exercise exr:jdtq-orders-compute {level=2 compute=true}
With the package `slides`, rectify random standard skew tableaux in all orders of slides, and check that all orders give $P(w(T))$. Then show that a skew tableau of shape $\lambda/\mu$ has exactly $f^\mu$ orders of slides.
:::

::: exercise exr:jdtq-lean-smaller {level=2}
In a forward slide, let the hole have the right neighbor $a$ and the lower neighbor $b$. Let $l$ be the entry left of the hole and $t$ the entry above it, with $l \le a$, $l < b$, $t < a$ and $t < b$. Let $s$ be the entry that moves, so $s = a$ if $a < b$ and $s = b$ otherwise. In Lean 4 with no library, prove that $l \le s$ and $t < s$, that $s < b$ if $a < b$, that $s \le a$ if not, and that $s = b$ if $a = b$.
:::

::: exercise exr:jdtq-two-row-evacuation {level=3}
Let $T$ be a standard tableau with $n$ cells and at most two rows. Read $1, \dots, n$ as a sequence of parentheses: an entry of row $1$ opens, and an entry of row $2$ closes. Match each closing entry with the nearest open entry on its left that is not matched yet. Show that $\{i, j\}$ is a matched pair of $T$ if and only if $\{n + 1 - i, n + 1 - j\}$ is a matched pair of $\operatorname{ev}_n(T)$.
:::

::: exercise exr:jdtq-skew-count {level=3}
Let $\lambda/\mu$ be a skew shape, and let $V$ be a tableau of shape $\nu$. Show that the number of skew tableaux $S$ of shape $\lambda/\mu$ with $\operatorname{Rect}(S) = V$ depends only on $\nu$, and not on $V$.
:::

::: exercise exr:jdtq-column-insertion {level=3}
Let $T$ be a tableau and $x$ a letter. The column insertion $x \to T$ puts $x$ in place of the topmost entry of column $1$ that is at least $x$. The replaced entry goes into column $2$ in the same way, and so on. A letter that finds no such entry goes below the end of its column. Show that $x \to T = x \cdot T$. First treat the case of distinct letters with @thm:jdtq-reversal.
:::

::: exercise exr:jdtq-commuting-insertions {level=3}
Let $T$ be a tableau and let $x$ and $y$ be letters. Show that $(x \to T) \leftarrow y = x \to (T \leftarrow y)$.
:::

::: exercise exr:jdtq-promotion {level=4}
Let $n \ge 3$. Show that promotion $\partial$ has the order $2n$ on the standard tableaux of shape $(n, n)$. What is the order for $n \le 2$?
:::
