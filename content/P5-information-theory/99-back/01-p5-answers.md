---
title: Answers to the test
---

## Are you ready?

These are the answers to @sec:p5-are-you-ready at the start of the book. After each answer, the brackets name the section of an earlier book that teaches the skill. If you missed a question, read that section, and then do the question again.

1. Add the rows and the columns. $X$ has the law $(0.5, 0.5)$, and $Y$ has the law $(0.35, 0.35, 0.3)$. Given $Y = 2$, the law of $X$ is $\left(\frac{0.1}{0.35}, \frac{0.25}{0.35}\right) = \left(\frac27, \frac57\right)$. The variables are not independent, since $0.3 \ne 0.5 \cdot 0.35 = 0.175$. (P1, Sections 7.2, 7.3 and 8.1.)
2. The first mean is $\frac12 \cdot 2 + \frac14 \cdot 4 + \frac14 \cdot 4 = 3$, the number of letters. The second is $\frac12 \cdot 1 + \frac14 \cdot 2 + \frac14 \cdot 2 = 1.5$. You need only the law of $X$ and the function, and not the law of the new variable. (P1, Section 4.4.)
3. $\mathbb{E} \ln X = \frac12 \ln 3 \approx 0.549$, and $\ln \mathbb{E} X = \ln 2 \approx 0.693$. By Jensen's inequality $\ln \mathbb{E} X$ is never the smaller one, since $\ln$ is concave. They are equal exactly if $X$ has one value with probability 1, because $\ln$ is strictly concave. (P1, Section 4.7.)
4. The mean is 100 and the variance is $1000 \cdot 0.1 \cdot 0.9 = 90$. Chebyshev gives $\frac{90}{900} = 0.1$, and Hoeffding gives $2 e^{-2 \cdot 900 / 1000} = 2 e^{-1.8} \approx 0.331$. For 100 in place of 30, Chebyshev gives $0.009$ and Hoeffding gives $2 e^{-20} \approx 4 \cdot 10^{-9}$. So the second bound wins only for large deviations. (P1, Sections 4.6, 5.1 and 10.3.)
5. The probability of a union is at most the sum of the probabilities, so it is at most $2^{20} \cdot 2^{-30} = 2^{-10} < 0.001$. The events can depend on each other in any way. (P1, Section 1.4.)
6. They converge to $\mathbb{E} f(X_1)$, in probability by the weak law and with probability one by the strong law. The sum of the probabilities $\mathbb{P}(A_n)$ is finite, so by the first lemma of Borel and Cantelli the probability is 0. (P1, Sections 2.5, 10.2 and 10.4.)
7. Given $N = k$ the mean number of heads is $\frac{k}{2}$. By the tower rule the mean is $\mathbb{E} \frac{N}{2} = \frac{3.5}{2} = 1.75$. (P1, Section 8.3.)
8. With the continuity correction, $\frac{115.5 - 100}{\sqrt{90}} \approx 1.63$. So the probability is about 0.948. The exact value is 0.947. (P1, Section 11.7.)
9. $X + Z$ is normal with mean 0 and variance $P + N$. Its density is $\frac{1}{\sqrt{2 \pi (P + N)}} e^{-x^2 / (2(P + N))}$. The mean of the square is the variance $P + N$, since the mean is 0. (P1, Sections 6.3 and 7.4.)
10. A stationary law $(a, 1 - a)$ has $0.1 a = 0.4 (1 - a)$, so it is $(0.8, 0.2)$. By the ergodic theorem the chain is in state 1 for the part 0.8 of the time, and then it moves to state 2 with probability 0.1. So the part is 0.08. (P1, Sections 12.6 and 12.8.)
11. $f''(t) = \frac1t > 0$, so $f$ is convex. By L'Hôpital's rule for $\frac{\ln t}{1/t}$ the limit is 0. The function $t - 1 - \ln t$ has the derivative $1 - \frac1t$, which is negative for $t < 1$ and positive for $t > 1$. So its only minimum is at $t = 1$, and the value there is 0. (N1, Sections 8.4, 8.6 and 8.7.)
12. Write $k \, 2^{-k}$ as $2^{-k} + \dots + 2^{-k}$ with $k$ terms, and let $j \le k$ count them. Stop the series at $k = K$, so that the sum is finite and any order is allowed. For a fixed $j$ the sum over $k$ from $j$ to $K$ is $2^{-(j - 1)} - 2^{-K}$. The sum of these numbers over $j \le K$ is $2 - 2 \cdot 2^{-K} - K \, 2^{-K}$, and this tends to 2. (N1, Sections 2.6 and 4.1.)
13. $\Delta$ is closed and bounded in $\mathbb{R}^3$, so it is compact, and a continuous function on a compact set reaches its largest value. For $p_i > 0$ this fails. The function $p_1$ has values as near to 1 as you like, and it never reaches 1. (N3, Sections 4.5 and 5.4.)
14. $g$ is continuous on $[0, 1]$, also at 0 by Question 11. This interval is compact, so $g$ is uniformly continuous. It is not a Lipschitz map, since $\frac{g(t) - g(0)}{t} = -\ln t$ has no upper bound near 0. (N3, Section 5.5.)
15. There are 18. One is empty, 6 have one vertex, 9 have two vertices and 2 have three. There are 2 perfect matchings, each with every second edge. The graph is bipartite, because the vertices go round the cycle in two colors in turn. (D1, Sections 9.4, 12.1 and 13.1.)
