---
title: Upper tails
---

Janson's inequality bounds the probability that a count of events is $0$, and the same method bounds the probability that it is much smaller than its mean (@exr:jsn-lower-tail). It says nothing about the probability that the count is much larger than its mean. This section shows why that upper tail is harder, and it names what the chapter did not cover.

## The upper tail of the triangle count

Let $X$ be the number of triangles of $G(n, p)$, with $\mu = \binom{n}{3} p^3$ and $\Delta = 3(n - 3) p^2 \mu$ as in @ex:jsn-triangles. The lower tail bound of @exr:jsn-lower-tail gives, for a fixed $t \in (0, 1]$,
$$ \mathbb{P}\big( X \le (1 - t) \mu \big) \le \exp\Big( -\frac{t^2 \mu^2}{2 (\mu + \Delta)} \Big) = \exp\big( -\Theta\big( \min(n^3 p^3, \, n^2 p) \big) \big) . $$
For the upper tail $X \ge (1 + \eta) \mu$ with a fixed $\eta > 0$, no bound of this form holds. A small set of vertices can carry many triangles. If some $s$ vertices span a clique with $\binom{s}{3} \ge \eta \mu$, then $X \ge (1 + \eta)\mu$ is likely. This needs $s$ of the order $np$, and the clique has the probability $p^{\binom{s}{2}} = e^{-\Theta(n^2 p^2 \ln(1/p))}$. For $p = n^{-a}$ with $0 < a < 1$, this is far more than the bound for the lower tail.

S. Janson and A. Ruciński called this problem the infamous upper tail, and they compared the methods for it [@jansonrucinski2002]. For $p = n^{-a}$ with a fixed $a \in (0, 1)$ and a fixed $\eta > 0$, the answer is
$$ -\ln \mathbb{P}\big( X \ge (1 + \eta) \mu \big) = \Theta\big( n^2 p^2 \ln n \big) . $$
S. Chatterjee [@chatterjee2012] and, independently, B. DeMarco and J. Kahn [@demarcokahn2012] proved the upper bound on the probability in 2012. The lower bound on the probability is the clique above. So the two tails of the same count have exponents of different orders.

## Polynomials of independent variables

The count $X$ is a polynomial of degree $3$ in the indicators of the edges. J. H. Kim and V. Vu proved a bound on the upper tail of such polynomials in terms of the means of their partial derivatives [@kimvu2000]. For the triangle count their bound is weaker than the answer above, but it applies to any polynomial of fixed degree with nonnegative coefficients.

## What the chapter did not cover

The Poisson paradigm has a quantitative form. The Stein and Chen method bounds the total variation distance between the law of a count and a Poisson law for a fixed $n$. The chromatic number of a sparse random graph has strong concentration: E. Shamir and J. Spencer showed that it takes few values [@shamirspencer1987], and T. Łuczak showed that it takes two values for $p = n^{-a}$ with $a > 5/6$ [@luczak1991]. The volume D18 Random Graphs treats these subjects and the evolution of $G(n, p)$.

::: check chk:jsn-limits
1. For $p = n^{-1/3}$, compare the exponents $n^2 p$ and $n^2 p^2 \ln n$ of the two tails of the triangle count.
2. How many triangles does a clique on $s$ vertices hold?
3. Why does Janson's inequality not bound $\mathbb{P}(X \ge 2\mu)$?
:::
