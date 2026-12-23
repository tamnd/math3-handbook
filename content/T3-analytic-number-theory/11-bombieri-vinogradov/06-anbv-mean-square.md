---
title: The mean square
---

The maximum over the classes looks only at the worst class. What is the mean of the squares over all classes?

## A table first

For $x = 10^6$ we square the errors $\pi(x; q, a) - \frac{\operatorname{li}(x)}{\varphi(q)}$ and add over all classes prime to $q$ and all $q \le Q$. If a class receives its primes like balls that fall at random, then the mean of the square is about the expected number $\frac{\pi(x)}{\varphi(q)}$. The classes modulo $q$ then give $\pi(x)$ together, and all moduli give $Q \pi(x)$.

| $Q$ | Sum of the squares divided by $Q \pi(x)$ | The same for $\psi$, divided by $Q x \log x$ |
| --- | --- | --- |
| 10 | 0.135 | 0.020 |
| 32 | 0.099 | 0.036 |
| 100 | 0.106 | 0.074 |
| 316 | 0.155 | 0.136 |
| 1000 | 0.224 | 0.208 |

The primes are spread more evenly than random balls. The quotient grows with $Q$, and it stays below 1. A bound of this size holds for all $Q$ up to $x$.

::: theorem thm:anbv-bdh (Barban, Davenport and Halberstam)
Let $A > 0$. For all $x \ge 3$ and $1 \le Q \le x$
$$ \sum_{q \le Q} \ \sum_{\substack{a \bmod q \\ \gcd(a, q) = 1}} \Big| \psi(x; q, a) - \frac{x}{\varphi(q)} \Big|^2 = O(Q x \log x) + O_A\Big( \frac{x^2}{(\log x)^A} \Big) . $$ {#eq:anbv-bdh}
The first constant is absolute. For the second one this proof gives no way to compute it.
So the sum is $O_A(Q x \log x)$ for $x (\log x)^{-A} \le Q \le x$.
:::

This is the [[barban-davenport-halberstam-theorem|**Barban-Davenport-Halberstam theorem**]].

::: proof
Let $L = \log x$, and let $V$ be the left side. We put $\psi'(x, \chi) = \psi(x, \chi)$ for $\chi \ne \chi_0$ and $\psi'(x, \chi_0) = \psi(x, \chi_0) - x$.

*Step 1: orthogonality.* By @eq:anbv-class-formula the error in the class $a$ is $\frac{1}{\varphi(q)} \sum_\chi \overline{\chi(a)} \, \psi'(x, \chi)$. We multiply the square out and sum over $a$. By @thm:anch-orthogonality only the pairs of equal characters remain:
$$ \sum_{\substack{a \bmod q \\ \gcd(a, q) = 1}} |E(x; q, a)|^2 = \frac{1}{\varphi(q)} \sum_{\chi \bmod q} |\psi'(x, \chi)|^2 . $$ {#eq:anbv-parseval}

*Step 2: primitive characters.* Put $\psi'(x, 1) = \psi(x) - x$ for the character modulo 1. By @lem:anbv-reduction and $(u + v)^2 \le 2u^2 + 2v^2$ we have $|\psi'(x, \chi)|^2 \le 2 |\psi'(x, \chi^*)|^2 + 2 (\omega(q) L)^2$. The last terms cost at most $2L^2 \sum_{q \le Q} \omega(q)^2 = O(Q L^4)$ in $V$, and this is $O(QxL)$. The other ones we collect by the conductor, as in @eq:anbv-collected. With @lem:anbv-phi-sum
$$ V \le 2C \sum_{r \le Q} \frac{1 + \log(Q/r)}{\varphi(r)} {\sum_{\chi \bmod r}}^{\!\!*} \, |\psi'(x, \chi)|^2 + O(QxL) . $$ {#eq:anbv-square-collected}

*Step 3: small conductors.* Let $R_1 = L^{A + 2}$. For $r \le R_1$ there are at most $\varphi(r)$ characters, and @lem:anbv-small-conductors with $D = A + 2$ bounds each $|\psi'(x, \chi)|^2$ by $O_A(x^2 e^{-\kappa \sqrt L})$. These $r$ cost $O(R_1 (1 + L)) \cdot O_A(x^2 e^{-\kappa \sqrt L}) = O_A(x^2 L^{-A})$.

*Step 4: large conductors.* Take a block $R < r \le 2R$ with $R = 2^i R_1 < Q$. Again $\frac{1}{\varphi(r)} \le \frac1R \cdot \frac{r}{\varphi(r)}$. The large sieve for characters (@thm:anls-multiplicative) with $a_n = \Lambda(n)$ and $\sum_{n \le x} \Lambda(n)^2 \le 4xL$ gives
$$ \sum_{R < r \le 2R} \frac{1}{\varphi(r)} {\sum_{\chi \bmod r}}^{\!\!*} \, |\psi(x, \chi)|^2 \le \frac1R (x + 4R^2) \cdot 4xL = 4xL \Big( \frac xR + 4R \Big) . $$
The block has the factor $1 + \log \frac QR$ in @eq:anbv-square-collected. The terms with $\frac xR$ add up to at most $(1 + L) \cdot 4xL \cdot \frac{2x}{R_1} = O(x^2 L^{-A})$. For the terms with $R$ we number the blocks from the last one, so $R \le 2^{-j} Q$ and $\frac QR \le 2^{j + 1}$ for $j = 0, 1, \dots$ Then
$$ \sum_R R \Big( 1 + \log \frac QR \Big) \le Q \sum_{j \ge 0} \frac{j + 2}{2^j} = 6Q . $$
These terms cost $O(QxL)$.

*The last claim.* For $Q \ge x L^{-A}$ use the theorem with $A$ replaced by $2A$ if $A \ge 1$, and by $A + 1$ if $A < 1$. The second term is then at most $x^2 L^{1 - A} \le QxL$ up to the constant.
:::

In Step 4 a term with $Q^2$ from the large sieve is divided by $R$, and only $Qx \log x$ is left. No logarithm is lost: the weight $1 + \log \frac QR$ is large only for small $R$.

::: figure fig:anbv-bdh {fig=t3-anbv-bdh width=0.85}
The sum of the squares for $\psi$, for all $Q \le 1000$, both axes logarithmic. Solid: $x = 10^6$. Dashed: $x = 10^5$. Dotted: $x = 10^4$. The thin straight lines are $Q x \log x$ for the same $x$.
:::

@fig:anbv-bdh shows that the sum approaches the line $Qx \log x$ from below. For $Q = x$ the quotient tends to 1 (@exr:anbv-bdh-asymptotic).

## Why larger moduli are possible

For $Q > \sqrt x$ the last section says nothing, and here $Q$ may be almost as large as $x$. The reason is the number of classes. Up to $Q$ there are $\sum_{q \le Q} \varphi(q) \approx 0.304 \, Q^2$ classes. The theorem says that the mean square for one class is at most a constant times $\frac{x \log x}{Q}$, which is the size of random errors. So for almost all pairs of $q$ and $a$ the error is small.

Can we go back to the worst class? The largest square is at most the sum of all squares. With Cauchy's inequality over $q \le Q$ the theorem gives
$$ \sum_{q \le Q} \ \max_a |E(x; q, a)| \le \Big( Q \sum_{q \le Q} \sum_a |E(x; q, a)|^2 \Big)^{1/2} = O\big( Q \sqrt{x \log x} \big) $$
as long as the first term of @eq:anbv-bdh is the larger one. This is smaller than $x$ only for $Q < \sqrt x$, up to logarithms. We meet the same barrier. A bad class for each $q$ would not disturb the mean square, because it is one class among $\varphi(q)$. So the two theorems answer different questions. For one fixed class, such as $a = 1$, the mean square says nothing.

::: check chk:anbv-mean-square
1. For $q = 5$ and $x = 100$ compute the sum of the squares of the errors of $\pi(100; 5, a)$ from the table in @sec:anbv-opening.
2. Which $\chi$ gives the main contribution to @eq:anbv-parseval if $\psi(x; q, a)$ has the same value for all $a$?
:::
