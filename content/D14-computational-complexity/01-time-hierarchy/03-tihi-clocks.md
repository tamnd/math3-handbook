---
title: Clocks
---

To stop after $T(n)$ steps, a machine must first find out how large $T(n)$ is, in no more than about $T(n)$ steps. Write $\operatorname{bin}(m)$ for the binary numeral of $m \geq 1$ and $\ell(m) = \lfloor \log m \rfloor + 1$ for its length.

::: definition def:tihi-constructible (Time-constructible function) {lean="none: Mathlib has no such bounds"}
A function $T \colon \mathbb{N} \to \mathbb{N}$ with $T(n) \geq n + 1$ is a [[time-constructible-function|**time-constructible function**]] if some machine computes it in its own time. This means that on each input $x$ the machine writes $\operatorname{bin}(T(|x|))$ on its output tape and halts within $c \, T(|x|)$ steps, for a constant $c$.
:::

The usual bounds are of this kind, because sums and products keep the property.

::: proposition prop:tihi-constructible (Constructible bounds) {lean="none: Mathlib has no such bounds"}
1. If $S$ and $T$ are time-constructible, then so are $S + T$, $S \cdot T$ and $T^k$ for each $k \geq 1$.
2. The functions $n^k$ for $k \geq 1$, $n\lceil \log n \rceil$ and $2^n$ are time-constructible, each with the value $n + 1$ where it is smaller than $n + 1$.
:::

::: proof
1. Compute both numerals on two work tapes, with a walk of the input head back to the cell $1$ in between. This takes $O(S(n) + T(n))$ steps. The sum of the numerals takes $O(\ell(S(n)) + \ell(T(n)))$ more steps. The school method for the product adds one shifted copy of the second numeral for each digit of the first, which takes $O(\ell(S(n)) \, \ell(T(n)))$ steps. Since $\ell(m) \leq m$, these costs are at most of the order of the results. For $T^k$ repeat this.
2. The machine reads $x$ from left to right and adds $1$ to a binary counter on a work tape for each letter. An increment that changes $f$ digits costs at most $2f$ moves, and all $n$ increments together change fewer than $2n$ digits (D12, @thm:amz-counter). So after $O(n)$ steps the machine has $\operatorname{bin}(n)$. A few operations on these numerals give $\operatorname{bin}(n^k)$ and $\operatorname{bin}(n + 1)$, and the larger one is the output. They take $O(\log^2 n)$ steps for a fixed $k$. For $n \geq 2$ we have $\lceil \log n \rceil = \ell(n - 1)$. So the machine subtracts $1$, counts the digits, and multiplies by $n$. Last, $\operatorname{bin}(2^n)$ is a $1$ with $n$ zeros, which the machine writes while it reads the input.
:::

::: example ex:tihi-nlogn (A clock for $n\lceil \log n \rceil$)
Let $|x| = 1000$. The counter reaches $\operatorname{bin}(1000) = 1111101000$, which has six ones. By the exact count of D12 it has changed $2 \cdot 1000 - 6 = 1994$ digits. The numeral of $999$ has $10$ digits, so $\lceil \log 1000 \rceil = 10$. The product is $1000 \cdot 10 = 10\,000$, with the numeral $10011100010000$ of $14$ digits. So the clock is set after a few thousand steps.
:::

Not every bound is constructible. @thm:tihi-gap gives a computable bound that is not, and @exr:tihi-not-constructible asks for the proof.

## A machine with a clock

::: lemma lem:tihi-clock (A clock for a machine) {lean="none: Mathlib does not count the steps of such machines"}
Let $T$ be time-constructible and let $M$ be any machine. There is a machine $M^T$ that halts on every input $x$ of length $n$ after $O(T(n))$ steps. If $M$ halts on $x$ within $T(n)$ steps, then $M^T$ gives the same answer. Otherwise $M^T$ rejects $x$. The constant in $O(T(n))$ depends on $T$ and not on $M$.
:::

::: proof
$M^T$ has the work tapes of $M$ and further ones for the clock. It first writes $\operatorname{bin}(T(n))$ on a tape for the clock and brings the input head back to the cell $1$. Then it repeats two actions: subtract $1$ from the clock, and do one step of $M$ on the other tapes. It stops with the answer of $M$ when $M$ halts, and it rejects when the clock is at $0$ before.

A subtraction can change many digits. But counting down from $T(n)$ to $0$ changes the same digits as counting up from $0$ to $T(n)$, in the opposite order. So all subtractions together change fewer than $2 \, T(n)$ digits, and they cost $O(T(n))$ steps.
:::

So each set in $\mathrm{DTIME}(T)$ has a machine that halts in time $O(T(n))$ by its construction. This gives a list of all sets in $\mathrm{P}$.

::: proposition prop:tihi-clocked-list (A list of clocked machines for P) {lean="none: Mathlib has no machine with a clock"}
There are machines $N_1, N_2, \dots$ and polynomials $p_1, p_2, \dots$ such that $N_j$ runs in time $p_j$ for each $j$, and $\mathrm{P}$ is the class of the sets that some $N_j$ decides. An algorithm computes a code of $N_j$ and the polynomial $p_j$ from $j$.
:::

::: proof
For $k \geq 1$ let $T_k(n) = n^k + k$, so $T_k(n) \geq n + 1$. This function is constructible by the proof of @prop:tihi-constructible, which also gives the machine that computes it. Number the pairs $(i, k)$ of positive integers by $j = 1, 2, \dots$. If $j$ is the number of $(i, k)$, let $N_j$ be the machine $M_i^{T_k}$ of @lem:tihi-clock. The proof of the lemma is a construction, so an algorithm writes the table of $N_j$. It also gives an explicit constant $c_k$ such that $N_j$ runs in time $p_j(n) = c_k (n^k + k)$.

So each $N_j$ decides a set in $\mathrm{P}$. Conversely let a machine $M = M_i$ decide $A$ in time $c \max(n^a, n + 1)$ with integers $a, c \geq 1$. Take $k = a + 1 + 2c$. For $n \leq 1$ the time is at most $2c \leq T_k(n)$. For $n \geq 2$ we have $\max(n^a, n + 1) \leq n^{a + 1}$ and $n^{2c} \geq c$, so the time is at most $n^k \leq T_k(n)$. So the machine $N_j$ for the pair $(i, k)$ decides $A$.
:::

The list does not say which of the original machines $M_i$ are fast. It cuts off each slow one. We cannot do better.

::: pitfall pit:tihi-which-are-fast (No algorithm finds the fast machines)
No algorithm finds those of the machines $M_1, M_2, \dots$ that run in polynomial time. Let $M$ be a machine and $w$ a word. Build a machine $M'$ that on the input $x$ runs $M$ on $w$ for $|x|$ steps. If $M$ has not halted by then, $M'$ halts. Otherwise $M'$ goes on for $2^{|x|}$ more steps. So $M'$ runs in polynomial time exactly if $M$ does not halt on $w$, and an algorithm that finds the fast machines would decide the halting problem, against @thm:halt-halting. Use the list with clocks when a proof must go through all sets in $\mathrm{P}$.
:::

::: check chk:tihi-clocks
1. Why is $T(n) = n + \lfloor \log(n + 1) \rfloor + 1$ time-constructible?
2. How many digits change when a counter goes from $1024$ down to $0$?
3. Two numbers $j$ of the list in @prop:tihi-clocked-list belong to the same set $A$. Is this a problem?
:::
