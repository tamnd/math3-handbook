---
title: The product rule
---

In the tree of @fig:product-tree, the outfits split into three groups, one for each shirt, and each group has two outfits. The sum rule adds the groups: $2 + 2 + 2 = 3 \cdot 2$. An outfit is a pair (shirt, trousers), so the tree counts the Cartesian product of a set of 3 shirts and a set of 2 trousers. The same grouping works for any two finite sets.

The tree also shows a more general process. A first choice is made, then a second, then a third, and the set from which the second choice comes may depend on the first. What must not depend on the first choice is the number of options for the second. The rule below says this with lists.

::: theorem thm:product-rule (The product rule)
1. Let $A$ and $B$ be finite sets. Then $\lvert A \times B \rvert = \lvert A \rvert \cdot \lvert B \rvert$.
2. Let $S$ be a nonempty finite set of lists $(x_1, \dots, x_k)$ of length $k \ge 1$, and let $n_1, \dots, n_k$ be integers at least 0. Suppose that for each $i$ from 1 to $k$, and for each list $(x_1, \dots, x_{i-1})$ that begins some list of $S$, exactly $n_i$ elements $x_i$ make $(x_1, \dots, x_i)$ the beginning of some list of $S$. Then $\lvert S \rvert = n_1 n_2 \cdots n_k$.
:::

::: proof
We prove part 2 by induction on $k$. For $i = 1$ the beginning $(x_1, \dots, x_{i-1})$ is the empty list, which begins each list of $S$, and $S$ has at least one list.

For $k = 1$ the lists of $S$ are $(x_1)$ for exactly $n_1$ elements $x_1$, so $\lvert S \rvert = n_1$.

Let $k \ge 2$, and let $S'$ be the set of the beginnings $(x_1, \dots, x_{k-1})$ of the lists of $S$. The set $S'$ is nonempty because $S$ is nonempty. A list that begins a list of $S'$ also begins a list of $S$, so $S'$ satisfies the hypothesis with $n_1, \dots, n_{k-1}$. By induction, $\lvert S' \rvert = n_1 \cdots n_{k-1}$.

For each $p \in S'$, let $S_p$ be the set of lists of $S$ that begin with $p$. The map $(p, x_k) \mapsto x_k$ is a bijection from $S_p$ to the set of the last entries that complete $p$. By the hypothesis for $i = k$, that set has $n_k$ elements, so $\lvert S_p \rvert = n_k$. Each list of $S$ lies in exactly one $S_p$, namely the one for its own beginning. So the sets $S_p$ are disjoint and their union is $S$. The sum rule (@thm:sum-rule) gives
$$ \lvert S \rvert = \sum_{p \in S'} \lvert S_p \rvert = \lvert S' \rvert \cdot n_k = n_1 \cdots n_{k-1} n_k . $$
Part 1 is the case $k = 2$ with $S = A \times B$, $n_1 = \lvert A \rvert$ and $n_2 = \lvert B \rvert$: each $a \in A$ begins the pairs $(a, b)$ for the $\lvert B \rvert$ elements $b \in B$.
:::

::: lean thm:product-rule
:::

The theorem is the **product rule**. Read part 2 as a recipe. Describe each object as the result of $k$ steps. Check that step $i$ has the same number $n_i$ of options at each node of the tree. Then multiply.

::: example ex:cnt-plates (Licence plates)
A licence plate has three letters from the 26 letters A to Z, followed by three digits from 0 to 9. Each step has the same number of options whatever came before: 26 for each letter and 10 for each digit. So there are $26^3 \cdot 10^3 = 17\,576\,000$ plates, as in @fig:licence-plates (a). If no letter may repeat, the first letter has 26 options, the second 25 and the third 24. The set of options for the second letter depends on the first, but their number does not. The count is $26 \cdot 25 \cdot 24 \cdot 10^3 = 15\,600\,000$, as in @fig:licence-plates (b).
:::

::: figure fig:licence-plates {fig=d1-licence-plates width=0.9}
Plates of three letters and three digits, with the number of options for each place. (a) Letters may repeat: $26^3 \cdot 10^3$ plates. (b) The three letters differ: the second place has 25 options and the third 24, whatever the earlier letters are.
:::

::: example ex:cnt-distinct-digits (Four digits, all different)
How many integers from 1000 to 9999 have four different digits? Choose the digits from left to right. The first digit is not 0, so it has 9 options. The second may be 0 but not the first digit, so 9 options. The third has 8 and the fourth 7. The count is $9 \cdot 9 \cdot 8 \cdot 7 = 4536$.
:::

The order of the steps matters for the hypothesis. Choose the digits of @ex:cnt-distinct-digits from right to left. The last digit has 10 options, the third digit 9 and the second digit 8. The first digit comes last. It must differ from the three digits already chosen and must not be 0, so it has 7 options if one of those three digits is 0, and 6 if not. The product rule does not apply to this order as it stands. When the number of options depends on an earlier choice, split into cases first.

::: example ex:cnt-even-distinct (Even, with different digits)
How many integers from 100 to 999 are even and have three different digits? The last digit must be 0, 2, 4, 6 or 8, and it changes the options for the first digit. So split by the last digit and use the sum rule. If the last digit is 0, the first digit has 9 options and the middle one 8, so 72 numbers. If the last digit is 2, 4, 6 or 8, the first digit has 8 options (not 0 and not the last digit) and the middle one 8, so $4 \cdot 8 \cdot 8 = 256$ numbers. The total is $72 + 256 = 328$.
:::

The product rule and the complement work well together. How many integers from 100 to 999 contain at least one digit 7? There are $900$ integers in that range. Those with no 7 have a first digit from the 8 options $1, \dots, 9$ without 7, and two more digits from the 9 options without 7, so $8 \cdot 9 \cdot 9 = 648$. By @cor:cnt-complement, $900 - 648 = 252$ integers contain a 7. A direct count by the place of the first 7 is possible, but longer.

::: pitfall pit:cnt-order-matters (Order or no order)
From 5 people, a club chooses a president and a secretary. The product rule gives $5 \cdot 4 = 20$ choices, because the list (Ana, Ben) and the list (Ben, Ana) give different jobs. If the club only chooses two people for a task, Ana and Ben are one choice, and the count is $20/2 = 10$. The product rule counts lists. Chapter 2 counts sets, by counting the lists and dividing.
:::

::: pitfall pit:cnt-varying-options (Options that change in number)
"There are 10 choices for each of three digits, minus the ones that start with 0" leads to $10^3 - 10^2 = 900$ three-digit numbers, which is right. The same kind of patch on @ex:cnt-even-distinct is easy to get wrong. When the number of options at a step depends on an earlier step, either choose the steps in another order or split into cases until each case has fixed numbers.
:::

::: check chk:cnt-product
1. A password has two letters from A to Z followed by four digits. How many passwords are there?
2. How many integers from 100 to 999 have all three digits odd?
3. Why is $10 \cdot 9 \cdot 8 = 720$ not the number of integers from 100 to 999 with three different digits? Find the right number.
:::
