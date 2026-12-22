---
title: Worst case, average case and the tools of analysis
---

Search for $x$ in a list of 10 different numbers by comparing it with each number in turn. If $x$ is the first number, one comparison finds it. If it is the last one, or not in the list, ten comparisons are needed. If $x$ is in the list at a random place, each place has the probability $1/10$, and the mean number of comparisons is $(1 + 2 + \dots + 10)/10 = 5.5$. One algorithm has several costs, and this section names them. Then it gives the tools that compute them: sums bounded by integrals, the size of $n!$, and recurrences solved by a guess.

## Worst case and average case

::: definition def:amz-worst-case (Worst-case cost)
Let $c(I)$ be the number of steps of an algorithm on the input $I$. Its **worst-case cost** is the function
$$ T(n) = \max \{\, c(I) : I \text{ an input of size } n \,\} . $$
:::

::: lean def:amz-worst-case
:::

This is the running time of D1. It is a guarantee: no input of size $n$ costs more than $T(n)$. When this book says "the cost" without a word more, it means the worst-case cost.

::: definition def:amz-average-case (Average-case cost)
Fix for each $n$ a probability distribution on the inputs of size $n$, and let $I_n$ be a random input with that distribution. The **average-case cost** of the algorithm is the expectation
$$ A(n) = \mathbb{E}[c(I_n)] = \sum_{I} \Pr[I_n = I] \, c(I) . $$
:::

::: lean def:amz-average-case
:::

The average-case cost is at most the worst-case cost, since a mean is at most the largest value. It depends on the distribution, and the distribution must fit the use of the algorithm.

::: example ex:amz-search-average (Linear search on average)
Let $x$ be one of the $n$ numbers of the list, at a place $K$ that is uniform on $\{1, \dots, n\}$. Linear search makes $K$ comparisons, so its average-case cost is $\mathbb{E}[K] = (1 + 2 + \dots + n)/n = (n+1)/2$. Its worst-case cost is $n$. Both are $\Theta(n)$. If $x$ is at the place 1 with the probability $1/2$ and uniform on the other places otherwise, the mean is $1/2 + (n+2)/4$, smaller but still $\Theta(n)$.
:::

## Little o and little omega

D1 said that $g$ grows faster than $f$ when $f(n)/g(n) \to 0$. We write $f(n) = o(g(n))$ for this, and $f(n) = \omega(g(n))$ when $g(n) = o(f(n))$. So $n = o(n \log n)$, $\log n = o(\sqrt{n})$ and $n^2 = \omega(n \log n)$, by @prop:growth-hierarchy. If $f(n) = o(g(n))$, then $f(n) = O(g(n))$, but $f(n)$ is not $\Omega(g(n))$. Little o compares growths, and big O bounds them up to a constant.

## Sums and integrals

Costs are often sums, such as $\sum_{k=1}^{n} \log_2 k$ for a loop whose $k$-th pass costs $\log_2 k$. An integral bounds such a sum from both sides.

::: proposition prop:amz-sum-integral (Sums bounded by integrals)
Let $a < b$ be integers and let $f$ be nondecreasing on $[a, b]$. Then
$$ \sum_{k=a}^{b-1} f(k) \le \int_a^b f(x)\,dx \le \sum_{k=a+1}^{b} f(k) . $$
If $f$ is nonincreasing on $[a, b]$, the two inequalities are reversed.
:::

::: proof
For $k \le x \le k + 1$ we have $f(k) \le f(x) \le f(k+1)$. Integrate over $[k, k+1]$: $f(k) \le \int_k^{k+1} f(x)\,dx \le f(k+1)$. Add these inequalities for $k = a, \dots, b - 1$. For a nonincreasing $f$, all the inequalities turn around.
:::

::: lean prop:amz-sum-integral
:::

With $f(x) = 1/x$ on $[1, n+1]$ and on $[1, n]$ this gives $\ln(n+1) \le H_n \le 1 + \ln n$ for the harmonic number $H_n = 1 + 1/2 + \dots + 1/n$, as in @prop:harmonic-log. @fig:amz-sum-integral shows the case $f(x) = \log_2 x$. Since $\ln x$ has the antiderivative $x \ln x - x$, the function $\log_2 x$ has the antiderivative $x \log_2 x - x \log_2 e$.

::: figure fig:amz-sum-integral {fig=d12-amz-sum-integral width=0.8}
The sum $\log_2 2 + \dots + \log_2 8 = \log_2 8!$ as the area of seven rectangles. The rectangle over $[k, k+1]$ has the height $\log_2 k$, so it lies under $\log_2 x$ and over $\log_2(x - 1)$. The area 15.30 lies between 13.90, the integral of $\log_2 x$ from 1 to 8, and 16.99, its integral from 1 to 9.
:::

## The size of n!

The number $n!$ is the number of orders of $n$ items, and Chapter 2 shows that sorting by comparisons needs $\log_2 n!$ comparisons. A first estimate is simple. Each of the $n$ factors of $n!$ is at most $n$, so $n! \le n^n$. The factors $k$ with $k \geq n/2$ are at least $n/2$, and there are at least $n/2$ of them, so $n! \geq (n/2)^{n/2}$. Take logarithms: $\frac{n}{2} \log_2 \frac{n}{2} \le \log_2 n! \le n \log_2 n$, and so $\log_2 n! = \Theta(n \log n)$. The integrals give the second term too.

::: proposition prop:amz-log-factorial (The logarithm of n!)
For $n \geq 2$,
$$ n \log_2 n - (n - 1) \log_2 e \;\le\; \log_2 n! \;\le\; n \log_2 n - n \log_2 e + \log_2 n + 2 \log_2 e . $$
So $\log_2 n! = n \log_2 n - n \log_2 e + O(\log n)$.
:::

::: proof
We have $\log_2 n! = \sum_{k=2}^{n} \log_2 k$, and $\log_2 x$ is increasing. @prop:amz-sum-integral on $[1, n]$ gives the lower bound
$$ \log_2 n! \geq \int_1^n \log_2 x\,dx = n \log_2 n - n \log_2 e + \log_2 e . $$
On $[1, n+1]$ it gives $\log_2 n! \le (n+1) \log_2 (n+1) - n \log_2 e$. Now $\log_2(n+1) = \log_2 n + \log_2(1 + 1/n) \le \log_2 n + (\log_2 e)/n$, since $\ln(1 + y) \le y$. So $(n+1) \log_2(n+1) \le n \log_2 n + \log_2 n + 2 \log_2 e$, where we used $(n+1)/n \le 2$. This gives the upper bound.
:::

::: lean prop:amz-log-factorial
:::

For $n = 8$ the bounds are $13.90 \le 15.30 \le 18.34$, and the integral on $[1, 9]$ by itself gives 16.99.

## Recurrences: guess and prove

D1 solved the recurrences of divide and conquer with the master theorem (@thm:master-theorem). When the sizes are not powers of 2, or the recurrence has another form, a simple method still works: guess the answer, then prove it by strong induction.

::: example ex:amz-guess (Merge sort with any n)
Merge sort makes at most $T(n)$ comparisons, where $T(1) = 0$ and $T(n) = T(\lceil n/2 \rceil) + T(\lfloor n/2 \rfloor) + n - 1$ for $n \geq 2$. Small values suggest the guess $T(n) \le n \lceil \log_2 n \rceil$. It holds for $n = 1$. Let $n \geq 2$ and $k = \lceil \log_2 n \rceil$, so $n \le 2^k$ and $\lceil n/2 \rceil \le 2^{k-1}$. So $\lceil \log_2 m \rceil \le k - 1$ for both halves $m = \lceil n/2 \rceil$ and $m = \lfloor n/2 \rfloor$, and the induction hypothesis gives
$$ T(n) \le \lceil n/2 \rceil (k - 1) + \lfloor n/2 \rfloor (k - 1) + n - 1 = nk - 1 < nk . $$
:::

::: pitfall pit:amz-guess-constant (The constant must not grow)
Here is a false proof that $T(n) = 2T(\lfloor n/2 \rfloor) + n$ gives $T(n) = O(n)$. "Assume $T(m) \le cm$ for $m < n$. Then $T(n) \le 2c \lfloor n/2 \rfloor + n \le (c + 1) n = O(n)$." The error: the claim was $T(n) \le cn$ with the same $c$, and $(c+1)n$ is not at most $cn$. In fact $T(n) = \Theta(n \log n)$. An induction proves one exact inequality, not a statement with $O$.
:::

::: check chk:amz-analysis
1. A list holds $x$ with the probability $1/2$, at a uniform place, and does not hold it otherwise. What is the average-case cost of linear search?
2. Use @prop:amz-sum-integral to bound $\sum_{k=1}^{n} \sqrt{k}$ from both sides.
3. Is $2^n = o(3^n)$? Is $\log_2 n! = o(n \log n)$?
:::
