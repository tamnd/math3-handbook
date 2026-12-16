---
title: The normal sample
---

We can now prove the fact behind the left panel of @fig:sdist-opening. Let $X_1, \ldots, X_n$ be i.i.d. $\mathcal{N}(\mu, \sigma^2)$. The data vector $\mathbf{X} = (X_1, \ldots, X_n)^{\mathsf T}$ is $\mathcal{N}_n(\mu\mathbf{1}, \sigma^2 I)$: it is $\mu\mathbf{1} + \sigma\mathbf{Z}$ with $\mathbf{Z}$ a standard normal vector. The sample mean and the sample variance are the two parts of the split of $\mathbf{X}$ along the line of $\mathbf{1}$ and its orthogonal complement, which @fig:sdist-helmert drew for $n = 3$.

## The theorem

::: theorem thm:sdist-normal-sample (The mean and the variance of a normal sample)
Let $X_1, \ldots, X_n$ be i.i.d. $\mathcal{N}(\mu, \sigma^2)$ with $n \ge 2$, and let $\overline{X}$ and $S^2$ be the sample mean and the sample variance. Then

1. $\overline{X} \sim \mathcal{N}(\mu, \frac{\sigma^2}{n})$;
2. $\frac{(n - 1)S^2}{\sigma^2} \sim \chi^2(n - 1)$;
3. $\overline{X}$ and $S^2$ are independent.
:::

::: proof
Write $\mathbf{X} = \mu\mathbf{1} + \sigma\mathbf{Z}$, where $\mathbf{Z} = \frac{\mathbf{X} - \mu\mathbf{1}}{\sigma}$ is a standard normal vector in $\mathbb{R}^n$. Let $P = \frac1n \mathbf{1}\mathbf{1}^{\mathsf T}$, the $n \times n$ matrix with all entries $\frac1n$. It is the projection matrix onto the line spanned by $\mathbf{1}$ (@prop:orth-projection-formula), of rank 1. For any vector $\mathbf{z}$, $P\mathbf{z} = \overline{z}\mathbf{1}$, where $\overline{z}$ is the mean of the components, and $(I - P)\mathbf{z} = \mathbf{z} - \overline{z}\mathbf{1}$ is the vector of deviations.

Apply this to $\mathbf{Z}$. Since $\overline{X} = \mu + \sigma\overline{Z}$ and $X_i - \overline{X} = \sigma(Z_i - \overline{Z})$,
$$ \overline{X} = \mu + \frac{\sigma}{n} \mathbf{1}^{\mathsf T}P\mathbf{Z} , \qquad \frac{(n - 1)S^2}{\sigma^2} = \sum_{i=1}^n (Z_i - \overline{Z})^2 = \lVert (I - P)\mathbf{Z} \rVert^2 . $$
By @thm:sdist-projection-chi-squared with $r = 1$, $\lVert (I - P)\mathbf{Z} \rVert^2 \sim \chi^2(n - 1)$, which is part 2. By the same theorem, $P\mathbf{Z}$ and $(I - P)\mathbf{Z}$ are independent. The mean $\overline{X}$ is a function of $P\mathbf{Z}$ and $S^2$ is a function of $(I - P)\mathbf{Z}$, so they are independent (@prop:jd-functions-independent). This is part 3. Part 1 follows from @thm:sdist-mvn-affine, since $\overline{X} = \frac1n \mathbf{1}^{\mathsf T}\mathbf{X}$ is a linear function of a normal vector, with the mean and the variance of @prop:sdist-mean-of-mean.
:::

The proof shows where the $n - 1$ comes from. The deviations $X_i - \overline{X}$ are $n$ numbers, but they add to 0, so the vector of deviations lies in the subspace orthogonal to $\mathbf{1}$, of dimension $n - 1$. Its squared length is a sum of $n - 1$ independent squares, written in an orthonormal basis of this subspace. Helmert's matrix of @sec:sdist-orthogonal is one such basis, and @exr:sdist-normal-sample-helmert redoes the proof with it.

By @prop:sdist-chi-squared-mgf, $\frac{(n - 1)S^2}{\sigma^2}$ has the mean $n - 1$, which gives $\mathbb{E}[S^2] = \sigma^2$ again, and the variance $2(n - 1)$, which gives
$$ \operatorname{Var}(S^2) = \frac{\sigma^4}{(n - 1)^2} \cdot 2(n - 1) = \frac{2\sigma^4}{n - 1} . $$ {#eq:sdist-var-s2}
For $n = 10$ the standard deviation of $S^2$ is $\sigma^2\sqrt{2/9} \approx 0.47\sigma^2$. A sample variance from ten points is a rough guide to $\sigma^2$.

::: example ex:sdist-bottles (A machine that fills bottles)
Kenji's machine fills bottles with volumes that are $\mathcal{N}(\mu, \sigma^2)$ with $\sigma = 2$ ml. Each hour he measures $n = 10$ bottles.

1. The probability that $\overline{X}$ is within 1 ml of $\mu$ is $\mathbb{P}(|Z| \le \frac{1}{2/\sqrt{10}}) = 2\Phi(1.581) - 1 \approx 0.886$.
2. Kenji wants a warning limit $c$ for the sample standard deviation $S$ with $\mathbb{P}(S > c) = 0.025$ when the machine works well. By part 2 of the theorem, $\frac{9S^2}{4} \sim \chi^2(9)$, and $\chi^2_{9,0.025} = 19.023$. So $c^2 = \frac{4 \cdot 19.023}{9} = 8.455$ and $c \approx 2.91$ ml.
3. The probability that the mean is within 1 ml of $\mu$ and $S \le 2.91$, both in one hour, is the product $0.886 \cdot 0.975 \approx 0.864$, by part 3. Without the independence we could not multiply.
:::

## Only the normal law has this property

The right panel of @fig:sdist-opening shows that part 3 fails for the exponential law. There, $\operatorname{Cov}(\overline{X}, S^2) = \frac{\mu_3}{n}$, where $\mu_3 = \mathbb{E}[(X - \mu)^3]$ is the third central moment; @exr:sdist-var-s2 asks for a proof. A skewed law has $\mu_3 \ne 0$, so its $\overline{X}$ and $S^2$ are correlated. Symmetric laws have $\mu_3 = 0$, but even for them $\overline{X}$ and $S^2$ are not independent. The independence characterizes the normal law. Eugene Lukacs proved in 1942 that if $X_1, \ldots, X_n$ are i.i.d. with a finite variance, $n \ge 2$, and $\overline{X}$ and $S^2$ are independent, then the law of $X_1$ is normal [@lukacs1942]. Lukacs notes that R. C. Geary had proved this in 1936 under the condition that all moments are finite. We state the result without proof; the proof uses characteristic functions.

::: pitfall pit:sdist-variance-not-robust (The chi-squared law of $S^2$ needs normal data)
For a law with a finite fourth moment and the excess kurtosis $\kappa = \frac{\mathbb{E}[(X - \mu)^4]}{\sigma^4} - 3$, a longer computation of the kind in @prop:sdist-unbiased-s2 gives
$$ \operatorname{Var}(S^2) = \sigma^4 \Big(\frac{2}{n - 1} + \frac{\kappa}{n}\Big) . $$
For normal data $\kappa = 0$ and this is @eq:sdist-var-s2. For exponential data $\kappa = 6$, and with $n = 10$ the variance is $0.82\sigma^4$ instead of $0.22\sigma^4$, almost four times larger. The term $\frac{\kappa}{n}$ does not become small compared with $\frac{2}{n - 1}$ as $n$ grows. So intervals and tests for $\sigma^2$ that use the $\chi^2$ law of part 2 are wrong for laws with heavy tails, even for large samples. The $t$ procedures of the next section for $\mu$ behave much better, as @sec:sdist-large-samples shows.
:::

::: check chk:sdist-normal-sample
1. Let $X_1, \ldots, X_{16}$ be i.i.d. $\mathcal{N}(50, 64)$. Give the laws of $\overline{X}$ and of $\frac{15S^2}{64}$. What are $\mathbb{E}[S^2]$ and $\operatorname{Var}(S^2)$?
2. In the proof, which projection matrix gives the deviations, and what is its trace?
3. Ana says: "For any sample, the mean and the variance are uncorrelated, since they measure different things." Give a law for which she is wrong.
:::
