---
title: Carmichael's function
---

Modulo 15 there is no primitive root, and every unit has $a^4 \equiv 1$, although $\varphi(15) = 8$. For moduli with no primitive root, Euler's exponent is too large. The best exponent has a name.

::: definition def:ord-carmichael (Carmichael's function)
Let $n \geq 2$. The **Carmichael function** $\lambda_C(n)$ is the least $e \geq 1$ such that $a^e \equiv 1 \pmod n$ for every unit $a$ modulo $n$.
:::

::: lean def:ord-carmichael
:::

Most books write $\lambda(n)$. This volume writes $\lambda_C(n)$, because Chapter 5 uses $\lambda(n)$ for Liouville's function. By @prop:ord-divides, $a^e \equiv 1$ for every unit exactly when every order divides $e$. So $\lambda_C(n)$ is the least common multiple of the orders of the units, and it divides $\varphi(n)$.

::: proposition prop:ord-carmichael-formula (Computing Carmichael's function)
1. For an odd prime $p$ and $k \geq 1$, $\lambda_C(p^k) = \varphi(p^k) = p^{k-1}(p - 1)$. Also $\lambda_C(2) = 1$, $\lambda_C(4) = 2$, and $\lambda_C(2^k) = 2^{k-2}$ for $k \geq 3$.
2. If $\gcd(m, n) = 1$, then $\lambda_C(mn) = \operatorname{lcm}(\lambda_C(m), \lambda_C(n))$.
3. Some unit modulo $n$ has the order $\lambda_C(n)$.

So $\lambda_C(n) = \varphi(n)$ exactly when $n$ has a primitive root.
:::

::: proof
1. When $n$ has a primitive root, its order $\varphi(n)$ is one of the orders, so $\lambda_C(n) = \varphi(n)$. For $2^k$ with $k \geq 3$, every unit has $a^{2^{k-2}} \equiv 1$, and 5 has order $2^{k-2}$, by @prop:ord-two-power.
2. By @thm:zn-crt-map, the units modulo $mn$ correspond to the pairs of a unit modulo $m$ and a unit modulo $n$. A unit $a$ has $a^e \equiv 1 \pmod{mn}$ exactly when $a^e \equiv 1$ modulo $m$ and modulo $n$. So $a^e \equiv 1$ holds for all units modulo $mn$ exactly when $\lambda_C(m) \mid e$ and $\lambda_C(n) \mid e$.
3. Write $n = q_1 \cdots q_r$ with prime powers $q_i$ that are pairwise coprime. By part 1, each $q_i$ has a unit $g_i$ of order $\lambda_C(q_i)$. By the Chinese remainder theorem there is an $a$ with $a \equiv g_i \pmod{q_i}$ for each $i$. Its order modulo $n$ is the least common multiple of its orders modulo the $q_i$, which is $\lambda_C(n)$ by part 2.

The last claim follows from part 3: $\lambda_C(n) = \varphi(n)$ says that some unit has order $\varphi(n)$.
:::

Some values:

$$
\begin{array}{c|ccccccccc} n & 8 & 12 & 15 & 16 & 20 & 24 & 65 & 105 & 561 \\ \hline \varphi(n) & 4 & 4 & 8 & 8 & 8 & 8 & 48 & 48 & 320 \\ \lambda_C(n) & 2 & 2 & 4 & 4 & 4 & 2 & 12 & 12 & 80 \end{array}
$$

For $561 = 3 \cdot 11 \cdot 17$, $\lambda_C(561) = \operatorname{lcm}(2, 10, 16) = 80$. Since 80 divides $560$, every unit has $a^{560} \equiv 1 \pmod{561}$, as if 561 were a prime. Carmichael found this number in 1910, and Chapter 11 studies such numbers, which fool the Fermat test. Modulo 24, $\lambda_C(24) = 2$, so every unit is its own inverse.

Carmichael's function also gives the best exponent for RSA. If $n = pq$ and $ed \equiv 1 \pmod{\lambda_C(n)}$, then $(m^e)^d \equiv m$ for every unit $m$, because $m^{ed} = m \cdot (m^{\lambda_C(n)})^t \equiv m$. Here $\lambda_C(pq) = \operatorname{lcm}(p - 1, q - 1)$, which is smaller than $\varphi(pq) = (p - 1)(q - 1)$, since both factors are even.

::: check chk:ord-carmichael
1. Compute $\lambda_C(100)$ and $\lambda_C(1001)$, where $1001 = 7 \cdot 11 \cdot 13$.
2. Find a unit modulo 15 of order 4.
3. Show that $a^{12} \equiv 1 \pmod{65}$ for every $a$ coprime to 65.
:::
