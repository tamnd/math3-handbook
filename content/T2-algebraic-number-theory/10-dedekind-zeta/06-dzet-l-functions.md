---
title: Cyclotomic fields and L-functions
---

Are there infinitely many primes that end in $7$? T1 states the general answer without proof (@thm:cheb-dirichlet). The class number formula of a cyclotomic field proves it. For this we factor the zeta function of $\mathbb{Q}(\zeta_m)$ into one series for each character modulo $m$.

## Characters modulo m

A5 studies the [[character-of-group|characters of a group]]. For a finite abelian group $G$ let $\hat G$ be the group of all homomorphisms $\chi \colon G \to \mathbb{C}^{\times}$. We write $1$ for the character with the constant value $1$.

::: lemma lem:dzet-characters (Characters of a finite abelian group)
Let $G$ be a finite abelian group of order $N$.

1. The group $\hat G$ has the order $N$.
2. For each $g \neq 1$ in $G$ there is a $\chi \in \hat G$ with $\chi(g) \neq 1$.
3. For $\chi \in \hat G$ the sum $\sum_{g \in G}\chi(g)$ is $N$ if $\chi = 1$, and $0$ otherwise. For $g \in G$ the sum $\sum_{\chi \in \hat G}\chi(g)$ is $N$ if $g = 1$, and $0$ otherwise.
4. If $g \in G$ has the order $f$, then $\displaystyle\prod_{\chi \in \hat G}(1 - \chi(g)T) = (1 - T^f)^{N/f}$.
:::

::: proof
*Parts 1 and 2.* By @thm:fab-structure we may take $G = \mathbb{Z}/d_1 \times \dots \times \mathbb{Z}/d_t$. A character is determined by its values at the $t$ standard generators, and the value at the $i$-th one can be any $d_i$-th root of unity. This gives $d_1 \cdots d_t = N$ characters. If $g = (g_1, \dots, g_t)$ has $g_i \not\equiv 0 \pmod{d_i}$, then the character $\chi(x) = e^{2\pi ix_i/d_i}$ has $\chi(g) \neq 1$.

*Part 3.* If $\chi(h) \neq 1$ for some $h$, then $\chi(h)\sum_g\chi(g) = \sum_g\chi(hg) = \sum_g\chi(g)$, so the sum is $0$. If $g \neq 1$, take $\psi$ with $\psi(g) \neq 1$ by part 2. Then $\psi(g)\sum_\chi\chi(g) = \sum_\chi(\psi\chi)(g) = \sum_\chi\chi(g)$, so this sum is $0$ too.

*Part 4.* The map $\chi \mapsto \chi(g)$ is a homomorphism from $\hat G$ to the group of $f$-th roots of unity. Its image is the group of $f'$-th roots of unity for some $f' \mid f$. Then $\chi(g^{f'}) = 1$ for all $\chi$, so $g^{f'} = 1$ by part 2, and $f' = f$. Each value is taken by $N/f$ characters. The product of $1 - \eta T$ over all $f$-th roots of unity $\eta$ is $1 - T^f$.
:::

::: lean lem:dzet-characters
:::

A *character modulo $m$* is a character $\chi$ of the group $(\mathbb{Z}/m\mathbb{Z})^{\times}$. We extend it to all integers: $\chi(a)$ is the value at the class of $a$ if $\gcd(a, m) = 1$, and $\chi(a) = 0$ otherwise. By part 1 there are $\varphi(m)$ of them. For example, $\chi_d$ is a character modulo $\lvert d\rvert$ by @thm:qfld-character.

Let $m' \mid m$ and let $\psi$ be a character modulo $m'$. Then $\chi(a) = \psi(a)$ for $\gcd(a, m) = 1$ defines a character modulo $m$. We say that $\chi$ *comes from* $\psi$, and from the modulus $m'$. Since $(\mathbb{Z}/m\mathbb{Z})^{\times}$ maps onto $(\mathbb{Z}/m'\mathbb{Z})^{\times}$, different $\psi$ give different $\chi$. A character $\chi$ comes from $m'$ exactly when $\chi(a) = 1$ for all $a \equiv 1 \pmod{m'}$ that are prime to $m$.

Suppose that $\chi$ comes from $m_1$ and from $m_2$. Then it comes from $m_0 = \gcd(m_1, m_2)$. To see this, let $a \equiv 1 \pmod{m_0}$ be prime to $m$. There is an integer $b$ with $b \equiv 1 \pmod{m_1}$ and $b \equiv a \pmod{m_2}$, and it is prime to $m_1$ and $m_2$. A class prime to $m' = \operatorname{lcm}(m_1, m_2)$ contains numbers prime to $m$, so we can choose $b$ prime to $m$. Then $\chi(b) = 1$, and $\chi(a) = \chi(b)$ since $a/b \equiv 1 \pmod{m_2}$. So there is a least modulus $m_\chi$ from which $\chi$ comes, and it divides all others. It is the *conductor* of $\chi$. The character modulo $m_\chi$ behind $\chi$ is written $\chi^*$, and a character with $\chi = \chi^*$ is called *primitive*. We have $\chi^*(a) = \chi(a)$ for $\gcd(a, m) = 1$. For other $a$ the value $\chi(a)$ is $0$, but $\chi^*(a)$ can be different from $0$. For $\chi = 1$ the conductor is $1$, and $\chi^*(a) = 1$ for all $a$.

## L-functions

::: definition def:dzet-l-function (Dirichlet L-function)
The **Dirichlet L-function** of a character $\chi$ modulo $m$ is
$$ L(s, \chi) = \sum_{a=1}^{\infty} \frac{\chi(a)}{a^s} . $$
:::

::: lean def:dzet-l-function
:::

The series converges absolutely for $\operatorname{Re} s > 1$. Since $\chi(ab) = \chi(a)\chi(b)$ for all $a, b$, the proof of the Euler product for $\zeta(s)$ gives there
$$ L(s, \chi) = \prod_p \frac{1}{1 - \chi(p)p^{-s}} . $$ {#eq:dzet-l-euler}
For the character modulo $1$ this is $\zeta(s)$. Let $\chi \neq 1$. By part 3 of @lem:dzet-characters the sum of $\chi(a)$ over $m$ consecutive integers is $0$. So the sums $\chi(1) + \dots + \chi(N)$ have absolute value at most $m$. By @prop:dzet-half-plane with $b = 0$ the series converges for $\operatorname{Re} s > 0$, and $L(s, \chi)$ is holomorphic there. In particular $L(1, \chi)$ is a number.

::: theorem thm:dzet-factorization (The zeta function of a cyclotomic field) {lean="none: the zeta function of a cyclotomic field as a product of L-functions needs the Euler product over the prime ideals and the splitting law, which Mathlib does not have"}
Let $m \geq 1$ and $K = \mathbb{Q}(\zeta_m)$. Then for $\operatorname{Re} s > 1$
$$ \zeta_K(s) = \prod_{\chi} L(s, \chi^*) , $$
where $\chi$ runs through the $\varphi(m)$ characters modulo $m$.
:::

::: proof
All Euler products converge absolutely. So it is enough to compare the factors at each prime $p$. Let $m = p^km'$ with $p \nmid m'$, and let $f$ be the order of $p$ modulo $m'$.

By @prop:cyfd-splitting there are $\varphi(m')/f$ primes over $p$ in $K$, and each has the residue degree $f$. So the factor of $\zeta_K(s)$ at $p$ is $(1 - p^{-fs})^{-\varphi(m')/f}$.

On the right side, $\chi^*(p) \neq 0$ means that $p$ does not divide the conductor of $\chi$. The conductor divides $m$, so this means that it divides $m'$, that is, $\chi$ comes from a character $\psi$ modulo $m'$. Then $\chi^*(p) = \psi(p)$. So the factor on the right is the product of $(1 - \psi(p)p^{-s})^{-1}$ over the $\varphi(m')$ characters $\psi$ modulo $m'$. By part 4 of @lem:dzet-characters, with $G = (\mathbb{Z}/m'\mathbb{Z})^{\times}$, $g$ the class of $p$ and $T = p^{-s}$, it is $(1 - p^{-fs})^{-\varphi(m')/f}$.
:::

With $\chi$ in place of $\chi^*$ the formula would be false at the primes that divide $m$. The two sides of the theorem are meromorphic for $\operatorname{Re} s > 1 - 1/\varphi(m)$, so they agree there by the identity theorem.

::: example ex:dzet-zeta-12 (Four characters for $\mathbb{Q}(\zeta_{12})$)
The group $(\mathbb{Z}/12\mathbb{Z})^{\times} = \{1, 5, 7, 11\}$ has four characters. The primitive characters behind them are $1$, $\chi_{-4}$, $\chi_{-3}$ and $\chi_{12}$, one for $\mathbb{Q}$ and one for each quadratic subfield $\mathbb{Q}(i)$, $\mathbb{Q}(\sqrt{-3})$, $\mathbb{Q}(\sqrt3)$. So $\zeta_K(s) = \zeta(s)L(s, \chi_{-4})L(s, \chi_{-3})L(s, \chi_{12})$. At $p = 2$ the characters $\chi_{-4}$ and $\chi_{12}$ are $0$, and $\chi_{-3}(2) = -1$. The product of the other two factors is $(1 - 2^{-s})^{-1}(1 + 2^{-s})^{-1} = (1 - 4^{-s})^{-1}$. This belongs to one prime of norm $4$, and indeed $m' = 3$ and $f = 2$.
:::

## No L-function is zero at 1

::: corollary cor:dzet-nonvanishing (L-functions do not vanish at 1)
Let $\chi \neq 1$ be a character modulo $m$. Then $L(1, \chi) \neq 0$.
:::

::: proof
In @thm:dzet-factorization the character $1$ gives the factor $\zeta(s)$, which has a simple pole at $s = 1$. All other factors are holomorphic at $s = 1$. If one of them were $0$ at $s = 1$, then the zero would cancel the pole, and the product would be holomorphic at $s = 1$. But $\zeta_K$ has a pole there by @thm:dzet-class-number-formula. So $L(1, \chi^*) \neq 0$. By @eq:dzet-l-euler
$$ L(s, \chi) = L(s, \chi^*)\prod_{p \mid m}(1 - \chi^*(p)p^{-s}) $$
for $\operatorname{Re} s > 1$, and by the identity theorem for $\operatorname{Re} s > 0$. At $s = 1$ no factor of the finite product is $0$, because $\lvert\chi^*(p)p^{-1}\rvert < 1$.
:::

::: lean cor:dzet-nonvanishing
:::

::: theorem thm:dzet-dirichlet (Dirichlet's theorem on primes in progressions)
Let $m \geq 1$ and $\gcd(a, m) = 1$. Then there is a constant $C$ with
$$ \left\lvert \sum_{p \equiv a \, (m)} \frac{1}{p^s} - \frac{1}{\varphi(m)}\log\frac{1}{s - 1} \right\rvert \leq C \qquad \text{for } 1 < s < 2 . $$
So there are infinitely many primes $p \equiv a \pmod m$.
:::

::: proof
Let $1 < s < 2$. In this proof $O(1)$ is a function of $s$ with a bound that does not depend on $s$. For a character $\chi$ modulo $m$ let
$$ \ell_\chi(s) = \sum_p\sum_{k=1}^{\infty}\frac{\chi(p)^k}{k\,p^{ks}} . $$
The double series converges absolutely, and $e^{\ell_\chi(s)} = L(s, \chi)$ by @eq:dzet-l-euler and the series of the logarithm. The terms with $k \geq 2$ have together an absolute value of at most $\sum_p\sum_{k \geq 2}p^{-k} = \sum_p\frac{1}{p(p-1)} \leq 1$. So
$$ \sum_p\frac{\chi(p)}{p^s} = \ell_\chi(s) + O(1) . $$ {#eq:dzet-log-l}

*The character $1$.* Here $L(s, 1) = \zeta(s)\prod_{p \mid m}(1 - p^{-s})$. The function $(s-1)\zeta(s)$ is continuous and positive on $[1, 2]$ with the value $1$ at $s = 1$. So the real number $\ell_1(s) = \log L(s, 1)$ is $\log\frac{1}{s-1} + O(1)$.

*A character $\chi \neq 1$.* We have $L(1, \chi) \neq 0$ by @cor:dzet-nonvanishing. So for $s$ in some interval $(1, 1 + \delta)$ the number $L(s, \chi)$ lies in the disc around $L(1, \chi)$ of radius $\frac12\lvert L(1, \chi)\rvert$. On this disc there is a continuous and bounded logarithm $\lambda$. The series $\ell_\chi$ converges uniformly for $s \geq s_0 > 1$. So $\ell_\chi(s) - \lambda(L(s, \chi))$ is continuous, and its values are integral multiples of $2\pi i$. So it is constant, and $\ell_\chi$ is bounded on $(1, 1 + \delta)$. For $1 + \delta \leq s < 2$ we have $\lvert\ell_\chi(s)\rvert \leq \sum_p\sum_k p^{-k(1+\delta)}$. So $\ell_\chi(s) = O(1)$.

*The class of $a$.* By part 3 of @lem:dzet-characters for the element $pa^{-1}$, the sum $\sum_\chi\chi(a)^{-1}\chi(p)$ is $\varphi(m)$ for $p \equiv a \pmod m$, and it is $0$ for all other primes. So
$$ \sum_{p \equiv a \, (m)}\frac{1}{p^s} = \frac{1}{\varphi(m)}\sum_\chi\chi(a)^{-1}\sum_p\frac{\chi(p)}{p^s} = \frac{1}{\varphi(m)}\log\frac{1}{s-1} + O(1) . $$
The right side is not bounded for $s \to 1$. A finite sum would be bounded.
:::

::: lean thm:dzet-dirichlet
:::

The main term is the same for each class $a$. So no class is preferred, and @fig:dzet-progressions shows this for $m = 20$. That the ratios of the numbers of primes up to $x$ in two classes tend to $1$ is a deeper theorem, proved by de la Vallée Poussin [@vallee1896].

::: figure fig:dzet-progressions {fig=t2-dzet-progressions width=0.85}
The $1227$ primes below $10000$ other than $2$ and $5$, in the eight classes modulo $20$ that are prime to $20$. The dashed line is the mean $1227/8$. The primes that end in $7$ are those of the classes $7$ and $17$.
:::

::: check chk:dzet-l-functions
1. List the characters modulo $5$ by their values at $2$. What are their conductors?
2. Which characters modulo $15$ come from the modulus $3$, and which from the modulus $5$?
3. Write $\zeta_K(s)$ for $K = \mathbb{Q}(\zeta_8)$ as a product of four series, and find its factor at $p = 3$ and at $p = 17$.
:::
