---
title: Coins or bells
---

Chapter 8 ended with a question: what does a function look like when all its influences are small at once? This chapter gives one answer. Such a function, if its degree is low, behaves in the same way on random signs and on Gaussian variables. Here is an experiment that shows what the answer means, and a second experiment that shows why the condition on the influences is necessary.

Let $n = 200$, and put
$$ f(x) = \frac{1}{\sqrt{n}} \big( x_1 x_2 + x_2 x_3 + \dots + x_{n-1} x_n + x_n x_1 \big) . $$
This is a polynomial of degree $2$ with $n$ terms, one for each edge of a cycle on $n$ points. First put uniform random signs $x_i \in \{-1, 1\}$ into $f$. Then put independent standard Gaussian variables $g_1, \dots, g_n$ into the same polynomial. In both cases the $n$ products in the sum are pairwise uncorrelated with mean $0$ and variance $1$, so $f$ has mean $0$ and variance $1$.

With signs, the products $y_i = x_i x_{i+1}$ (with $x_{n+1} = x_1$) are uniform on the sign vectors with product $1$. So $f(x) = (y_1 + \dots + y_n)/\sqrt{n}$ takes the values $(n - 2m)/\sqrt{n}$ for even $m$, with the probability $\binom{n}{m} / 2^{n-1}$. With Gaussian variables, neighbouring products share a variable, and we compute the law of $f(g)$ from the eigenvalues $\cos(2 \pi j/n)/\sqrt{n}$ of its quadratic form.

The left panel of @fig:gsip-histograms shows the two laws. The bars are the probabilities of the cube, divided by the gap $4/\sqrt{n}$ between neighbouring values. The curve is the density on the Gaussian side. They agree to the eye. The fourth moments differ a little: an exact count, which our tests check by brute force for small $n$, gives
$$ \mathbb{E}[f(x)^4] = 3 - \frac{2}{n} = 2.99 , \qquad \mathbb{E}[f(g)^4] = 3 + \frac{18}{n} = 3.09 \qquad (n = 200) . $$ {#eq:gsip-cyclic-moments}
Both are near $3$, the fourth moment of a standard normal variable.

Now take the polynomial $x_1 x_2$, which has $n = 2$ variables, mean $0$ and variance $1$. With signs it takes the values $1$ and $-1$, each with probability $\frac{1}{2}$. With Gaussian variables, $g_1 g_2$ has a density on the whole line, that tends to infinity at $0$, and its fourth moment is $\mathbb{E}[g_1^4] \, \mathbb{E}[g_2^4] = 9$ against $1$ for the signs. The right panel of @fig:gsip-histograms shows the two laws.

What separates the two cases? Both polynomials have degree $2$, mean $0$ and variance $1$. The difference is in the influences. In the cyclic sum each variable occurs in two terms, each with the coefficient $1/\sqrt{n}$, so each variable has the influence $2/n = 0.01$. In $x_1 x_2$ each variable has the influence $1$.

For sums the central limit theorem gives the condition. A sum $\sum_i a_i x_i$ with $\sum_i a_i^2 = 1$ is close to a Gaussian variable when all the weights $a_i^2$ are small, and the weight $a_i^2$ is the influence of $x_i$. For polynomials of higher degree the central limit theorem says nothing, since the terms are not independent. The rest of the chapter shows that, for a fixed degree, small influences are again the right condition, with an error of the order of the sum of the squares of the influences. For the cyclic sum this sum is $n \cdot (2/n)^2 = 4/n$.

@sec:gsip-space to @sec:gsip-hypercontractive build the Gaussian side, with the Hermite polynomials in the part of the characters $\chi_S$. @sec:gsip-sums to @sec:gsip-tests prove the principle by replacing one variable at a time, the method of Lindeberg. @sec:gsip-bounded prepares Chapter 10.
