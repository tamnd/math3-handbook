---
title: Where the method stops
---

The count of @thm:pfol-rounding depends on the bit size $L$. A strongly polynomial method would need a count of arithmetic operations that is bounded by a polynomial in $m$ and $n$, whatever the size of the numbers (@sec:lpcx-strongly-polynomial). Can a path-following method do this, perhaps with a clever barrier? This section states two theorems that say no. Their proofs use tropical geometry, and we do not give them.

## The tropical central path

Allamigeon, Benchimol, Gaubert and Joswig study the linear programs $\mathrm{LW}_r(\rho)$, for $r \ge 1$ and a parameter $\rho > 1$ [@allamigeonbenchimolgaubertjoswig2018]:
$$ \begin{aligned} & \text{minimize } x_1 \text{ subject to } x_1 \le \rho^2 , \quad x_2 \le \rho , \quad x_{2r-1} \ge 0 , \quad x_{2r} \ge 0 , \\ & x_{2j+1} \le \rho \, x_{2j-1} , \quad x_{2j+1} \le \rho \, x_{2j} , \quad x_{2j+2} \le \rho^{1 - 2^{-j}} (x_{2j-1} + x_{2j}) \quad (1 \le j < r) . \end{aligned} $$
There are $2r$ variables and $3r + 1$ constraints. Write $\mu = 1/t$ for the parameter of the central path, so that the duality gap is proportional to $\mu$. Look at the path through logarithmic glasses: apply $x \mapsto \log_\rho x$ to each coordinate of the point with $\mu = \rho^\lambda$. As $\rho \to \infty$ these curves tend to a piecewise linear curve $\lambda \mapsto x^\lambda$, the **tropical central path**. By [@allamigeonbenchimolgaubertjoswig2018, Proposition 20] it is given by the recursion
$$ x^\lambda_1 = \min(\lambda, 2) , \quad x^\lambda_2 = 1 , \quad x^\lambda_{2j+1} = 1 + \min(x^\lambda_{2j-1}, x^\lambda_{2j}) , \quad x^\lambda_{2j+2} = (1 - 2^{-j}) + \max(x^\lambda_{2j-1}, x^\lambda_{2j}) . $$
For $r = 1$ the path is $(\min(\lambda, 2), 1)$, a single segment. For $r = 2$ the new coordinates are $x_3 = 1 + \min(\lambda, 1)$ and $x_4 = \frac12 + \max(\min(\lambda, 2), 1)$. In the plane $(x_3, x_4)$ the path is horizontal for $\lambda \le 1$, at height $3/2$, and vertical for $1 \le \lambda \le 2$, at $x_3 = 2$. Each new pair of coordinates doubles the number of segments, as @fig:pfol-tropical shows for $r = 3$.

::: figure fig:pfol-tropical {fig=c17-pfol-tropical width=0.75}
The tropical central path of $\mathrm{LW}_3$, projected to the plane $(x_5, x_6)$. It has $2^{r - 1} = 4$ segments, with corners at $\lambda = 1/2$, $1$ and $3/2$. For $\lambda \ge 2$ it stays at its end $(3, 13/4)$, and for $\lambda \to -\infty$ it runs off to the left.
:::

The idea is this. Through the glasses, the reduction of the duality measure from $\rho^2$ to $1$ is the passage of $\lambda$ from $2$ to $0$. A method that stays near the path stays near the tropical path through the glasses, and one straight step cannot follow a corner. So it needs at least one step for each segment. The authors make this precise.

::: theorem thm:pfol-abgj (Allamigeon, Benchimol, Gaubert and Joswig, stated) {lean="none: stated without proof"}
Let $r \ge 1$ and $0 < \theta < 1$. Write $\mathrm{LW}_r(\rho)$ with slack variables, as a program in standard form. Consider the primal-dual path-following methods with the logarithmic barrier whose iterates, and the segments between them, stay in the wide neighbourhood of the central path. This is the set of strictly feasible pairs with $x_i s_i \ge (1 - \theta) \mu$ for all $i$, where $\mu$ is the duality measure, the mean of the products $x_i s_i$. For every $\rho$ that is large enough for $r$ and $\theta$, each of these methods needs at least $2^{r - 1}$ iterations to reduce the duality measure from $\rho^2$ to $1$.
:::

This is [@allamigeonbenchimolgaubertjoswig2018, Corollary 31], and the paper also shows that the total curvature of the path is exponential in $r$. The theorem does not contradict @thm:pfol-rounding. The bit size of $\mathrm{LW}_r(\rho)$ grows with $\log \rho$, and $\rho$ must be large, so $\sqrt{m} \, L$ is large as well.

Short steps, long steps and predictor and corrector methods all stay in such a neighbourhood. A cleverer barrier might still help. Allamigeon, Gaubert and Vandame closed this door [@allamigeongaubertvandame2022].

::: theorem thm:pfol-agv (Allamigeon, Gaubert and Vandame, stated) {lean="none: stated without proof"}
None of the interior point methods based on self-concordant barriers is strongly polynomial, in the sense made precise in the paper. There is an explicit linear program in dimension $n$ with $2n$ constraints on which such methods need $\Omega(2^n)$ iterations.
:::

The proof shows that, on parametric families of programs, the log-limit of the central path is the same piecewise linear curve for every barrier. So no barrier, not even the universal or the entropic barrier of @sec:scbr-entropic, escapes the bound.

## What remains open, and what is fast

These theorems concern methods that follow a central path. They say nothing about algorithms of other kinds. On 24 November 2026 OpenAI posted a preprint that claims a strongly polynomial algorithm for linear programming [@openai2026stronglp]. No referee has checked it, and we do not judge its proof. If it is correct, it does not contradict @thm:pfol-agv, since the theorem bounds only one class of methods.

In the other direction, path-following gives fast methods for linear programs with $n$ variables in standard form. Cohen, Lee and Song use a stochastic central path method and solve such programs to relative accuracy $\delta$ in time $O^*(n^\omega \log(n/\delta))$ where $\omega \approx 2.37$ is the exponent of matrix multiplication, as it was known then [@cohenleesong2021]. Here $O^*$ hides factors of lower order. So the central path gives fast methods, but not strongly polynomial ones.

::: check chk:pfol-limits
(a) Compute the tropical central path of $\mathrm{LW}_2$ at $\lambda = 0$, $1$ and $3$. (b) How many variables and constraints does $\mathrm{LW}_r$ have for $r = 10$, and what does @thm:pfol-abgj give? (c) Why is a step that reduces $\mu$ by a fixed factor short through the logarithmic glasses when $\rho$ is large?
:::
