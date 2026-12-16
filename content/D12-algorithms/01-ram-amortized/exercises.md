---
title: Exercises
---

::: exercise exr:amz-count-steps {level=1}
Count the passes through the innermost line of each loop as a function of $n \geq 1$, exactly or up to $\Theta$.

1. For $i = 1, \dots, n$: for $j = 1, \dots, i$: one step.
2. Set $i = n$. While $i > 1$: set $i = \lfloor i/2 \rfloor$.
3. For $i = 1, \dots, n$: set $j = i$, and while $j \le n$: set $j = j + i$.
:::

::: exercise exr:amz-find-invariant {level=1}
Give an invariant for each loop and use it to say what the loop computes.

1. Set $m = a[1]$. For $i = 2, \dots, n$: if $a[i] > m$, set $m = a[i]$.
2. Set $p = 1$ and $i = 0$. While $i < n$: set $p = 2p$ and $i = i + 1$.
3. Set $q = 0$ and $r = a$, for integers $a \geq 0$ and $b \geq 1$. While $r \geq b$: set $r = r - b$ and $q = q + 1$.
:::

::: exercise exr:amz-increments-by-hand {level=1}
1. Count the bits flipped by each of the 32 increments of a counter from 0 to 32, and check the total against @thm:amz-counter.
2. A counter starts at $11 = 1011_2$, not at 0. Count the flips of the next 5 increments. Compare the total with $2m + \Phi(D_0) - \Phi(D_m)$, where $\Phi$ is the number of ones.
:::

::: exercise exr:amz-two-counters {level=2}
A loop starts with $i = 0$ and $j = n$. While $j > 0$, it adds 1 to $i$ if $i < j$, and otherwise it sets $i = 0$ and subtracts 1 from $j$. Show that $V = j(j+3)/2 - i$ is a loop variant that falls by exactly 1 at each pass. How many passes does the loop make?
:::

::: exercise exr:amz-counter-reset {level=2}
A binary counter has a second operation, Reset, which sets all bits to 0.

1. For a counter with a fixed number $k$ of bits, let Reset cost $k$ steps. Give a sequence of $m$ operations that costs about $mk/2$ steps.
2. Now keep a number $h$ such that all bits from the bit $h$ on are 0, with $h = 0$ at the start. Reset clears only the bits $0, \dots, h - 1$ and sets $h = 0$, at the cost $1 + h$. Show with the potential $\Phi = (\text{number of ones}) + h$ that $m$ operations from 0 cost at most $3m$ steps.
:::

::: exercise exr:amz-growth-three-halves {level=2}
A dynamic array grows a full block of capacity $c \geq 1$ to the capacity $\lceil 3c/2 \rceil$, and an empty block of capacity 0 to the capacity 1. Show with the potential $\Phi = 3n - 2c$ that $n$ appends cost at most $4n$ steps. Then show that the growth factor $g > 1$ and the potential $(gn - c)/(g - 1)$ give the bound $(2g - 1)/(g - 1)$ for each append.
:::

::: exercise exr:amz-multipush {level=2}
Add the operation multipush($k$) to the stack of @ex:amz-multipop. It pushes $k$ items at the cost $k$.

1. Show that no constant is an amortized cost of all four operations.
2. Show that $m$ operations cost at most twice the number of items pushed. Give the amortized costs with the potential $\Phi$, the size of the stack.
:::

::: exercise exr:amz-factorial-bounds {level=2}
Use @prop:amz-sum-integral with $\ln x$ to prove $e (n/e)^n \le n! \le e n (n/e)^n$ for $n \geq 1$. Check the bounds for $n = 10$.
:::

::: exercise exr:amz-hiring-changes {level=2}
In the hiring problem with a random order of the $n$ candidates, the firm changes its clerk at each hire after the first.

1. Find the expected number of changes.
2. Find the probability of exactly one hire and of exactly $n$ hires.
3. For $n = 3$, list the six orders with their numbers of hires, and check that the mean is $H_3$.
:::

::: exercise exr:amz-shrink-potential {level=3}
This exercise is about the potential of the array that grows and shrinks.

1. Show that $\Phi = \max(2n - c, 0)$ does not prove @prop:amz-shrinking-array: find an operation with a large amortized cost.
2. Show that the bound 3 cannot be made smaller: find $n$ appends that cost $3n - 3$ steps.
3. Change the rule of the delete: the block is halved when $3n < c$. Show that $\Phi = \max\bigl(2n - c, \; 3(c/2 - n)\bigr)$ gives each operation an amortized cost of at most 4.
:::

::: exercise exr:amz-decrement {level=3}
A binary counter has the operations increment and decrement, and each costs the number of bits that it flips. Show that no constant $C$ is an amortized cost of both operations: for each $C$, find a sequence of $m$ operations from 0 that costs more than $Cm$ steps.
:::

::: exercise exr:amz-deque {level=3}
A deque holds a sequence and allows a push and a pop at both ends. Build a deque from three stacks: $L$ for the left part, $R$ for the right part, and a third one for temporary use. When a pop finds its own stack empty and the other stack holds $n \geq 2$ items, split that stack in half. Show that $m$ operations from the empty deque cost $O(m)$ pushes and pops. Use the potential $\Phi = 4 \bigl| |L| - |R| \bigr|$.
:::

::: exercise exr:amz-random-search {level=3}
A list of $n$ items holds $x$ at exactly $k \geq 1$ places. A randomized search looks at the places in a uniform random order and stops at the first place that holds $x$. Show that the expected number of places that it looks at is $(n + 1)/(k + 1)$ for every such list. Compare this with the worst case of linear search from the left.
:::

::: exercise exr:amz-records-cycles {level=3}
Show that the number of records of a uniform random permutation of $1, \dots, n$ and the number of its cycles have the same law. Hint: write each cycle with its largest element first, list the cycles in the increasing order of these elements, and remove the brackets. Conclude that a random permutation has $H_n$ cycles on average.
:::

::: exercise exr:amz-splay-path {level=4 source=tarjan1985}
Tarjan describes two views of amortized analysis: a banker's view, with credits stored in the structure, and a physicist's view, with a potential [@tarjan1985].

1. Show that the two views prove the same bounds. Turn a scheme of credits into a potential, and a potential into a scheme of credits.
2. A binary search tree holds the numbers $1, \dots, n$. After each search it moves the number that it found to the root by single rotations. Start with the path in which $n$ is the root and each $k \geq 2$ has the left child $k - 1$. Search for $1, 2, \dots, n$ in this order. Show that this costs $(n - 1)(n + 2)/2$ rotations, and that the tree is the same path again at the end.
3. Conclude that this rule has no amortized cost $O(\log n)$ per search. The splay rule of @tarjan1985 rotates in pairs and has one.
:::

::: exercise exr:amz-knuth-omega {level=4 source=knuth1976}
Hardy and Littlewood wrote $f(n) = \Omega(g(n))$ when $f(n) \geq C g(n)$ for some $C > 0$ and infinitely many $n$. Knuth proposed to require this for all large $n$ instead, which is the meaning of D1 [@knuth1976].

1. Let $f(n) = n^{1 + (-1)^n}$. Show that $f(n) = \Omega(n)$ in the sense of Hardy and Littlewood but not in Knuth's sense, and that $f(n)$ is not $O(n)$.
2. Show that for positive $f$ and $g$, the Hardy and Littlewood $\Omega(g(n))$ means that $f(n)$ is not $o(g(n))$.
3. A sorting algorithm makes $T(n)$ comparisons in the worst case. What does $T(n) = \Omega(n \log n)$ say in each sense? Which sense gives a lower bound that holds for every large input size?
:::

::: exercise exr:amz-growth-compute {level=2 compute=true}
Write a program that appends $n = 10^6$ items to a dynamic array that grows a full block of capacity $c$ to $\max(1, \lceil gc \rceil)$, and counts one step for each write and each copy. Report the mean cost of an append for $g = 1.25$, $1.5$, $2$ and $3$, and compare it with the bound $(2g - 1)/(g - 1)$ of @exr:amz-growth-three-halves. For which $n$ is the mean closest to the bound?
:::
