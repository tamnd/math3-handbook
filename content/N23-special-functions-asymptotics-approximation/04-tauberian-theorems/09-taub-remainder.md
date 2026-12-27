---
title: What the theorem does not give
---

## No rate

@thm:taub-prime-number says that $\psi(x) - x$ is small compared with $x$. It does not say how small. This is not a defect of the presentation. In the proof of Wiener's theorem we replace a function $g$ by $k * u$ with an error $\varepsilon$, and nothing is said about the size of $\lVert u \rVert_1$ as $\varepsilon \to 0$. This size depends on how close $\hat k$ comes to 0, and for the kernel $K$ of @sec:taub-prime we know only that $\hat K$ has no zero. So a rate for primes needs more information about $\zeta$ than the statement that it has no zero on the line.

## An equivalent statement

Many statements follow from $\psi(x) \sim x$. The best known is about the Möbius function. Let $\mu(1) = 1$, let $\mu(n) = (-1)^r$ if $n$ is a product of $r$ different primes, and let $\mu(n) = 0$ if the square of a prime divides $n$. The sum of its values shows whether the squarefree numbers with an even number of prime factors are as frequent as those with an odd number.

::: proposition prop:taub-mobius (The sum of the Möbius function) {lean="none: Mathlib has no bound for the sums of the Möbius function"}
Let $M(x) = \sum_{n \le x} \mu(n)$. Then $M(x)/x \to 0$ as $x \to \infty$.
:::

::: proof
We use $\psi(x) \sim x$. The function $\Lambda$ is connected with $\mu$ by an identity with the factor $\ln n$. We add this identity over $n \le x$, and at the end we remove the logarithm.

*Step 1.* For each $n \ge 1$,
$$ \sum_{d \mid n} \mu(d) \, \Lambda \Big( \frac nd \Big) = -\mu(n) \ln n . $$ {#eq:taub-mobius-identity}
The terms that are not 0 have $\frac nd = p^j$ for a prime $p$ with $j \ge 1$. So the left side is $\sum_p \ln p \sum_{j=1}^{a} \mu(\frac{n}{p^j})$, where $p$ runs through the primes that divide $n$ and $p^a$ is the largest power of $p$ that divides $n$. If $n$ is squarefree, then each $a$ is 1 and $\mu(\frac np) = -\mu(n)$. The sum is $-\mu(n) \sum_p \ln p = -\mu(n) \ln n$. If $n$ is not squarefree, the right side is 0. Let $n = p^a m$, where $p$ does not divide $m$. For $a \ge 2$ only $j = a$ and $j = a - 1$ can give nonzero terms, and they are $\mu(m) + \mu(pm) = 0$. For $a = 1$ the only term is $\mu(m)$, and $m$ is not squarefree, so it is 0.

*Step 2.* Let $R(y) = \psi(y) - \lfloor y \rfloor$. We add @eq:taub-mobius-identity over $n \le x$, with $n = de$, and get
$$ \sum_{n \le x} \mu(n) \ln n = -\sum_{d \le x} \mu(d) \psi \Big( \frac xd \Big) = -\sum_{d \le x} \mu(d) \Big\lfloor \frac xd \Big\rfloor - \sum_{d \le x} \mu(d) R \Big( \frac xd \Big) , \qquad x \ge 1 . $$
The sum $\sum_{d \mid n} \mu(d)$ is 1 for $n = 1$ and 0 for $n > 1$, because for $n > 1$ we can pair each squarefree $d$ that does not contain a fixed prime $p \mid n$ with $pd$. We add over $n \le x$, and see that the sum with $\lfloor \frac xd \rfloor$ is 1.

By @lem:taub-chebyshev, $|R(y)| \le 3y$ for $y > 0$. By @thm:taub-prime-number, for each $\varepsilon > 0$ there is $Y \ge 1$ with $|R(y)| \le \varepsilon y$ for $y \ge Y$. For $x \ge Y$ we split the last sum at $d = \frac xY$. With $\sum_{d \le x} \frac1d \le 1 + \ln x$ and $\sum_{x/Y < d \le x} \frac1d \le 1 + \ln Y$,
$$ \Big| \sum_{n \le x} \mu(n) \ln n \Big| \le 1 + \varepsilon x (1 + \ln x) + 3x (1 + \ln Y) . $$

*Step 3.* We compare with $M(x) \ln x$. Since $\ln \frac xt$ decreases in $t$,
$$ \Big| M(x) \ln x - \sum_{n \le x} \mu(n) \ln n \Big| \le \sum_{n \le x} \ln \frac xn \le \int_0^x \ln \frac xt \, dt = x . $$
So the upper limit of $\frac{|M(x)|}{x}$ as $x \to \infty$ is at most $\varepsilon$, and $\varepsilon$ is arbitrary.
:::

| $x$ | $10^2$ | $10^3$ | $10^4$ | $10^5$ | $10^6$ |
| --- | --- | --- | --- | --- | --- |
| $M(x)$ | $1$ | $2$ | $-23$ | $-48$ | $212$ |

::: remark rem:taub-mobius-converse (The opposite direction)
The statement $M(x) = o(x)$ also implies $\psi(x) \sim x$, and the proof uses only elementary sums [@montgomeryvaughan2007, Section 8.1]. So the two statements are called equivalent. Both are also equivalent to $\sum \frac{\mu(n)}{n} = 0$. In @exr:taub-mobius-sum we prove this equation, not from $M(x) = o(x)$, but from a Tauberian theorem for Lambert's method.
:::

## Error terms and regions without zeros

This part states results and proves none of them. They describe the knowledge on December 27, 2026. A bound for $\psi(x) - x$ comes from a region to the left of the line $\operatorname{Re} s = 1$ in which $\zeta$ has no zero. We write $s = \sigma + i\tau$ with $|\tau| \ge 3$.

- *The classical region.* There is a constant $C > 0$ such that $\zeta$ has no zero with $\sigma \ge 1 - \frac{C}{\ln |\tau|}$. It goes back to de la Vallée Poussin [@vallee1899], and it gives $\psi(x) - x = O \big( x \, e^{-C' \sqrt{\ln x}} \big)$ with a constant $C' > 0$. Mossinghoff, Trudgian and Yang proved in 2024 that $C = \frac{1}{5.558691}$ is allowed [@mossinghofftrudgianyang2024].
- *The region of Vinogradov and Korobov.* It was found in 1958 [@vinogradov1958; @korobov1958], and it is the best shape with a refereed proof for large $|\tau|$. Ford gave a form with explicit constants [@ford2002b]. The paper of 2024 has $\sigma \ge 1 - \frac{1}{55.241 \, (\ln |\tau|)^{2/3} (\ln \ln |\tau|)^{1/3}}$ [@mossinghofftrudgianyang2024]. The error in the prime number theorem becomes $O \big( x \exp( -C'' (\ln x)^{3/5} (\ln \ln x)^{-1/5} ) \big)$ with a constant $C'' > 0$.
- *Zeros up to a height.* All zeros of $\zeta$ with $0 < \sigma < 1$ and $0 < \tau \le 3 \cdot 10^{12}$ have $\sigma = \frac12$, by a rigorous computation of Platt and Trudgian [@platttrudgian2021].

The next claims are in preprints. None of them is refereed on December 27, 2026, and nothing in this chapter depends on them.

- Bellotti, Trudgian and Yang (March 23, 2026) claim the classical region with $C = \frac{1}{4.896}$ for $|\tau| \ge 3$ [@bellottitrudgianyang2026].
- Fiori and Jaskari (September 19, 2026, second version of October 8, 2026) claim an explicit bound of the kind of Vinogradov and Korobov for $|\psi(x) - x|$, for all $x \ge 21$ [@fiorijaskari2026].
- A preprint of OpenAI, dated September 30, 2026, claims that $\zeta$ has no zero with $\sigma > \frac78$ [@openai2026m]. A later preprint of OpenAI, dated December 11, 2026, claims the Riemann hypothesis, that is, that $\zeta$ has no zero with $\sigma > \frac12$ [@openai2026da].

If a half-plane $\sigma > \beta$ with $\beta < 1$ has no zeros, then $\psi(x) - x = O(x^{\beta + \varepsilon})$ for each $\varepsilon > 0$, with a constant that depends on $\varepsilon$ and $\beta$. No region of this kind has a refereed proof.

::: check chk:taub-remainder
1. Check @eq:taub-mobius-identity for $n = 6$, $n = 12$ and $n = 8$.
2. Let $Q(x)$ be the number of squarefree $n \le x$. Deduce from @prop:taub-mobius and @ex:taub-squarefree that the squarefree $n \le x$ with an even number of prime factors have the number $(\frac{3}{\pi^2} + o(1)) x$.
3. Suppose that $|\psi(y) - y| \le \varepsilon y$ for all $y \ge Y$. Which bound for $|M(x)|/x$ follows from the proof as $x \to \infty$?
:::
