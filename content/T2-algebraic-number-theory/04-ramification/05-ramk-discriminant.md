---
title: Which primes ramify
---

In our examples few primes are ramified: $2$ and $5$ in $\mathbb{Q}(\sqrt{-5})$, $2$ and $3$ in $\mathbb{Q}(\sqrt[3]{2})$, and $5$ in $\mathbb{Q}(\zeta_5)$. The discriminants of these fields are $-20$, $-108$ and $125$. In this section we prove that the ramified primes are the divisors of the discriminant. The reason is that $d_K$ modulo $p$ is the discriminant of the finite ring $\mathcal{O}_K/p\mathcal{O}_K$, and this ring knows whether a prime factor is repeated.

## The trace form modulo a prime

Let $\omega_1, \dots, \omega_n$ be an integral basis of $K$, and let $V = \mathcal{O}_K/p\mathcal{O}_K$. The classes $\bar\omega_i$ are a basis of $V$ over $\mathbb{F}_p$. For $x \in V$ let $\operatorname{Tr}_V(x)$ be the trace of the linear map $y \mapsto xy$ of $V$. If $\alpha \in \mathcal{O}_K$ has the class $x$, then the matrix of multiplication by $x$ is the reduction of the matrix of multiplication by $\alpha$. So $\operatorname{Tr}_V(x)$ is the class of $\operatorname{Tr}(\alpha)$ modulo $p$, and
$$ d_K \equiv \det\bigl(\operatorname{Tr}_V(\bar\omega_i\bar\omega_j)\bigr) \pmod p . $$ {#eq:ramk-disc-mod-p}
The right side is not $0$ exactly when the bilinear form $(x, y) \mapsto \operatorname{Tr}_V(xy)$ on $V$ is nondegenerate, that is, when no $x \neq 0$ satisfies $\operatorname{Tr}_V(xy) = 0$ for all $y$.

::: theorem thm:ramk-discriminant (Dedekind's discriminant theorem)
A prime $p$ is ramified in $K$ exactly when $p$ divides $d_K$. So only finitely many primes are ramified in $K$.
:::

::: proof
Let $p\mathcal{O}_K = \mathfrak{p}_1^{e_1} \cdots \mathfrak{p}_g^{e_g}$.

Suppose first that some $e_i$ is at least $2$. Then the ideal $\mathfrak{p}_1 \cdots \mathfrak{p}_g$ is strictly larger than $p\mathcal{O}_K$. So there is $x \neq 0$ in $V$ that is the class of an element of $\mathfrak{p}_1 \cdots \mathfrak{p}_g$. With $m = \max e_i$ we have $x^m = 0$. For every $y \in V$ also $(xy)^m = 0$, so multiplication by $xy$ is a nilpotent map, and its trace is $0$. Hence the form is degenerate, and $p \mid d_K$.

Now let all $e_i$ be $1$. By the Chinese remainder theorem $V$ is the product of the fields $V_i = \mathcal{O}_K/\mathfrak{p}_i$. Multiplication by $x = (x_1, \dots, x_g)$ acts on each factor separately, so
$$ \operatorname{Tr}_V(x) = \sum_{i=1}^{g} \operatorname{Tr}_{V_i/\mathbb{F}_p}(x_i) . $$ {#eq:ramk-trace-sum}
In a basis of $V$ that consists of bases of the factors, the matrix of the form has blocks along the diagonal, one for each $V_i$. A finite extension of the finite field $\mathbb{F}_p$ is separable, so the determinant of each block is not $0$ (A7, @lem:intx-trace-form). So the form is nondegenerate, and $p$ does not divide $d_K$. The last sentence follows because $d_K \neq 0$.
:::

::: lean thm:ramk-discriminant
:::

::: example ex:ramk-ramified (Reading the discriminant)
- Dedekind's cubic field has $d_K = -503$, and $503$ is prime. So $503$ is its only ramified prime. The discriminant of the polynomial $x^3 - x^2 - 2x - 8$ is $-2012$, and its divisor $2$ is not ramified. The index of $a$ is prime to $503$, and modulo $503$ the polynomial is $(x - 354)^2(x - 299)$. So there are two primes over $503$, one with $e = 2$ and one with $e = 1$, both with $f = 1$.
- In $\mathbb{Q}(\zeta_p)$ with an odd prime $p$, the discriminant is $\pm p^{p-2}$ by @eq:nrmd-cyclotomic. So $p$ is the only ramified prime. As for $p = 5$, $\Phi_p(x) \equiv (x - 1)^{p-1}$ modulo $p$, so $p$ is totally ramified. The numbers $(1 - \zeta_p^i)/(1 - \zeta_p)$ are units for $1 \leq i < p$ (compare @exr:nrmd-one-minus-zeta), and $p = \Phi_p(1)$ is the product of the $1 - \zeta_p^i$. So $(p) = (1 - \zeta_p)^{p-1}$.
- For squarefree $d$, the ramified primes of $\mathbb{Q}(\sqrt d)$ are the divisors of $d$, and also $2$ when $d \equiv 3 \pmod 4$. This agrees with @prop:ramk-quadratic.
:::

Often one does not know $d_K$ but only the polynomial $f(x)$ of a generator $a$. By @thm:nrmd-index, $\operatorname{disc} f = [\mathcal{O}_K : \mathbb{Z}[a]]^2\, d_K$. So a prime that does not divide $\operatorname{disc} f$ is unramified, and it does not divide the index either. A prime that divides $\operatorname{disc} f$ exactly once is ramified. Only the primes whose square divides $\operatorname{disc} f$ need more work.

Is there a field other than $\mathbb{Q}$ in which no prime is ramified? By the theorem this asks for a field with $d_K = \pm 1$. Chapter 5 proves with the geometry of numbers that there is none. Over a larger base field such extensions exist: $\mathbb{Q}(\sqrt{-5}, i)$ is an extension of degree $2$ of $\mathbb{Q}(\sqrt{-5})$ in which every prime is unramified (@exr:ramk-unramified). The different of an extension, in the next section, shows this at once.

::: check chk:ramk-discriminant
1. The field of a root of $x^3 - x - 1$ has the discriminant $-23$. Which primes are ramified? Factor the polynomial modulo $23$, and give $e$ and $f$ for each prime over $23$.
2. The polynomial $x^4 - x - 1$ has the discriminant $-283$. Which primes are ramified in the field of a root?
3. Which primes are ramified in $\mathbb{Q}(\sqrt{21})$, and which in $\mathbb{Q}(\sqrt{15})$?
:::
