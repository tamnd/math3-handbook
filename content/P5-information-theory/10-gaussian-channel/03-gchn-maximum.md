---
title: The normal law has the largest entropy
---

A law on 8 letters has at most the entropy $\log 8$, and the uniform law reaches it. On the whole line there is no largest entropy: a uniform law on a long interval has a large $h$. The question makes sense if something keeps the variable small. The most natural limit is the one for a signal, a bound for the mean of $X^2$.

@fig:gchn-densities shows three densities with the variance 1. Their entropies are 1.792, 1.943 and 2.047. The normal one is the largest of the three, and this section shows that no density with this variance has more.

::: figure fig:gchn-densities {fig=p5-gchn-densities width=1.0 panels=3}
Three densities with the mean 0 and the variance 1. Left: uniform, with $h = \log \sqrt{12} = 1.792$. Middle: the exponential density on both sides of 0, with $h = \log(e \sqrt 2) = 1.943$. Right: normal, with $h = 2.047$.
:::

## Two densities

In Chapter 2 the comparison of two laws gave all bounds for entropies (@thm:mutu-nonnegative). The same works for densities. We read $f \log g$ as 0 at each place with $f = 0$.

::: lemma lem:gchn-divergence (Divergence of two densities) {lean="none: Mathlib has the divergence of two measures as InformationTheory.klDiv"}
Let $f$ and $g$ be piecewise continuous densities such that $f(x) = 0$ wherever $g(x) = 0$. Let the integrals of $f \, |\log f|$ and $f \, |\log g|$ converge. Then
$$ D(f \,\Vert\, g) = \int f(x) \log \frac{f(x)}{g(x)} \, dx \ge 0 . $$ {#eq:gchn-divergence}
Equality holds exactly if $f(x) = g(x)$ at each $x$ at which both functions are continuous.
:::

::: proof
Let $w = g - f - f \ln g + f \ln f$. This is $g$ where $f = 0$. Where $f > 0$ we put $t = \frac{g(x)}{f(x)}$, and then $w = f \cdot (t - 1 - \ln t) \ge 0$. So $w \ge 0$ everywhere. The densities $f$ and $g$ have the integral 1. Hence the integral of $w$ is $1 - 1 + D(f \,\Vert\, g) \ln 2$, and this is at least 0.

If $f = g$ at all places where both are continuous, then $D(f \,\Vert\, g) = 0$. Conversely let the integral of $w$ be 0. Take a point $x$ at which both are continuous. If $g(x) = 0$, then $f(x) = 0$ as well. If $g(x) > 0$, then $w$ is continuous at $x$, also in the case $f(x) = 0$, since $t \ln t \to 0$ for $t \to 0$. A nonnegative function with the integral 0 is 0 at each point where it is continuous. So $w(x) = 0$. Then $f(x) > 0$, because otherwise $w(x) = g(x) > 0$. And $t - 1 - \ln t = 0$ holds only for $t = 1$.
:::

In a bounded interval only finitely many points are left out. So in the case of equality $f$ and $g$ are densities of the same law.

For two normal laws the integral is quick. Let $s, t > 0$. Under $\mathcal{N}(\mu, s)$ the mean of $\log f$ is $-\frac12 \log(2 \pi e s)$, and the mean of $x^2$ is $\mu^2 + s$. So
$$ D\big( \mathcal{N}(\mu, s) \,\Vert\, \mathcal{N}(0, t) \big) = \frac12 \log \frac ts + \frac{\log e}2 \Big( \frac{\mu^2 + s}t - 1 \Big) . $$ {#eq:gchn-normal-divergence}
The converse in @sec:gchn-converse rests on this formula.

## The theorem

::: theorem thm:gchn-gaussian-maximum (The normal law has the largest entropy) {lean="none: a new tie, not in Mathlib"}
Let $\sigma > 0$, and let $X$ have a piecewise continuous density, an entropy $h(X)$ and $\mathbb{E} X^2 \le \sigma^2$. Then
$$ h(X) \le \frac12 \log (2 \pi e \sigma^2) , $$ {#eq:gchn-maximum}
with equality exactly if $X$ has the law $\mathcal{N}(0, \sigma^2)$.
:::

::: proof
Let $f$ be the density of $X$ and $g$ the density of $\mathcal{N}(0, \sigma^2)$. The function $-\log g(x) = \frac12 \log(2 \pi \sigma^2) + \frac{x^2}{2 \sigma^2} \log e$ is a polynomial of degree 2. So its mean under $f$ needs only the second moment:
$$ - \int f(x) \log g(x) \, dx = \frac12 \log(2 \pi \sigma^2) + \frac{\mathbb{E} X^2}{2 \sigma^2} \log e \le \frac12 \log(2 \pi e \sigma^2) . $$
By @lem:gchn-divergence the left side is $h(X) + D(f \,\Vert\, g) \ge h(X)$. Equality forces $D(f \,\Vert\, g) = 0$, so $X$ has the law $\mathcal{N}(0, \sigma^2)$. The converse is @eq:gchn-normal-entropy.
:::

For $\sigma = 0$ there is nothing to say, because then $X = 0$ with probability one, and $X$ has no density. For a tame density $h(X)$ always exists. If only the variance is known, we apply the theorem to $X - \mathbb{E} X$. By @prop:gchn-scaling this has the same entropy, so $h(X) \le \frac12 \log(2 \pi e \operatorname{Var} X)$.

@fig:gchn-maximum shows the proof for the uniform density. The curve $-\log g$ is a parabola. Two densities with the same second moment give it the same mean.

::: figure fig:gchn-maximum {fig=p5-gchn-maximum width=1.0 panels=2}
Left: the uniform density $f$ on $[-\sqrt 3, \sqrt 3]$ and the normal density $g$. Both have the second moment 1. Right: $-\log f$ and the parabola $-\log g$. Under $f$ the mean of $-\log f$ is 1.792 and the mean of the parabola is 2.047. Under $g$ the parabola has the same mean 2.047, and this is $h$ of the normal law.
:::

The method is more general than the theorem. Look for a density $g$ such that $\log g$ is a combination of the functions whose means are given. Then $-\int f \log g$ is the same number for all candidates $f$, and $g$ wins. If only an interval is given, $\log g$ is a constant and $g$ is uniform. If $X \ge 0$ has a given mean $m$, then $\log g$ is a polynomial of degree 1, and $g$ is the exponential density with the mean $m$. So the largest entropy is $\log(em)$. @exr:gchn-interval and @exr:gchn-exponential ask you for these proofs.

::: example ex:gchn-waiting (Waiting times)
A bus company says only that the mean waiting time is 5 minutes. Among all laws on $[0, \infty)$ with this mean the exponential law has the largest entropy, $\log(5e) = 3.765$. The uniform law on $[0, 10]$ has $\log 10 = 3.322$. If the company also says that nobody waits longer than 10 minutes, the uniform law has the largest entropy, and 3.322 is the largest value.
:::

::: pitfall pit:gchn-maximum (What the theorem does not say)
The theorem compares densities with a limit for the second moment. It does not say that every variable with a large entropy looks normal. A uniform law on $[0, 100]$ has the entropy 6.644, more than $\mathcal{N}(0, 1)$, but its second moment is 3333.
:::

::: check chk:gchn-maximum
1. A voltage has the mean 0 and the variance $\frac14$. What is the largest possible $h(X)$?
2. Compute $D(\mathcal{N}(1, 1) \,\Vert\, \mathcal{N}(0, 1))$.
3. Why does the proof need the second moment of $X$, but not its mean?
4. Is there a largest $h(X)$ among all densities with $\mathbb{E} |X| = 1$? Which density would you try?
:::
