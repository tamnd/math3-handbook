---
title: The continuous mapping theorem
---

If $X_n \Rightarrow X$ and $h$ is continuous, then $h(X_n) \Rightarrow h(X)$: for $f \in C_b$, the function $f \circ h$ is bounded and continuous, so $\mathbb{E}[f(h(X_n))] \to \mathbb{E}[f(h(X))]$. This is often too weak. Indicators of sets and functions such as $x \mapsto 1/x$ are not continuous everywhere. The theorem of this section allows discontinuities where the limit puts no mass.

## Squares of a standardized count

::: example ex:wconv-square (The square of a standardized count)
Let $X_n$ be the standardized binomial count with $p = 0.3$, and $Z$ standard normal. Then $X_n^2 \Rightarrow Z^2$, and $Z^2$ has the chi-squared law with one degree of freedom. The Go program computes the exact probabilities:

| $n$ | $10$ | $100$ | $1000$ | limit |
| --- | --- | --- | --- | --- |
| $\mathbb{P}(X_n^2 \le 1)$ | $0.7004$ | $0.6740$ | $0.6830$ | $0.6827$ |
| $\mathbb{P}(X_n^2 \le 3.8415)$ | $0.9244$ | $0.9372$ | $0.9509$ | $0.9500$ |

The number $3.8415 \approx 1.96^2$ is the point where the chi-squared law has the upper tail $0.05$. A test that rejects when $X_n^2 > 3.8415$ has a level close to $0.05$ for large $n$, and $0.0756$ for $n = 10$.
:::

@fig:wconv-mapping compares the distribution function of $X_n^2$ with that of the chi-squared law, for $n = 10$ and $n = 100$.

::: figure fig:wconv-mapping {fig=p3-wconv-mapping width=1.0 panels=2}
The distribution function of $X_n^2$ for the standardized binomial count with $p = 0.3$ (steps), against the distribution function of the chi-squared law with one degree of freedom (dashed). (a) $n = 10$. (b) $n = 100$. The captions give the largest vertical gap.
:::

## The theorem

For a function $h : S \to S'$ between metric spaces, let $D_h$ be the set of points of $S$ where $h$ is not continuous. The set $D_h$ is a Borel set, as @exr:wconv-discontinuity-set shows. The **continuous mapping theorem** allows $h$ to have points of discontinuity, as long as the limit law gives them the mass $0$.

::: theorem thm:wconv-mapping (Continuous mapping theorem)
Let $S$ and $S'$ be metric spaces, and let $h : S \to S'$ be Borel. If $\mu_n \Rightarrow \mu$ on $S$ and $\mu(D_h) = 0$, then $\mu_n \circ h^{-1} \Rightarrow \mu \circ h^{-1}$ on $S'$. In terms of random elements: if $X_n \Rightarrow X$ and $\mathbb{P}(X \in D_h) = 0$, then $h(X_n) \Rightarrow h(X)$.
:::

::: proof
We use the closed set form of @thm:wconv-portmanteau. Let $F \subseteq S'$ be closed. We first show
$$ \overline{h^{-1}(F)} \subseteq h^{-1}(F) \cup D_h . $$
Let $x$ be in the closure of $h^{-1}(F)$, and suppose that $h$ is continuous at $x$. There are points $x_k \to x$ with $h(x_k) \in F$. Then $h(x_k) \to h(x)$, and $h(x) \in F$, since $F$ is closed. So $x \in h^{-1}(F)$.

Now apply the portmanteau theorem to the closed set $\overline{h^{-1}(F)}$:
$$ \limsup_n \mu_n\big(h^{-1}(F)\big) \le \limsup_n \mu_n\big(\overline{h^{-1}(F)}\big) \le \mu\big(\overline{h^{-1}(F)}\big) \le \mu\big(h^{-1}(F)\big) + \mu(D_h) = \mu\big(h^{-1}(F)\big) . $$
This is the closed set form for the laws $\mu_n \circ h^{-1}$ and $\mu \circ h^{-1}$.
:::

::: lean thm:wconv-mapping
:::

A second proof through Skorokhod's representation comes in @sec:wconv-skorokhod. The laws $\mu_n$ may give mass to $D_h$. Only the limit $\mu$ must give it the mass $0$.

::: example ex:wconv-sign (The sign of a standardized count)
Let $h(x) = 1$ for $x > 0$ and $h(x) = 0$ for $x \le 0$. Then $D_h = \{0\}$, and the normal law gives it the mass $0$. So $h(X_n) \Rightarrow h(Z)$, that is $\mathbb{P}(X_n > 0) \to \frac12$. For $p = 0.3$ the Go program gives $\mathbb{P}(X_n \le 0) = 0.6080$, $0.5491$ and $0.5156$ for $n = 20$, $100$ and $1000$. For these $n$ the number $np$ is an integer, so $X_n$ has an atom at $0$, a point of $D_h$. The atom has the mass of order $1/\sqrt{n}$, and it does no harm.

The condition $\mu(D_h) = 0$ cannot be dropped. Let $X_n = 1/n$ and $X = 0$. Then $X_n \Rightarrow X$, but $h(X_n) = 1$ and $h(X) = 0$.
:::

::: example ex:wconv-quotient (Functions of two coordinates)
Let $(X_n, Y_n) \Rightarrow (X, Y)$ in $\mathbb{R}^2$. Then $X_n + Y_n \Rightarrow X + Y$ and $X_n Y_n \Rightarrow XY$, since sum and product are continuous on $\mathbb{R}^2$. If $\mathbb{P}(Y = 0) = 0$, then also $X_n / Y_n \Rightarrow X / Y$, with any value for $x/0$: the quotient is continuous off the line $\{y = 0\}$, which has the mass $0$. Note that the joint convergence of the pairs is needed. @sec:wconv-slutsky gives it when $Y_n$ tends to a constant.
:::

::: pitfall pit:wconv-marginals (Convergence of the coordinates is not joint convergence)
Let $X_n = Z$ and $Y_n = (-1)^n Z$ for one standard normal $Z$. Then $X_n \Rightarrow Z$ and $Y_n \Rightarrow Z$, since $-Z$ has the law of $Z$. But $X_n + Y_n$ is $2Z$ for even $n$ and $0$ for odd $n$, so it has no limit in law. The continuous mapping theorem needs the convergence of the pair $(X_n, Y_n)$ as a random element of $\mathbb{R}^2$.
:::

::: check chk:wconv-mapping
1. Let $X_n \Rightarrow Z$ with $Z$ standard normal. Does $1/X_n$ converge in law? To what?
2. Let $X_n \Rightarrow X$ where $X$ is uniform on $\{0, 1\}$. Does $\lfloor X_n \rfloor \Rightarrow \lfloor X \rfloor$ follow from @thm:wconv-mapping?
3. Let $X_n \Rightarrow Z$. Show that $\max(X_n, 0) \Rightarrow \max(Z, 0)$.
:::
