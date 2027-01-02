---
title: Three candidates
---

Six people vote. Candidate A gets three votes, B gets two and C gets one. The votes lie in a box and are counted one at a time. In how many orders can they be counted so that A never has fewer votes than B, and B never fewer than C?

Without the condition there are $\frac{6!}{3!\,2!\,1!} = 60$ orders. The order A, B, A, C, A, B of @fig:ptab-ballots is good. The order A, B, B, A, A, C is bad, because B leads after three votes. For two candidates this is a form of the [[ballot-problem|ballot problem]] of D1, and one reflection answers it. For three candidates one reflection is not enough.

So let us write down the good orders. A table with one row for each candidate records an order: if vote number $k$ goes to a candidate, we write $k$ in the row of this candidate. The order A, B, A, C, A, B gives the rows $1\,3\,5$, $2\,6$ and $4$, or $135|26|4$ with bars between the rows. The rows increase, because the votes are counted in the order $1, 2, 3, \dots$. The condition on the count becomes a condition on the columns. The second vote for B must come after the second vote for A, and the same holds for each number of votes and for B and C. So the columns increase too. The good orders are the standard tableaux of shape $(3, 2, 1)$, and there are 16 of them:

$$ \begin{aligned} & 123|45|6, \quad 123|46|5, \quad 124|35|6, \quad 124|36|5, \quad 125|34|6, \quad 125|36|4, \\ & 126|34|5, \quad 126|35|4, \quad 134|25|6, \quad 134|26|5, \quad 135|24|6, \quad 135|26|4, \\ & 136|24|5, \quad 136|25|4, \quad 145|26|3, \quad 146|25|3 . \end{aligned} $$

The first of them is the order A, A, A, B, B, C, and the last is A, B, C, A, B, A.

A8 has a formula for this number. The [[hook-length|hook length]] of a cell counts the cell, the cells to its right in its row and the cells below it in its column. The hook lengths of $(3, 2, 1)$ are $5, 3, 1$ in the first row, $3, 1$ in the second and $1$ in the third. The [[hook-length-formula|hook length formula]] gives

$$ \frac{6!}{5 \cdot 3 \cdot 1 \cdot 3 \cdot 1 \cdot 1} = \frac{720}{45} = 16 . $$

The list and the formula agree, but they do not look alike. The list has a rule for each neighbor of each cell. The formula has one factor for each cell, as if the six cells did not know of each other. If we put the numbers 1 to 6 in the cells at random, the chance of a good filling is $\frac{16}{720}$. The formula says that this chance is the product of six numbers $\frac{1}{h}$, where $h$ is a hook length. But the six events behind these factors are not independent. For example, let a cell be good if it has the least entry of its hook. A filling is standard exactly when every cell is good, and a cell is good with the chance $\frac{1}{h}$. In the shape $(3, 2, 1)$ take the cells $(1, 1)$ and $(1, 2)$. Both are good only if the 1 lies in the cell $(1, 1)$, since the two hooks cover the whole diagram. So this has the chance $\frac{1}{6} \cdot \frac{1}{3} = \frac{1}{18}$, and not $\frac{1}{5} \cdot \frac{1}{3}$.

So where does the product come from? The proof of A8 checks a sum over corners. This chapter finds six independent things. We replace the numbers $1, \dots, 6$ by any integers $\ge 0$ that increase weakly along rows and columns. The sum of such a filling can be built from a free choice of one integer for each cell, and the integer of a cell counts with the factor $h$. That is the theorem of @sec:ptab-hillman-grassl. The hook length formula follows from it in @sec:ptab-hook-formula by a limit.

::: check chk:ptab-opening
1. Which tableau belongs to the order A, A, B, C, B, A?
2. Which candidates can get the last vote in a good order?
3. Three candidates get two votes each. Use the hook length formula to count the good orders.
:::
