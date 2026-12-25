---
title: Aggregate analysis
---

A binary counter starts at 0, and each increment adds 1. To add 1, change the trailing ones into zeros, and change the lowest zero into a one. The increment from 7 = 0111 to 8 = 1000 flips four bits, and the increment from 15 to 16 flips five. So one increment of a counter with $k$ bits can flip $k$ bits. Now count all the flips of the first 16 increments, as in @fig:amz-counter. They are $1, 2, 1, 3, 1, 2, 1, 4, \dots$, and the total is 31, less than 2 per increment.

::: figure fig:amz-counter {fig=d12-amz-counter width=0.95}
The bits of a binary counter after each of 16 increments, with bit 0 at the bottom. A shaded cell is a bit that the increment flipped, and the counts of flips are under the columns. Bit $j$ flips at every $2^j$-th increment, so the total is $16 + 8 + 4 + 2 + 1 = 31$.
:::

## Amortized cost

A data structure starts in a state $D_0$, and a sequence of operations changes it into the states $D_1, D_2, \dots$. Let $c_i$ be the actual cost of the $i$-th operation. A separate bound for each $c_i$ can be far too large, as for the counter. What a program needs is a bound for the sum.

::: definition def:amz-amortized-cost (Amortized cost)
Give each operation $i$ a number $\hat{c}_i$, computed from the kind of the operation and the state before it. Each $\hat{c}_i$ is called the **amortized cost** of the operation $i$ if every sequence of operations from $D_0$ satisfies, for each $m$,
$$ \sum_{i=1}^{m} c_i \le \sum_{i=1}^{m} \hat{c}_i . $$
:::

::: lean def:amz-amortized-cost
:::

An amortized cost of 2 for the increment is a promise about every sequence: $m$ increments cost at most $2m$. A single increment may cost more than 2, and some earlier ones then cost less. Amortized costs are worst-case bounds for sequences. They do not use probability.

The simplest way to find them is **aggregate analysis**: bound the total cost $T(m)$ of any sequence of $m$ operations, and give each operation the amortized cost $T(m)/m$. The next two sections give two more ways, which can give different kinds of operations different amortized costs.

## The binary counter

::: algorithm alg:amz-counter (Increment of a binary counter)
Input: the bits $b_0, b_1, \dots, b_{k-1}$ of a counter, with $b_0$ the lowest bit.

1. set $j = 0$
2. while $j < k$ and $b_j = 1$:
3. $\quad$ set $b_j = 0$ and $j = j + 1$
4. if $j = k$: add a new bit $b_k$ and set $k = k + 1$
5. set $b_j = 1$
:::

::: theorem thm:amz-counter (Counting flips)
Start a binary counter at 0. Then $n$ increments flip exactly $2n - s(n)$ bits, where $s(n)$ is the number of ones in the binary form of $n$. In particular, they flip fewer than $2n$ bits.
:::

::: proof
The increment from $i - 1$ to $i$ flips the bits $0, 1, \dots, t$, where $t$ is the number of trailing ones of $i - 1$. These ones become zeros, and so $i$ ends with exactly $t$ zeros. So the increment flips the bit $j$ exactly when $2^j$ divides $i$. Among $1, \dots, n$ there are $\lfloor n/2^j \rfloor$ multiples of $2^j$, so the total is $\sum_{j \geq 0} \lfloor n/2^j \rfloor$.

Write $n = \sum_t d_t 2^t$ with binary digits $d_t$. Then $\lfloor n/2^j \rfloor = \sum_{t \geq j} d_t 2^{t-j}$. In the sum over $j$, the digit $d_t$ has the factor $2^t + 2^{t-1} + \dots + 1 = 2^{t+1} - 1$. So the total is $\sum_t d_t (2^{t+1} - 1) = 2n - s(n)$. Since $s(n) \geq 1$ for $n \geq 1$, the total is less than $2n$.
:::

::: lean thm:amz-counter
:::

The Go method `Increment` follows @alg:amz-counter. It keeps the bits in a slice, lowest bit first:

```go file=examples/D12/amortized/counter.go region=increment
i := 0
for i < len(c.bits) && c.bits[i] { // the trailing ones become zeros
    c.bits[i] = false
    i++
}
if i == len(c.bits) {
    c.bits = append(c.bits, false)
}
c.bits[i] = true // the lowest zero becomes a one
```

The test of the package checks the exact count $2n - s(n)$ for every $n \le 10^5$.

## A stack with multipop

A stack has the operations push and pop, and a third one, multipop($k$), which pops $\min(k, \text{size})$ items. Push and pop cost 1, and multipop($k$) costs the number of items that it pops. One multipop can cost $m - 1$ after $m - 1$ pushes, so the bound for one operation is about $m$.

::: example ex:amz-multipop (The stack with multipop)
Start with an empty stack and do any $m$ operations. Each item is popped at most once after it is pushed, by a pop or by a multipop. So the number of items popped is at most the number of pushes, which is at most $m$. The total cost is the pushes plus the items popped, at most $2m$. The amortized cost of each operation is 2, although one multipop can cost $m - 1$.
:::

## The dynamic array

A **dynamic array** keeps its items in a block of memory of a fixed size $c$, the capacity, and grows when the block is full. An append to a full block asks for a new block of twice the size and copies the $n$ items into it. A delete takes the last item away, and a block that is less than a quarter full is halved. We count one step for each item that is written or copied, and nothing for asking for a new block. That request costs $O(1)$ steps on the word RAM and comes with a write, so it changes the count by a constant factor at most.

::: algorithm alg:amz-dynamic-array (Dynamic array)
Input: a block $A[1..c]$ that holds the items $A[1], \dots, A[n]$, with $c = n = 0$ at the start.

1. Append($x$):
2. $\quad$ if $n = c$: copy $A[1..n]$ to a new block of size $\max(1, 2c)$, and set $c$ to that size
3. $\quad$ set $n = n + 1$ and $A[n] = x$
4. Delete, for $n \geq 1$:
5. $\quad$ set $x = A[n]$ and $n = n - 1$
6. $\quad$ if $4n < c$: copy $A[1..n]$ to a new block of size $\lfloor c/2 \rfloor$, and set $c$ to that size
7. $\quad$ return $x$
:::

The capacity is always 0 or a power of 2. Here is the append in Go:

```go file=examples/D12/amortized/array.go region=append
if d.n == len(d.block) { // full: move to a block twice as large
    d.move(max(1, 2*len(d.block)))
}
d.block[d.n] = x
d.n++
d.Steps++
```

::: theorem thm:amz-dynamic-array (Appends to a dynamic array)
Start with an empty dynamic array. Then $n$ appends cost fewer than $3n$ steps.
:::

::: proof
While only appends happen, the capacity after $i$ appends is the least power of 2 that is at least $i$. So the $i$-th append finds the block full exactly when $i - 1$ is 0 or a power of 2, and then it copies $i - 1$ items. The copies of $n$ appends cost
$$ \sum_{0 \le j \le \log_2 (n-1)} 2^j = 2^{\lfloor \log_2 (n - 1) \rfloor + 1} - 1 < 2(n - 1) $$
steps for $n \geq 2$, and 0 steps for $n = 1$. The writes cost $n$ steps. The total is less than $3n$.
:::

::: lean thm:amz-dynamic-array
:::

@fig:amz-opening showed the 64 appends: the total is 127 steps, and the mean of the first $i$ costs is at most $32/11 \approx 2.91$, at $i = 33$. The bound 3 does not need the doubling factor 2. A factor $g > 1$ gives a bound $(2g - 1)/(g - 1)$, as @exr:amz-growth-three-halves and @exr:amz-growth-compute show. The deletes need more care, and @sec:amz-potential treats them.

::: check chk:amz-aggregate
1. How many bits do the increments from 0 to 100 flip in all? Use $100 = 1100100_2$.
2. A sequence of 6 pushes, a multipop(4), 3 pushes and a multipop(10). What is its cost, and what is the bound of @ex:amz-multipop?
3. After 100 appends to an empty dynamic array, what is the capacity, and how many items have been copied?
:::
