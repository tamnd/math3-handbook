---
title: "Correctness: invariants and variants"
---

Sort a row of twelve flags by colour: first the red ones, then the white ones, then the blue ones. You may look at one flag at a time and swap two flags, and you want to pass along the row once. Try it on the row R B W W R B W R B W R W before you read on. Which facts about the row stay true while you work? And why must you finish?

These two questions are the two halves of a proof of a loop. An invariant answers the first one and gives the correct answer. A variant answers the second one and proves that the loop stops.

## Invariants

A loop invariant (@def:loop-invariant) is a statement that holds before the first pass and that each pass keeps true. A proof with an invariant has three parts:

1. initialization: the invariant holds before the first pass;
2. maintenance: if the invariant and the condition of the loop hold before a pass, then the invariant holds after it;
3. termination: when the loop stops, the invariant and the negation of the condition give the result.

By induction on the number of passes, the invariant holds after every pass. But the third part says nothing about whether the loop stops. A loop `while true: do nothing` keeps every invariant and gives no result.

## Variants

::: definition def:amz-variant (Loop variant)
A **loop variant** of a loop is a function $V$ of the variables of the algorithm with values in $\mathbb{N}$ such that each pass through the loop makes the value of $V$ smaller.
:::

::: lean def:amz-variant
:::

If $V$ has the value $V_0$ before the first pass, then it is at most $V_0 - k$ after $k$ passes. Since $V \geq 0$, the loop makes at most $V_0$ passes. A natural number cannot decrease forever, and this is the whole argument. A variant often gives a bound on the cost too. If $V$ falls by at least half at each pass, the loop makes at most $\lfloor \log_2 V_0 \rfloor + 1$ passes while $V \geq 1$.

Euclid's algorithm (@alg:euclid) replaces $(a, b)$ with $(b, a \bmod b)$ while $b \neq 0$. Its invariant is $\gcd(a, b) = \gcd(a_0, b_0)$ for the input $(a_0, b_0)$, and F1 proved it in @thm:euclid-algorithm. Its variant is $b$.

::: proposition prop:amz-euclid-variant (A variant for Euclid's algorithm)
Let $a, b \in \mathbb{N}$. In @alg:euclid the second number $b$ is a loop variant, so the loop stops after at most $b$ passes. If $b \geq 1$, it stops after at most $2 \lfloor \log_2 b \rfloor + 2$ passes.
:::

::: proof
A pass replaces $b$ with $a \bmod b$, and $a \bmod b < b$ when $b \geq 1$. So $b$ is a variant. Now look at two passes, from $(a, b)$ to $(b, r)$ to $(r, b \bmod r)$, with $r = a \bmod b \geq 1$. Since $b \geq r \geq 1$, @prop:div-euclid-halving gives $b \bmod r < b/2$. So after $2k$ passes the second number is less than $b/2^k$, if the loop has not stopped. Take $k = \lfloor \log_2 b \rfloor + 1$. Then $b < 2^k$, so the second number is less than 1, and it is 0. The loop has stopped after at most $2k$ passes.
:::

::: lean prop:amz-euclid-variant
:::

For $(89, 55)$ the loop makes 9 passes, and the bound is $2 \cdot 5 + 2 = 12$. @sec:amz-lean counts these passes in Lean.

Binary search (@alg:binary-search) has the invariant "if $x$ is in the list, then it is among $a_{\mathit{lo}}, \dots, a_{\mathit{hi}-1}$". Its variant is $\mathit{hi} - \mathit{lo}$, the length of the interval that is left. Each pass either returns or replaces it by at most half of it, and @prop:asy-binary-search turned this into the bound $\lfloor \log_2 n \rfloor + 1$.

::: pitfall pit:amz-no-progress (A pass that makes no progress)
Change binary search to set $\mathit{lo} = \mathit{mid}$ instead of $\mathit{mid} + 1$. The invariant still holds, but $\mathit{hi} - \mathit{lo}$ is no longer a variant. For $\mathit{lo} = 0$, $\mathit{hi} = 1$ and $a_0 < x$ we get $\mathit{mid} = 0$, and the loop sets $\mathit{lo} = 0$ again forever. Check that every branch of the loop makes the variant smaller, also at the smallest values.
:::

## The Dutch national flag

The problem of the first paragraph is the problem of the Dutch national flag. The algorithm keeps the row in four regions: red flags, white flags, flags that it has not yet looked at, and blue flags. @fig:amz-dutch-flag shows the regions and the three positions $\mathit{lo}$, $\mathit{mid}$ and $\mathit{hi}$ between them.

::: algorithm alg:amz-dutch-flag (Three-way partition)
Input: an array $a[1..n]$ of the colours red, white and blue.

1. set $\mathit{lo} = 1$, $\mathit{mid} = 1$ and $\mathit{hi} = n$
2. while $\mathit{mid} \le \mathit{hi}$:
3. $\quad$ if $a[\mathit{mid}]$ is red: swap $a[\mathit{lo}]$ and $a[\mathit{mid}]$, and add 1 to $\mathit{lo}$ and to $\mathit{mid}$
4. $\quad$ else if $a[\mathit{mid}]$ is white: add 1 to $\mathit{mid}$
5. $\quad$ else: swap $a[\mathit{mid}]$ and $a[\mathit{hi}]$, and subtract 1 from $\mathit{hi}$
:::

::: figure fig:amz-dutch-flag {fig=d12-amz-dutch-flag width=0.9}
The invariant of @alg:amz-dutch-flag on the row R B W W R B W R B W R W, after 5 of its 12 passes. The cells before $\mathit{lo}$ are red, the cells from $\mathit{lo}$ to $\mathit{mid} - 1$ are white, the cells from $\mathit{mid}$ to $\mathit{hi}$ are unknown (grey), and the cells after $\mathit{hi}$ are blue.
:::

::: example ex:amz-flag (The flag algorithm is correct)
The invariant is: $a[1..\mathit{lo}-1]$ is red, $a[\mathit{lo}..\mathit{mid}-1]$ is white, $a[\mathit{hi}+1..n]$ is blue, and the array holds the flags of the input. At the start the three regions are empty, so it holds. Suppose that it holds and $\mathit{mid} \le \mathit{hi}$. If $a[\mathit{mid}]$ is red, then $a[\mathit{lo}]$ is the first white flag, or the same flag when $\mathit{lo} = \mathit{mid}$. The swap puts the red flag at $\mathit{lo}$ and a white flag at $\mathit{mid}$, so both regions move one place to the right. If $a[\mathit{mid}]$ is white, the white region grows by one. If it is blue, the swap puts it at $\mathit{hi}$, and the blue region grows by one. Swaps do not change the set of flags.

The variant is $\mathit{hi} - \mathit{mid} + 1$, the size of the unknown region. Each pass adds 1 to $\mathit{mid}$ or subtracts 1 from $\mathit{hi}$, so the variant falls by exactly 1. The loop therefore makes exactly $n$ passes. When it stops, $\mathit{mid} = \mathit{hi} + 1$, the unknown region is empty, and the invariant says that the row is sorted.
:::

The Go function `Flag` of the package `amortized` does the same with indices from 0. Its `hi` points one place after the unknown region, so the variant is `hi - mid`:

```go file=examples/D12/amortized/flag.go region=flag
// Invariant: a[:lo] is red, a[lo:mid] is white, a[mid:hi] is unknown, a[hi:] is blue.
lo, mid, hi := 0, 0, len(a)
for mid < hi { // variant: hi - mid, the size of the unknown region
    steps++
    switch a[mid] {
    case 0:
        a[lo], a[mid] = a[mid], a[lo]
        lo++
        mid++
    case 1:
        mid++
    default:
        hi--
        a[mid], a[hi] = a[hi], a[mid]
    }
}
```

## Recursive algorithms

A recursive algorithm calls itself on smaller inputs. Its proof is by strong induction (@thm:strong-induction) on the size of the input. Assume that the calls on smaller inputs are correct, and prove that the call on the input of size $n$ is correct. The size plays the role of the variant. It must fall at each call, so that the chain of calls ends at a case that the algorithm answers directly.

::: example ex:amz-power (Powers by halving)
To compute $x^n$, return 1 if $n = 0$. Otherwise compute $y = x^{\lfloor n/2 \rfloor}$ by a recursive call, and return $y^2$ if $n$ is even and $y^2 x$ if $n$ is odd. Correctness: the case $n = 0$ is right. For $n \geq 1$, $\lfloor n/2 \rfloor < n$, so the call returns $x^{\lfloor n/2 \rfloor}$ by the strong induction hypothesis. Then $y^2 = x^{2 \lfloor n/2 \rfloor}$, which is $x^n$ for even $n$ and $x^{n-1}$ for odd $n$. Cost: the exponents of the calls are $n$, $\lfloor n/2 \rfloor$, $\lfloor n/4 \rfloor$ and so on, so there are $\lfloor \log_2 n \rfloor + 2$ calls for $n \geq 1$, with $O(1)$ multiplications each.
:::

::: check chk:amz-invariants
1. Run @alg:amz-dutch-flag on R B W W R B W R B W R W to the end. How many swaps does it make?
2. A loop starts with $i = 0$ and $j = n$ and, while $i < j$, adds 2 to $i$ or subtracts 1 from $j$. Give a variant.
3. Why is $\lfloor n/2 \rfloor < n$ needed in @ex:amz-power, and for which $n$ does it fail?
:::
