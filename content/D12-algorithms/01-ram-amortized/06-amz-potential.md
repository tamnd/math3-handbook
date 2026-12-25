---
title: The potential method
---

Append 9 items to an empty dynamic array, and then delete one item and append one item, again and again. If the array halved its block as soon as it was half full, then the delete after the ninth append would halve the block from 16 to 8 and copy 8 items. The next append would double it again and copy 8 items, and so on forever. Each pair of operations would copy 16 items. The array of @alg:amz-dynamic-array waits until the block is a quarter full, and this section proves that this is enough. The tool stores the credits of @sec:amz-accounting not on items but in one number for the whole structure.

## Potential

::: definition def:amz-potential (Potential and the potential method)
A potential is a function $\Phi$ from the states of a data structure to the real numbers with $\Phi(D_0) = 0$ and $\Phi(D) \geq 0$ for every state $D$ that operations can reach from $D_0$. The **potential method** gives the $i$-th operation, from $D_{i-1}$ to $D_i$ with the actual cost $c_i$, the amortized cost
$$ \hat{c}_i = c_i + \Phi(D_i) - \Phi(D_{i-1}) . $$
:::

::: lean def:amz-potential
:::

An operation that raises the potential pays more than its cost, and the rise is a saving. An operation that lowers the potential is paid in part by the drop. The theorem says that these amortized costs are amortized costs in the sense of @def:amz-amortized-cost.

::: theorem thm:amz-potential-method (The potential method)
Let $\Phi$ be a potential. For every sequence of $m$ operations from $D_0$,
$$ \sum_{i=1}^{m} c_i = \sum_{i=1}^{m} \hat{c}_i - \Phi(D_m) \le \sum_{i=1}^{m} \hat{c}_i . $$
:::

::: proof
Add the equations $c_i = \hat{c}_i - \Phi(D_i) + \Phi(D_{i-1})$ for $i = 1, \dots, m$. The potentials telescope, and the sum of the $c_i$ is $\sum \hat{c}_i - \Phi(D_m) + \Phi(D_0)$. Now use $\Phi(D_0) = 0$ and $\Phi(D_m) \geq 0$.
:::

::: lean thm:amz-potential-method
:::

So the work of the method is to choose $\Phi$. A good potential is large when the structure is close to an expensive operation, and the expensive operation lowers it.

::: example ex:amz-counter-potential (The counter again)
For the binary counter let $\Phi$ be the number of ones. An increment that changes $t$ trailing ones into zeros and one zero into a one has $c_i = t + 1$ and changes $\Phi$ by $1 - t$. So $\hat{c}_i = 2$ for every increment. @thm:amz-potential-method gives the exact count: $n$ increments flip $2n - \Phi(D_n) = 2n - s(n)$ bits, as in @thm:amz-counter.
:::

For the dynamic array with appends only, $\Phi = 2n - c$ is the invariant of the credits in @sec:amz-accounting. It is 0 at the start and at least 0 later, since the block is at least half full after the first append. Each append has the amortized cost at most 3.

## The array that grows and shrinks

::: pitfall pit:amz-thrashing (Halving at one half)
Halving the block when it becomes half full looks natural, but it fails. At $n = c = 2^k$, an append doubles the block, and the delete that follows makes it half full and halves it. Each of the two operations copies about $2^k$ items, so a sequence of $m$ such pairs costs about $m 2^k$ steps. The gap between the load at which the block grows and the load at which it shrinks is what saves the bound.
:::

With the rule of @alg:amz-dynamic-array the load $n/c$ stays at least $1/4$ while the array is not empty. A useful potential must be large both when the block is almost full and when it is almost a quarter full. Take
$$ \Phi(n, c) = \max\Bigl(2n - c, \; \frac{c}{2} - n\Bigr) . $$
The first term rules when $n \geq c/2$ and the second when $n < c/2$. The two terms cannot both be negative, since that would need $n > c/2$ and $n < c/2$. So $\Phi \geq 0$, and $\Phi(0, 0) = 0$.

::: proposition prop:amz-shrinking-array (The array that grows and shrinks)
With the potential $\Phi$ above, every append and every delete of @alg:amz-dynamic-array has an amortized cost of at most 3. So any $m$ appends and deletes from an empty array cost at most $3m$ steps.
:::

::: proof
Let $n$ and $c$ be the values before the operation. We use one fact: if $f$ changes by at most $\delta$ and $g$ by at most $\varepsilon$, then $\max(f, g)$ changes by at most $\max(\delta, \varepsilon)$.

1. Append with $n < c$. The cost is 1. The term $2n - c$ rises by 2 and $c/2 - n$ falls by 1, so $\Phi$ rises by at most 2, and $\hat{c} \le 3$.
2. Append with $n = c \geq 1$. The cost is $1 + c$. Before, $\Phi = c$. After, $n = c + 1$ and the capacity is $2c$, so $\Phi = \max(2, -1) = 2$. Then $\hat{c} = 1 + c + 2 - c = 3$. For $n = c = 0$, $\hat{c} = 1 + 1 - 0 = 2$.
3. Delete with no halving. The cost is 1. The term $2n - c$ falls by 2 and $c/2 - n$ rises by 1, so $\hat{c} \le 2$.
4. Delete with halving. Write $n' = n - 1$ for the number of items after the delete, so $4n' < c$, and the cost is $1 + n'$. If $c = 1$, then $n' = 0$, $\Phi$ falls from 1 to 0, and $\hat{c} = 0$. Otherwise $c$ is a power of 2 with $c \geq 2$, and $c \geq 2n' + 2$. Before, $\Phi = c/2 - n' - 1$. After, the capacity is $c/2 > 4n'/2$, so $\Phi = c/4 - n'$. Then $\hat{c} = 1 + n' + c/4 - n' - c/2 + n' + 1 = 2 + n' - c/4 < 2$, since $4n' < c$.

The bound $3m$ follows from @thm:amz-potential-method.
:::

::: lean prop:amz-shrinking-array
:::

@fig:amz-potential shows a run of 9 appends, 7 deletes and 7 appends. The potential climbs before each copy and drops at it, and the amortized costs never exceed 3. Here is the delete in Go:

```go file=examples/D12/amortized/array.go region=delete
d.n--
x := d.block[d.n]
d.Steps++
if 4*d.n < len(d.block) { // less than a quarter in use: halve the block
    d.move(len(d.block) / 2)
}
```

::: figure fig:amz-potential {fig=d12-amz-potential width=0.95}
The dynamic array of @alg:amz-dynamic-array under 9 appends, 7 deletes (grey band) and 7 appends. Bars are the actual costs, dots the amortized costs and the dashed line is $\Phi$ after each operation. The copies at the appends 2, 3, 5, 9 and 23 and at the delete 15 are paid by drops of $\Phi$. The 23 operations cost 49 steps.
:::

The Go test checks the proof at each step of $10^5$ random appends and deletes. It computes $2\Phi$, an integer, and checks that the actual cost plus the change of $\Phi$ is at most 3.

::: check chk:amz-potential
1. In @ex:amz-counter-potential, why is $\Phi(D_0) = 0$ needed, and what goes wrong for a counter that starts at $2^k - 1$?
2. Compute $\Phi$ for $(n, c) = (5, 8)$, $(4, 8)$, $(3, 8)$ and $(2, 8)$.
3. Is $\Phi = c - n$ a good potential for @alg:amz-dynamic-array? Look at a delete that halves the block.
:::
