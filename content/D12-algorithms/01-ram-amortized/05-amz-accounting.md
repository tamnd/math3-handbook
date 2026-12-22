---
title: The accounting method
---

A shop sells a service for 3 coins that costs it 1 coin to provide, and it saves the other 2 coins. Once in a while a large bill arrives, and the savings pay it. If the savings never run out, the shop never pays more than 3 coins per sale in all. The dynamic array of @sec:amz-aggregate works the same way: most appends cost 1, and the rare copies are paid from savings.

## Credits

The **accounting method** charges each operation an amortized cost $\hat{c}_i$, which may differ from its actual cost $c_i$. When $\hat{c}_i > c_i$, the difference is stored as credits in the data structure, often on some items. When $\hat{c}_i < c_i$, stored credits pay the difference. The rule is that the stored credits never become negative. The credits stored after $m$ operations are $\sum_{i \le m} (\hat{c}_i - c_i) \geq 0$, so the $\hat{c}_i$ are amortized costs in the sense of @def:amz-amortized-cost.

The method needs a good choice of charges and an invariant on the stored credits that shows they suffice. It can give different kinds of operations different charges, which aggregate analysis cannot.

## The dynamic array with three credits

Charge 3 credits for each append. One credit pays for the write of the new item, and the other two are saved. The invariant is that the saved credits are at least $2n - c$, for $n$ items and the capacity $c$.

It holds at the start, when $n = c = 0$. An append to a block that is not full adds 2 to the savings and 2 to $2n - c$. An append to a full block has $n = c$, so the savings are at least $2c - c = c$, and they pay for the $c$ copies. After the append, $n = c + 1$ and the capacity is $2c$, so the invariant needs $2(c+1) - 2c = 2$ credits, and the append saves exactly 2. For $c = 0$, it needs 1. So the credits never run out, and $n$ appends cost at most $3n$ steps. This is @thm:amz-dynamic-array again, without the sum of powers of 2.

## A queue made of two stacks

A queue returns its items in the order in which they came, first in, first out. Many systems give only stacks, which return the last item first. Two stacks make a queue. New items go onto the in-stack. To take an item from the front, use the out-stack, and when it is empty, move the in-stack onto it item by item. This move reverses the order, so the oldest item comes to the top of the out-stack, as @fig:amz-two-stacks shows.

::: algorithm alg:amz-two-stack-queue (Queue from two stacks)
Input: two stacks $\mathit{In}$ and $\mathit{Out}$, both empty at the start.

1. Enqueue($x$): push $x$ onto $\mathit{In}$
2. Dequeue:
3. $\quad$ if $\mathit{Out}$ is empty: while $\mathit{In}$ is not empty, pop an item from $\mathit{In}$ and push it onto $\mathit{Out}$
4. $\quad$ if $\mathit{Out}$ is empty: return "empty"
5. $\quad$ pop an item from $\mathit{Out}$ and return it
:::

::: figure fig:amz-two-stacks {fig=d12-amz-two-stacks width=0.9}
A dequeue after the enqueues of 1, 2, 3 and 4. The out-stack is empty, so the four items move from the in-stack to the out-stack, which reverses their order. Then the pop returns 1, the oldest item. This dequeue costs 9 pushes and pops, and the next three cost 1 each.
:::

In Go, the dequeue counts each push and each pop as one step:

```go file=examples/D12/amortized/queue.go region=dequeue
if len(q.out) == 0 { // move the in-stack onto the out-stack
    for len(q.in) > 0 {
        x := q.in[len(q.in)-1]
        q.in = q.in[:len(q.in)-1]
        q.out = append(q.out, x)
        q.Steps += 2 // one pop and one push
    }
}
if len(q.out) == 0 {
    return 0, false
}
x := q.out[len(q.out)-1]
q.out = q.out[:len(q.out)-1]
q.Steps++
```

::: proposition prop:amz-two-stack-queue (A queue from two stacks)
@alg:amz-two-stack-queue returns the items in the order of their enqueues. Starting from empty stacks, a sequence of $e$ enqueues and $d$ dequeues costs at most $3e + d$ pushes and pops, so $m$ operations cost at most $3m$.
:::

::: proof
Correctness. The invariant is: the items of the queue, from the oldest to the newest, are the items of $\mathit{Out}$ from the top down, followed by the items of $\mathit{In}$ from the bottom up. It holds for empty stacks. An enqueue puts the newest item on top of $\mathit{In}$, at the end of the order. The move in line 3 happens only when $\mathit{Out}$ is empty, and it puts the bottom item of $\mathit{In}$ on top of $\mathit{Out}$, so it keeps the order. Then line 5 pops the oldest item.

Cost. Charge 3 for each enqueue and 1 for each dequeue. An enqueue pays 1 for its push and leaves 2 credits on the new item. An item that moves costs one pop from $\mathit{In}$ and one push onto $\mathit{Out}$, paid by its 2 credits. The pop in line 5 is paid by the charge of the dequeue. So the invariant "each item on $\mathit{In}$ holds 2 credits" holds throughout, and the credits never become negative.
:::

::: lean prop:amz-two-stack-queue
:::

The test of the package runs $10^5$ random operations on the Go queue and on a Go slice used as a queue. It checks that both give the same items, and that the cost stays below $3m$.

::: check chk:amz-accounting
1. In the dynamic array, why do appends to a block that is not full save 2 credits, and not 1?
2. Enqueue 1, 2, 3, dequeue twice, enqueue 4 and 5, and dequeue three times. Give the stacks after each operation and the total cost.
3. In @alg:amz-two-stack-queue, what goes wrong if line 3 moves the in-stack also when $\mathit{Out}$ is not empty?
:::
