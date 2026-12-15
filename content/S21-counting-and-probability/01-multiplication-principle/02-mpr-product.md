---
title: "The multiplication principle"
---

In @ex:mpr-outfits the table had 4 rows of 3 outfits, and $4 \cdot 3 = 12$. In the café, the tree had 2 branches, then 3 branches after each, then 2 after each, and $2 \cdot 3 \cdot 2 = 12$. The count is a product each time. In this section we prove that this always happens when each choice has the same number of options, whatever the earlier choices were.

## Two choices

@fig:mpr-grid shows the reason for two choices. Put the outcomes in a rectangle of dots. The first choice gives the row, and the second choice gives the place in the row.

::: figure fig:mpr-grid {fig=s21-mpr-grid width=0.8}
The 12 outfits of @ex:mpr-outfits as a rectangle of dots. Each row is one shirt, and each row has one dot for each pair of trousers. There are 4 rows of 3 dots.
:::

::: theorem thm:mpr-product (The multiplication principle)
A task is done in two steps. The first step can be done in $m$ ways. For each way of doing the first step, the second step can be done in $n$ ways. Then the whole task can be done in $m \cdot n$ ways.
:::

::: proof
Sort the ways of doing the whole task into groups by the first step. There are $m$ groups, one for each way of doing the first step. In each group the first step is fixed, and the second step can be done in $n$ ways, so each group has $n$ members. Two different groups have no member in common, because their first steps differ. So the total is $n + n + \dots + n$ with $m$ terms, which is $m \cdot n$.
:::

This rule is the **multiplication principle**. Its condition says "for each way of doing the first step". The options of the second step may change with the first step, as with Mai's cards, but their number must stay the same.

## More than two choices

::: corollary cor:mpr-steps (Many steps)
A task is done in $k$ steps. The first step can be done in $n_1$ ways. For each way of doing the earlier steps, step $j$ can be done in $n_j$ ways, for $j = 2, \dots, k$. Then the whole task can be done in $n_1 \cdot n_2 \cdots n_k$ ways.
:::

::: proof
We use induction on $k$, as in S20. For $k = 1$ there is nothing to prove. Suppose the statement is true for $k$ steps, and take a task of $k + 1$ steps. Treat the first $k$ steps as one step. By the statement for $k$ steps, it can be done in $n_1 \cdots n_k$ ways. For each of them, the last step can be done in $n_{k+1}$ ways. By @thm:mpr-product the task can be done in $(n_1 \cdots n_k) \cdot n_{k+1}$ ways.
:::

::: example ex:mpr-codes (Codes on a door)
A door lock opens with a code of 3 digits, such as 095 or 777. Each digit can be any of the 10 digits from 0 to 9, so the code can be chosen in $10 \cdot 10 \cdot 10 = 1000$ ways. These are the numbers from 000 to 999.

If the three digits must be different, the first digit has 10 options, the second digit 9 options and the third digit 8 options. For each choice of the earlier digits the count of options is the same, even when the options themselves change. So there are $10 \cdot 9 \cdot 8 = 720$ codes.
:::

::: example ex:mpr-three-digit (Numbers of three different digits)
How many whole numbers from 100 to 999 have three different digits?

The first digit cannot be 0, so it has 9 options. The second digit can be 0 but must differ from the first digit: 9 options. The third digit must differ from both: 8 options. So there are $9 \cdot 9 \cdot 8 = 648$ such numbers.
:::

Start with the step that has the strongest condition. In @ex:mpr-three-digit the first digit cannot be 0. If we started with the last digit, the number of options for the first digit would depend on whether the last digit is 0, and the multiplication principle would not apply directly.

::: pitfall pit:mpr-depends (The number of options depends on an earlier step)
How many numbers from 100 to 999 with three different digits are even? Tom says: "The last digit has 5 options, 0, 2, 4, 6 or 8. Then the first digit has 8 options, not 0 and not the last digit, and the middle digit has 8 options. So there are $5 \cdot 8 \cdot 8 = 320$." But when the last digit is 0, the first digit has 9 options, not 8. The number of options depends on the earlier step, so the product is wrong. The next section shows how to split the count into cases. The correct count is 328.
:::

::: check chk:mpr-product
1. A menu has 5 starters, 4 main dishes and 3 desserts. How many meals of three courses are there?
2. How many codes of 4 digits are there? How many of them have four different digits?
3. In how many ways can a class of 25 students choose a captain and a vice captain, if they must be two different students?
4. Explain why the count of @ex:mpr-games is not a product.
:::
