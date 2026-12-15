---
title: Divide and conquer
---

Binary search and merge sort follow one plan, called divide and conquer. Split the input into parts of the same size, solve each part by the same method, and combine the answers. If an input of size $n$ makes $a$ calls on inputs of size $n/b$, and the split and the combination take $f(n)$ steps, then the running time satisfies
$$ T(n) = a \, T(n/b) + f(n) . $$ {#eq:asy-divide-conquer}
Binary search has $a = 1$, $b = 2$ and $f(n) = 1$: one comparison, then one half. Merge sort has $a = 2$, $b = 2$ and $f(n) = n$. This section solves such recurrences, as Chapter 6 announced.

## A third example

Two numbers with $n$ digits each can be multiplied by the school method with about $n^2$ products of digits. In 1960 A. Karatsuba found a faster way [@karatsuba1962]. Let $n$ be even and $B = 10^{n/2}$, and write the numbers as $x = x_1 B + x_0$ and $y = y_1 B + y_0$, with $x_0, x_1, y_0, y_1$ of $n/2$ digits. Then
$$ x y = x_1 y_1 B^2 + (x_1 y_0 + x_0 y_1) B + x_0 y_0 , $$
and the middle coefficient is
$$ x_1 y_0 + x_0 y_1 = (x_1 + x_0)(y_1 + y_0) - x_1 y_1 - x_0 y_0 . $$
So three products of numbers with about $n/2$ digits are enough: $x_1 y_1$, $x_0 y_0$ and $(x_1 + x_0)(y_1 + y_0)$. The additions and the shifts by powers of $B$ take $c n$ steps. If each of the three products is computed by the same method, the running time satisfies $T(n) = 3 T(n/2) + c n$. Is this better than $n^2$?

## The master theorem

We solve @eq:asy-divide-conquer when $f(n)$ is a constant times a power of $n$, and first for the sizes $n = b^k$, where the division always gives an integer. @fig:master-cases shows the idea. Unfold the recurrence into a tree of calls: the root does $f(n)$ steps, its $a$ children do $f(n/b)$ steps each, the $a^2$ grandchildren do $f(n/b^2)$ each, and so on. The answer depends on whether the work per level shrinks, stays the same, or grows from the root to the leaves.

::: figure fig:master-cases {fig=d1-master-cases width=1.0}
The three cases of the master theorem as trees of calls. The bar at the right of each level shows the work of the level. (a) The levels shrink by the factor $1/2$, and the root dominates. (b) All levels do the same work $n$. (c) The levels grow by the factor 2, and the leaves dominate.
:::

::: theorem thm:master-theorem (The master theorem, simple form)
Let $a \ge 1$ and $b \ge 2$ and $d \ge 0$ be integers, and let $c > 0$ and $c_0 \ge 0$ be real numbers. Let $T(1) = c_0$ and
$$ T(n) = a \, T(n/b) + c \, n^d \qquad \text{for } n = b, b^2, b^3, \dots $$
Then, for $n$ running through the powers of $b$,
$$ T(n) = \begin{cases} \Theta(n^d) & \text{if } a < b^d , \\ \Theta(n^d \log n) & \text{if } a = b^d , \\ \Theta(n^{\log_b a}) & \text{if } a > b^d . \end{cases} $$
Here $n^{\log_b a}$ means $a^k$ for $n = b^k$.
:::

::: proof
Let $n = b^k$ with $k \ge 1$. Apply the recurrence $k$ times:
$$ T(b^k) = c \, b^{dk} + a \, T(b^{k-1}) = c \, b^{dk} + a c \, b^{d(k-1)} + a^2 \, T(b^{k-2}) = \dots = a^k c_0 + c \sum_{j=0}^{k-1} a^j \, b^{d(k-j)} . $$
The term with index $j$ is the work of level $j$ of the tree: $a^j$ calls on inputs of size $b^{k-j}$. Let $r = a / b^d$, the factor from one level to the next. Then $a^j b^{d(k-j)} = b^{dk} r^j = n^d r^j$, and
$$ T(n) = a^k c_0 + c \, n^d \sum_{j=0}^{k-1} r^j . $$ {#eq:asy-master-sum}
The sum is a geometric sum.

If $r < 1$, the sum lies between its first term 1 and $1/(1 - r)$. Also $a^k = r^k b^{dk} \le n^d$. So $c \, n^d \le T(n) \le (c_0 + c/(1 - r)) \, n^d$, and $T(n) = \Theta(n^d)$.

If $r = 1$, then $a^k = b^{dk} = n^d$, and each of the $k$ terms of the sum is 1. So $T(n) = n^d (c_0 + c k)$ with $k = \log_b n$. For $n \ge b$ we have $k \ge 1$, so $c \, n^d \log_b n \le T(n) \le (c_0 + c) \, n^d \log_b n$, and $T(n) = \Theta(n^d \log n)$.

If $r > 1$, the sum is $(r^k - 1)/(r - 1) \le r^k/(r - 1)$, and $n^d r^k = b^{dk} r^k = a^k$. So $T(n) \le (c_0 + c/(r - 1)) \, a^k$. For a lower bound, keep the last term $j = k - 1$ of the sum: $T(n) \ge c \, n^d r^{k-1} = (c/r) \, a^k$. So $T(n) = \Theta(a^k)$.
:::

The proof shows more than the theorem says. In the first case the work at the root, $c n^d$, already gives the growth. In the third case the $a^k$ leaves of the tree give it, and $a^k = n^{\log_b a}$ since $\log_b n = k$. In the middle case all $k + 1$ levels do the same work, and the logarithm counts the levels.

::: example ex:asy-master-examples (Four recurrences)
- Binary search: $a = 1$, $b = 2$, $d = 0$. Here $a = b^d = 1$, so $T(n) = \Theta(\log n)$.
- Merge sort: $a = 2$, $b = 2$, $d = 1$. Here $a = b^d$, so $T(n) = \Theta(n \log n)$, as Section 4 found.
- Karatsuba: $a = 3$, $b = 2$, $d = 1$. Here $a > b^d$, so $T(n) = \Theta(n^{\log_2 3})$, and $\log_2 3 \approx 1.585$. This is much less than $n^2$ for large $n$.
- Strassen's method multiplies two $n \times n$ matrices with 7 products of matrices of size $n/2$, instead of 8 [@strassen1969]. So $T(n) = 7 T(n/2) + c n^2$, with $a = 7 > 4 = b^d$, and $T(n) = \Theta(n^{\log_2 7})$, with $\log_2 7 \approx 2.807$, less than the $n^3$ of the usual method.
:::

## All sizes

The theorem speaks only about powers of $b$. Real inputs have all sizes, and the recurrences then contain $\lfloor n/b \rfloor$ and $\lceil n/b \rceil$. When $T$ is nondecreasing, the powers of $b$ are enough.

::: corollary cor:asy-master-all-n (The master theorem for all sizes)
Let $T(n)$ be defined for all $n \ge 1$ and nondecreasing, and let it satisfy the hypotheses of @thm:master-theorem for the powers of $b$. Then the conclusion of the theorem holds for all $n \ge b$, where $n^{\log_b a}$ means $a^{\log_b n}$.
:::

::: proof
Let $g$ be the function of the conclusion: $n^d$, or $n^d \log_b n$, or $a^{\log_b n}$. Each of them is nondecreasing, and multiplying $n$ by $b$ multiplies $g(n)$ by at most a constant $M$: by $b^d$, by at most $2 b^d$ for $n \ge b$, or by $a$. Let $b^k \le n < b^{k+1}$ with $k \ge 1$. The theorem gives $c_1$ and $C_1$ with $c_1 g(b^j) \le T(b^j) \le C_1 g(b^j)$ for all $j \ge 1$. Then
$$ T(n) \le T(b^{k+1}) \le C_1 \, g(b^{k+1}) \le C_1 M \, g(b^k) \le C_1 M \, g(n) , $$
and in the same way $T(n) \ge T(b^k) \ge c_1 g(b^k) \ge (c_1/M) \, g(b^{k+1}) \ge (c_1/M) \, g(n)$.
:::

In practice you often check that $T$ is nondecreasing directly from the algorithm. A larger input never needs fewer steps in the worst case for binary search, for instance, since the interval of a longer list is never shorter. For merge sort, Section 4 gave a bound for all $n$ without the corollary.

::: pitfall pit:asy-master-not-all (Not every recurrence fits)
The theorem needs $f(n) = c n^d$. For $T(n) = 2 T(n/2) + n \log_2 n$ the work at level $j$ is $n (\log_2 n - j)$, which is neither a constant ratio from level to level nor constant. Summing the levels gives $\Theta(n \log^2 n)$, a case that the simple form does not cover. Recurrences with parts of different sizes, such as $T(n) = T(n/3) + T(2n/3) + n$, need the theorem of Akra and Bazzi (@exr:asy-akra-bazzi).
:::

::: check chk:asy-master
1. Solve $T(n) = 4 T(n/2) + n^2$, $T(n) = 8 T(n/2) + n^2$ and $T(n) = T(n/2) + n$ with the master theorem.
2. In the proof, which level of the tree does the most work when $r > 1$?
3. A method splits a problem into 9 parts of a third of the size and combines them in $c n^2$ steps. What is its running time?
:::
