---
title: One set and all sets
---

Let $X_1, \ldots, X_N$ be independent random points of a measurable space $S$, all with the same law $P$. The **empirical measure** $P_N$ of the sample gives each point the mass $\frac1N$. So for a measurable set $A$ and an integrable function $f$
$$ P_N(A) = \frac1N \sum_{i=1}^N \mathbf{1}_A(X_i) , \qquad P_N f = \frac1N \sum_{i=1}^N f(X_i) , $$ {#eq:vcu-empirical}
and we write $P(A)$ and $Pf = \int f \, dP$ for the true values. For one set $A$ Hoeffding's inequality (@thm:hoeffding) says that
$$ \mathbb{P}\big( \lvert P_N(A) - P(A) \rvert \ge t \big) \le 2 e^{-2Nt^2} \qquad (t > 0) . $$ {#eq:vcu-one-set}
With $N = 1{,}000$ and $t = 0.05$ the bound is $0.013$. Now let a program look at the sample first, and choose the set $A$ after that. Then the set depends on the sample, and @eq:vcu-one-set says nothing. The question is about the supremum of the error over all sets that the program can choose.

::: example ex:vcu-half-lines (Two classes on the line)
Let $P$ be a law on $\mathbb{R}$ with a density.

*Half-lines.* For the sets $(-\infty, t]$ the largest error is $D_N = \sup_t \lvert F_N(t) - F(t) \rvert$, with the distribution functions of $P_N$ and $P$. The theorem of Glivenko and Cantelli says that $D_N \to 0$ almost surely (@prop:slaw-glivenko-cantelli). In @fig:vcu-opening it falls like $1/\sqrt N$.

*Finite sets.* The set $A = \{X_1, \ldots, X_N\}$ has $P_N(A) = 1$ and $P(A) = 0$. So the largest error over all finite sets is $1$ for every sample and every $N$.
:::

::: figure fig:vcu-opening {fig=p8-vcu-opening width=1.0 panels=2}
Points with the uniform law on $[0, 1]$. (a) The function $F_N$ of a sample of $N = 20$ points (marks on the axis), and $F(t) = t$ (thin line). The error is largest at the thick vertical line. (b) The largest error over all half-lines for the first $N$ points of one long sample (dots), the line $1/\sqrt N$ (dashed), and the largest error over all finite sets (solid line at $1$). Both axes are logarithmic.
:::

The family of the centred and scaled errors $\sqrt N (P_N f - Pf)$, where $f$ goes through a class of functions, is an **empirical process**. A class of sets is a class of functions too: take the indicators $\mathbf{1}_A$.

## The rule for suprema

A supremum of uncountably many random variables need not be measurable. In this chapter $\mathcal{A}$ is a nonempty class of measurable subsets of $S$, and $\mathcal{F}$ is a nonempty class of measurable functions $S \to \mathbb{R}$. When a theorem takes a supremum over such a class, it assumes the following rule.

1. There is a countable subclass such that each member of the class is the limit, at every point of $S$, of a sequence from the subclass. For sets this is meant for the indicators.
2. For a class $\mathcal{F}$ there is one function $F$ with $\lvert f \rvert \le F$ for all $f \in \mathcal{F}$ and $PF < \infty$.

By dominated convergence $f_k \to f$ gives $P f_k \to P f$, and also $P_N f_k \to P_N f$ for every sample. So each supremum of this chapter over the class is the supremum over the countable subclass, for every sample and for two samples together. It is a random variable with a finite mean.

Half-lines $(-\infty, t]$ follow the rule: take rational $t_k$ that decrease to $t$. The same idea works for rectangles, for closed half-spaces and for compact convex sets of the plane, which are decreasing limits of polygons with rational corners. The class of all finite subsets of $\mathbb{R}$ does not follow it, but its supremum is the constant $1$.

::: check chk:vcu-opening
1. Let $\mathcal{A}$ have $M$ members. Use the union bound and @eq:vcu-one-set to bound $\mathbb{P}(\sup_{A \in \mathcal{A}} \lvert P_N(A) - P(A) \rvert \ge t)$. For $N = 1{,}000$ and $t = 0.05$, for which $M$ is the bound below $1$?
2. Why does the strong law of large numbers for each set $A$ not give the result for the supremum?
3. Let $P$ be the law of a fair coin on $S = \{0, 1\}$, and let $\mathcal{A}$ hold all subsets of $S$. Find $\sup_{A} \lvert P_N(A) - P(A) \rvert$ for a sample with $k$ ones.
:::
