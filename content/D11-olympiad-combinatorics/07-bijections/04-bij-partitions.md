---
title: Partitions
---

An [[integer-partition|integer partition]] of $n$ is a list of positive integers $\lambda_1 \ge \lambda_2 \ge \dots \ge \lambda_r$ with sum $n$ (@def:integer-partition). Its Ferrers diagram has a row of $\lambda_i$ cells for each part, flush left, with the longest row on top (@fig:gf-ferrers). Many identities between partitions have short proofs by generating functions, and the proofs say nothing about which partition goes to which. A bijection on the diagrams gives that missing information. D1 already has two such maps: the [[conjugate-partition|conjugate partition]], which reads the diagram by columns (@thm:conjugate-partition), and Glaisher's map from odd parts to distinct parts (@thm:odd-equals-distinct). This section extends the second map, and then proves Euler's pentagonal theorem with an involution.

## Glaisher's theorem

Let $k \ge 2$. Each positive integer $q$ can be written in exactly one way as $q = p \cdot k^j$, where $j \ge 0$ and $k$ does not divide $p$: divide $q$ by $k$ as long as the result is an integer. Each $m \ge 0$ has exactly one base-$k$ form $m = d_0 + d_1 k + d_2 k^2 + \dots$, with digits $0 \le d_j < k$. These two facts drive the map.

::: theorem thm:bij-glaisher (Glaisher's theorem)
Let $k \ge 2$ and $n \ge 0$. The partitions of $n$ with no part divisible by $k$ are as many as the partitions of $n$ in which no part occurs $k$ or more times [@glaisher1883].
:::

::: proof
Let $\lambda$ be a partition of $n$ with no part divisible by $k$. Let the part $p$ occur $m$ times, and write $m = d_0 + d_1 k + d_2 k^2 + \dots$ in base $k$. Replace the $m$ parts $p$ by $d_j$ parts $p k^j$ for each $j$. The sum does not change, since $m p = \sum_j d_j \, p k^j$. Do this for each part size $p$, and call the result $g(\lambda)$.

A part $q$ of $g(\lambda)$ has the form $p k^j$ with $k \nmid p$, and this form is unique. So all the parts $q$ come from the one part size $p$ and the one exponent $j$, and $q$ occurs exactly $d_j < k$ times. So $g(\lambda)$ is a partition of the second kind.

For the inverse, let $\mu$ be a partition of $n$ in which each part occurs fewer than $k$ times. Write each part $q$ as $p k^j$ with $k \nmid p$, and replace the $d$ copies of $q$ by $d k^j$ copies of $p$. The result has no part divisible by $k$. The part $p$ now occurs $\sum_j d_j k^j$ times, where $d_j < k$ is the number of times that $p k^j$ occurs in $\mu$. By the uniqueness of the base-$k$ form, the digits of this number are the $d_j$, so $g$ of the result is $\mu$. In the same way the inverse of $g(\lambda)$ is $\lambda$.
:::

::: lean thm:bij-glaisher
:::

For $k = 2$ the theorem matches odd parts with distinct parts, as in D1. @fig:bij-glaisher shows the map on a partition of 20.

::: figure fig:bij-glaisher {fig=d11-bij-glaisher}
Glaisher's map for $k = 2$. Left: the partition $5 + 3 + 3 + 3 + 1 + 1 + 1 + 1 + 1 + 1$ of 20 into odd parts. Right: its image $6 + 5 + 4 + 3 + 2$ into distinct parts. The part 3 occurs $3 = 1 + 2$ times, and gives the parts 3 and 6. The part 1 occurs $6 = 2 + 4$ times, and gives the parts 2 and 4. Thick lines inside a row show the parts that were joined.
:::

::: example ex:bij-glaisher-three (The case $k = 3$)
Take the partition $5 + 2 + 2 + 2 + 2 + 1 + 1 + 1$ of 16, with no part divisible by 3. The part 5 occurs once. The part 2 occurs $4 = 1 + 1 \cdot 3$ times, so it gives one part 2 and one part 6. The part 1 occurs $3 = 0 + 1 \cdot 3$ times, so it gives one part 3. The image is $6 + 5 + 3 + 2$, a partition of 16 in which no part occurs three times. The inverse splits 6 into two parts 2 and 3 into three parts 1, and gives the first partition back.
:::

## Euler's pentagonal theorem

Expand the product $(1 - x)(1 - x^2)(1 - x^3) \cdots$. Each term of the expansion chooses a finite set of distinct exponents, that is, a partition $\lambda$ into distinct parts, and it contributes $(-1)^{r} x^{n}$, where $r$ is the number of parts and $n$ their sum. So the coefficient of $x^n$ is $e(n) - o(n)$, where $e(n)$ and $o(n)$ count the partitions of $n$ into an even and an odd number of distinct parts. For $n = 7$ the partitions into distinct parts are $7$, $6 + 1$, $5 + 2$, $4 + 3$ and $4 + 2 + 1$, so $e(7) = 3$ and $o(7) = 2$. Euler found that most of these differences are 0. D1 left the proof as an exercise (@exr:gf-pentagonal); here it is in full, as an example of @lem:bij-involution.

For a partition $\lambda$ into distinct parts with $r \ge 1$ parts, let the base $b$ be its smallest part, the bottom row of the diagram. Let the slope $s$ be the largest number such that the top $s$ rows have the lengths $\lambda_1, \lambda_1 - 1, \dots, \lambda_1 - s + 1$. The last cells of these rows form a diagonal. Franklin's move is the following [@franklin1881]:

- if $b \le s$, remove the bottom row and add one cell to each of the top $b$ rows;
- if $b > s$, remove the last cell of each of the top $s$ rows and add them as a new bottom row of $s$ cells.

@fig:bij-franklin shows the move on the partition $8 + 7 + 6 + 3 + 2$, where $b = 2 \le 3 = s$.

::: figure fig:bij-franklin {fig=d11-bij-franklin}
Franklin's move. Left: the partition $8 + 7 + 6 + 3 + 2$, with the base of $b = 2$ cells shaded and the slope of $s = 3$ cells outlined. Right: the base moved onto the top two rows gives $9 + 8 + 6 + 3$, with $b = 3$ and $s = 2$. Its slope is the two shaded cells, and the move of this partition takes them back down.
:::

The move fails in two cases, both with the slope through all $r$ rows. If $s = r$ and $b = s$, the bottom row is part of the slope, and after we remove it only $s - 1$ rows are left to receive its cells. If $s = r$ and $b = s + 1$, removing the slope shortens the bottom row to $s$ cells, the size of the new row, and the parts are no longer distinct. These exceptional partitions are $(2s - 1) + (2s - 2) + \dots + s$, with the sum $s(3s - 1)/2$, and $2s + (2s - 1) + \dots + (s + 1)$, with the sum $s(3s + 1)/2$. Both have $s$ parts. The numbers $s(3s \mp 1)/2$ are the pentagonal numbers $1, 2, 5, 7, 12, 15, 22, 26, \dots$, and they are all different.

::: theorem thm:bij-pentagonal (Euler's pentagonal theorem)
Let $n \ge 1$. If $n = j(3j - 1)/2$ or $n = j(3j + 1)/2$ for an integer $j \ge 1$, then $e(n) - o(n) = (-1)^j$. For all other $n$, $e(n) = o(n)$.
:::

::: proof
Let $X$ be the set of partitions of $n$ into distinct parts, with the sign $(-1)^r$. Let $\varphi$ be Franklin's move on the partitions that are not exceptional, and the identity on the exceptional ones. We check that $\varphi$ is an involution that reverses the sign outside its fixed points. Then @lem:bij-involution gives $e(n) - o(n)$ as the signed number of exceptional partitions of $n$. There is at most one, and it exists exactly when $n = j(3j \mp 1)/2$, with $j$ parts.

First let $b \le s$, and not $b = s = r$. Then $b \le r - 1$, so the top $b$ rows are still there after the bottom row goes. They belong to the slope, and with one more cell each they still have consecutive lengths. Row $b + 1$ was at least one cell shorter than row $b$, and now it is at least two cells shorter. So the new slope is exactly $b$. The new base is a part that was larger than $b$, and it did not get smaller, so the new base is larger than the new slope. The parts are still distinct. If the result were exceptional, its slope $b$ would run through all its $r - 1$ rows, and its base would be $b + 1$ or less. But then all rows grew, and the new base is at least $(b + 1) + 1$. So the result is not exceptional, it lies in the second case, and the move there removes the $b$ cells we added and returns the bottom row. The number of parts went down by one.

Now let $b > s$, and not $b = s + 1$ with $s = r$. The top $s$ rows lose a cell each and keep consecutive lengths. If the slope does not reach the bottom row, the bottom row keeps its $b > s$ cells. If it does, then $b \ge s + 2$, and the bottom row keeps $b - 1 > s$ cells. Row $s + 1$, if it is not the new row, was at least two cells shorter than row $s$, so it stays shorter. So the parts are distinct, the new base is $s$, and the new slope is at least $s$. The result has $r + 1 > s$ rows, so it is not exceptional with base equal to its slope. So it lies in the first case, and the move there takes the new row of $s$ cells back to the top $s$ rows. The number of parts went up by one.

In both cases the number of parts changes by one, so the sign reverses, and the move applied twice gives the partition back.
:::

For $n = 7 = 2 \cdot 7/2$ we have $j = 2$, and the exceptional partition is $4 + 3$. The theorem says $e(7) - o(7) = (-1)^2 = 1$, as we counted. The other four partitions pair up: $7$ with $6 + 1$, and $5 + 2$ with $4 + 2 + 1$. With the remark on the product, the theorem is the identity of D1
$$ \prod_{i \ge 1} (1 - x^i) = 1 + \sum_{j \ge 1} (-1)^j \bigl( x^{j(3j-1)/2} + x^{j(3j+1)/2} \bigr) = 1 - x - x^2 + x^5 + x^7 - x^{12} - x^{15} + \dots . $$

::: check chk:bij-partitions
1. Apply the map of @thm:bij-glaisher with $k = 3$ to $4 + 4 + 4 + 4 + 1 + 1$, and check the image.
2. Find the base, the slope and the image under Franklin's move of $6 + 4 + 3$.
3. Which partition of 12 into distinct parts is exceptional, and what is its sign?
:::
