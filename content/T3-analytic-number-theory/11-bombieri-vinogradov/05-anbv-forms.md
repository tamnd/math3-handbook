---
title: Other forms
---

Applications ask for $\pi$ in place of $\psi$, for weights, and for other functions than $\Lambda$. The first two forms follow from the theorem. The third needs a new proof.

## The forms for primes

::: corollary cor:anbv-pi-form (The forms for $\theta$ and $\pi$)
Let $A > 0$ and $B = A + 5$. For $x \ge 3$ and $Q \le \sqrt x \, (\log x)^{-B}$
$$ \sum_{q \le Q} \ \max_{2 \le y \le x} \ \max_{\gcd(a, q) = 1} \Big| \pi(y; q, a) - \frac{\operatorname{li}(y)}{\varphi(q)} \Big| = O_A\Big( \frac{x}{(\log x)^A} \Big) . $$ {#eq:anbv-pi-form}
The same holds with $\theta(y; q, a)$ and $\frac{y}{\varphi(q)}$.
:::

::: proof
*The form for $\theta$.* For $y \le x$ the difference $\psi(y; q, a) - \theta(y; q, a)$ is at least 0. It is at most the sum of $\log p$ over all powers $p^j \le x$ with $j \ge 2$. A prime $p \le \sqrt x$ gives at most $\log x$, so by @thm:cheb-bounds this is at most $\pi(\sqrt x) \log x = O(\sqrt x)$. For all $q \le Q$ together it is $O(Q \sqrt x) = O(x (\log x)^{-B})$.

*The form for $\pi$.* Fix $q$ and $a$, and let $\Delta(t) = \theta(t; q, a) - \frac{t}{\varphi(q)}$. Let $\Delta^*$ be the maximum of $|\Delta(t)|$ over $2 \le t \le x$ and over all $a$. Partial summation (@thm:ands-partial-summation) and partial integration give
$$ \pi(y; q, a) = \frac{\theta(y; q, a)}{\log y} + \int_2^y \frac{\theta(t; q, a)}{t \log^2 t} \, dt , \qquad \operatorname{li}(y) = \frac{y}{\log y} - \frac{2}{\log 2} + \int_2^y \frac{dt}{\log^2 t} . $$
We divide the second formula by $\varphi(q)$ and subtract:
$$ \pi(y; q, a) - \frac{\operatorname{li}(y)}{\varphi(q)} = \frac{\Delta(y)}{\log y} + \int_2^y \frac{\Delta(t)}{t \log^2 t} \, dt + \frac{2}{\varphi(q) \log 2} . $$ {#eq:anbv-pi-from-theta}
Since $\frac{1}{\log y} + \int_2^y \frac{dt}{t \log^2 t} = \frac{1}{\log 2}$, the right side is at most $\frac{\Delta^*}{\log 2} + \frac{2}{\varphi(q) \log 2}$ in absolute value, for every $y$ and $a$. Now we sum over $q$. The first terms give the form for $\theta$, and the second ones $O(\log x)$ by @lem:anbv-phi-sum.
:::

The integral in @eq:anbv-pi-from-theta needs $\Delta(t)$ for all $t \le y$. So even for $y = x$ the proof uses the maximum over $y$ in the theorem.

## A weight in front

In a sieve several pairs $(d, d')$ lead to the same modulus $q$, and then the error for $q$ is counted $\tau(q)$ times or more. We lose only powers of the logarithm.

::: corollary cor:anbv-weighted (The form with a weight)
Let $A > 0$, let $k \ge 1$ be an integer, and let $B = 2A + 4^k + 6$. For $x \ge 3$ and $Q \le \sqrt x \, (\log x)^{-B}$
$$ \sum_{q \le Q} \tau(q)^k E^*(x, q) = O_{A, k}\Big( \frac{x}{(\log x)^A} \Big) . $$ {#eq:anbv-weighted}
:::

::: proof
Let $L = \log x$ and $Q \ge 2$. For $Q < 2$ only $q = 1$ occurs, and its weight is 1.

*A trivial bound.* A class modulo $q \le x$ has at most $\frac xq + 1 \le \frac{2x}{q}$ elements up to $x$, so $\psi(y; q, a) \le \frac{2xL}{q}$. By the proof of @lem:anbv-phi-sum $\frac{q}{\varphi(q)} = \sum_{d \mid q} \frac{\mu(d)^2}{\varphi(d)} \le \sum_{d \le q} \frac{1}{\varphi(d)} \le C(1 + L)$. So $\frac{y}{\varphi(q)} \le C(1 + L) \frac xq$, and $E^*(x, q) \le C_1 \frac{xL}{q}$ with an absolute $C_1$.

*Cauchy's inequality.* We write $\tau(q)^k E^* = \tau(q)^k \sqrt{E^*} \cdot \sqrt{E^*}$ and use @thm:cauchy-schwarz:
$$ \sum_{q \le Q} \tau(q)^k E^*(x, q) \le \Big( C_1 x L \sum_{q \le Q} \frac{\tau(q)^{2k}}{q} \Big)^{1/2} \Big( \sum_{q \le Q} E^*(x, q) \Big)^{1/2} . $$ {#eq:anbv-cauchy}

*The sum with $\tau$.* The function $\tau(q)^{2k}$ is multiplicative, and $\tau(p) = 2$. So
$$ \sum_{q \le Q} \frac{\tau(q)^{2k}}{q} \le \prod_{p \le Q} \Big( 1 + \frac{4^k}{p} + \sum_{j \ge 2} \frac{(j + 1)^{2k}}{p^j} \Big) \le \exp\Big( \sum_{p \le Q} \frac{4^k}{p} + O_k(1) \Big) = O_k\big( L^{4^k} \big) . $$
Here we used $1 + u \le e^u$ and Mertens' formula @eq:ands-mertens-second. The terms with $j \ge 2$ are $O_k(p^{-2})$.

*The end.* By @thm:anbv-bombieri-vinogradov with $A_1 = 2A + 4^k + 1$ in place of $A$ the last sum in @eq:anbv-cauchy is $O(x L^{-A_1})$ for $Q \le \sqrt x \, L^{-A_1 - 5}$, and $A_1 + 5 = B$. So the product of the two roots is $O_{A,k}\big( x L^{(1 + 4^k - A_1)/2} \big) = O_{A,k}(x L^{-A})$.
:::

::: example ex:anbv-weights
For $k = 1$ and $A = 1$ we get $B = 12$. For $k = 3$ it is $B = 72$. The factor $L^{4^k}$ is the mean of $\tau^{2k}$, and it is far from the best that one can do. For the applications any fixed $B$ is enough.
:::

## The Möbius function

The sums of $\mu(n)$ in classes have no main term, and a theorem of the same form holds. Why is it not a corollary? For $\Lambda$ the change from $\chi$ to $\chi^*$ costs almost nothing, since few $n$ with a common factor with $q$ are prime powers. The function $\mu$ is not 0 at such $n$. The cost would be of the size $y$. So we need an exact formula for the change.

::: lemma lem:anbv-mobius-change (Back to the primitive character)
Let $M(y, \chi) = \sum_{n \le y} \mu(n) \chi(n)$. Let $\chi$ be a character modulo $q$, induced by the primitive character $\chi^*$ modulo $r$. Then
$$ M(y, \chi) = \sum_{d} \chi^*(d) \, M\Big( \frac yd, \chi^* \Big) , $$ {#eq:anbv-mobius-change}
where $d$ runs over the integers $1 \le d \le y$ whose primes all divide $q$ and do not divide $r$.
:::

::: proof
Let $h(d) = \chi^*(d)$ if all primes of $d$ divide $q$, and $h(d) = 0$ otherwise. If a prime of $d$ divides $r$, then $\chi^*(d) = 0$. The claim says that $\mu\chi = (\mu\chi^*) * h$. Both sides are multiplicative, so we look at a prime power $p^j$ with $j \ge 1$. If $p \nmid q$, then $h(p^i) = 0$ for $i \ge 1$ and both sides are $\mu(p^j) \chi^*(p^j)$. If $p \mid q$, the left side is 0. The right side is $h(p^j) - \chi^*(p) h(p^{j - 1}) = \chi^*(p^j) - \chi^*(p) \chi^*(p^{j - 1}) = 0$.
:::

::: example ex:anbv-mobius-change
Let $q = 2$, so $\chi^* = 1$ and $d = 1, 2, 4, \dots$ With $M(y) = \sum_{n \le y} \mu(n)$ we have $M(10) = -1$, $M(5) = -2$, $M(2) = 0$ and $M(1) = 1$. The sum of the four numbers is $-2$. The sum over the odd $n \le 10$ is $\mu(1) + \mu(3) + \mu(5) + \mu(7) + \mu(9) = 1 - 3 = -2$.
:::

::: theorem thm:anbv-mobius (The theorem for the Möbius function)
Let $A > 0$ and $B = A + 5$. For $x \ge 3$ and $Q \le \sqrt x \, (\log x)^{-B}$
$$ \sum_{q \le Q} \ \max_{y \le x} \ \max_{\gcd(a, q) = 1} \Big| \sum_{\substack{n \le y \\ n \equiv a \, (q)}} \mu(n) \Big| = O_A\Big( \frac{x}{(\log x)^A} \Big) . $$ {#eq:anbv-mobius}
This proof gives no way to compute the constant.
:::

::: proof
Let $L = \log x$ and $R_1 = L^{A + 5}$.

*Step 1: the mean value.* For all real $z \ge 1$ and integers $R \ge 1$
$$ \sum_{r \le R} \frac{r}{\varphi(r)} {\sum_{\chi \bmod r}}^{\!\!*} \, \max_{y \le z} |M(y, \chi)| = O\big( (z + z^{5/6} R + z^{1/2} R^2) \log^4 2z \big) . $$ {#eq:anbv-mobius-mean}
For $z < 2$ the left side is at most $R^2$, so let $z \ge 2$. We follow the proof of @thm:anbv-vaughan-mean with @lem:anex-vaughan-mobius and $V = U$.

- For $R > \sqrt z$ take $b_n = \mu(n)$ in Step 1 there. For $r = 1$ use $|M(y)| \le z$.
- The terms $\mu_{\le U}$ and $\mu_{\le V}$ give at most $2U$ for each $\chi$, in place of $T_1$.
- There is no sum with a logarithm, so $T_2$ is missing.
- In place of $c_k$ stands $c_k' = \sum \mu(m) \mu(d)$ over $md = k$ with $m, d \le U$, and $|c_k'| \le \tau(k)$. For $k \le U$ we have $\sum \tau(k) \le U(1 + \log U)$, so the bound $O(U R^{5/2} \log^2 2z)$ of Step 5 stays. In the blocks $A^2 = O(K \log^3 2z)$, so $\log^2 2z$ becomes $\log^{5/2} 2z$ there.
- In $T_4$ the coefficient $\Lambda(m)$ becomes $\mu(m)$, and $A^2 \le 2M$. This is smaller than before.

With the $O(\log 2z)$ blocks no power of the logarithm is larger than the fourth. Step 7 needs no change.

*Step 2: all moduli.* By @eq:anch-class-sum the sum over a class is at most $\frac{1}{\varphi(q)} \sum_\chi |M(y, \chi)|$ over all characters modulo $q$, also the principal one. We insert @eq:anbv-mobius-change. A pair of $r$ and $d$ occurs for $q$ if $r \mid q$, $\gcd(d, r) = 1$ and all primes of $d$ divide $q$. Let $\operatorname{rad}(d)$ be the product of the primes that divide $d$. Then the condition is $r \operatorname{rad}(d) \mid q$. By @lem:anbv-phi-sum
$$ \sum_{\substack{q \le Q \\ r \operatorname{rad}(d) \mid q}} \frac{1}{\varphi(q)} \le \frac{C(1 + L)}{\varphi(r) \, \varphi(\operatorname{rad}(d))} . $$
So the left side of @eq:anbv-mobius is at most
$$ C(1 + L) \sum_{d \le x} \frac{1}{\varphi(\operatorname{rad}(d))} \sum_{r \le Q} \frac{1}{\varphi(r)} {\sum_{\chi \bmod r}}^{\!\!*} \, \max_{y \le x/d} |M(y, \chi)| . $$ {#eq:anbv-mobius-collected}
For the sum over $d$ we use that
$$ K_0 = \sum_{d = 1}^\infty \frac{1}{\sqrt d \, \varphi(\operatorname{rad}(d))} = \prod_p \Big( 1 + \frac{1}{p - 1} \sum_{j \ge 1} p^{-j/2} \Big) = \prod_p \Big( 1 + \frac{1}{(p - 1)(\sqrt p - 1)} \Big) $$ {#eq:anbv-rad-sum}
is finite, because $\sum_p p^{-3/2}$ converges.

*Step 3: large conductors.* For $R_1 < r \le Q$ we take blocks as in Step 3 of the proof of @thm:anbv-bombieri-vinogradov, now with $z = \frac xd$ and @eq:anbv-mobius-mean. For one $d$ the blocks give
$$ O\Big( \Big( \frac{z}{R_1} + z^{5/6} L + z^{1/2} Q \Big) L^4 \Big) , \qquad z = \frac xd . $$
The powers $d^{-1}$, $d^{-5/6}$ and $d^{-1/2}$ are all at most $d^{-1/2}$. So by @eq:anbv-rad-sum the sum over $d$ costs the factor $K_0$, and with $C(1 + L)$ in front we have $O\big( (\frac{x}{R_1} + x^{5/6} L + x^{1/2} Q) L^5 \big) = O_A(x L^{-A})$.

*Step 4: small conductors and small $d$.* Let $r \le R_1$ and $d \le \sqrt x$, so $z = \frac xd \ge \sqrt x$. We claim
$$ \max_{y \le z} |M(y, \chi)| = O_A\big( z \, e^{-\frac\kappa2 \sqrt L} \big) . $$
For $y < x^{1/4}$ this is trivial, since $|M(y, \chi)| \le x^{1/4} \le z x^{-1/4}$. For $x^{1/4} \le y \le z$ we have $\log y \ge \frac L4$. For large $x$ then $r \le L^{A + 5} \le (4 \log y)^{A + 5} \le (\log y)^{A + 6}$, and @cor:ansg-mobius gives $O_A(y e^{-\kappa \sqrt{\log y}})$ with $\sqrt{\log y} \ge \frac12 \sqrt L$. For bounded $x$ everything is trivial. There are at most $\varphi(r)$ characters for each $r$, so in @eq:anbv-mobius-collected these terms give at most
$$ C(1 + L) \, R_1 \sum_{d} \frac{1}{\varphi(\operatorname{rad}(d))} \cdot O_A\Big( \frac xd \, e^{-\frac\kappa2 \sqrt L} \Big) = O_A(x L^{-A}) . $$

*Step 5: small conductors and large $d$.* For $d > \sqrt x$ we use $|M(y, \chi)| \le \frac xd \le x^{3/4} d^{-1/2}$. These terms give at most $C(1 + L) R_1 K_0 x^{3/4} = O_A(x L^{-A})$.
:::

::: check chk:anbv-forms
1. Why can $\pi(y; q, a) - \frac{\operatorname{li}(y)}{\varphi(q)}$ have an error of size 1 for small $y$, and why does this do no harm in the sum over $q \le Q$?
2. Compute $M(6, \chi_0)$ for the principal character modulo 6 from @eq:anbv-mobius-change. Check it with the definition.
:::
