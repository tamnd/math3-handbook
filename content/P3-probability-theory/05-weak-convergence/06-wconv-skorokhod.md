---
title: Skorokhod's representation
---

Weak convergence is a statement on laws. Almost sure convergence is a statement on variables on one space, and it is much easier to use: limits of functions, Fatou's lemma and dominated convergence all apply. Skorokhod's representation says that we can always pass from the first to the second, by a good choice of the variables. On the line the choice is the quantile transform of @prop:pspace-quantile-sample.

## The quantile coupling

::: example ex:wconv-quantile-coupling (One uniform variable for all laws)
Let $U$ be uniform on $(0, 1)$, let $F_n$ be the distribution function of the standardized binomial count with $p = 0.3$, and let $\Phi$ be the normal one. Put $X_n = F_n^{-1}(U)$ and $X = \Phi^{-1}(U)$. By @prop:pspace-quantile-sample, $X_n$ has the law of the count and $X$ is standard normal. The two variables now live on one space, and we can measure how far apart they are. The mean gap $\mathbb{E}|X_n - X| = \int_0^1 |F_n^{-1}(u) - \Phi^{-1}(u)| \, du$ is also the area between the graphs of $F_n$ and $\Phi$. The Go program computes this area:

| $n$ | $10$ | $100$ | $1000$ |
| --- | --- | --- | --- |
| $\mathbb{E}\lvert X_n - X \rvert$ | $0.1809$ | $0.0565$ | $0.0179$ |

The gap falls like $0.57 / \sqrt{n}$. For most values of $u$ the step function $F_n^{-1}$ comes close to $\Phi^{-1}$, as @fig:wconv-skorokhod shows.
:::

::: figure fig:wconv-skorokhod {fig=p3-wconv-skorokhod width=1.0 panels=3}
The quantile functions $F_n^{-1}(u)$ of the standardized binomial count with $p = 0.3$ (steps), against the normal quantile function $\Phi^{-1}(u)$ (dashed), for $u$ in $[0.005, 0.995]$. (a) $n = 5$. (b) $n = 20$. (c) $n = 100$. The captions give the mean gap over a grid of $u$.
:::

The two integrals for the mean gap agree because both measure the area of the region between the graph of $F_n$ and the graph of $\Phi$: once in horizontal slices, once in vertical slices. @exr:wconv-wasserstein asks for the details.

## The representation on the line

::: proposition prop:wconv-skorokhod-real (Skorokhod's representation on the line)
Let $\mu_n \Rightarrow \mu$ be laws on $\mathbb{R}$ with the distribution functions $F_n$ and $F$. On the space $(0, 1)$ with Lebesgue measure, let $X_n(u) = F_n^{-1}(u)$ and $X(u) = F^{-1}(u)$. Then $X_n$ has the law $\mu_n$, $X$ has the law $\mu$, and $X_n(u) \to X(u)$ at each $u$ where $F^{-1}$ is continuous. In particular $X_n \to X$ almost surely.
:::

::: proof
The laws are those of @prop:pspace-quantile-sample. We use the switching rule of @prop:rv-quantile-switch: $F^{-1}(u) \le x$ if and only if $u \le F(x)$, and the same for $F_n$. Let $F^{-1}$ be continuous at $u$, and let $\varepsilon > 0$. The continuity points of $F$ are dense.

Lower bound. Choose a continuity point $x$ of $F$ with $F^{-1}(u) - \varepsilon < x < F^{-1}(u)$. Since $F^{-1}(u) > x$, the switching rule gives $F(x) < u$. Since $F_n(x) \to F(x)$, also $F_n(x) < u$ for all large $n$, and then $F_n^{-1}(u) > x$. So $\liminf_n F_n^{-1}(u) \ge F^{-1}(u) - \varepsilon$.

Upper bound. Let $u < v < 1$, and choose a continuity point $y$ of $F$ with $F^{-1}(v) < y < F^{-1}(v) + \varepsilon$. The switching rule gives $F(y) \ge v > u$. So $F_n(y) > u$ for all large $n$, and then $F_n^{-1}(u) \le y$. So $\limsup_n F_n^{-1}(u) \le F^{-1}(v) + \varepsilon$. Let $v \downarrow u$; by the continuity of $F^{-1}$ at $u$, $\limsup_n F_n^{-1}(u) \le F^{-1}(u) + \varepsilon$.

The function $F^{-1}$ is nondecreasing, so it has at most countably many points of discontinuity. A countable set has the length $0$, so $X_n \to X$ almost surely.
:::

::: lean prop:wconv-skorokhod-real
:::

On a general space there is no quantile function, but the result still holds. This is **Skorokhod's representation theorem**.

::: theorem thm:wconv-skorokhod (Skorokhod's representation theorem)
Let $S$ be a Polish space, and let $\mu_n \Rightarrow \mu$ be laws on $S$. There are a probability space and random elements $X_n$ and $X$ of $S$ on it, such that $X_n$ has the law $\mu_n$, $X$ has the law $\mu$, and $X_n \to X$ almost surely.
:::

::: lean thm:wconv-skorokhod
:::

We do not prove the general case here. The proof splits $S$ into small sets that are continuity sets of $\mu$, and uses one uniform variable to choose the sets for all $n$ at once, as the quantile transform does on the line. Billingsley gives it in Section 6 of the second edition of his book [@billingsley1999]. On the line, @prop:wconv-skorokhod-real is all that we need.

## Uses

The representation turns proofs on laws into proofs on paths. We give three.

The continuous mapping theorem on the line. Let $X_n \Rightarrow X$, and let $h$ be Borel with $\mathbb{P}(X \in D_h) = 0$. Take the variables $Y_n$ and $Y$ of @prop:wconv-skorokhod-real, with the laws of $X_n$ and $X$ and $Y_n \to Y$ almost surely. Outside a null set, $Y \notin D_h$, so $h$ is continuous at $Y$, and $h(Y_n) \to h(Y)$. Almost sure convergence implies convergence in law (@thm:pexp-modes, parts 1 and 3). The variable $h(Y_n)$ has the law of $h(X_n)$, so $h(X_n) \Rightarrow h(X)$. This is @thm:wconv-mapping again for $S = \mathbb{R}$.

A Fatou inequality for laws. Let $X_n \Rightarrow X$. With the same $Y_n \to Y$ and Fatou's lemma (@thm:mct-fatou),
$$ \mathbb{E}|X| = \mathbb{E}|Y| \le \liminf_n \mathbb{E}|Y_n| = \liminf_n \mathbb{E}|X_n| . $$ {#eq:wconv-fatou}

Convergence of the means. Uniform integrability (@eq:pexp-ui) is a condition on the laws of the $X_n$ only, so the $Y_n$ inherit it.

::: proposition prop:wconv-ui-means (Means converge under uniform integrability)
Let $X_n \Rightarrow X$ be random variables, perhaps on different spaces, and let the family $(X_n)$ be uniformly integrable. Then $X$ is integrable and $\mathbb{E}[X_n] \to \mathbb{E}[X]$.
:::

::: proof
Take $Y_n \to Y$ almost surely as in @prop:wconv-skorokhod-real. The family $(Y_n)$ is uniformly integrable, and almost sure convergence implies convergence in probability. By Vitali's theorem (@thm:pexp-vitali), $Y$ is integrable and $\mathbb{E}[Y_n] \to \mathbb{E}[Y]$. The means depend only on the laws, so $\mathbb{E}[X_n] \to \mathbb{E}[X]$.
:::

::: lean prop:wconv-ui-means
:::

::: example ex:wconv-mean-abs (The mean absolute value of a standardized count)
For the standardized binomial count with $p = 0.3$, $\mathbb{E}[X_n^2] = 1$ for all $n$. A family bounded in $L^2$ is uniformly integrable by @prop:pexp-bounded-lp-ui, and so is $(|X_n|)$. By @thm:wconv-mapping, $|X_n| \Rightarrow |Z|$. By @prop:wconv-ui-means, $\mathbb{E}|X_n| \to \mathbb{E}|Z| = \sqrt{2/\pi} = 0.7979$. The Go program gives $0.7733$, $0.7954$ and $0.7976$ for $n = 10$, $100$ and $1000$.

Without uniform integrability the means can go wrong. Let $X_n = n$ with the probability $1/n$ and $X_n = 0$ otherwise. Then $X_n \Rightarrow 0$, but $\mathbb{E}[X_n] = 1$ for all $n$. The inequality @eq:wconv-fatou is strict here: $0 < 1$.
:::

::: check chk:wconv-skorokhod
1. Let $\mu_n = \delta_{1/n}$ and $\mu = \delta_0$. What are the variables $X_n$ and $X$ of @prop:wconv-skorokhod-real?
2. Let $\mu_n$ be the uniform law on $\{1/n, 2/n, \ldots, 1\}$ and $\mu$ the uniform law on $[0, 1]$. Compute $F_n^{-1}(u)$, and bound $|F_n^{-1}(u) - u|$.
3. Does $X_n \Rightarrow X$ with $\sup_n \mathbb{E}|X_n| < \infty$ imply $\mathbb{E}[X_n] \to \mathbb{E}[X]$?
:::
