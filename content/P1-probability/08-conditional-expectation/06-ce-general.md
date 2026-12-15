---
title: The general definition
---

Sections 1 to 3 cover two cases: $X$ discrete, or $(X, Y)$ with a joint density. Many pairs fall in neither case. In the non-example of Section 2, $X$ is uniform on $(0, 1)$ and $Y = X$; the pair has no joint density. Or let a waiting time be $W = \max(U, \frac12)$ for $U$ uniform on $(0, 1)$: it has the value $\frac12$ with the probability $\frac12$ and a density above $\frac12$, so it is neither discrete nor continuous. We still want $\mathbb{E}[Y \mid X]$ in such cases, and we want it to keep the rules of Sections 3 to 5.

The tower rule shows the way. Take $h = \mathbf{1}_B$, the indicator of a Borel set $B$, in @thm:tower-rule. Then $h(X) = \mathbf{1}_{\{X \in B\}}$, and the theorem says
$$ \mathbb{E}\big[Y \, \mathbf{1}_{\{X \in B\}}\big] = \mathbb{E}\big[g(X) \, \mathbf{1}_{\{X \in B\}}\big] \quad \text{for each Borel set } B . $$
In words: on each event that $X$ can decide, the variable $g(X)$ has the same total as $Y$. For a discrete $X$ and $B = \{x\}$ this is $\mathbb{E}[Y \mathbf{1}_{\{X = x\}}] = g(x) \, p_X(x)$, which is the definition of $g(x)$ again. So the property holds in both of our cases, and it makes sense for every pair. Kolmogorov made it the definition in 1933 [@kolmogorov1933, Chapter V].

## The definition and the theorem

::: definition def:ce-general (Conditional expectation in general)
Let $X$ be a random variable, and let $Y$ be an integrable random variable (@def:expectation-general). A random variable $Z$ is a conditional expectation of $Y$ given $X$ when

1. $Z = g(X)$ for a Borel function $g$, and $Z$ is integrable, and
2. $\mathbb{E}[Y \, \mathbf{1}_{\{X \in B\}}] = \mathbb{E}[Z \, \mathbf{1}_{\{X \in B\}}]$ for each Borel set $B$.

Such a $Z$ is also called a version of $\mathbb{E}[Y \mid X]$.
:::

::: theorem thm:conditional-expectation-exists (Existence and uniqueness of conditional expectation)
Let $X$ be a random variable, and let $Y$ be integrable. Then a conditional expectation of $Y$ given $X$ exists. Two of them are equal with the probability 1. When $X$ is discrete or $(X, Y)$ has a joint density, the variable $\mathbb{E}[Y \mid X]$ of @def:conditional-expectation is one of them.
:::

::: proof
We prove the uniqueness and the last sentence; the existence is proved in N6, with the theorem of Radon and Nikodym, and again in P3. Let $Z_1 = g_1(X)$ and $Z_2 = g_2(X)$ both satisfy the definition, and let $B = \{x : g_1(x) > g_2(x)\}$, a Borel set. Property 2 for $Z_1$ and $Z_2$ gives
$$ \mathbb{E}\big[(Z_1 - Z_2) \, \mathbf{1}_{\{X \in B\}}\big] = \mathbb{E}\big[Y \, \mathbf{1}_{\{X \in B\}}\big] - \mathbb{E}\big[Y \, \mathbf{1}_{\{X \in B\}}\big] = 0 . $$
The variable $D = (Z_1 - Z_2) \mathbf{1}_{\{X \in B\}}$ is nonnegative and has the mean 0. By Markov's inequality (@thm:markov-inequality), $\mathbb{P}(D \ge \frac1n) \le n \, \mathbb{E}[D] = 0$ for each $n$, and by the continuity of probability $\mathbb{P}(D > 0) = 0$. But $D > 0$ exactly when $Z_1 > Z_2$. So $\mathbb{P}(Z_1 > Z_2) = 0$, and in the same way $\mathbb{P}(Z_2 > Z_1) = 0$.

For the last sentence, $\mathbb{E}[Y \mid X] = g(X)$ is a Borel function of $X$, and property 2 is the case $h = \mathbf{1}_B$ of @thm:tower-rule, as we saw above.
:::

The uniqueness has a price. A conditional expectation is fixed only up to an event of probability 0. So we may change $g$ on a set $B$ with $\mathbb{P}(X \in B) = 0$, and we get another version of $\mathbb{E}[Y \mid X]$. This is why we could put $g(x) = 0$ where $f_X(x) = 0$ in Section 3. Equations between conditional expectations, such as $\mathbb{E}[Y \mid X] = \mathbb{E}[Y]$ for independent $X$ and $Y$, hold with the probability 1, not at each outcome.

::: example ex:ce-general-examples (Conditional expectations from the definition)
1. If $Y = h(X)$ for a Borel function $h$ and $Y$ is integrable, then $Z = h(X)$ satisfies both properties, so $\mathbb{E}[Y \mid X] = Y$. This covers the pair $Y = X$ of the opening, which has no joint density.
2. Let $X$ be constant, $X = c$. Then $\{X \in B\}$ is $\Omega$ or $\emptyset$, and property 2 says only that $\mathbb{E}[Z] = \mathbb{E}[Y]$. A function of a constant is a constant, so $\mathbb{E}[Y \mid X] = \mathbb{E}[Y]$. A constant tells you nothing.
3. Let $W = \max(U, \frac12)$ as in the opening, and $Y = U$. The variable $g(W)$ with $g(w) = w$ for $w > \frac12$ and $g(\frac12) = \frac14$ is a version of $\mathbb{E}[U \mid W]$. On $\{W > \frac12\}$ we know $U = W$, and on $\{W = \frac12\}$ the variable $U$ is uniform on $(0, \frac12)$ with the mean $\frac14$. @exr:ce-general-check asks you to check property 2.
:::

The definition also explains what conditioning means. Property 2 uses $X$ only through the events $\{X \in B\}$. These events form a σ-algebra, the σ-algebra $\sigma(X)$ of the information that $X$ gives. So $\mathbb{E}[Y \mid X]$ depends on the information of $X$, not on its values: $\mathbb{E}[Y \mid X] = \mathbb{E}[Y \mid 2X + 1]$, since $X$ and $2X + 1$ decide the same events. In general one conditions on a σ-algebra $\mathcal{G}$ inside $\mathcal{F}$: $\mathbb{E}[Y \mid \mathcal{G}]$ is the variable $Z$ whose events $\{Z \le z\}$ are in $\mathcal{G}$ and with $\mathbb{E}[Y \mathbf{1}_G] = \mathbb{E}[Z \mathbf{1}_G]$ for each $G \in \mathcal{G}$. Joseph Doob built the theory of martingales on this form in his book of 1953 [@doob1953], and P3 takes it up. For $\mathbb{E}[Y^2] < \infty$ the existence is the projection of Section 5 in a space of infinite dimension, as @rem:ce-link-a1 suggests.

## Conditioning on an event of probability 0

Our first definitions divided by $\mathbb{P}(X = x)$ or by $f_X(x)$, and the general one divides by nothing. Its answer $g(x)$ at a single point $x$ with $\mathbb{P}(X = x) = 0$ is not fixed, since any version may change it there. Only the whole function $g$, up to a set that $X$ avoids, has a meaning. The next remark shows that this is no technical detail.

::: remark rem:ce-borel-kolmogorov (The paradox of Borel and Kolmogorov)
Choose a point uniformly on the surface of the Earth, a sphere. Given that it lies on a fixed great circle, what is its law on the circle? Symmetry says uniform. Émile Borel discussed this question in 1909 [@borel1909elements], and in 1933 Kolmogorov explained the paradox [@kolmogorov1933, Chapter V]: the answer depends on how the circle is described.

Describe the point by its longitude $\Lambda \in [-\pi, \pi)$ and its latitude $\Phi \in [-\frac{\pi}{2}, \frac{\pi}{2}]$. The area of a small patch is $\cos \varphi \, d\lambda \, d\varphi$ on a sphere of radius 1, with the total area $4\pi$. So the pair has the density $\frac{1}{4\pi} \cos \varphi$, the longitude is uniform, and the latitude has the density $\frac12 \cos \varphi$.

Take first the equator, $\{\Phi = 0\}$. By @def:conditional-density, $f_{\Lambda \mid \Phi}(\lambda \mid 0) = \frac{1/(4\pi)}{1/2} = \frac{1}{2\pi}$: the point is uniform on the equator. Take next the great circle through the poles made of the meridians $\Lambda = 0$ and $\Lambda = -\pi$. Given $\Lambda = 0$, the conditional density of the latitude is $\frac{\cos \varphi/(4\pi)}{1/(2\pi)} = \frac12 \cos \varphi$, and the same holds on the other half. So on this great circle the point is not uniform: it lies near the equator more often than near the poles.

@fig:ce-paradox shows why. Conditioning on $\Phi = 0$ is the limit of conditioning on a band $|\Phi| < \varepsilon$, which has the same width all around. Conditioning on the meridians is the limit of conditioning on a pair of wedges $|\Lambda| < \varepsilon$ or $|\Lambda + \pi| < \varepsilon$, which are wide at the equator and thin at the poles. The event "the point lies on this great circle" has the probability 0, and the two descriptions approach it through different events. A conditional law given an event of probability 0 has no meaning by itself; it needs the random variable whose value we learn.
:::

::: figure fig:ce-paradox {fig=p1-conditioning-paradox width=1}
The paradox of Borel and Kolmogorov. (a) A band of latitudes $|\Phi| < \varepsilon$ around the equator has the same width all around, and in the limit the point is uniform on the circle. (b) A pair of wedges of longitudes around a great circle through the poles is wide at the equator and thin at the poles. (c) The two conditional densities along the great circle, against the angle $\psi$ from the equator: $\frac{1}{2\pi}$ for the band and $\frac14 |\cos \psi|$ for the wedges.
:::

::: pitfall pit:ce-condition-on-variable (Condition on a variable, not on a null event)
When $\mathbb{P}(X = x) = 0$, the words "given $X = x$" belong to the variable $X$, not to the event $\{X = x\}$. If two variables $X$ and $X'$ have $\{X = x\} = \{X' = x'\}$, the laws given $X = x$ and given $X' = x'$ may still differ. Before you condition on an exact value of a continuous quantity, say which variable you measure.
:::

::: check chk:ce-general
1. Let $X$ be discrete. Show that property 2 of @def:ce-general for all sets $B = \{x\}$ gives $g(x) = \mathbb{E}[Y \mid X = x]$ when $p_X(x) > 0$.
2. Explain why $\mathbb{E}[Y \mid X] = \mathbb{E}[Y \mid X^3]$, but $\mathbb{E}[Y \mid X]$ and $\mathbb{E}[Y \mid X^2]$ may differ.
3. In the remark, find the probability that the point lies in the band $|\Phi| < \varepsilon$, and in the wedges.
:::
