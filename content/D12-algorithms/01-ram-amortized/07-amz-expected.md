---
title: Expected cost
---

The amortized bounds of this chapter hold for every sequence of operations. An expected cost is a bound of a different type. It is a mean, and it is only as good as the probability law behind it. There are two sources of such a law.

1. The input is random. The average-case cost of @def:amz-average-case takes the mean over a law on the inputs, and the bound is true only when the inputs follow that law.
2. The algorithm makes random choices. Then the cost of each fixed input is a random variable, and we bound its mean for every input. No law on the inputs is needed.

The second kind is stronger, since a bad input cannot exist. The two kinds give the same numbers when the algorithm first puts its input in a random order. The example of this section shows this.

## Records

A record of a sequence $a_1, \dots, a_n$ of distinct numbers is an entry $a_k$ that is larger than $a_1, \dots, a_{k-1}$. The entry $a_1$ is always a record. The sequence 3 1 4 5 2 has the records 3, 4 and 5. The count rests on one fact. The entry $a_k$ is a record exactly when it is the largest of the first $k$ entries.

::: theorem thm:amz-records (Records of a random permutation) {lean="none: the proof needs the probability that the k-th entry of a random permutation is a record, which this library has not stated yet"}
Let $a_1, \dots, a_n$ be a uniform random order of $n$ distinct numbers. The expected number of records is the harmonic number $H_n = 1 + \frac{1}{2} + \dots + \frac{1}{n}$, and so it lies between $\ln(n+1)$ and $1 + \ln n$.
:::

::: proof
Let $X_k$ be the indicator variable (@def:indicator-variable) of the event that $a_k$ is a record. In a uniform random order, each of the first $k$ entries is equally likely to be the largest of them, so $\Pr[X_k = 1] = 1/k$ and $\mathbb{E}[X_k] = 1/k$. The number of records is $X_1 + \dots + X_n$, and @thm:linearity-expectation-finite gives the mean $1 + 1/2 + \dots + 1/n = H_n$. The bounds are @prop:harmonic-log.
:::

The events $X_k = 1$ are in fact independent, but the proof does not need this. Linearity of expectation holds for any random variables. @fig:amz-records compares the theorem with a simulation.

::: figure fig:amz-records {fig=d12-amz-records width=0.75}
The mean number of records in the first $n$ entries of 10,000 random permutations of 50 numbers (dots), and $H_n$ (curve). Each mean is within 0.05 of $H_n$, and $H_{50} \approx 4.50$.
:::

Knuth counts in the same way how often the search for a maximum changes its current best entry. On a random input this happens $H_n - 1$ times on average [@knuth1968, Section 1.2.10].

## The hiring problem

A firm needs a new clerk. An agency sends $n$ candidates, one each day, in an order that it chooses. The firm interviews each candidate at the cost $c_i$. If the candidate is better than the clerk of the moment, the firm fires that clerk and hires the candidate at the cost $c_h$, which is much larger than $c_i$. The hires are the records of the order of the candidates, and the total cost is $n c_i + c_h R$, where $R$ is the number of records [@cormen2022, Section 5.1].

In the worst case the candidates arrive from the worst to the best, and $R = n$. If the agency sends them in a random order, then $\mathbb{E}[R] = H_n$ by @thm:amz-records. This is an average-case bound, and it fails if the agency is not random.

The firm can make the bound safe. It asks for the list of all $n$ candidates first, puts the list in a uniform random order, and then interviews them in that order. Now the order is random whatever list the agency sends, and the expected cost is $n c_i + c_h H_n$ for every input. This is $n c_i + O(c_h \log n)$, against $n c_i + c_h n$ in the worst case. The random choice moves the probability from the input to the algorithm.

::: pitfall pit:amz-expected-not-always (A mean is not a bound on each run)
An expected cost of $O(\log n)$ hires does not say that each run makes $O(\log n)$ hires. With the probability $1/n!$ the random order is the worst one, and that run makes $n$ hires. Only the mean is small.
:::

::: check chk:amz-expected
1. List the records of 2 7 1 8 2 8 1 8 with ties counted as no record. What is the count?
2. For $n = 4$, compute $H_4$ and list the orders of 1, 2, 3, 4 with exactly 4 records and with exactly 1 record.
3. Which of the two expected costs of the hiring problem holds if the agency sends the candidates from the worst to the best?
:::
