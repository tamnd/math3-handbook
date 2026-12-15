---
title: Conditional distributions and conditional expectation
---

Roll a fair die, and then toss a fair coin as many times as the die shows. Let $N$ be the number on the die and $H$ the number of heads. How many heads do you get on average? You can find the distribution of $H$ first. For each $h$ you must add over the six faces, $\mathbb{P}(H = h) = \frac16 \sum_{n=1}^{6} \binom{n}{h} 2^{-n}$, and then compute $\sum_h h \, \mathbb{P}(H = h)$. That is a page of fractions.

There is a shorter way. Suppose that you already know the die. If it shows $n$, then you toss $n$ times, and the mean number of heads is $\frac{n}{2}$. So the mean is $\frac12$ in the group of games where the die shows 1, it is 1 in the group where the die shows 2, and so on up to 3. Each group has the weight $\frac16$, so the mean of all games is the mean of the group means:
$$ \mathbb{E}[H] = \frac16 \Big( \frac12 + 1 + \frac32 + 2 + \frac52 + 3 \Big) = \frac{21}{12} = \frac74 . $$
@fig:ce-tower shows the two steps. First we average inside each group, and then we average the group means.

::: figure fig:ce-tower {fig=p1-tower width=1}
Averaging in two steps. (a) For each face $n$ of the die, the distribution of the number of heads in $n$ tosses, with its mean $\frac{n}{2}$ marked by a triangle. (b) The six group means, each with the weight $\frac16$. Their mean is $\frac74$, the mean number of heads.
:::

The group mean $\frac{n}{2}$ is the conditional expectation of $H$ given $N = n$. It is a function of $n$. When we put the random $N$ in place of $n$, we get the random variable $\frac{N}{2}$, the conditional expectation of $H$ given $N$. The computation above says that the mean of this random variable is the mean of $H$. This is the tower rule, and it is the most used tool of this chapter.

The chapter builds these ideas in order. Sections 1 and 2 define the distribution of $Y$ given $X = x$, first when $X$ is discrete and then when $(X, Y)$ has a density. Section 3 turns $\mathbb{E}[Y \mid X = x]$ into the random variable $\mathbb{E}[Y \mid X]$ and proves the tower rule. Section 4 splits a variance into the spread inside the groups and the spread between them. Section 5 shows that $\mathbb{E}[Y \mid X]$ is the best prediction of $Y$ from $X$, and that it is an orthogonal projection, as in linear algebra. Section 6 names the general definition and explains why conditioning on an event of probability 0 needs care. Section 7 applies all of this to sums with a random number of terms, such as $H$ above.

## Goals

After this chapter you can:

- compute a conditional probability mass function from a table, and a conditional density from a joint density, and use them in total probability and Bayes's rule;
- compute $\mathbb{E}[Y \mid X = x]$ as a function of $x$, and explain why $\mathbb{E}[Y \mid X]$ is a random variable;
- prove and use the tower rule $\mathbb{E}[\mathbb{E}[Y \mid X]] = \mathbb{E}[Y]$, and solve problems by conditioning on the first step;
- split a variance with the conditional variance formula $\operatorname{Var}(Y) = \mathbb{E}[\operatorname{Var}(Y \mid X)] + \operatorname{Var}(\mathbb{E}[Y \mid X])$;
- explain why $\mathbb{E}[Y \mid X]$ is the best predictor of $Y$ in mean square, and draw it as a projection;
- state the general definition of the conditional expectation, and explain the paradox of Borel and Kolmogorov;
- compute the mean and the variance of a sum with a random number of terms with Wald's identity.

## Prerequisites

From Chapter 2 you need conditional probability, the law of total probability and Bayes's rule (@def:conditional-probability, @thm:total-probability, @thm:bayes). From Chapters 3 and 4 you need probability mass functions, densities, expectations, the law of the unconscious statistician and the variance (@def:pmf, @def:density, @def:expectation-discrete, @def:expectation-density, @thm:lotus, @def:variance). From Chapter 7 you need joint probability mass functions and joint densities, marginals, independence of random variables, the covariance and the bivariate normal law (@def:joint-density, @def:marginal, @def:independent-random-variables, @def:covariance, @def:bivariate-normal). Section 5 uses inner products and orthogonal projections from A1, Chapter 10 (@def:inner-product-space, @def:orthogonal-projection, @thm:best-approximation), but it explains what it needs.
