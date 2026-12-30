---
title: Regular conditional laws
---

Many models are built in two steps: first draw $Y$, then draw $X$ from a law that depends on the value of $Y$. Let $Y$ have the density $y e^{-y}$ on $(0, \infty)$, and given $Y = y$ let $X$ be exponential with the rate $y$. The Go function `KernelPair` draws $400\,000$ such pairs with seed $4$. It finds $X > 1$ in the fraction $0.24984$ of the pairs, and $X > 3$ in the fraction $0.06264$. This section shows that $\mathbb{P}(X > x) = (1 + x)^{-2}$, which gives $0.25$ and $0.0625$. The law of $X$ given $Y = y$ is a family of laws, one for each $y$, and the right object for it is a kernel.

::: definition def:cexp-kernel (Probability kernel)
Let $(E, \mathcal{E})$ and $(D, \mathcal{D})$ be measurable spaces. A **probability kernel** from $E$ to $D$ is a map $\kappa \colon E \times \mathcal{D} \to [0, 1]$ such that

1. for each $y \in E$, $B \mapsto \kappa(y, B)$ is a probability on $(D, \mathcal{D})$;
2. for each $B \in \mathcal{D}$, $y \mapsto \kappa(y, B)$ is $\mathcal{E}$-measurable.

We write $\kappa(y, dx)$ for the law $\kappa(y, \cdot)$.
:::

::: lean def:cexp-kernel
:::

The transition matrix $P$ of a Markov chain on $S$ is a kernel from $S$ to $S$, with $\kappa(i, B) = \sum_{j \in B} P(i, j)$. In the example above, $\kappa(y, dx) = y e^{-yx} \, dx$ on $(0, \infty)$, and $y \mapsto \kappa(y, (x, \infty)) = e^{-yx}$ is continuous. @fig:cexp-kernel draws this kernel as a family of densities.

::: figure fig:cexp-kernel {fig=p3-cexp-kernel width=1.0 panels=2}
A two-step model: $Y$ has the density $y e^{-y}$, and given $Y = y$ the variable $X$ is exponential with the rate $y$. (a) The densities $y e^{-yx}$ of the kernel for $y = \frac12, 1, 2, 4$. (b) A histogram of $20\,000$ values of $X$ and the density $2(1 + x)^{-3}$ that the disintegration formula gives.
:::

::: definition def:cexp-regular (Regular conditional law)
Let $X$ be a random element of $(D, \mathcal{D})$ and $Y$ a random element of $(E, \mathcal{E})$. A **regular conditional law** of $X$ given $Y$ is a probability kernel $\kappa$ from $E$ to $D$ with
$$ \kappa(Y, B) = \mathbb{P}(X \in B \mid Y) \qquad \text{almost surely, for each } B \in \mathcal{D} . $$
It is also called a regular conditional distribution.
:::

::: lean def:cexp-regular
:::

So a regular conditional law is a choice of versions of all the conditional probabilities $\mathbb{P}(X \in B \mid Y)$ that is a probability for each value of $Y$, the good joint choice that @ex:cexp-bad-versions asked for. By @eq:cexp-defining and the Doob-Dynkin lemma, $\kappa$ is a regular conditional law exactly when
$$ \mathbb{P}(X \in B, Y \in A) = \int_A \kappa(y, B) \, \mathbb{P}_Y(dy) \qquad \text{for all } A \in \mathcal{E}, \ B \in \mathcal{D} , $$ {#eq:cexp-regular}
where $\mathbb{P}_Y$ is the law of $Y$. If $Y$ is discrete, take $\kappa(y, B) = \mathbb{P}(X \in B \mid Y = y)$ when $\mathbb{P}(Y = y) > 0$, and a fixed law for the other $y$. If $(X, Y)$ has a joint density, the conditional density of P1 (@def:conditional-density) gives $\kappa(y, dx) = f_{X \mid Y}(x \mid y) \, dx$, again with a fixed law where it is not defined. In the two-step model, @eq:cexp-regular is how the model is defined.

## Existence for real variables

::: theorem thm:cexp-regular-exists (Existence of regular conditional laws)
Let $X$ be a real random variable and $Y$ a random element of $(E, \mathcal{E})$. Then $X$ has a regular conditional law given $Y$. Two of them, $\kappa$ and $\kappa'$, agree for $\mathbb{P}_Y$-almost every $y$: $\kappa(y, \cdot) = \kappa'(y, \cdot)$ outside a $\mathbb{P}_Y$-null set.
:::

::: proof
For each rational $q$, choose a version of $\mathbb{P}(X \le q \mid Y)$ with values in $[0, 1]$, and by the Doob-Dynkin lemma a measurable $g_q \colon E \to [0, 1]$ with $g_q(Y)$ equal to it. By @thm:cexp-properties and @prop:cexp-convergence the following hold almost surely, for rationals $q < r$:

1. $g_q(Y) \le g_r(Y)$;
2. $g_{q + 1/n}(Y) \to g_q(Y)$ as $n \to \infty$;
3. $g_{-n}(Y) \to 0$ and $g_n(Y) \to 1$ as $n \to \infty$.

For part 2 the indicators of $\{X \le q + 1/n\}$ decrease to that of $\{X \le q\}$, and conditional dominated convergence applies (@prop:cexp-convergence). Part 3 is similar. These are countably many conditions. Let $N \in \mathcal{E}$ be the set of $y$ where one of the inequalities $g_q(y) \le g_r(y)$ or one of the limits fails. It is measurable, since each condition is a measurable condition on countably many measurable functions, and $\mathbb{P}_Y(N) = 0$.

For $y \notin N$ put $F(y, x) = \inf_{q > x} g_q(y)$. By the three conditions, $F(y, \cdot)$ is nondecreasing, right-continuous, and tends to $0$ and $1$ at $-\infty$ and $\infty$. So by N6, @thm:omeas-stieltjes it is the distribution function of a unique law $\kappa(y, \cdot)$. For $y \in N$ let $\kappa(y, \cdot)$ be the point mass at $0$.

For $B = (-\infty, x]$, the function $y \mapsto \kappa(y, B)$ is the limit of $g_{q_n}(y)$ for rationals $q_n \downarrow x$, off $N$, so it is measurable. Conditional dominated convergence gives $\kappa(Y, B) = \lim_n \mathbb{P}(X \le q_n \mid Y) = \mathbb{P}(X \le x \mid Y)$. So the class of the Borel sets $B$ for which $y \mapsto \kappa(y, B)$ is measurable and $\kappa(Y, B) = \mathbb{P}(X \in B \mid Y)$ contains the half-lines. It is closed under proper differences and increasing unions, by linearity and conditional monotone convergence. The half-lines form a π-system, so by the π-λ theorem (N6, @thm:salg-pi-lambda) the class contains all Borel sets.

For the uniqueness, $\kappa(Y, (-\infty, q]) = \kappa'(Y, (-\infty, q])$ almost surely for each rational $q$. So the distribution functions of $\kappa(y, \cdot)$ and $\kappa'(y, \cdot)$ agree at all rationals, outside a $\mathbb{P}_Y$-null set. They are right-continuous, so they agree everywhere, and the laws are equal.
:::

::: lean thm:cexp-regular-exists
:::

The same proof, with small changes, works for $X$ with values in $\mathbb{R}^d$. It also works in each space that is in a bijection with a Borel subset of $\mathbb{R}$ that is measurable with a measurable inverse, such as a complete separable metric space. Conditioning on $\mathcal{G}$ in place of $Y$ is the case $(E, \mathcal{E}) = (\Omega, \mathcal{G})$ with $Y(\omega) = \omega$.

## Disintegration

A regular conditional law lets us compute every expectation of $(X, Y)$ in two steps, first in $x$ and then in $y$.

::: theorem thm:cexp-disintegration (Disintegration)
Let $\kappa$ be a regular conditional law of $X$ given $Y$, and let $f \colon E \times D \to \mathbb{R}$ be measurable for $\mathcal{E} \otimes \mathcal{D}$. If $f \ge 0$ or $f(Y, X)$ is integrable, then
$$ \mathbb{E}[f(Y, X)] = \int_E \int_D f(y, x) \, \kappa(y, dx) \, \mathbb{P}_Y(dy) . $$ {#eq:cexp-disintegration}
If $f(Y, X)$ is integrable, then $\mathbb{E}[f(Y, X) \mid Y] = h(Y)$, with $h(y) = \int_D f(y, x) \, \kappa(y, dx)$ where $\int_D \lvert f(y, x) \rvert \, \kappa(y, dx) < \infty$ and $h(y) = 0$ on the rest of $E$, a $\mathbb{P}_Y$-null set.
:::

::: proof
Let $\mathcal{C}$ be the class of the sets $C \in \mathcal{E} \otimes \mathcal{D}$ for which $y \mapsto \kappa(y, C_y)$ is measurable, where $C_y = \{x : (y, x) \in C\}$, and for which @eq:cexp-disintegration holds with $f = \mathbf{1}_C$. For a rectangle $C = A \times B$, $\kappa(y, C_y) = \mathbf{1}_A(y) \kappa(y, B)$, and @eq:cexp-disintegration is @eq:cexp-regular. The class $\mathcal{C}$ is closed under proper differences and increasing unions, by linearity and monotone convergence. The rectangles form a π-system that generates $\mathcal{E} \otimes \mathcal{D}$, so $\mathcal{C} = \mathcal{E} \otimes \mathcal{D}$ by the π-λ theorem. By linearity @eq:cexp-disintegration holds for simple $f \ge 0$, then by monotone convergence for measurable $f \ge 0$, and for integrable $f(Y, X)$ by splitting $f = f^+ - f^-$. Here $h$ is measurable as a limit of measurable functions. For the conditional form, apply @eq:cexp-disintegration to $f(y, x) \mathbf{1}_A(y)$. This gives $\mathbb{E}[f(Y, X) \mathbf{1}_{\{Y \in A\}}] = \mathbb{E}[h(Y) \mathbf{1}_{\{Y \in A\}}]$, which is @eq:cexp-defining for $\sigma(Y)$.
:::

::: lean thm:cexp-disintegration
:::

In the language of measures, @eq:cexp-disintegration with $f = \mathbf{1}_C$ says that the joint law of $(Y, X)$ is $\mathbb{P}_Y \otimes \kappa$, the measure $C \mapsto \int \kappa(y, C_y) \, \mathbb{P}_Y(dy)$. This splitting of a law on a product into a law of the first coordinate and a kernel is a **disintegration**. For independent $X$ and $Y$ the constant kernel $\kappa(y, \cdot) = \mathbb{P}_X$ works, and the theorem is Tonelli's theorem for the product law.

In the two-step model, take $f(y, x) = \mathbf{1}\{x > t\}$. Then $h(y) = e^{-yt}$, and
$$ \mathbb{P}(X > t) = \int_0^\infty e^{-yt} \, y e^{-y} \, dy = \frac{1}{(1 + t)^2} . $$
So $X$ has the density $2(1 + t)^{-3}$, drawn in @fig:cexp-kernel. With $f(y, x) = x$ we get $\mathbb{E}[X \mid Y] = 1/Y$ and $\mathbb{E}[X] = \mathbb{E}[1/Y] = \int_0^\infty e^{-y} \, dy = 1$.

## The paradox of Borel and Kolmogorov again

A regular conditional law is fixed only up to a $\mathbb{P}_Y$-null set. So if $\mathbb{P}(Y = y_0) = 0$, its value at $y_0$ is not fixed, and a law "given $Y = y_0$" has no meaning by itself. Continuity selects a value.

::: proposition prop:cexp-borel-kolmogorov (The law given a null event)
Let $\kappa$ be a regular conditional law of $X$ given a real variable $Y$, and let $\mathbb{P}(\lvert Y - y_0 \rvert < \varepsilon) > 0$ for every $\varepsilon > 0$.

1. If $\kappa'$ equals $\kappa$ except that $\kappa'(y_0, \cdot)$ is another law, and $\mathbb{P}(Y = y_0) = 0$, then $\kappa'$ is also a regular conditional law of $X$ given $Y$.
2. If $y \mapsto \kappa(y, B)$ is continuous at $y_0$, then $\mathbb{P}(X \in B \mid \lvert Y - y_0 \rvert < \varepsilon) \to \kappa(y_0, B)$ as $\varepsilon \to 0$.
:::

::: proof
1. The two kernels differ only on $\{y_0\}$, a $\mathbb{P}_Y$-null set, so the integrals in @eq:cexp-regular agree.

2. By @eq:cexp-regular with $A = (y_0 - \varepsilon, y_0 + \varepsilon)$, the conditional probability is the average of $\kappa(y, B)$ over $A$ for the law $\mathbb{P}_Y$. For small $\varepsilon$ the integrand is within any given distance of $\kappa(y_0, B)$ on $A$, so the average is too.
:::

::: lean prop:cexp-borel-kolmogorov
:::

On the sphere of @rem:ce-borel-kolmogorov, the kernel of the longitude given the latitude is uniform for every latitude, and the kernel of the latitude given the longitude has the density $\frac12 \cos \varphi$ for every longitude. Both kernels are continuous, and part 2 selects the uniform law on the equator and the law $\frac12 \cos \varphi \, d\varphi$ on the meridian $\Lambda = 0$. These are the limits that P1 found. The two answers belong to two different variables, $\Phi$ and $\Lambda$, as @pit:ce-condition-on-variable warned.

::: check chk:cexp-regular
1. Let $Y$ be uniform on $(0, 1)$, and given $Y = y$ let $X$ be uniform on $(0, y)$. Write the kernel, and compute $\mathbb{E}[X]$ by @eq:cexp-disintegration.
2. Show that if $X$ and $Y$ are independent, the constant kernel $\kappa(y, \cdot) = \mathbb{P}_X$ is a regular conditional law.
3. In the two-step model, find $\mathbb{P}(X > 1 \mid Y)$.
:::
