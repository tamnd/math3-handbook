---
title: Exercises
---

::: exercise exr:sdist-die-sample {level=1}
Ana rolls a fair die $n = 4$ times. Let $\overline{X}$ be the mean and $S^2$ the sample variance of the four results.

1. Give $\mathbb{E}[\overline{X}]$, $\operatorname{Var}(\overline{X})$ and $\mathbb{E}[S^2]$.
2. What is the largest possible value of $S^2$, and for which results?
3. Is $\overline{X}$ normal? Is $\frac{3S^2}{\sigma^2}$ a $\chi^2(3)$ variable? Explain.
:::

::: exercise exr:sdist-t-table {level=1}
Let $T \sim t(10)$. The table gives $t_{10,0.05} = 1.812$, $t_{10,0.025} = 2.228$ and $t_{10,0.01} = 2.764$. Find

1. $\mathbb{P}(T > 2.228)$ and $\mathbb{P}(|T| \le 1.812)$;
2. $\mathbb{P}(T < -2.764)$ and $\mathbb{P}(-1.812 < T < 2.764)$;
3. the number $c$ with $\mathbb{P}(|T| > c) = 0.05$.
:::

::: exercise exr:sdist-f-from-t {level=1}
Use $t_{15,0.025} = 2.131$ and $t_{15,0.005} = 2.947$ to find $F_{1,15,0.05}$ and $F_{1,15,0.01}$. Then find the lower point $c$ with $\mathbb{P}(F < c) = 0.05$ for $F \sim F(15, 1)$.
:::

::: exercise exr:sdist-chi-squared-mgf {level=2}
Let $Z$ be standard normal.

1. Compute $\mathbb{E}[e^{tZ^2}]$ for $t < \frac12$ directly, from the normal density.
2. Deduce the mgf of $Z_1^2 + \cdots + Z_k^2$, and check that it agrees with @prop:sdist-chi-squared-mgf.
3. From the mgf, find $\mathbb{E}[V^3]$ for $V \sim \chi^2(k)$.
:::

::: exercise exr:sdist-pairs-variance {level=2}
Let $X_1, \ldots, X_n$ be i.i.d. with the variance $\sigma^2$.

1. Show that $\sum_{i<j} (X_i - X_j)^2 = n \sum_i (X_i - \overline{X})^2$, so that $S^2 = \frac{1}{n(n - 1)} \sum_{i<j} (X_i - X_j)^2$.
2. Use part 1 to give a second proof of $\mathbb{E}[S^2] = \sigma^2$, with no use of $\mu$.
:::

::: exercise exr:sdist-t1-cauchy {level=2}
Let $Z$ and $Z'$ be independent and standard normal.

1. Show that $T = \frac{Z}{|Z'|}$ has the law $t(1)$.
2. Write $(Z', Z) = (R\cos\Theta, R\sin\Theta)$ in polar coordinates. Use the result of P1 that $\Theta$ is uniform and independent of $R$ to show that $\frac{Z}{Z'} = \tan\Theta$ has the Cauchy law (@prop:cl-cauchy-tangent).
3. Explain why $\frac{Z}{|Z'|}$ and $\frac{Z}{Z'}$ have the same law.
:::

::: exercise exr:sdist-t-squared-density {level=2}
Let $T \sim t(k)$ with the density $f_k$ of @eq:sdist-t-density. Show that $T^2$ has the density $\frac{f_k(\sqrt y)}{\sqrt y}$ for $y > 0$, and that this is $f_{1,k}(y)$ of @eq:sdist-f-density. This checks part 1 of @prop:sdist-t-squared-f through densities.
:::

::: exercise exr:sdist-helmert-three {level=2}
1. Write the Helmert matrix $H$ of order 3, and check that $HH^{\mathsf T} = I$.
2. Lan's data are $\mathbf{x} = (4, 7, 10)^{\mathsf T}$. Compute $\mathbf{y} = H\mathbf{x}$ and check that $y_2^2 + y_3^2 = \sum_i (x_i - \overline{x})^2$.
3. For $\mathbf{X} \sim \mathcal{N}_3(\mu\mathbf{1}, \sigma^2 I)$, give the joint law of $(Y_1, Y_2, Y_3)$.
:::

::: exercise exr:sdist-delta-log {level=2}
1. Let $X_1, X_2, \ldots$ be i.i.d. exponential with the mean $\mu$. Show that $\sqrt n(\ln\overline{X} - \ln\mu) \xrightarrow{d} \mathcal{N}(0, 1)$, a limit that does not depend on $\mu$.
2. Do the same for i.i.d. Poisson variables with the mean $\mu$. Which function $g$ gives a limit variance that does not depend on $\mu$?
:::

::: exercise exr:sdist-normal-sample-helmert {level=3}
Prove @thm:sdist-normal-sample with the Helmert matrix $H$ of @def:sdist-helmert-matrix instead of the projection $P$. Use $\mathbf{Y} = H\mathbf{X}$, @prop:sdist-orthogonal-invariance and @eq:sdist-helmert-split. Which coordinate of $\mathbf{Y}$ carries $\overline{X}$?
:::

::: exercise exr:sdist-slutsky-quotient {level=3}
1. Let $Y_n \xrightarrow{\mathbb{P}} c$ and let $h$ be a function that is continuous at $c$. Prove that $h(Y_n) \xrightarrow{\mathbb{P}} h(c)$.
2. Deduce part 3 of @thm:sdist-slutsky from part 2.
3. Let $X_n \xrightarrow{d} X$ and $Y_n \xrightarrow{d} c$ for a constant $c$. Prove that $Y_n \xrightarrow{\mathbb{P}} c$, so that Slutsky's theorem holds with this condition.
:::

::: exercise exr:sdist-t-density-conditional {level=3}
Derive the density of $t(k)$ a second way. Given $V = v$, the variable $T = \frac{Z}{\sqrt{V/k}}$ is $\mathcal{N}(0, \frac kv)$. So $f_k(t) = \int_0^\infty \sqrt{\frac{v}{2\pi k}} e^{-t^2v/(2k)} g_k(v) \, dv$, with $g_k$ the $\chi^2(k)$ density. Evaluate the integral, and explain why this is the same computation as in the proof of @prop:sdist-t-density.
:::

::: exercise exr:sdist-var-s2 {level=3}
Let $X_1, \ldots, X_n$ be i.i.d. with the mean $\mu$, the variance $\sigma^2$ and the central moments $\mu_3 = \mathbb{E}[(X - \mu)^3]$ and $\mu_4 = \mathbb{E}[(X - \mu)^4]$, all finite.

1. For a normal sample, prove $\operatorname{Var}(S^2) = \frac{2\sigma^4}{n - 1}$ from @thm:sdist-normal-sample.
2. In general, prove $\operatorname{Cov}(\overline{X}, S^2) = \frac{\mu_3}{n}$.
3. In general, prove $\operatorname{Var}(S^2) = \frac{\mu_4}{n} - \frac{(n - 3)\sigma^4}{n(n - 1)}$, and write it with the excess kurtosis as in @pit:sdist-variance-not-robust.
:::

::: exercise exr:sdist-median {level=3}
Use @prop:sdist-quantile-asymptotic to compare the sample mean and the sample median as estimators of the centre $m$ of a symmetric law. For each law, give the asymptotic variances of $\sqrt n(\overline{X} - m)$ and of $\sqrt n(\hat\xi_{1/2} - m)$, or say that one does not exist.

1. The normal law $\mathcal{N}(m, \sigma^2)$.
2. The Laplace law with the density $\frac12 e^{-|x - m|}$.
3. The Cauchy law with the density $\frac{1}{\pi(1 + (x - m)^2)}$.
4. The $t(3)$ law shifted by $m$, with the density $f_3(x - m)$.
:::

::: exercise exr:sdist-student-z {level=4 source=student1908}
Gosset worked with $z = \frac{\overline{x} - \mu}{s}$, where $s^2 = \frac1n\sum_i (x_i - \overline{x})^2$ has the divisor $n$ [@student1908; @hanley2008].

1. Show that $z = \frac{t}{\sqrt{n - 1}}$ with the studentized mean $t$ of @eq:sdist-studentized, and that $z$ has the density proportional to $(1 + z^2)^{-n/2}$, as Gosset found.
2. Gosset computed the first four moments of $s^2$ for normal samples and matched them with a curve of Pearson's type III. Compute $\mathbb{E}[(\frac{ns^2}{\sigma^2})^j]$ for $j = 1, 2, 3, 4$ from the $\chi^2(n - 1)$ law, and check that they are the moments of a gamma law, so that the match is exact.
3. Gosset simulated 750 samples of size 4 and compared the histogram of $z$ with his curve. Repeat the experiment with normal samples in Go, and compare the fraction of samples with $|z| > 1$ with the exact value from `TSF`.
:::

::: exercise exr:sdist-fisher-geometry {level=4 source=fisher1915}
Fisher's proof of the $t$ law used the geometry of the sample space [@fisher1915]. Let $\mathbf{X} \sim \mathcal{N}_n(\mu\mathbf{1}, \sigma^2 I)$ and $\mathbf{D} = \mathbf{X} - \mu\mathbf{1}$.

1. Let $\theta$ be the angle between $\mathbf{D}$ and $\mathbf{1}$. Show that the studentized mean is $\sqrt{n - 1}\cot\theta$.
2. The law of $\frac{\mathbf{D}}{\lVert \mathbf{D} \rVert}$ is uniform on the unit sphere of $\mathbb{R}^n$, since the law of $\mathbf{D}$ depends only on $\lVert \mathbf{D} \rVert$. Accept that the area of the part of the sphere where the angle to $\mathbf{1}$ lies in $[\theta, \theta + d\theta]$ is proportional to $\sin^{n-2}\theta \, d\theta$. Find the density of $\theta$ on $(0, \pi)$.
3. Change the variable to $t = \sqrt{n - 1}\cot\theta$ and obtain the density of $t(n - 1)$, up to the constant.
:::

::: exercise exr:sdist-tables-compute {level=2 compute=true}
Use the package `examples/P2/dist` in Go.

1. Print a table of $t_{k,\alpha}$ for $k = 1, \ldots, 10, 20, 30, 60, 120$ and $\alpha = 0.05, 0.025, 0.005$, with three decimals. Check $t_{10,0.025} = 2.228$.
2. Print $\chi^2_{k,0.05}$ and $\chi^2_{k,0.95}$ for $k = 1, \ldots, 10$. Check $\chi^2_{1,0.05} = 3.841$ and compare $\chi^2_{2,\alpha}$ with $-2\ln\alpha$.
3. Print $F_{m,n,0.05}$ for $m = 1, 2, 3, 5, 10$ and $n = 5, 10, 20$. Check $F_{3,20,0.05} = 3.098$ and $F_{1,n,0.05} = t_{n,0.025}^2$.
4. How large must $k$ be for $t_{k,0.025}$ to round to $1.96$?
:::

## Talk about it

- Explain to a friend why the mean and the spread of a normal sample are independent, with the picture of @fig:sdist-helmert and no formulas. Why does the picture break for exponential data?
- Gosset worked with samples of four. Today data sets have millions of points. Discuss with a partner whether the exact $t$ law still matters, and where small samples still occur.
- A colleague says: "the $F$ test for two variances and the $t$ test for two means need the same assumptions, so they are equally safe." Use @pit:sdist-variance-not-robust and @fig:sdist-slutsky to answer.
- The $t$ table of a textbook stops at 30 degrees of freedom and then gives the normal points. Is that a good rule? Use @cor:sdist-t-limit and the table of @exr:sdist-tables-compute.
- Explain the words "degrees of freedom" to someone who knows only the formula for $S^2$. Use the fact that the deviations add to 0.
