---
title: The whole plane
---

Our proofs used $\zeta_K(s)$ only for $\operatorname{Re} s > 1 - \frac1n$. The function exists in the whole plane, and it has a symmetry. This section states facts without proof and one conjecture. Nothing later in this volume rests on them.

## The functional equation

For a number field $K$ with signature $(r_1, r_2)$ put
$$ \Lambda_K(s) = \lvert d_K\rvert^{s/2}\bigl(\pi^{-s/2}\,\Gamma(\tfrac s2)\bigr)^{r_1}\bigl((2\pi)^{-s}\,\Gamma(s)\bigr)^{r_2}\,\zeta_K(s) . $$
There is one factor for each real embedding and one for each pair of complex embeddings.

::: theorem thm:dzet-functional-equation (Hecke) {lean="none: the functional equation of the Dedekind zeta function needs the theta function argument of Hecke, which Mathlib does not have"}
The function $\zeta_K$ extends to a holomorphic function on $\mathbb{C} \setminus \{1\}$, and
$$ \Lambda_K(s) = \Lambda_K(1 - s) . $$ {#eq:dzet-functional-equation}
:::

We state this theorem without proof [@hecke1917; @neukirch1999]. For $K = \mathbb{Q}$ it is the functional equation of $\zeta(s)$. The equation moves the pole at $s = 1$ to the point $s = 0$, and there the class number formula has its shortest form.

::: example ex:dzet-at-zero (The formula at $s = 0$)
Let $s \to 0$. By @eq:dzet-functional-equation and the residue at $1$, with $\Gamma(\frac12) = \sqrt\pi$,
$$ \Lambda_K(s) \sim \lvert d_K\rvert^{1/2}(2\pi)^{-r_2} \cdot \frac{h_K\kappa_K}{-s} = -\frac{2^{r_1}h_KR_K}{w_K} \cdot \frac1s . $$
On the other side $\Gamma(\frac s2) \sim \frac2s$ and $\Gamma(s) \sim \frac1s$, so $\Lambda_K(s) \sim 2^{r_1}s^{-r_1-r_2}\zeta_K(s)$. Hence
$$ \zeta_K(s) \sim -\frac{h_KR_K}{w_K}\,s^{r_1+r_2-1} . $$ {#eq:dzet-at-zero}
The discriminant and all powers of $\pi$ are gone. The order of the zero is the rank of the group of units. For $K = \mathbb{Q}$ we get $\zeta(0) = -\frac12$.
:::

## Values at other integers

::: example ex:dzet-value-two (The value at $2$ for $\mathbb{Q}(\sqrt5)$)
Here $\zeta_K(2) = \zeta(2)L(2, \chi_5)$ with $\zeta(2) = \pi^2/6$. We use one series without proof: for $0 \leq x \leq 1$ the sum of $\cos(2\pi mx)/m^2$ over $m \geq 1$ is $\pi^2(x^2 - x + \frac16)$. As in the proof of @thm:dzet-finite-formula, the Gauss sum gives
$$ \sqrt5\,L(2, \chi_5) = \sum_{a=1}^{4}\chi_5(a)\,\pi^2\left(\frac{a^2}{25} - \frac a5 + \frac16\right) = \frac{4\pi^2}{25} . $$
Therefore $\zeta_K(2) = \frac{\pi^2}{6} \cdot \frac{4\pi^2}{25\sqrt5} = \frac{2\pi^4}{75\sqrt5} = 1.1616\ldots$. The functional equation turns this into a rational number, $\zeta_K(-1) = \frac{1}{30}$.
:::

## Zeros and the size of $h_KR_K$

By the Euler product $\zeta_K$ has no zero with $\operatorname{Re} s > 1$. The *generalized Riemann hypothesis* is the conjecture that every zero $s$ of $\zeta_K$ with $0 < \operatorname{Re} s < 1$ has $\operatorname{Re} s = \frac12$, for each number field $K$. As of December 2026 it has no refereed proof, not even for $K = \mathbb{Q}$. A preprint of OpenAI, dated December 11, 2026, claims it for every number field [@openai2026da]. It is not refereed at the time of writing, and this chapter does not use it. Programs for class groups use the hypothesis (Chapter 6).

The class number formula compares $h_KR_K$ with $\sqrt{\lvert d_K\rvert}$. The residue is the quotient, up to $w_K$ and powers of $2$ and $\pi$, and under the condition below its logarithm is small against $\log\sqrt{\lvert d_K\rvert}$ [@brauer1947a].

::: theorem thm:dzet-brauer-siegel (Brauer and Siegel) {lean="none: Mathlib does not have the theorem of Brauer and Siegel"}
Let $K_1, K_2, \dots$ be Galois extensions of $\mathbb{Q}$ with degrees $n_i$ and discriminants $d_i$ such that $n_i/\log\lvert d_i\rvert \to 0$. Then
$$ \frac{\log(h_{K_i}R_{K_i})}{\log\sqrt{\lvert d_i\rvert}} \longrightarrow 1 . $$
:::

This too is stated without proof. For imaginary quadratic fields $R_K = 1$, and the theorem says that $h(d)$ grows about like $\sqrt{\lvert d\rvert}$. That is Siegel's theorem from @sec:qfld-euler. For real quadratic fields it speaks of $h\log\varepsilon$ only. It leaves open whether infinitely many of them have class number $1$.

::: check chk:dzet-functional-equation
1. For which number fields is $\zeta_K(0) \neq 0$? Find the value for $\mathbb{Q}(i)$.
2. Check the sum $\frac{4}{25}$ in @ex:dzet-value-two.
3. Why does @thm:dzet-brauer-siegel not say that $h(d) \to \infty$ for real quadratic fields?
:::
