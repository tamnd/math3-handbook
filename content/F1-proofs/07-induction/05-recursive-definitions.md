---
title: Recursive definitions
---

A puzzle has a stack of discs on one peg, and you must move the stack to another peg, one disc at a time. Let $a_n$ be the number of moves for a stack of $n$ discs. Suppose the rules give $a_0 = 0$ and $a_{n+1} = 2a_n + 1$: to move $n + 1$ discs you move the top $n$ away, move the largest disc, and move the $n$ discs back on top of it. These two lines fix each value of the sequence, one after the other:
$$ a_0 = 0, \quad a_1 = 1, \quad a_2 = 3, \quad a_3 = 7, \quad a_4 = 15, \quad a_5 = 31 . $$
The values are one less than the powers of 2, and induction proves it. Base case: $a_0 = 0 = 2^0 - 1$. Inductive step: if $a_k = 2^k - 1$, then $a_{k+1} = 2(2^k - 1) + 1 = 2^{k+1} - 1$. So $a_n = 2^n - 1$ for each $n$.

Here the sequence came first as a rule that gives each value from the value before it, and the formula came second, with a proof by induction. This section studies such rules. They define most of the sequences of this book, and induction is the tool that proves facts about them.

## Definitions by recursion

A **recursive definition** of a sequence $(a_n)_{n \in \mathbb{N}}$ (@def:sequence) gives two things:

1. the start value $a_0$, and
2. a rule that gives $a_{k+1}$ from $k$ and $a_k$, for each $k \in \mathbb{N}$.

Some recursive definitions use more than one earlier value, as the Fibonacci numbers below do. Then they give as many start values as the rule reaches back.

Does such a rule define a sequence? Two questions hide here. Is there a sequence that obeys the rule, and is there only one? The second question has a short answer.

::: proposition prop:recursion-unique (Recursive definitions have one solution)
Let $(a_n)$ and $(b_n)$ be two sequences with $a_0 = b_0$. Let $g$ be a function, and assume that $a_{k+1} = g(k, a_k)$ and $b_{k+1} = g(k, b_k)$ for each $k \in \mathbb{N}$. Then $a_n = b_n$ for each $n \in \mathbb{N}$.
:::

::: proof
By induction on $n$. The base case $a_0 = b_0$ is an assumption. If $a_k = b_k$, then $a_{k+1} = g(k, a_k) = g(k, b_k) = b_{k+1}$.
:::

::: lean prop:recursion-unique
:::

The first question, existence, seems to need no proof: compute $a_0$, then $a_1$, then $a_2$, and go on. But "go on" is the part that needs care, since a function on $\mathbb{N}$ is a set of pairs (@def:function), and we must show that one set holds all the pairs at once. Chapter 11 builds this set from the axioms of set theory. Until then we use recursive definitions freely, and we know that each one gives at most one sequence.

## Sums, products and powers

The dots in "$1 + 2 + \dots + n$" ask the reader to guess the pattern. A recursive definition removes the guess.

::: definition def:sum-notation
Let $a_1, a_2, a_3, \dots$ be numbers. The **sum notation** $\sum_{i=1}^{n} a_i$ is defined by recursion on $n$:
$$ \sum_{i=1}^{0} a_i = 0, \qquad \sum_{i=1}^{k+1} a_i = \left( \sum_{i=1}^{k} a_i \right) + a_{k+1} . $$
We read it as "the sum of $a_i$ for $i$ from 1 to $n$".
:::

So $\sum_{i=1}^{3} a_i = ((0 + a_1) + a_2) + a_3$, which is $a_1 + a_2 + a_3$. The sum with no terms is 0, the empty sum. With the empty sum, the identity $\sum_{i=1}^{n} i = n(n + 1)/2$ holds for $n = 0$ too. The letter $i$ is a bound variable, like the variable of a quantifier: $\sum_{i=1}^{n} i^2$ and $\sum_{j=1}^{n} j^2$ are the same number. The same definition works with other limits, such as $\sum_{i=0}^{n}$ or $\sum_{i=m}^{n}$. In this notation, @prop:finite-geometric-sum reads $\sum_{i=0}^{n} r^i = (r^{n+1} - 1)/(r - 1)$.

::: definition def:product-notation
The **product notation** $\prod_{i=1}^{n} a_i$ is defined by
$$ \prod_{i=1}^{0} a_i = 1, \qquad \prod_{i=1}^{k+1} a_i = \left( \prod_{i=1}^{k} a_i \right) \cdot a_{k+1} . $$
:::

The empty product is 1, not 0, for the same reason that the empty sum is 0: multiplying by 1 changes nothing, as adding 0 changes nothing. Powers fit the same pattern: $x^0 = 1$ and $x^{k+1} = x^k \cdot x$. The rules $x^{m+n} = x^m x^n$ and $(x^m)^n = x^{mn}$ follow by induction on $n$ (@exr:ind-power-laws).

::: definition def:factorial
The **factorial** of $n \in \mathbb{N}$ is defined by $0! = 1$ and $(k + 1)! = (k + 1) \cdot k!$. So $n! = \prod_{i=1}^{n} i$.
:::

The first values are $1, 1, 2, 6, 24, 120, 720$. They grow fast: $10! = 3628800$, and $20!$ is about $2.4 \cdot 10^{18}$. A computer word of 64 bits holds $20!$ but not $21!$. In Go the definition becomes a loop that keeps the value $k!$ and multiplies it by the next $k$:

```go file=examples/F1/recursion/recursion.go region=factorial
f := uint64(1) // 0! = 1
for k := 1; k <= n; k++ {
    f *= uint64(k) // k! = k * (k-1)!
}
return f
```

## The Fibonacci numbers

In 1202 Leonardo of Pisa, later called Fibonacci, put a puzzle about rabbits in his book of arithmetic. Each pair of rabbits gives a new pair each month from its second month on. How many pairs are there after $n$ months? The answer is the next sequence.

::: definition def:fibonacci
The **Fibonacci numbers** $F_n$ are defined by
$$ F_0 = 0, \qquad F_1 = 1, \qquad F_{k+2} = F_{k+1} + F_k \text{ for each } k \in \mathbb{N} . $$
:::

The rule reaches back two places, so the definition gives two start values. The first values are

| $n$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $F_n$ | 0 | 1 | 1 | 2 | 3 | 5 | 8 | 13 | 21 | 34 | 55 |

A rule that uses two earlier values defines at most one sequence too: if two sequences obey it and agree at 0 and 1, strong induction shows that they agree everywhere. Facts about the Fibonacci numbers come by induction, and often by strong induction, since the rule uses two earlier values. Here is a fact with a picture, @fig:fibonacci-squares.

::: proposition prop:fibonacci-squares (A sum of squares of Fibonacci numbers)
For each $n \in \mathbb{N}$,
$$ F_1^2 + F_2^2 + \dots + F_n^2 = F_n F_{n+1} . $$
:::

::: proof
By induction on $n$. For $n = 0$ the left side is the empty sum 0 and the right side is $F_0 F_1 = 0$. Assume the claim for $k$. Then
$$ \sum_{i=1}^{k+1} F_i^2 = F_k F_{k+1} + F_{k+1}^2 = F_{k+1} (F_k + F_{k+1}) = F_{k+1} F_{k+2} , $$
which is the claim for $k + 1$.
:::

::: figure fig:fibonacci-squares {fig=f1-fibonacci-squares width=0.56}
Squares with sides $1, 1, 2, 3, 5, 8$ fill a rectangle of 8 by 13, so $1 + 1 + 4 + 9 + 25 + 64 = 8 \cdot 13 = 104$. Each new square sits on the long side of the rectangle before it.
:::

The figure shows the inductive step. A rectangle of $F_k$ by $F_{k+1}$, with a square of side $F_{k+1}$ on its long side, makes a rectangle of $F_{k+1}$ by $F_k + F_{k+1} = F_{k+2}$.

The table suggests that the Fibonacci numbers grow, but more slowly than the powers of 2. The proof of the next bound uses strong induction with two base cases.

::: proposition prop:fibonacci-bound (A bound on the Fibonacci numbers)
For each $n \in \mathbb{N}$, $F_n < 2^n$.
:::

::: proof
By strong induction. Base cases: $F_0 = 0 < 1 = 2^0$ and $F_1 = 1 < 2 = 2^1$. Inductive step: let $k \geq 1$ and assume $F_j < 2^j$ for each $j \leq k$. Then
$$ F_{k+1} = F_k + F_{k-1} < 2^k + 2^{k-1} < 2^k + 2^k = 2^{k+1} . $$
The step uses $k - 1$, which is in the range because $k \geq 1$. So it covers each $n \geq 2$, and the base cases cover 0 and 1.
:::

## Computing by recursion

A recursive definition is also a program. Written as it stands, the definition of $F_n$ becomes a function that calls itself twice:

```go file=examples/F1/recursion/recursion.go region=fib-rec
*calls++
if n < 2 {
    return uint64(n) // F_0 = 0, F_1 = 1
}
return FibRec(n-1, calls) + FibRec(n-2, calls)
```

The function is correct, by @prop:recursion-unique: it obeys the rule and the start values, so it returns $F_n$. But it is slow. The call for $F_5$ calls $F_4$ and $F_3$, the call for $F_4$ calls $F_3$ again, and so on. The counter `calls` counts the calls. Let $c_n$ be the count for $F_n$. Then $c_0 = c_1 = 1$ and $c_{k+2} = 1 + c_{k+1} + c_k$.

::: proposition prop:ind-fib-calls (The cost of the recursion)
For each $n \in \mathbb{N}$, the recursive function makes $c_n = 2F_{n+1} - 1$ calls.
:::

::: proof
By strong induction. For $n = 0$ and $n = 1$: $2F_1 - 1 = 1$ and $2F_2 - 1 = 1$. For $k + 2$ with $k \in \mathbb{N}$, assume the claim for $k$ and $k + 1$. Then
$$ c_{k+2} = 1 + (2F_{k+2} - 1) + (2F_{k+1} - 1) = 2(F_{k+2} + F_{k+1}) - 1 = 2F_{k+3} - 1 . $$
:::

So the function makes more calls than the size of the answer: for $F_{30} = 832040$ it makes $2F_{31} - 1 = 2692537$ calls. A better method keeps the last two values and moves along the sequence.

::: algorithm alg:fib-iter (Fibonacci numbers by iteration)
1. given $n \in \mathbb{N}$
2. set $(a, b) = (0, 1)$
3. repeat $n$ times
4. | set $(a, b) = (b, a + b)$
5. return $a$
:::

After $k$ rounds of the loop, $(a, b) = (F_k, F_{k+1})$. This is a claim about each $k$, and induction on $k$ proves it: it holds for $k = 0$, and one round turns $(F_k, F_{k+1})$ into $(F_{k+1}, F_k + F_{k+1}) = (F_{k+1}, F_{k+2})$. A statement that stays true at each round of a loop is a loop invariant, and induction is how you prove one. In Go:

```go file=examples/F1/recursion/recursion.go region=fib-iter
a, b := uint64(0), uint64(1) // (F_0, F_1)
for k := 0; k < n; k++ {
    a, b = b, a+b // (F_k, F_{k+1}) becomes (F_{k+1}, F_{k+2})
}
return a
```

The loop does $n$ additions. With 64-bit words it computes $F_n$ up to $F_{93} = 12200160415121876738$; $F_{94}$ does not fit.

::: pitfall pit:ind-bad-recursion
A rule defines a sequence by recursion only if it gives each value from earlier values, and if it has enough start values. The rule $a_{k+2} = a_{k+1} + a_k$ with the single start value $a_0 = 0$ does not fix a sequence: the zero sequence obeys it, and so do $(F_n)$ and $(2F_n)$. The rule $a_n = a_{2n} - n$ gives $a_n$ from a later value. It says $a_2 = a_1 + 1$ and $a_4 = a_2 + 2$, but nothing fixes $a_1$, $a_3$ or $a_5$, so many sequences obey it. Before you use a recursive definition, write it so that each value comes from earlier ones, and count the start values that the rule needs.
:::

::: check chk:ind-recursion
1. Compute $\sum_{i=1}^{4} i^3$ and $\prod_{i=1}^{4} (2i - 1)$.
2. What is $\sum_{i=5}^{4} i$, by the convention of the empty sum?
3. Compute $F_{11}$ and $F_{12}$, and check @prop:fibonacci-squares for $n = 6$.
4. How many calls does the recursive function make for $F_{10}$?
:::
