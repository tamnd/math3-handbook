---
title: Student's t
---

For a normal sample, $\frac{\sqrt n(\overline{X} - \mu)}{\sigma}$ is standard normal. When $\sigma$ is unknown, the natural step is to put $S$ in its place. The new ratio is not normal: $S$ is random, and it is sometimes much smaller than $\sigma$, which makes the ratio large. Gosset met this problem with samples of four to ten numbers at the Guinness brewery in Dublin, and solved it in 1908 [@student1908]. This section derives his law.

## The definition and the density

::: definition def:sdist-t (The $t$ law)
Let $Z$ and $V$ be independent, with $Z \sim \mathcal{N}(0, 1)$ and $V \sim \chi^2(k)$. The law of
$$ T = \frac{Z}{\sqrt{V / k}} $$
is the **t distribution** with $k$ degrees of freedom, also called Student's $t$ law. We write $T \sim t(k)$.
:::

The denominator $\sqrt{V/k}$ has the mean square $\mathbb{E}[\frac{V}{k}] = 1$, and it is close to 1 for a large $k$. For a small $k$ it is often small, and then $T$ is large. @fig:sdist-t-construction shows the construction as a picture in the plane.

::: figure fig:sdist-t-construction {fig=p2-sdist-t-construction width=1}
2000 draws of the pair $(W, Z)$ with $W = \sqrt{V/4}$ for $V \sim \chi^2(4)$, and $Z$ standard normal and independent of $W$. The value of $T = \frac{Z}{W}$ is the slope of the line from the origin to the point. The lines of the slopes $\pm 2.776 = \pm t_{4,0.025}$ are drawn; 95 percent of the points lie between them. The points to the left, with a small $W$, are the ones that leave the band, although their $Z$ is not large. 4.9 percent of the 2000 points lie outside the band.
:::

::: proposition prop:sdist-t-density (The density of the $t$ law)
The law $t(k)$ has the density
$$ f_k(t) = \frac{\Gamma\big(\frac{k + 1}{2}\big)}{\sqrt{k\pi} \, \Gamma\big(\frac{k}{2}\big)} \Big(1 + \frac{t^2}{k}\Big)^{-(k+1)/2} , \qquad t \in \mathbb{R} . $$ {#eq:sdist-t-density}
:::

::: proof
The pair $(Z, V)$ has the joint density $\varphi(z) g_k(v)$ on $\mathbb{R} \times (0, \infty)$, where $g_k$ is the $\chi^2(k)$ density of @eq:sdist-chi-squared-density. Change the variables to $t = \frac{z}{\sqrt{v/k}}$ and $w = v$. The inverse map is $z = t\sqrt{w/k}$, $v = w$, a bijection of $\mathbb{R} \times (0, \infty)$ onto itself, with the Jacobian $\frac{\partial z}{\partial t}\frac{\partial v}{\partial w} - \frac{\partial z}{\partial w}\frac{\partial v}{\partial t} = \sqrt{w/k}$. By @thm:jd-change-of-variables, the pair $(T, W)$ has the density $\varphi(t\sqrt{w/k}) \, g_k(w) \sqrt{w/k}$. Integrate out $w$:
$$ f_k(t) = \frac{1}{\sqrt{2\pi k} \, 2^{k/2} \, \Gamma(k/2)} \int_0^\infty w^{\frac{k+1}{2} - 1} \exp\Big(-\frac{w}{2}\Big(1 + \frac{t^2}{k}\Big)\Big) \, dw . $$
The gamma integral $\int_0^\infty w^{a-1}e^{-cw} \, dw = \Gamma(a)c^{-a}$, with $a = \frac{k+1}{2}$ and $c = \frac12(1 + \frac{t^2}{k})$, gives $\Gamma(\frac{k+1}{2}) \, 2^{(k+1)/2} (1 + \frac{t^2}{k})^{-(k+1)/2}$. The powers of 2 leave $\frac{\sqrt 2}{\sqrt{2\pi k}} = \frac{1}{\sqrt{k\pi}}$, which is @eq:sdist-t-density.
:::

The density is symmetric about 0, with the shape of a bell, but its tails decrease like $|t|^{-(k+1)}$ and not like $e^{-t^2/2}$. So $\mathbb{E}[|T|^r]$ is finite only for $r < k$. For $k > 2$, the independence of $Z$ and $V$ and the value $\mathbb{E}[\frac1V] = \frac{1}{k - 2}$ of the gamma law give
$$ \operatorname{Var}(T) = k \, \mathbb{E}[Z^2] \, \mathbb{E}\Big[\frac1V\Big] = \frac{k}{k - 2} . $$
For $k = 1$ the constant in @eq:sdist-t-density is $\frac{\Gamma(1)}{\sqrt\pi \, \Gamma(1/2)} = \frac1\pi$, and $f_1(t) = \frac{1}{\pi(1 + t^2)}$: the law $t(1)$ is the Cauchy law of P1 (@def:cauchy-law), which has no mean. At the other end, $t(k)$ comes close to $\mathcal{N}(0, 1)$.

::: corollary cor:sdist-t-limit (The $t$ law tends to the normal law)
Let $T_k \sim t(k)$. Then $\mathbb{P}(T_k \le x) \to \Phi(x)$ for each real $x$ as $k \to \infty$.
:::

::: proof
Write $T_k = \frac{Z}{\sqrt{V/k}}$ as in @def:sdist-t. Given $V = v$, the variable $Z$ is still standard normal, since it is independent of $V$. So $\mathbb{P}(T_k \le x \mid V = v) = \mathbb{P}(Z \le x\sqrt{v/k}) = \Phi(x\sqrt{v/k})$, and the tower rule (@thm:tower-rule) gives $\mathbb{P}(T_k \le x) = \mathbb{E}[\Phi(x\sqrt{V/k})]$.

Fix $x$ and $\varepsilon > 0$. The function $u \mapsto \Phi(x\sqrt u)$ is continuous at $u = 1$, so there is $\delta > 0$ with $|\Phi(x\sqrt u) - \Phi(x)| < \varepsilon$ when $|u - 1| < \delta$. The difference is at most 1 for every $u$. Hence
$$ |\mathbb{P}(T_k \le x) - \Phi(x)| \le \mathbb{E}\big[|\Phi(x\sqrt{V/k}) - \Phi(x)|\big] \le \varepsilon + \mathbb{P}\Big(\Big|\frac Vk - 1\Big| \ge \delta\Big) \le \varepsilon + \frac{2}{k\delta^2} , $$
by Chebyshev's inequality (@thm:chebyshev-inequality) with $\operatorname{Var}(\frac Vk) = \frac{2k}{k^2}$ from @prop:sdist-chi-squared-mgf. The right side is less than $2\varepsilon$ for all large $k$.
:::

@fig:sdist-t-densities compares the densities. In the middle the curves are close for $k \ge 10$. In the tails they differ by large factors, and the log scale of the right panel shows it: $\mathbb{P}(T > 3)$ is 0.102 for $k = 1$, 0.0288 for $k = 3$, 0.0067 for $k = 10$ and 0.00135 for the normal law.

::: figure fig:sdist-t-densities {fig=p2-sdist-t-densities width=1}
Left: the densities of $t(1)$, $t(3)$, $t(10)$ and $\mathcal{N}(0, 1)$. The $t$ densities are lower at 0 and higher in the tails. Right: the upper tail $\mathbb{P}(T > x)$ for $0 \le x \le 6$ on a log scale. The normal tail falls like $e^{-x^2/2}$, the $t(k)$ tail like $x^{-k}$.
:::

## The studentized mean

::: corollary cor:sdist-t-normal-sample (The studentized mean of a normal sample)
Let $X_1, \ldots, X_n$ be i.i.d. $\mathcal{N}(\mu, \sigma^2)$ with $n \ge 2$. Then
$$ \frac{\sqrt n \, (\overline{X} - \mu)}{S} \sim t(n - 1) . $$ {#eq:sdist-studentized}
:::

::: proof
Put $Z = \frac{\sqrt n(\overline{X} - \mu)}{\sigma}$ and $V = \frac{(n - 1)S^2}{\sigma^2}$. By @thm:sdist-normal-sample, $Z \sim \mathcal{N}(0, 1)$ and $V \sim \chi^2(n - 1)$, and they are independent, since $Z$ is a function of $\overline{X}$ and $V$ of $S^2$. So $\frac{Z}{\sqrt{V/(n-1)}} \sim t(n - 1)$. In this ratio $\sigma$ cancels:
$$ \frac{Z}{\sqrt{V/(n - 1)}} = \frac{\sqrt n(\overline{X} - \mu)/\sigma}{S/\sigma} = \frac{\sqrt n(\overline{X} - \mu)}{S} . $$
:::

The quantity in @eq:sdist-studentized is the **studentized mean**: the error of the mean divided by its estimated standard error $\frac{S}{\sqrt n}$. It is not a statistic, since it contains $\mu$, but its law does not depend on $\mu$ or $\sigma$. This makes it the pivot of the confidence interval for $\mu$ in Chapter 5 and of the $t$ test in Chapter 6. With the upper point $t_{k,\alpha}$, defined by $\mathbb{P}(T > t_{k,\alpha}) = \alpha$ for $T \sim t(k)$, and the symmetry of the law,
$$ \mathbb{P}\Big(\Big|\frac{\sqrt n(\overline{X} - \mu)}{S}\Big| \le t_{n-1,\alpha/2}\Big) = 1 - \alpha . $$
The points $t_{k,0.025}$ are 12.706, 4.303, 2.571, 2.042 and 1.984 for $k = 1, 2, 5, 30, 100$, and they decrease to $z_{0.025} = 1.960$, as @cor:sdist-t-limit says.

::: example ex:sdist-sleep (Student's sleep data)
The front matter told the story of the data that Gosset used in 1908: ten patients slept on average 1.58 hours more under one drug than under the other, and the ten differences had $s = 1.23$ hours. If the drugs act the same, the differences are a sample from $\mathcal{N}(0, \sigma^2)$, and by @cor:sdist-t-normal-sample the studentized mean
$$ t = \frac{\sqrt{10} \cdot 1.58}{1.23} = 4.06 $$
is a value of $t(9)$. The probability that $|T| \ge 4.06$ for $T \sim t(9)$ is 0.0028, so the difference is hard to explain by chance. The normal law would give $\mathbb{P}(|Z| \ge 4.06) \approx 0.00005$, fifty times smaller: with ten numbers, the normal law exaggerates the evidence.
:::

::: pitfall pit:sdist-t-not-z (Do not use 1.96 for small samples)
With $n = 5$ and the rule "the mean is within $1.96 \frac{S}{\sqrt n}$ of $\mu$", the true probability of an error is $\mathbb{P}(|T| > 1.96) = 0.122$ for $T \sim t(4)$, not 0.05. With $n = 10$ it is 0.082. The right multiplier is $t_{n-1,0.025}$: 2.776 for $n = 5$ and 2.262 for $n = 10$. The difference matters below about 30 observations, where $t_{29,0.025} = 2.045$.
:::

## The brewer and the statistician

William Sealy Gosset joined Guinness in Dublin in 1899 and worked for the company until his death in 1937, from 1935 in London. He published his statistical papers under the pen name "Student" [@hanley2008]. His paper of 1908 worked with $z = \frac{\overline{x} - \mu}{s}$, where $s$ had the divisor $n$, so that $t = z\sqrt{n - 1}$. He found the moments of $s^2$, fitted them with a curve of Pearson's type III, which is the chi-squared law, argued that $\overline{x}$ and $s$ are uncorrelated, and derived the density of $z$, proportional to $(1 + z^2)^{-n/2}$. The argument was not a full proof, and Gosset checked the result by a simulation: he wrote the heights and finger lengths of 3000 criminals on cards, shuffled them, and formed 750 samples of 4 [@hanley2008; @student1908].

Ronald Fisher sent Gosset a complete proof in 1912. It used the geometry of the sample space of this chapter: the sample is a point of $\mathbb{R}^n$, the normal density is constant on spheres, and the ratio is constant on cones around the line of $\mathbf{1}$. Fisher published the argument in 1915 [@fisher1915], and @exr:sdist-fisher-geometry follows it. Gosset introduced the letter $t$ in letters of the early 1920s, for the form with $\sqrt{n - 1}$ that Fisher preferred, and Fisher's book of 1925 spread the tables of $t$ to the users of statistics [@miller2026s; @fisher1925].

::: check chk:sdist-t
1. Let $T \sim t(10)$. Use $t_{10,0.025} = 2.228$ to find $\mathbb{P}(-2.228 \le T \le 2.228)$ and $\mathbb{P}(T < -2.228)$.
2. Lan measures 9 bottles: $\overline{x} = 502.1$ ml and $s = 2.4$ ml. Compute the studentized mean for $\mu = 500$, and compare it with $t_{8,0.025} = 2.306$.
3. Why does $t(2)$ have no variance, although it has a mean?
:::
