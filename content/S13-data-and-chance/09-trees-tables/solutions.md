---
title: Solutions
---

::: answer chk:tre-table
1. The cells are HH, HT, TH and TT. One head and one tail is HT or TH, so the probability is $\tfrac{2}{4} = \tfrac{1}{2}$.
2. The cells T5 and T6, so $\tfrac{2}{12} = \tfrac{1}{6}$.
3. The pairs (4, 6), (5, 5) and (6, 4), so $\tfrac{3}{36} = \tfrac{1}{12}$. By @prop:tre-mirror the sum $14 - 10 = 4$ has the same probability.
4. The table has 9 cells, and 3 of them, (1, 1), (2, 2) and (3, 3), have equal numbers. The probability is $\tfrac{3}{9} = \tfrac{1}{3}$.
:::

::: answer chk:tre-tree
1. The paths are GG, GB, BG and BB. One girl and one boy is GB or BG, so the probability is $\tfrac{1}{2}$.
2. 4 first branches and 3 branches after each: 12 paths.
3. A is first in 3 paths and second in 3 paths, so the probability is $\tfrac{6}{12} = \tfrac{1}{2}$.
4. Name the counters R, $\text{W}_1$, $\text{W}_2$ and $\text{W}_3$. With replacement there are 16 paths, and 9 have two white counters: $\tfrac{9}{16}$. Without replacement there are 12 paths, and $3 \times 2 = 6$ have two white counters: $\tfrac{6}{12} = \tfrac{1}{2}$.
:::

::: answer chk:tre-product
1. $4 \times 3 = 12$ choices.
2. $\tfrac{1}{2} \times \tfrac{1}{6} = \tfrac{1}{12}$.
3. $0.3 \times 0.3 = 0.09$.
4. $\tfrac{2}{5} \times \tfrac{2}{5} = \tfrac{4}{25}$.
:::

::: answer chk:tre-three
1. $2 \times 6 \times 4 = 48$ outcomes.
2. At most one head is 0 or 1 head: $\tfrac{1}{8} + \tfrac{3}{8} = \tfrac{1}{2}$.
3. The tree of three children has 8 paths, and one of them is GGG, so the probability is $\tfrac{1}{8}$.
4. About $\tfrac{3}{8} \times 800 = 300$ tosses.
:::

::: solution exr:tre-two-coins
The cells are HH, HT, TH and TT. $P(\text{two heads}) = \tfrac{1}{4}$. At least one tail is "not two heads", so its probability is $1 - \tfrac{1}{4} = \tfrac{3}{4}$.
:::

::: solution exr:tre-coin-spinner
The table has 2 rows and 4 columns, so 8 cells: H1 to H4 and T1 to T4. $P(\text{T3}) = \tfrac{1}{8}$. A head and an even number is H2 or H4, so its probability is $\tfrac{2}{8} = \tfrac{1}{4}$.
:::

::: solution exr:tre-dice-same
The 6 pairs (1, 1) to (6, 6) show the same number, so the probability is $\tfrac{6}{36} = \tfrac{1}{6}$. The sum 10 comes from (4, 6), (5, 5) and (6, 4), so its probability is $\tfrac{3}{36} = \tfrac{1}{12}$.
:::

::: solution exr:tre-children
The tree has the paths GG, GB, BG and BB. $P(\text{two boys}) = \tfrac{1}{4}$, and $P(\text{at least one girl}) = 1 - \tfrac{1}{4} = \tfrac{3}{4}$.
:::

::: solution exr:tre-lunch
By @prop:tre-three, $3 \times 4 \times 2 = 24$ lunches.
:::

::: solution exr:tre-pin-code
$10 \times 10 \times 10 = 1000$ codes of three digits, and $10 \times 10 \times 10 \times 10 = 10{,}000$ codes of four digits. One guess opens the lock with the probability $\tfrac{1}{10000}$.
:::

::: solution exr:tre-head-six
$P(\text{head, then 6}) = \tfrac{1}{2} \times \tfrac{1}{6} = \tfrac{1}{12}$. $P(\text{tail, then not 6}) = \tfrac{1}{2} \times \tfrac{5}{6} = \tfrac{5}{12}$.
:::

::: solution exr:tre-mirror
The sum 4 comes from (1, 3), (2, 2) and (3, 1). Upside down they become (6, 4), (5, 5) and (4, 6). These are the three pairs with the sum $14 - 4 = 10$.
:::

::: solution exr:tre-spinner-sum
The rows of the table hold the sums 2, 3, 4, 5; then 3, 4, 5, 6; then 4, 5, 6, 7. Among the 12 cells, 2 and 7 appear once, 3 and 6 twice, and 4 and 5 three times. The most likely sums are 4 and 5, each with the probability $\tfrac{3}{12} = \tfrac{1}{4}$.
:::

::: solution exr:tre-bag-without
By @thm:tre-product there are $5 \times 4 = 20$ outcomes. Two red: $3 \times 2 = 6$ outcomes, so $\tfrac{6}{20} = \tfrac{3}{10}$. Two blue: $2 \times 1 = 2$ outcomes, so $\tfrac{2}{20} = \tfrac{1}{10}$. One of each: $1 - \tfrac{6}{20} - \tfrac{2}{20} = \tfrac{12}{20} = \tfrac{3}{5}$.
:::

::: solution exr:tre-bag-with
There are $5 \times 5 = 25$ outcomes. Two red: $\tfrac{9}{25}$. Two blue: $\tfrac{4}{25}$. One of each: $1 - \tfrac{13}{25} = \tfrac{12}{25}$. With replacement, two red ($\tfrac{9}{25} = 0.36 > 0.3$) and two blue ($0.16 > 0.1$) are more likely, and one of each ($0.48 < 0.6$) is less likely.
:::

::: solution exr:tre-three-children
The 8 paths are equally likely. Exactly two girls: GGB, GBG and BGG, so $\tfrac{3}{8}$. At least one boy is "not three girls", so $1 - \tfrac{1}{8} = \tfrac{7}{8}$.
:::

::: solution exr:tre-dice-max
The larger number is at most 5 when both dice show 1 to 5, in $5 \times 5 = 25$ pairs. So it is 6 in $36 - 25 = 11$ pairs, with the probability $\tfrac{11}{36}$. It is 1, 2 or 3 when both dice show 1 to 3, in $3 \times 3 = 9$ pairs, so the probability is $\tfrac{9}{36} = \tfrac{1}{4}$.
:::

::: solution exr:tre-two-of-three
Exactly two goals is GGM, GMG or MGG. Each of them comes from $7 \times 7 \times 3 = 147$ of the 1,000 blocks of three digits. So the probability is $\tfrac{3 \times 147}{1000} = 0.441$.
:::

::: solution exr:tre-check-dice
For fair dice, expect about $\tfrac{6}{36} \times 180 = 30$ sums of 7 and $\tfrac{1}{36} \times 180 = 5$ sums of 12. The 33 sums of 7 agree well with 30. But 15 sums of 12 are three times the prediction, a relative frequency of about 0.083 against 0.028. The check gives a reason to doubt that the dice are fair, and Mai should roll them more to test it.
:::

::: solution exr:tre-plates
$26 \times 26 \times 10 \times 10 \times 10 = 676 \times 1000 = 676{,}000$ plates.
:::

::: solution exr:tre-at-least-six
No 6 in both rolls happens in $5 \times 5 = 25$ of the 36 pairs. So $P(\text{at least one 6}) = 1 - \tfrac{25}{36} = \tfrac{11}{36}$. In the table, the column of the second 6 has 6 cells and the row of the first 6 has 6 cells. Leo counted $6 + 6 = 12$ cells, but the cell (6, 6) is in both, so there are only 11.
:::

::: hint exr:tre-four-rolls
Count the outcomes of four rolls with no 6, and use the complementary event.
:::

::: solution exr:tre-four-rolls
By the product rule for four stages, four rolls have $6 \times 6 \times 6 \times 6 = 1296$ equally likely outcomes. No 6 happens in $5 \times 5 \times 5 \times 5 = 625$ of them. So $P(\text{at least one 6}) = \tfrac{1296 - 625}{1296} = \tfrac{671}{1296}$. Half of 1296 is 648, and $671 > 648$, so the probability is more than $\tfrac{1}{2}$.
:::

::: hint exr:tre-n-coins
Add one coin at a time, and use @thm:tre-product at each step.
:::

::: solution exr:tre-n-coins
1. One coin has 2 outcomes. When $k$ coins have $2^k$ outcomes, the next coin has 2 results after each of them, so by @thm:tre-product $k + 1$ coins have $2^k \times 2 = 2^{k + 1}$ outcomes. Step by step, $n$ coins have $2^n$ outcomes. The outcomes are equally likely, and only one has no head, so $P(\text{no head}) = \tfrac{1}{2^n}$.
2. $P(\text{at least one head}) = 1 - \tfrac{1}{2^n}$. It is more than 0.99 exactly when $\tfrac{1}{2^n} < \tfrac{1}{100}$, that is, when $2^n > 100$. Since $2^6 = 64$ and $2^7 = 128$, the smallest $n$ is 7.
:::

::: hint exr:tre-without-less
Find both probabilities with the product rule. Then compare $\tfrac{r - 1}{n - 1}$ with $\tfrac{r}{n}$ by cross-multiplying.
:::

::: solution exr:tre-without-less
With replacement there are $n \times n$ pairs, and $r \times r$ have two red counters, so the probability is $\tfrac{r}{n} \times \tfrac{r}{n}$. Without replacement there are $n \times (n - 1)$ pairs, and $r \times (r - 1)$ have two red counters, so the probability is $\tfrac{r}{n} \times \tfrac{r - 1}{n - 1}$.

Both have the positive factor $\tfrac{r}{n}$, so we compare $\tfrac{r - 1}{n - 1}$ with $\tfrac{r}{n}$. Multiply both by the positive number $n \times (n - 1)$. The first gives $n \times (r - 1) = n \times r - n$, and the second gives $r \times (n - 1) = n \times r - r$. Since $r < n$, we have $n \times r - n < n \times r - r$. So $\tfrac{r - 1}{n - 1} < \tfrac{r}{n}$, and two red counters are less likely without replacement.
:::
