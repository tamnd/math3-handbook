---
title: The formula for a character
---

For the primes in a progression we need the sums $\psi(x, \chi) = \sum_{n \le x} \chi(n) \Lambda(n)$. The road is the same as for $\psi(x)$, with $-\frac{L'}{L}(s, \chi)$ in place of $-\frac{\zeta'}{\zeta}(s)$. For $\chi \neq \chi_0$ there is no pole at $1$, so there is no main term $x$. But three details need care, since the constants must not depend on $q$.

- *The character is not primitive.* Then it is induced by a primitive character $\chi^*$, and $\psi(x, \chi)$ and $\psi(x, \chi^*)$ differ only in the powers of the primes $p$ that divide $q$. A prime $p$ has at most $\frac{\log x}{\log p}$ powers up to $x$, each with the weight $\log p$. There are $O(\log q)$ such primes, so
$$ |\psi(x, \chi) - \psi(x, \chi^*)| \le \sum_{p \mid q} \log x = O(\log q \log x) . $$ {#eq:anxf-imprimitive}
- *The point $0$.* An even primitive character has $L(0, \chi) = 0$. So the function $\frac{L'}{L}(s, \chi) \frac{x^s}{s}$ has a double pole at $0$.
- *A zero near $0$.* If $\beta_1$ is an exceptional zero (@def:anzr-exceptional), then $1 - \beta_1$ is also a zero, close to $0$. The term $\frac{x^\rho}{\rho}$ is then large, and something must cancel it.

In this section the nontrivial zeros of $L(s, \chi)$ are those of the primitive character $\chi^*$. They have $0 < \beta_\rho < 1$ by @thm:anzr-characters, @thm:anpr-nonvanishing and the symmetry.

::: theorem thm:anxf-explicit-l (Explicit formula for a character)
Let $q \ge 1$, let $\chi$ be a character modulo $q$, and let $2 \le T \le x$. The sums run over the nontrivial zeros of $L(s, \chi)$ with their orders. All constants are absolute.

1. For $\chi \neq \chi_0$
$$ \psi(x, \chi) = - \sum_{|\gamma_\rho| \le T} \frac{x^\rho}{\rho} + \sum_{|\gamma_\rho| \le 1} \frac1\rho + O\Big( \frac{x \log^2(qx)}{T} \Big) . $$ {#eq:anxf-explicit-l}
2. For $\chi \neq \chi_0$ let $\sum'$ be the sum over $|\gamma_\rho| \le T$ without the zeros that have both $|\gamma_\rho| \le 1$ and $\beta_\rho < \frac12$. Then
$$ \psi(x, \chi) = - {\sum_{|\gamma_\rho| \le T}}' \frac{x^\rho}{\rho} + O\Big( \frac{x \log^2(qx)}{T} + \sqrt x \log q \Big) . $$ {#eq:anxf-explicit-l-short}
3. For the principal character $\psi(x, \chi_0) = \psi(x) + O(\log q \log x)$.
:::

::: proof
Part 3 follows from @eq:anxf-imprimitive, with the constant function $1$ in the role of $\chi^*$. The plan for part 1 is the proof of @thm:anxf-explicit, but with a left side at $\sigma = -\frac12$. For $T \le x$ the error in @eq:anxf-imprimitive is $O\big( \frac{x \log^2(qx)}{T} \big)$. So we may assume that $\chi$ is primitive modulo $q > 1$.

*Perron.* Since $|\chi(n) \Lambda(n)| \le \Lambda(n)$, the error in Perron's formula with $b = 1 + \frac{1}{\log x}$ is not larger than in @ex:anxf-psi-perron. For $T \le x$ this is $O\big( \frac{x \log^2 x}{T} \big)$. The step from $\psi_0(x, \chi)$ to $\psi(x, \chi)$ costs $O(\log x)$, which is smaller.

*The height.* By @eq:anxf-unit-interval-l there are $O(\log qT)$ zeros with $T - 1 \le |\gamma_\rho| \le T + 2$. As in @lem:anxf-good-heights we find a $T_1 \in [T, T + 1]$ that has a distance of at least $\frac{c}{\log qT}$ from all numbers $|\gamma_\rho|$. By @eq:anxf-local-sum-l then $\frac{L'}{L}(s, \chi) = O(\log^2 qT)$ for $t = \pm T_1$ and $\sigma \ge -\frac12$. The two horizontal sides give $O\big( \frac{x \log^2(qT)}{T \log x} \big)$.

*The left side.* Every zero has a distance of at least $\frac12$ from the line $\sigma = -\frac12$. So $\frac{L'}{L} = O(\log(q(|t| + 2)))$ there, and the integral is $O\big( x^{-1/2} \log(qT) \log T \big)$.

*The residues.* A zero $\rho$ gives $-\frac{x^\rho}{\rho}$. For the step from $T_1$ to $T$ we leave out $O(\log qT)$ terms of size at most $\frac xT$. Now let $s \to 0$ in @eq:anxf-local-sum-l:
$$ \frac{L'}{L}(s, \chi) = \frac{1 - a}{s} + b_0 + O_\chi(|s|) , \qquad b_0 = - \sum_{|\gamma_\rho| \le 1} \frac1\rho + O(\log q) . $$ {#eq:anxf-b-zero}
Since $\frac{x^s}{s} = \frac1s + \log x + \dots$, the residue of $-\frac{L'}{L}(s, \chi) \frac{x^s}{s}$ at $0$ is $-b_0 - (1 - a) \log x$. This gives the second sum in part 1. The rest is $O(\log qx)$, which is $O\big( \frac{x \log^2(qx)}{T} \big)$.

*Part 2.* Take first a zero with $|\gamma_\rho| \le 1$ and $\beta_\rho < \frac12$. We put its two terms together:
$$ \Big| \frac{x^\rho - 1}{\rho} \Big| = \Big| \int_1^x u^{\rho - 1} \, du \Big| \le \int_1^x \frac{du}{\sqrt u} \le 2 \sqrt x . $$
There are $O(\log q)$ such zeros. For the other zeros with $|\gamma_\rho| \le 1$ we have $\frac{1}{|\rho|} \le 2$, so the sum of these $\frac1\rho$ is also $O(\log q)$.
:::

The proof of part 2 answers the question about the zero near $0$. For $\rho = 1 - \beta_1$ the two large terms $-\frac{x^\rho}{\rho}$ and $\frac1\rho$ cancel up to $2 \sqrt x$. But the exceptional zero $\beta_1$ itself stays in the sum. Its term $-\frac{x^{\beta_1}}{\beta_1}$ has almost the size of $x$. Chapter 8 must live with this term.

For a primitive character there is also an exact formula. For $\chi_{-4}$, which is odd, the trivial zeros are $-1, -3, -5, \dots$, and
$$ \psi_0(x, \chi_{-4}) = - \sum_\rho \frac{x^\rho}{\rho} - \frac{L'}{L}(0, \chi_{-4}) + \tfrac12 \log \frac{x + 1}{x - 1} , \qquad \frac{L'}{L}(0, \chi_{-4}) = 0.7832\ldots $$ {#eq:anxf-minus-four}

| $x$ | $\psi(x, \chi_{-4})$ | $0$ pairs | $10$ pairs | $50$ pairs |
| --- | --- | --- | --- | --- |
| $20.5$ | $-0.2806$ | $-0.7344$ | $-0.4165$ | $-0.2640$ |
| $50.5$ | $-1.3130$ | $-0.7634$ | $-1.1205$ | $-0.9282$ |
| $1000.5$ | $-8.7134$ | $-0.7822$ | $-5.4711$ | $-7.3523$ |

::: check chk:anxf-characters
1. What is $\psi(x, \chi_0) - \psi(x)$ for $q = 6$ and $x = 10$?
2. Which term of @eq:anxf-explicit-l comes from the point $0$ for an odd character?
3. Why do we not write $O(\sqrt x \log q)$ for the whole sum over the zeros with $|\gamma_\rho| \le 1$?
:::
