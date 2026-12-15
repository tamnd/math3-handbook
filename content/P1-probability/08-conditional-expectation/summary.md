---
title: Summary
---

- For a discrete $X$ with $p_X(x) > 0$, the conditional probability mass function is $p_{Y \mid X}(y \mid x) = p_{X,Y}(x, y) / p_X(x)$, one row of the joint table divided by its sum (@def:conditional-pmf). It is a probability mass function in $y$ (@prop:ce-conditional-pmf).
- For a pair with a joint density and $f_X(x) > 0$, the conditional density is $f_{Y \mid X}(y \mid x) = f_{X,Y}(x, y) / f_X(x)$, one slice of the joint density rescaled to the area 1 (@def:conditional-density). It is the limit of conditioning on a thin strip, although $\mathbb{P}(X = x) = 0$.
- The mean of the conditional law is $\mathbb{E}[Y \mid X = x]$ (@def:conditional-expectation-value, @def:ce-value-density). As a function of $x$ it is the regression function, and binned means of data estimate it.
- The conditional expectation $\mathbb{E}[Y \mid X] = g(X)$ is a random variable, a function of $X$ (@def:conditional-expectation). The tower rule says $\mathbb{E}[\mathbb{E}[Y \mid X]] = \mathbb{E}[Y]$, and more generally $\mathbb{E}[h(X) Y] = \mathbb{E}[h(X) \, \mathbb{E}[Y \mid X]]$ (@thm:tower-rule). Known factors come out (@prop:ce-take-out), and an independent $X$ gives the constant $\mathbb{E}[Y]$ (@prop:independent-conditioning).
- The conditional variance is $\operatorname{Var}(Y \mid X) = \mathbb{E}[Y^2 \mid X] - \mathbb{E}[Y \mid X]^2$ (@def:conditional-variance), and $\operatorname{Var}(Y) = \mathbb{E}[\operatorname{Var}(Y \mid X)] + \operatorname{Var}(\mathbb{E}[Y \mid X])$: the spread within the groups plus the spread between them (@thm:total-variance).
- Among all functions $h(X)$, the conditional expectation has the least mean square error $\mathbb{E}[(Y - h(X))^2]$ (@thm:best-predictor). It is the orthogonal projection of $Y$ onto the functions of $X$. For the bivariate normal law, $\mathbb{E}[Y \mid X = x] = \rho x$ in standard units, which is regression to the mean.
- In general, $\mathbb{E}[Y \mid X]$ is the function $g(X)$ with $\mathbb{E}[Y \mathbf{1}_{\{X \in B\}}] = \mathbb{E}[g(X) \mathbf{1}_{\{X \in B\}}]$ for each Borel set $B$ (@def:ce-general). It exists and is unique up to an event of probability 0 (@thm:conditional-expectation-exists). The paradox of Borel and Kolmogorov shows that conditioning on an event of probability 0 depends on the variable that we observe.
- For a random number $N$ of independent terms with the mean $\mu$ and the variance $\sigma^2$, independent of $N$, the sum $S$ has $\mathbb{E}[S] = \mathbb{E}[N] \mu$ and $\operatorname{Var}(S) = \mathbb{E}[N] \sigma^2 + \mu^2 \operatorname{Var}(N)$ (@thm:wald-identity). The mean formula also holds when $N$ is a stopping time with a finite mean.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $p_{Y \mid X}(y \mid x)$ | the conditional probability mass function of Y given X = x | @sec:ce-discrete |
| $f_{Y \mid X}(y \mid x)$ | the conditional density of Y given X = x | @sec:ce-densities |
| $\mathbb{E}[Y \mid X]$ | the conditional expectation of Y given X | @sec:ce-tower |
| $\operatorname{Var}(Y \mid X)$ | the conditional variance of Y given X | @sec:ce-variance |
