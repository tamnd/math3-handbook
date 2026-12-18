---
title: Fubini's theorem
---

For a function with both signs, we split it as $f = f^+ - f^-$ and use Tonelli's theorem on each part. This works when the parts have finite integrals, that is, when $f$ is integrable.

::: theorem thm:fub-fubini (Fubini's theorem)
Let $\mu$ and $\nu$ be σ-finite, and let $f$ be integrable on $X \times Y$ for $\mu \otimes \nu$. Then:

1. for almost every $x$, $f_x$ is $\nu$-integrable, and for almost every $y$, $f^y$ is $\mu$-integrable;
2. the functions $x \mapsto \int_Y f_x \, d\nu$ and $y \mapsto \int_X f^y \, d\mu$, defined almost everywhere, are integrable;
3. the three integrals agree:
$$ \int_{X \times Y} f \, d(\mu \otimes \nu) = \int_X \Big( \int_Y f(x, y) \, d\nu(y) \Big) d\mu(x) = \int_Y \Big( \int_X f(x, y) \, d\mu(x) \Big) d\nu(y) . $$ {#eq:fub-fubini}
:::

::: proof
By @thm:fub-tonelli for $|f|$, $\int_X \big(\int_Y |f_x| \, d\nu\big) d\mu = \int |f| < \infty$. So the inner integral is finite for $x$ outside a null set $N$ (@prop:lint-finite-ae), and $N = \{x : \int |f_x| \, d\nu = \infty\}$ is measurable by @thm:fub-tonelli. For $x \notin N$, put
$$ g(x) = \int_Y f_x^+ \, d\nu - \int_Y f_x^- \, d\nu , $$
and put $g = 0$ on $N$. Tonelli's theorem for $f^+$ and $f^-$ shows that both terms are measurable with finite integrals, so $g$ is integrable and $\int_X g \, d\mu = \int f^+ - \int f^- = \int f$. The other order is the same.
:::

The usual way to use the two theorems is a two-step check.

1. Apply Tonelli's theorem to $|f|$, in the order that is easier, and show $\int\!\!\int |f| < \infty$.
2. Then Fubini's theorem allows either order for $f$.

The first step does not need a guess: Tonelli's theorem gives the true value of $\int |f|$, finite or not.

::: example ex:fub-null-sections
The words "almost every" in part 1 are needed. On $[0, 1] \times (0, 1]$ let $f(x, y) = \frac{1}{y}$ when $x$ is rational and $f(x, y) = 0$ otherwise. The set $\mathbb{Q} \times (0, 1]$ has measure $0$, so $f = 0$ almost everywhere and $\int f = 0$. For rational $x$, the section $f_x(y) = \frac1y$ is not integrable. For the other $x$ it is $0$. So the inner integral is $0$ for almost every $x$, and @eq:fub-fubini holds.
:::

N2 proved Fubini's theorem for Riemann integrals over a box (@thm:fubini-box). There, $f$ and each section $f_x$ had to be Riemann integrable. Here only $f$ needs a condition, and it is the natural one. This gives the theorems of Fubini and Tonelli in full, as @rem:mult-lebesgue promised.

## Complete measures

Lebesgue measure on $\mathbb{R}^2$ is defined on more sets than $\mathcal{L} \otimes \mathcal{L}$ (@sec:fub-product-measure). The theorems still hold for it, with one more "almost every".

::: theorem thm:fub-complete (Fubini and Tonelli for complete measures)
Let $\mu$ and $\nu$ be complete and σ-finite, and let $\lambda$ be the completion of $\mu \otimes \nu$. Let $f$ be $\lambda$-measurable, and $f \ge 0$ or $\lambda$-integrable. Then for almost every $x$ the section $f_x$ is $\nu$-measurable, and for almost every $y$ the section $f^y$ is $\mu$-measurable. If $f$ is $\lambda$-integrable, then $f_x$ is $\nu$-integrable for almost every $x$ and $f^y$ is $\mu$-integrable for almost every $y$. The inner integrals are measurable where they are defined, and @eq:fub-tonelli or @eq:fub-fubini holds with $\lambda$ in place of $\mu \otimes \nu$.
:::

@exr:fub-complete-proof gives the proof. The idea is that a $\lambda$-measurable $f$ equals an $\mathcal{A} \otimes \mathcal{B}$-measurable $g$ outside a $\lambda$-null set, and that the sections of a null set are null for almost every $x$. With $\mu = \nu = m$, the theorem covers every Lebesgue measurable function on $\mathbb{R}^2$ that is $\ge 0$ or integrable.

::: check chk:fub-fubini
1. Let $f(x, y) = (x - y) e^{-x - y}$ on $(0, \infty)^2$. Show that $f$ is integrable, and find $\int f$ with @eq:fub-fubini.
2. In the proof of @thm:fub-fubini, why can we not define $g(x) = \int f_x \, d\nu$ for every $x$?
3. Let $f$ be integrable on $\mathbb{R}$ and $g$ integrable on $\mathbb{R}$. Show that $h(x, y) = f(x) g(y)$ is integrable on $\mathbb{R}^2$ with $\int h = \int f \int g$.
:::
