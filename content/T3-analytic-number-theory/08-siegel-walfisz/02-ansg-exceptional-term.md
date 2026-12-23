---
title: Progressions with one bad term
---

## A world with a zero at 0.99

Suppose for a moment that $L(s, \chi_1)$ has the zero $\beta_1 = 0.99$ for some real character $\chi_1$ modulo $q$. No such zero is known, and nobody expects one. In the explicit formula for $\psi(x, \chi_1)$ it gives the term $-\frac{x^{0.99}}{0.99}$. All other zeros of all characters modulo $q$ are farther from $1$, and we leave them out here. By orthogonality the class $a$ then gets
$$ \frac{x}{\varphi(q)} \Big( 1 - \chi_1(a) \, \frac{x^{-0.01}}{0.99} \Big) . $$ {#eq:ansg-model}
For $x = 10^{10}$ we have $\frac{x^{-0.01}}{0.99} = 0.8024$. The classes with $\chi_1(a) = 1$ get $0.198$ of their share, and the classes with $\chi_1(a) = -1$ get $1.802$ of it. At $x = 10^{100}$ the numbers are $0.899$ and $1.101$. @fig:ansg-bad-term shows how slowly the two halves come together.

::: figure fig:ansg-bad-term {fig=t3-ansg-bad-term width=0.85}
What an assumed zero $\beta_1 = 0.99$ would do. The curves show the main term of a class divided by its share $\frac{x}{\varphi(q)}$: for $\chi_1(a) = -1$ (dashed) and for $\chi_1(a) = 1$ (solid). Without the zero both would be the dotted line. No zero of this kind is known.
:::

## The theorem

The theorem says that this picture is complete: at most one term of this kind is there, and all the rest is a small error. Its error term has a constant $\kappa$ in the exponent, and we choose it once for the whole chapter.

::: theorem thm:ansg-exceptional (Primes in progressions with an exceptional zero)
There is a constant $\kappa > 0$ with the following property. Let $x \ge 2$, $1 \le q \le e^{\sqrt{\log x}}$ and $\gcd(a, q) = 1$.

1. If there is no exceptional zero modulo $q$, then
$$ \psi(x; q, a) = \frac{x}{\varphi(q)} + O\big( x e^{-\kappa \sqrt{\log x}} \big) . $$ {#eq:ansg-no-exception}
2. If $\beta_1$ is the exceptional zero modulo $q$ and $\chi_1$ is its character, then
$$ \psi(x; q, a) = \frac{x}{\varphi(q)} - \frac{\chi_1(a)}{\varphi(q)} \cdot \frac{x^{\beta_1}}{\beta_1} + O\big( x e^{-\kappa \sqrt{\log x}} \big) . $$ {#eq:ansg-exceptional}

The constant $\kappa$ and the constants in the error terms are absolute, and they can be computed.
:::

::: proof
*The order of the choices.* First comes the constant $c$ of @def:anzr-exceptional. It decides which zeros are exceptional. Then $\kappa_0 \le \frac12$ is the constant in the exponent of @thm:anxf-prime-number-error. We put
$$ \kappa = \min\Big( \frac c8 , \frac{\kappa_0}{2} \Big) . $$ {#eq:ansg-kappa}
At last $x$ and $q$ are given, and the height of the zeros is $T = e^{\sqrt L}$ with $L = \log x$. The constants in the error terms do not depend on $x$, $q$ and $a$. We may assume $L \ge 1$, since for $x < e$ all terms are bounded. Then $2 \le T \le x$.

*Characters.* By @eq:anch-orthogonality-chi
$$ \psi(x; q, a) = \frac{1}{\varphi(q)} \sum_{\chi} \overline{\chi(a)} \, \psi(x, \chi) , $$ {#eq:ansg-average}
where $\chi$ runs over the $\varphi(q)$ characters modulo $q$. So $\psi(x; q, a)$ is an average with factors of absolute value $1$. If each $\psi(x, \chi)$ has an error of at most $E$, the average has an error of at most $E$.

*The principal character.* By part 3 of @thm:anxf-explicit-l and by @thm:anxf-prime-number-error
$$ \psi(x, \chi_0) = \psi(x) + O(\log q \log x) = x + O\big( x e^{-\kappa_0 \sqrt L} \big) + O(L^{3/2}) . $$
This gives the main term and an error of the claimed size.

*The other characters.* Let $\chi \neq \chi_0$. We use @eq:anxf-explicit-l-short. Since $\log(qx) \le 2L$, its error is
$$ O\big( L^2 \, x e^{-\sqrt L} + \sqrt{x L} \big) = O\big( x e^{-\kappa \sqrt L} \big) . $$
This formula also holds if $\chi$ is not primitive: the extra term $O(\log q \log x)$ of @eq:anxf-imprimitive is a part of its error.

Its sum runs over the zeros with $|\gamma_\rho| \le T$, but without those that have $|\gamma_\rho| \le 1$ and $\beta_\rho < \frac12$. The mirror image $1 - \beta_1$ of an exceptional zero is one of the omitted zeros. The proof of @thm:anxf-explicit-l has already paid for it with $2 \sqrt x$.

*The zeros that are not exceptional.* The nontrivial zeros of $L(s, \chi)$ are zeros of $L(s, \chi)$ itself, whether $\chi$ is primitive or not. So @thm:anzr-characters for the modulus $q$ applies to them. Since $q (T + 2) \le 2q T \le 2 e^{2 \sqrt L}$, we have $\log(q (|\gamma_\rho| + 2)) \le 3 \sqrt L$. Hence
$$ \beta_\rho \le 1 - \frac{c}{3 \sqrt L} , \qquad |x^\rho| \le x e^{-\frac c3 \sqrt L} . $$ {#eq:ansg-other-zeros}
By @eq:anxf-unit-interval-l there are $O(\log q (n + 2))$ zeros with $n \le |\gamma_\rho| < n + 1$. Those of the sum with $|\gamma_\rho| \le 1$ have $\frac{1}{|\rho|} \le 2$. So over the zeros of the sum
$$ \sum \frac{1}{|\rho|} = O\Big( \log 2q + \sum_{1 \le n \le T} \frac{\log q (n + 2)}{n} \Big) = O(L) . $$ {#eq:ansg-inverse-sum}
Together these zeros add $O\big( L x e^{-\frac c3 \sqrt L} \big)$. Since $\kappa < \frac c3$, the factor $L$ goes into the exponential, and this is $O\big( x e^{-\kappa \sqrt L} \big)$.

*The exceptional zero.* By @thm:anzr-characters at most one of the characters modulo $q$ has an exceptional zero, and this zero is simple. It is larger than $\frac12$, so it is in the sum for its character $\chi_1$. There it adds $-\frac{x^{\beta_1}}{\beta_1}$. In @eq:ansg-average this term gets the factor $\frac{\overline{\chi_1(a)}}{\varphi(q)} = \frac{\chi_1(a)}{\varphi(q)}$, because $\chi_1$ is real.
:::

The error does not contain a factor $\frac{1}{\varphi(q)}$. So the theorem has a content only if $\varphi(q)$ is smaller than $e^{\kappa \sqrt{\log x}}$. With $\kappa \le \frac{c}{8} < \frac{1}{32000}$ this is a small range for all $x$ that you will ever write down. As in Chapter 7, the shape of the error for $x \to \infty$ is the point.

## Only one family of moduli is bad

Page's theorem says more. Let $Q = e^{\sqrt{\log x}} \ge 3$. By @thm:anzr-page there is at most one primitive character with a modulus $q_1 \le Q$ and with a real zero $\beta > 1 - \frac{c}{2 \log Q}$. If $q \le Q$ is not a multiple of this $q_1$, then an exceptional zero modulo $q$ belongs to another primitive character. It satisfies $\beta_1 \le 1 - \frac{c}{2 \sqrt{\log x}}$, and the second term of @eq:ansg-exceptional is at most
$$ 2 x^{\beta_1} \le 2 x e^{- \frac c2 \sqrt{\log x}} . $$ {#eq:ansg-page-term}
This is a part of the error term. So for each $x$ the formula @eq:ansg-no-exception holds for all moduli $q \le e^{\sqrt{\log x}}$, except perhaps for the multiples of one number $q_1$. All constants here are effective. This is often enough, for example if one adds the errors over many moduli. But a theorem on every single modulus must do something about $q_1$.

::: check chk:ansg-exceptional-term
1. Add the main terms of @eq:ansg-exceptional over all $a$ with $\gcd(a, q) = 1$. What becomes of the bad term?
2. Where in the proof do the zeros of $L(s, \chi)$ on the line $\sigma = 0$ appear, if $\chi$ is not primitive?
3. Let $\beta_1$ be exceptional modulo $q$. For which $x$ is $x^{\beta_1 - 1} = \frac{1}{10}$?
:::
