---
title: Random variables and expectation
---

Many questions about an experiment ask for a number: the sum of two dice, the number of heads in ten tosses, the number of comparisons of a sorting program. A random variable is such a number, and its expectation is its average value, weighted by the probabilities.

## Random variables

::: definition def:random-variable-finite (Random variable)
A **random variable** on a finite probability space $\Omega$ is a function $X \colon \Omega \to \mathbb{R}$.
:::

::: lean def:random-variable-finite
:::

A random variable has no randomness of its own; the randomness is in the choice of the outcome. For a value $x$, we write $\{X = x\}$ for the event $\{\omega \in \Omega : X(\omega) = x\}$, and $\mathbb{P}(X = x)$ for its probability. The list of the values of $X$ with these probabilities is the distribution of $X$. The sum $S$ of two dice is a random variable on the 36 outcomes, with $\mathbb{P}(S = 7) = 6/36$ and $\mathbb{P}(S = 12) = 1/36$.

::: definition def:indicator-variable (Indicator variable)
The **indicator variable** of an event $A$ is the random variable $\chi_A$ with $\chi_A(\omega) = 1$ for $\omega \in A$ and $\chi_A(\omega) = 0$ for $\omega \notin A$.
:::

::: lean def:indicator-variable
:::

This is the indicator function of Chapter 1, for the subset $A$ of $\Omega$. Indicators turn counts into sums. If $X$ counts how many of the events $A_1, \dots, A_n$ happen, then $X = \chi_{A_1} + \dots + \chi_{A_n}$, since at each outcome the right side adds 1 for each event that contains it, as @fig:indicator-sum shows.

::: figure fig:indicator-sum {fig=d1-indicator-sum width=0.9}
One outcome of ten tosses of a coin, and the indicators $\chi_{A_i}$ of the events $A_i$ "toss $i$ shows heads". The number of heads, 6 here, is the sum of the ten indicators. The same identity holds at every outcome, so it holds for the random variables.
:::

## Expectation

::: definition def:expectation-finite (Expectation)
The **expectation**, or mean, of a random variable $X$ on a finite probability space is
$$ \mathbb{E}[X] = \sum_{\omega \in \Omega} p(\omega) \, X(\omega) . $$
:::

::: lean def:expectation-finite
:::

The sum has a term for each outcome. If we group the outcomes by the value of $X$, we get a sum over the values.

::: proposition prop:dp-expectation-values (Expectation by values)
$$ \mathbb{E}[X] = \sum_{x} x \, \mathbb{P}(X = x) , $$ {#eq:dp-mean-values}
where $x$ runs through the values of $X$.
:::

::: proof
The events $\{X = x\}$ for the different values $x$ are pairwise disjoint, and their union is $\Omega$. So the sum over $\Omega$ splits into sums over these events. On $\{X = x\}$ the term $p(\omega) X(\omega)$ is $p(\omega) \, x$, and the sum of $p(\omega)$ over the event is $\mathbb{P}(X = x)$.
:::

::: lean prop:dp-expectation-values
:::

For one fair die, @eq:dp-mean-values gives $\mathbb{E}[X] = (1 + 2 + \dots + 6)/6 = 7/2$. The expectation need not be a value of $X$; it is the center of mass of the distribution, with the weight $\mathbb{P}(X = x)$ at the point $x$. For an indicator, $\mathbb{E}[\chi_A] = 1 \cdot \mathbb{P}(A) + 0 \cdot \mathbb{P}(A^c) = \mathbb{P}(A)$.

## Linearity

The most useful fact about expectation needs no condition on the random variables at all.

::: theorem thm:linearity-expectation-finite (Linearity of expectation)
For random variables $X$ and $Y$ on the same finite space and real numbers $a$ and $b$,
$$ \mathbb{E}[aX + bY] = a \, \mathbb{E}[X] + b \, \mathbb{E}[Y] . $$
In particular $\mathbb{E}[X_1 + \dots + X_n] = \mathbb{E}[X_1] + \dots + \mathbb{E}[X_n]$.
:::

::: proof
By @def:expectation-finite, $\mathbb{E}[aX + bY] = \sum_\omega p(\omega) \bigl(a X(\omega) + b Y(\omega)\bigr)$. Split the sum into two sums and take $a$ and $b$ out. The second claim follows by induction on $n$.
:::

::: lean thm:linearity-expectation-finite
:::

The proof is two lines, but the theorem is strong because $X$ and $Y$ may depend on each other in any way. Together with indicators it computes expectations without the distribution: if $X$ counts the events $A_1, \dots, A_n$ that happen, then
$$ \mathbb{E}[X] = \mathbb{P}(A_1) + \dots + \mathbb{P}(A_n) . $$ {#eq:dp-count-mean}

::: example ex:dp-empty-boxes (Empty boxes)
Throw $n$ balls into $n$ boxes, each ball into a uniformly random box, independently. How many boxes stay empty on average? Box $i$ is empty when all $n$ balls miss it, with the probability $(1 - 1/n)^n$. By @eq:dp-count-mean the expected number of empty boxes is $n (1 - 1/n)^n$. For $n = 100$ this is about $36.6$, close to $n/e$. The distribution of the number of empty boxes is complicated, but we never needed it.
:::

The sum of two dice has the mean $7/2 + 7/2 = 7$, and $n$ trials with the success probability $q$ give $nq$ successes on average, as the sum of $n$ indicators with the mean $q$ each.

## Independent random variables

::: definition def:dp-independent-variables (Independent random variables)
Random variables $X$ and $Y$ on the same space are independent when $\mathbb{P}(X = x, Y = y) = \mathbb{P}(X = x) \, \mathbb{P}(Y = y)$ for all values $x$ of $X$ and $y$ of $Y$.
:::

::: lean def:dp-independent-variables
:::

Here $\mathbb{P}(X = x, Y = y)$ is the probability of the event $\{X = x\} \cap \{Y = y\}$. The two dice are independent random variables by @prop:dp-product-independent. Linearity holds for all random variables; the product rule below needs independence.

::: proposition prop:dp-product-mean (The mean of a product)
If $X$ and $Y$ are independent, then $\mathbb{E}[XY] = \mathbb{E}[X] \, \mathbb{E}[Y]$.
:::

::: proof
Group the outcomes by the pair of values $(X, Y)$, as in the proof of @prop:dp-expectation-values: $\mathbb{E}[XY] = \sum_{x, y} x y \, \mathbb{P}(X = x, Y = y)$. By independence the double sum is $\sum_x x \, \mathbb{P}(X = x) \cdot \sum_y y \, \mathbb{P}(Y = y)$.
:::

::: lean prop:dp-product-mean
:::

For $X = Y = \chi_A$ with $0 < \mathbb{P}(A) < 1$ the rule fails: $\mathbb{E}[\chi_A \chi_A] = \mathbb{P}(A)$, but $\mathbb{E}[\chi_A]^2 = \mathbb{P}(A)^2$.

## Estimates by simulation

A computer can run an experiment many times with a generator of random numbers. The fraction of the runs in which an event happens estimates its probability, and the mean of the values of a random variable estimates its expectation.

::: algorithm alg:simulate-finite (Estimate a probability by simulation)
Input: an experiment that reports whether an event $A$ happens, and a number $T$ of runs.

1. $h \gets 0$
2. for $t$ from 1 to $T$:
3. $\quad$ run the experiment once, with fresh random numbers
4. $\quad$ if $A$ happens, $h \gets h + 1$
5. return $h / T$
:::

::: lean alg:simulate-finite
:::

The return value is the mean of the $T$ indicators of $A$ in the runs, so its expectation is $\mathbb{P}(A)$ by linearity. Section 5 shows that its error is of the order $1/\sqrt{T}$. The Go version takes the experiment as a function and a seeded generator, so that a run with the same seed gives the same estimate.

```go file=examples/D1/simulate/simulate.go region=estimate
hits := 0
for t := 0; t < trials; t++ {
    if event(r) { // one run of the experiment
        hits++
    }
}
return float64(hits) / float64(trials)
```

::: check chk:dp-expectation
1. A random variable takes the values $0, 1, 2$ with the probabilities $1/4, 1/2, 1/4$. Find its expectation.
2. Ten people each throw a fair die. What is the expected number of people who throw a 6?
3. Let $X$ be the result of a fair die. Compute $\mathbb{E}[X^2]$ and compare it with $\mathbb{E}[X]^2$.
:::
