---
title: Ribbon Schur functions
---

Some skew shapes are thin enough that a filling of them is a sequence in disguise. Their Schur functions link the three families $h_\alpha$, $s_\lambda$ and $F_\alpha$, and they count permutations by their descent sets.

## Ribbons

::: definition def:qsym-ribbon (Ribbon, ribbon Schur function) {lean="none: Mathlib has no skew tableaux"}
Let $\alpha = (\alpha_1, \dots, \alpha_k) \vDash n$ with $n \ge 1$. The *ribbon* $R_\alpha$ is the skew diagram with $k$ rows of the lengths $\alpha_k, \dots, \alpha_1$ from the top down. Each row ends in the column where the row above it begins. The **ribbon Schur function** is $r_\alpha = s_{R_\alpha}$, the skew Schur function of this shape. We put $r_\varnothing = 1$.
:::

So two rows next to each other share exactly one column, and the ribbon contains no square of four cells. @fig:qsym-ribbon draws the ribbon of $\alpha = (2, 1, 3)$. Its rows have the lengths $3, 1, 2$ from the top down, and it is the skew shape $(4, 2, 2)/(1, 1)$. The ribbon of $(n)$ is one row, so $r_n = h_n$. The ribbon of $(1, \dots, 1)$ is one column, so $r_{1 \cdots 1} = e_n$.

Read the cells of $R_\alpha$ from the lower left to the upper right. First read the bottom row from left to right, then the next row up, and so on. The first $\alpha_1$ cells of this reading are the bottom row. From each cell the reading goes one cell to the right, or one cell up at the end of a row. The steps up come after the cells $\alpha_1$, $\alpha_1 + \alpha_2$, and so on, that is after the cells in $D(\alpha)$. Two cells of $R_\alpha$ are next to each other in a row or a column only if they are consecutive in the reading.

::: figure fig:qsym-ribbon {fig=d6-qsym-ribbon width=0.97}
The ribbon of $(2, 1, 3)$. Left: a standard filling, with the entries $3, 5, 2, 1, 4, 6$ in the reading order. Right: the reading path from the lower left to the upper right. It goes up after the cells $2$ and $3$ of the reading, that is at $D(2, 1, 3) = \{2, 3\}$.
:::

Let $c_1, \dots, c_n$ be the cells in the reading order, and write $a_m$ for the entry in $c_m$. A step to the right is a step along a row, where the entries increase weakly. A step up is a step along a column, read upward, where the entries decrease strictly. The other conditions of a tableau follow from these, since rows and columns of $R_\alpha$ consist of consecutive cells. So the skew tableaux of shape $R_\alpha$ are the sequences $a_1, \dots, a_n$ of positive integers with

$$ a_m > a_{m+1} \text{ for } m \in D(\alpha) , \qquad a_m \le a_{m+1} \text{ for } m \notin D(\alpha) . $$ {#eq:qsym-ribbon-sequence}

In the same way, the standard fillings of $R_\alpha$ are the permutations $w \in S_n$, read along the ribbon, with $\operatorname{Des}(w) = D(\alpha)$. In the figure, the word $352146$ has the descent set $\{2, 3\}$.

## Five identities

::: proposition prop:qsym-ribbon (Ribbon identities) {lean="none: Mathlib has no skew tableaux"}
Let $\alpha \vDash n$ with $n \ge 1$.

1. $h_\alpha = \sum_\beta r_\beta$ over the $\beta \vDash n$ with $D(\beta) \subseteq D(\alpha)$.
2. $r_\alpha = \sum_\beta (-1)^{\ell(\alpha) - \ell(\beta)} h_\beta$ over the same $\beta$.
3. Let $\beta \vDash m$ with $m \ge 1$, let $\alpha \cdot \beta = (\alpha_1, \dots, \alpha_k, \beta_1, \dots, \beta_l)$ and $\alpha \odot \beta = (\alpha_1, \dots, \alpha_{k-1}, \alpha_k + \beta_1, \beta_2, \dots, \beta_l)$, the concatenation and the near concatenation of $\alpha$ and $\beta$. Then $r_\alpha r_\beta = r_{\alpha \cdot \beta} + r_{\alpha \odot \beta}$.
4. For each partition $\lambda \vdash n$, $\langle r_\alpha, s_\lambda \rangle$ is the number of $T \in \operatorname{SYT}(\lambda)$ with $\operatorname{Des}(T) = D(\alpha)$.
5. $\langle r_\alpha, h_1^n \rangle$ is the number of permutations $w \in S_n$ with $\operatorname{Des}(w) = D(\alpha)$.
:::

::: proof
1. The monomials of $h_\alpha = h_{\alpha_1} \cdots h_{\alpha_k}$ correspond to the sequences $a_1, \dots, a_n$ that increase weakly in each of the $k$ blocks of the lengths $\alpha_1, \dots, \alpha_k$. Let $S$ be the set of the block ends $m \in D(\alpha)$ with $a_m > a_{m+1}$. Let $\beta$ be the composition with $D(\beta) = S$. Then $a$ is a sequence as in @eq:qsym-ribbon-sequence for $\beta$. Conversely, each such sequence for a $\beta$ with $D(\beta) \subseteq D(\alpha)$ increases weakly in the blocks of $\alpha$, and its set $S$ is $D(\beta)$. So each monomial occurs on both sides with the same coefficient.
2. This is the inversion of part 1 over the subsets of $D(\alpha)$, as in part 3 of @prop:qsym-bases. Note $\ell(\alpha) - \ell(\beta) = \lvert D(\alpha) \rvert - \lvert D(\beta) \rvert$.
3. A pair of sequences for $\alpha$ and $\beta$ in @eq:qsym-ribbon-sequence gives the concatenated sequence of length $n + m$. If the first part ends with a larger entry than the second part starts with, the new sequence belongs to $\alpha \cdot \beta$, since $D(\alpha \cdot \beta) = D(\alpha) \cup \{n\} \cup (n + D(\beta))$. Otherwise it belongs to $\alpha \odot \beta$, since $D(\alpha \odot \beta) = D(\alpha) \cup (n + D(\beta))$. Each sequence for $\alpha \cdot \beta$ or $\alpha \odot \beta$ arises once.
4. Let $\beta \vDash n$, and let $\mu$ be the partition with the parts of $\beta$. Then $h_\beta = h_\mu$, and $\langle h_\mu, s_\lambda \rangle$ is the coefficient $K_{\lambda\mu}$ of $m_\mu$ in @eq:schf-kostka, by @def:hinn-hall-inner-product. By @cor:qsym-kostka-descent this is the number $N_B$ of $T \in \operatorname{SYT}(\lambda)$ with $\operatorname{Des}(T) \subseteq B$, for $B = D(\beta)$. By part 2, $\langle r_\alpha, s_\lambda \rangle = \sum_{B \subseteq D(\alpha)} (-1)^{\lvert D(\alpha) \rvert - \lvert B \rvert} N_B$. A tableau with $\operatorname{Des}(T) = C \subseteq D(\alpha)$ is counted in $N_B$ for $C \subseteq B \subseteq D(\alpha)$. The signs cancel unless $C = D(\alpha)$, as in part 3 of @prop:qsym-bases.
5. By @def:hinn-hall-inner-product and the symmetry of the form (@cor:hinn-isometry), $\langle f, h_1^n \rangle$ is the coefficient of $m_{1 \cdots 1}$ in $f$, which is the coefficient of $x_1 x_2 \cdots x_n$. A skew tableau of shape $R_\alpha$ with this monomial has the entries $1, \dots, n$, each once. So it is a standard filling, and these correspond to the permutations with $\operatorname{Des}(w) = D(\alpha)$.
:::

In part 5 the descent set is that of the word $w$ read along the ribbon. It is not the descent set of the filling as a tableau in @def:qsym-tableau-descent. The filling of @fig:qsym-ribbon has the reading word $352146$ with the descent set $\{2, 3\}$. As a standard tableau it has the descent set $\{1, 2, 4\}$.

Three small cases show the identities at work. For $\alpha = (1, 1, 1)$ part 2 gives $r_{111} = h_{111} - h_{12} - h_{21} + h_3 = h_1^3 - 2 h_2 h_1 + h_3$, which is $e_3$. Part 3 with $\alpha = \beta = (1)$ gives $r_1 r_1 = r_{11} + r_2$, that is $h_1^2 = e_2 + h_2$. For $\alpha = (2, 1, 3)$, part 5 counts the $w \in S_6$ with $\operatorname{Des}(w) = \{2, 3\}$. Our program finds $26$ of them, and the coefficient of $x_1 \cdots x_6$ in $r_{213}$ is also $26$. The tests of the package check part 2 for all $\alpha$ with $\lvert \alpha \rvert \le 6$, and part 3 for all pairs with $\lvert \alpha \rvert + \lvert \beta \rvert \le 6$.

By @cor:schf-orthonormal and part 4, $r_\alpha$ is a sum of Schur functions with coefficients $\ge 0$. By @thm:qsym-schur it is also a sum of functions $F_\alpha$ with coefficients $\ge 0$, one for each standard filling.

::: check chk:qsym-ribbons
1. Draw the ribbon of $(1, 3)$ and write it as a skew shape $\lambda/\mu$.
2. Use part 2 of @prop:qsym-ribbon to write $r_{12}$ and $r_{21}$ in the basis $h_\lambda$.
3. Use part 4 to expand $r_{21}$ in Schur functions.
:::
