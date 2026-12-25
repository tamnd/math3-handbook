---
title: Teichmüller representatives
---

In @eq:lcdv-powers-of-two the powers $2^{5^n}$ converged. The reason is a small gain in each step.

::: lemma lem:lcdv-congruence (The $p$-th power improves a congruence)
Let $k$ have characteristic $p > 0$, and let $x, y \in \mathcal{O}_K$ with $x \equiv y \pmod{\pi^n}$ for some $n \geq 1$. Then $x^{p^s} \equiv y^{p^s} \pmod{\pi^{n + s}}$ for all $s \geq 0$.
:::

::: proof
It is enough to treat $s = 1$. Write $x = y + \pi^nz$. In the binomial formula for $x^p$ the terms with $(\pi^nz)^i$ for $1 \leq i \leq p - 1$ have a coefficient divisible by $p$, so they are divisible by $\pi^{n + 1}$. The last term is divisible by $\pi^{pn}$, and $pn \geq n + 1$.
:::

::: lean lem:lcdv-congruence
:::

If two lifts of an element $b \in k$ differ, their $p^n$-th powers are near each other. This removes the choice of the lift. The price is that the class is raised to the power $p^n$ too, so we must start from a $p^n$-th root in $k$. A field $k$ of characteristic $p$ is [[perfect-field|perfect]] exactly when each $a \in k$ has a $p$-th root in $k$. The root is unique, and we write $a^{1/p^n}$ for the $p^n$-th root. Each finite field is perfect.

::: theorem thm:lcdv-teichmuller (Multiplicative representatives)
Let $k$ be perfect of characteristic $p > 0$.

1. There is exactly one map $k \to \mathcal{O}_K$, written $a \mapsto [a]$, such that $[a]$ lies in the class $a$ and $[ab] = [a][b]$ for all $a, b \in k$.
2. If $x_n \in \mathcal{O}_K$ is any element in the class of $a^{1/p^n}$, then
$$ x_n^{p^n} \equiv [a] \pmod{\pi^{n + 1}} , \qquad [a] = \lim_{n \to \infty} x_n^{p^n} . $$ {#eq:lcdv-teichmuller}
3. An element $x \in \mathcal{O}_K$ has the form $[a]$ if and only if $x$ is a $p^n$-th power in $\mathcal{O}_K$ for each $n$.
4. If $K$ has characteristic $p$, then also $[a + b] = [a] + [b]$.
:::

::: proof
We first construct $[a]$, then we read off its properties. For each $n$ choose $x_n$ in the class of $a^{1/p^n}$. The elements $x_{n + 1}^p$ and $x_n$ are in the same class, so @lem:lcdv-congruence with $s = n$ gives
$$ x_{n + 1}^{p^{n + 1}} \equiv x_n^{p^n} \pmod{\pi^{n + 1}} . $$
So the sequence $x_n^{p^n}$ converges, and its limit $[a]$ is congruent to $x_n^{p^n}$ modulo $\pi^{n + 1}$. For $n = 0$ this says that $[a]$ is in the class of $x_0$, which is $a$. If $x_n'$ is another choice, then $x_n' \equiv x_n \pmod \pi$ and $x_n'^{p^n} \equiv x_n^{p^n} \pmod{\pi^{n + 1}}$. So the limit does not depend on the choice, and part 2 holds.

If $y_n$ is in the class of $b^{1/p^n}$, then $x_ny_n$ is in the class of $(ab)^{1/p^n}$. The limit gives $[ab] = [a][b]$. If $K$ has characteristic $p$, then $(x_n + y_n)^{p^n} = x_n^{p^n} + y_n^{p^n}$, and the limit gives part 4.

Let $s: k \to \mathcal{O}_K$ be a map as in part 1. Then $s(a) = s(a^{1/p^n})^{p^n}$, and $s(a^{1/p^n})$ is a possible choice for $x_n$. So $s(a) \equiv [a] \pmod{\pi^{n + 1}}$ for all $n$, and $s(a) = [a]$.

For part 3, $[a] = [a^{1/p^n}]^{p^n}$. Conversely let $x = y_n^{p^n}$ with $y_n \in \mathcal{O}_K$ for each $n$, and let $a$ be the class of $x$. Then $y_n$ is in the class of $a^{1/p^n}$. By part 2 the constant sequence $x$ has the limit $[a]$.
:::

::: lean thm:lcdv-teichmuller
:::

The element $[a]$ is called the **Teichmüller representative** of $a$. We have $[0] = 0$ and $[1] = 1$. So the elements $[a]$ are a set of representatives with $0$, and @thm:lcmp-expansion applies: each $x \in \mathcal{O}_K$ is a sum
$$ x = \sum_{i \geq 0} [a_i]\pi^i , \qquad a_i \in k , $$ {#eq:lcdv-teichmuller-digits}
with exactly one sequence $a_0, a_1, a_2, \ldots$

::: corollary cor:lcdv-teichmuller-finite (Finite residue fields) {lean="none: the proof needs the limit of the powers x to the q to the n, which this library has not stated yet"}
Let $k$ be a finite field with $q$ elements. Then the $[a]$ with $a \neq 0$ are the $q - 1$ roots of unity in $K$ of order prime to $p$. For each $x \in \mathcal{O}_K$ in the class $a$ we have $[a] = \lim x^{q^n}$.
:::

::: proof
For $a \neq 0$ we have $[a]^{q - 1} = [a^{q - 1}] = 1$. The $q - 1$ elements $[a]$ are different, so by @prop:lhen-roots-of-unity they are all the roots of unity of order prime to $p$. With $q = p^f$ we have $a^{1/q^n} = a$, so $x$ is a possible choice for $x_{fn}$ in part 2 of the theorem.
:::

@fig:lcdv-teichmuller shows the four representatives $[1], [2], [3], [4]$ in $\mathbb{Z}_5$. In the tree of discs each of them is an infinite path.

::: figure fig:lcdv-teichmuller {fig=t5-lcdv-teichmuller width=0.95}
The four fourth roots of unity in $\mathbb{Z}_5$ in the tree of residue classes modulo $5$, $25$ and $125$. The class of $2$ modulo $5$ contains $[2]$, which is $7$ modulo $25$ and $57$ modulo $125$. For $[4] = -1$ all digits are $4$.
:::

::: example ex:lcdv-teichmuller-two (The number $[2]$ in $\mathbb{Z}_5$)
Part 2 of the theorem says that $2^{5^n} \equiv [2] \pmod{5^{n + 1}}$. So the fifth number in @eq:lcdv-powers-of-two gives
$$ [2] \equiv 2057 = 2 + 1 \cdot 5 + 2 \cdot 5^2 + 1 \cdot 5^3 + 3 \cdot 5^4 \pmod{5^5} . $$
Since $[2]^2 = [4]$ and $[4] = -1$, this is a square root of $-1$. As a test, $2057^2 + 1 = 4231250 = 5^5 \cdot 1354$. The other root is $[3] = [-1][2] = -[2]$.
:::

::: example ex:lcdv-digits-of-two (The number 2 in the new digits)
We write $2 = \sum [a_i]5^i$ in $\mathbb{Z}_5$. The first digit is $a_0 = 2$, and
$$ 2 - [2] \equiv 2 - 2057 = -5 \cdot 411 \pmod{5^5} . $$
Now $-411 \equiv 4 \pmod 5$, so $a_1 = 4$. With $[4] = -1$ the rest is $-411 + 1 = -5 \cdot 82$, and $-82 \equiv 3 \pmod 5$, so $a_2 = 3$. The next rest is $-82 - [3] = -82 + [2] \equiv 1975 \pmod{5^3}$, and $1975 = 5^2 \cdot 79$. So $a_3 = 0$. The integer $2$ has infinitely many digits here: $2 = [2] + [4]5 + [3]5^2 + [0]5^3 + [4]5^4 + \cdots$ Indeed, a finite sum lies in $\mathbb{Z}[i]$ with $i = [2]$. Its real part is divisible by $5$, since the first digit is $i$, so it is not $2$.
:::

::: pitfall pit:lcdv-teichmuller-sum (The digits do not respect sums)
In $\mathbb{Z}_5$ we have $[1] + [1] = 2$, and $2 \neq [2]$. So the sum of two series @eq:lcdv-teichmuller-digits has carries. In characteristic $0$ no choice of representatives avoids them. A representative $x$ of $1$ would satisfy $px = 0$ if sums were respected, and this forces $x = 0$. For $\pi = p$ the carries are given by polynomials, and Chapter 9 finds them.
:::

::: check chk:lcdv-teichmuller
1. Compute $[2]$ and $[3]$ in $\mathbb{Z}_7$ modulo $49$ from $2^7$ and $3^7$.
2. Which elements of $\mathbb{F}_9((t))$ have the form $[a]$?
3. Let $k = \mathbb{F}_p(s)$, which is not perfect, and $K = k((t))$. For which $a \in k$ does part 2 of @thm:lcdv-teichmuller still make sense?
:::
