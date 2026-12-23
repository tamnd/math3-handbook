---
title: The exceptional null sets
---

Rademacher's theorem gives a null set and says nothing about it. Is every null set possible? On the line the answer is yes. In higher dimensions it depends on the number of coordinates of the map, and the answer is much newer.

## The line

We look for a Lipschitz function that is not differentiable at any point of a given null set $\mathcal{N}$. A corner at each point is not possible: a function on the line has at most countably many points at which both derivatives from the sides exist and differ. The trick is to let the slopes oscillate between $1$ and $-1$ on smaller and smaller scales around each point of $\mathcal{N}$.

::: proposition prop:lipf-null-line (Every null set of the line)
Let $\mathcal{N} \subset \mathbb{R}$ be any set of measure $0$. There is a function $f \colon \mathbb{R} \to \mathbb{R}$ with the constant $1$ that is not differentiable at any point of $\mathcal{N}$.
:::

::: proof
*A chain of open sets.* There are open sets $G_1 \supseteq G_2 \supseteq \dots$ that contain $\mathcal{N}$, with $|G_1| \le 1$ and with the following property for each $k$. If $I$ is a component of $G_k$, an open interval, then
$$ |G_{k+1} \cap I| \le \tfrac14 |I| . $$ {#eq:lipf-null-chain}
We find $G_1$ because $\mathcal{N}$ has the outer measure $0$. Given $G_k$, choose for each of its countably many components $I$ an open set $G_I$ with $\mathcal{N} \cap I \subseteq G_I \subseteq I$ and $|G_I| \le \frac14 |I|$. Let $G_{k+1}$ be the union of the sets $G_I$. Then $|G_k| \le 4^{1-k}$, so $\bigcap_k G_k$ is a null set.

*The function.* Let $h = (-1)^k$ on $G_k \setminus G_{k+1}$ for each $k \ge 1$, and $h = 0$ at all other points. Then $h$ is a Borel function with $|h| \le 1$. The function $f(x) = \int_0^x h(s) \, ds$ has the constant $1$.

*The slopes.* Let $x \in \mathcal{N}$. For each $k$ let $I_k = (a_k, b_k)$ be the component of $G_k$ that contains $x$. We have $h = (-1)^k$ on $I_k \setminus G_{k+1}$, and $|h - (-1)^k| \le 2$ on $I_k \cap G_{k+1}$. So @eq:lipf-null-chain gives
$$ \Big| \frac{f(b_k) - f(a_k)}{b_k - a_k} - (-1)^k \Big| \le \frac{2 \, |I_k \cap G_{k+1}|}{|I_k|} \le \frac12 . $$ {#eq:lipf-null-slopes}
The slope of $f$ over $I_k$ is at least $\frac12$ for even $k$ and at most $-\frac12$ for odd $k$. The lengths satisfy $|I_k| \le |G_k| \le 4^{1-k}$, so they tend to $0$.

*No derivative.* Suppose that $f$ is differentiable at $x$. Since $a_k < x < b_k$, the slope over $I_k$ is a mean of two quotients at $x$:
$$ \frac{f(b_k) - f(a_k)}{b_k - a_k} = \frac{b_k - x}{b_k - a_k} \cdot \frac{f(b_k) - f(x)}{b_k - x} + \frac{x - a_k}{b_k - a_k} \cdot \frac{f(x) - f(a_k)}{x - a_k} . $$
Both quotients tend to $f'(x)$ for $k \to \infty$, so the slopes over $I_k$ tend to $f'(x)$. But they do not converge, by @eq:lipf-null-slopes.
:::

The set $\mathcal{N}$ need not be a Borel set. Every null set of the line is allowed, and it can be uncountable and dense. The function $f$ can have bad points outside $\mathcal{N}$ too. By @thm:lipf-rademacher they form a null set.

::: figure fig:lipf-null {fig=n20-lipf-null width=0.95}
The construction for the Cantor set. (a) Open sets $G_1 \supset G_2 \supset G_3$ around it. $G_1$ is one interval, $G_2$ has $16$ intervals and $G_3$ has $256$; in each interval of $G_k$ the next set has less than a quarter of the length. (b) The function $f$ from the first three sets. It falls with the slope $-1$ on $G_1 \setminus G_2$ and rises with the slope $1$ on $G_2 \setminus G_3$.
:::

The proposition has a consequence for measures. Let $\mu$ be a Borel measure on the line that is finite on compact sets, and suppose that every Lipschitz function $f \colon \mathbb{R} \to \mathbb{R}$ is differentiable at $\mu$-almost every point. Then $\mu(\mathcal{N}) = 0$ for every Borel null set $\mathcal{N}$, so $\mu$ has a density for Lebesgue measure. Otherwise the function of the proposition for a null set with $\mu(\mathcal{N}) > 0$ is a counterexample. Rademacher's theorem on the line holds for the measures with a density, and for no others.

## Higher dimensions

The rest of this section states results without proof, and no later proof uses them.

In dimension $n \ge 2$ the first half of the picture changes. There is a set of measure $0$ in $\mathbb{R}^n$ that contains a point of differentiability of every Lipschitz function $f \colon \mathbb{R}^n \to \mathbb{R}$. This is a result of Preiss [@preiss1990]. Such a set is not exotic. Take a null set that is a countable intersection of open sets and contains every line through two different points with rational coordinates. Each such set has the property [@preisspeight2015]. So the proposition is false for real functions of two variables.

Why do more coordinates help to destroy the derivative? A map into $\mathbb{R}^N$ is differentiable only where all its coordinates are. Preiss and Speight show that for each $n > 1$ there is a null set in $\mathbb{R}^n$ that contains a point of differentiability of every Lipschitz map $f \colon \mathbb{R}^n \to \mathbb{R}^{n-1}$ [@preisspeight2015]. So $n - 1$ coordinates are too few. For $n$ and more coordinates they report results of other authors that go in the other direction: every null set of $\mathbb{R}^n$ is then in the bad set of some Lipschitz map. At the time of their paper this had been announced.

The statement on measures survives in every dimension. De Philippis and Rindler prove the following [@dephilippisrindler2016, Theorem 1.14]. Let $\mu$ be a positive Radon measure on $\mathbb{R}^n$ such that every Lipschitz function $f \colon \mathbb{R}^n \to \mathbb{R}$ is differentiable at $\mu$-almost every point. Then $\mu$ is absolutely continuous with respect to Lebesgue measure.

There is no contradiction with the null set of Preiss. The set contains a point of differentiability of each function $f$, but one point has no weight. For a singular measure $\mu$ some function fails on a set of positive measure $\mu$.

::: example ex:lipf-line-measure (Length on a line in the plane)
Let $\mu$ be the length on the axis $\{x_2 = 0\}$ in $\mathbb{R}^2$. It is a Radon measure without a density. The function $f(x) = |x_2|$ has the constant $1$, and it is not differentiable at any point of the axis. The derivative in the direction of the axis exists at almost every point of it, for each Lipschitz function, by the theorem on the line. The other direction is lost. In Chapter 4 this is the reason for a derivative that looks only along the tangent of a set.
:::

::: check chk:lipf-null-sets
1. Why does the proof use $\frac14$ in @eq:lipf-null-chain? Would $\frac12$ be enough?
2. What is $f$ in the construction if $\mathcal{N}$ is empty and $G_1$ is empty?
3. Let $\mathcal{N} = \mathbb{Q} \cap [0, 1]$. Compare with the function of @ex:lipf-sum: what do the difference quotients do at a point of $\mathcal{N}$ in each case?
:::
