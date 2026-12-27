---
title: The Gaussian integers
---

The identity $x^2 + y^2 = (x + yi)(x - yi)$ turns a sum of two squares into a product. Gauss used this ring in 1832 to study the residues of fourth powers [@irelandrosen1990]. We work in the ring of numbers $x + yi$.

::: definition def:sqs-gaussian-integer (Gaussian integers)
A Gaussian integer is a complex number $\alpha = a + bi$ with $a, b \in \mathbb{Z}$. The set of them is $\mathbb{Z}[i]$.
:::

::: lean def:sqs-gaussian-integer
:::

Each $\alpha \in \mathbb{Z}[i]$ is a **Gaussian integer**. Sums, differences and products of Gaussian integers are Gaussian integers. Divisibility is defined as in $\mathbb{Z}$: $\beta \mid \alpha$ if $\alpha = \kappa \beta$ for some $\kappa \in \mathbb{Z}[i]$.

::: definition def:sqs-norm (Norm)
The norm of $\alpha = a + bi$ is $N(\alpha) = \alpha \bar\alpha = a^2 + b^2$, where $\bar\alpha = a - bi$.
:::

::: lean def:sqs-norm
:::

So $N(\alpha) = |\alpha|^2$ is the **norm of a Gaussian integer** $\alpha$. It is a nonnegative integer, zero only for $\alpha = 0$, and $N(\alpha \beta) = N(\alpha) N(\beta)$, which is @prop:sqs-brahmagupta again. If $\beta \mid \alpha$, then $N(\beta) \mid N(\alpha)$ in $\mathbb{Z}$. A unit is a divisor of 1. Its norm divides 1, so the units are $\pm 1$ and $\pm i$. Two Gaussian integers are associates if one is a unit times the other.

::: definition def:sqs-gaussian-prime (Gaussian prime)
A Gaussian integer $\pi$ is prime if it is not 0 and not a unit, and each of its divisors is a unit or an associate of $\pi$.
:::

::: lean def:sqs-gaussian-prime
:::

Such a $\pi$ is a **Gaussian prime**. If $N(\pi)$ is a prime of $\mathbb{Z}$, then $\pi$ is a Gaussian prime, since a divisor has norm 1 or $N(\pi)$, and a divisor $\beta$ of norm $N(\pi)$ gives $\pi = \kappa \beta$ with $N(\kappa) = 1$. So $1 + i$, $2 + i$ and $3 + 2i$ are Gaussian primes, while $5 = (2 + i)(2 - i)$ is not.

## Division with remainder

::: proposition prop:sqs-gaussian-division (Division with remainder)
Let $\alpha, \beta \in \mathbb{Z}[i]$ with $\beta \neq 0$. There are $\kappa, \rho \in \mathbb{Z}[i]$ with $\alpha = \kappa \beta + \rho$ and $N(\rho) \leq N(\beta)/2$.
:::

::: proof
Write the complex number $\alpha / \beta = s + ti$ with $s, t$ rational. Let $m$ and $n$ be integers nearest to $s$ and $t$, so $|s - m| \leq \frac12$ and $|t - n| \leq \frac12$, and let $\kappa = m + ni$. Then $\rho = \alpha - \kappa \beta$ is a Gaussian integer, and
$$
N(\rho) = |\alpha / \beta - \kappa|^2 \, N(\beta) = \bigl( (s - m)^2 + (t - n)^2 \bigr) N(\beta) \leq \tfrac12 N(\beta) .
$$
:::

::: lean prop:sqs-gaussian-division
:::

The quotient $\kappa$ is the lattice point nearest to $\alpha / \beta$, as in @fig:sqs-gaussian-division.

::: figure fig:sqs-gaussian-division {fig=t1-sqs-gaussian-division width=0.6}
Division of $\alpha = 27 + 23i$ by $\beta = 8 + i$. The quotient $\alpha / \beta = (239 + 157i)/65 \approx 3.68 + 2.42i$ lies in the unit square around $\kappa = 4 + 2i$. The remainder $\rho = \alpha - \kappa \beta = -3 + 3i$ has norm $18 \leq 65/2$.
:::

As in $\mathbb{Z}$, repeated division gives Euclid's algorithm. The norms of the remainders decrease, so it stops.

::: algorithm alg:sqs-gaussian-gcd (Euclid's algorithm in the Gaussian integers)
1. given $\alpha, \beta \in \mathbb{Z}[i]$
2. while $\beta \neq 0$
3. | let $\kappa$ be the Gaussian integer nearest to $\alpha / \beta$
4. | replace $(\alpha, \beta)$ with $(\beta, \alpha - \kappa \beta)$
5. return $\alpha$
:::

The result $\gamma$ is a gcd of $\alpha$ and $\beta$: it divides both, and each common divisor divides it. It is unique up to a unit. Running the steps back writes $\gamma = \mu \alpha + \nu \beta$ with $\mu, \nu \in \mathbb{Z}[i]$, as Bézout's identity does in F1. The proofs of F1 then carry over word for word. If a Gaussian prime $\pi$ divides $\alpha \beta$ and not $\alpha$, then $\gcd(\pi, \alpha) = 1$, so $1 = \mu \pi + \nu \alpha$, and $\pi$ divides $\beta = \mu \pi \beta + \nu \alpha \beta$. This is Euclid's lemma in $\mathbb{Z}[i]$. Every nonzero nonunit is a product of Gaussian primes, by induction on the norm. By Euclid's lemma this product is unique up to order and units. So $\mathbb{Z}[i]$ has unique factorization.

## The Gaussian primes

::: theorem thm:sqs-gaussian-primes (The Gaussian primes) {lean="none: this library has the rational primes that stay prime in the Gaussian integers, but not the list of all Gaussian primes up to units"}
Up to units, the Gaussian primes are:

- $1 + i$, of norm 2;
- the primes $q \equiv 3 \pmod 4$ of $\mathbb{Z}$, of norm $q^2$;
- $a + bi$ and $a - bi$ for each prime $p = a^2 + b^2 \equiv 1 \pmod 4$, of norm $p$; these two are not associates.
:::

::: proof
Let $\pi$ be a Gaussian prime. It divides $\pi \bar\pi = N(\pi)$, a product of primes of $\mathbb{Z}$, so by Euclid's lemma it divides one of them, say $p$. Then $N(\pi) \mid N(p) = p^2$, so $N(\pi)$ is $p$ or $p^2$.

If $N(\pi) = p$, then $\pi = a + bi$ with $a^2 + b^2 = p$, so $p = 2$ and $\pi$ is an associate of $1 + i$, or $p \equiv 1 \pmod 4$. If $N(\pi) = p^2$, then $p = \kappa \pi$ with $N(\kappa) = 1$, so $p$ itself is a Gaussian prime. This fails for $p = 2$ and for $p \equiv 1 \pmod 4$, since $p = (a + bi)(a - bi)$ with factors of norm $p$. So $p \equiv 3 \pmod 4$.

Conversely, each listed number of prime norm is a Gaussian prime. A prime $q \equiv 3 \pmod 4$ is one too: a factor $\beta$ that is neither a unit nor an associate has $N(\beta) = q$, but $q$ is not a sum of two squares. Last, if $a - bi = \varepsilon (a + bi)$ for a unit $\varepsilon$, then a check of the four units gives $a = 0$, $b = 0$ or $a = \pm b$, which is impossible for an odd prime $a^2 + b^2$.
:::

@fig:sqs-gaussian-plane shows the Gaussian primes of norm below 400. The picture has the symmetries of the square, since units and conjugation map primes to primes.

::: figure fig:sqs-gaussian-plane {fig=t1-sqs-gaussian-plane width=0.7}
The 316 Gaussian primes $a + bi$ with $a^2 + b^2 < 400$. On the axes (orange) lie the primes $q \equiv 3 \pmod 4$ up to 19 and their associates. The others have prime norm $2$ or $p \equiv 1 \pmod 4$.
:::

Now we can prove @prop:sqs-r2. Write $n = 2^c \prod p_j^{e_j} \prod q_k^{f_k}$, and $p_j = \pi_j \bar\pi_j$. If $x + yi$ has norm $n$, its factorization into primes has the form
$$
x + yi = \varepsilon \, (1 + i)^c \prod_j \pi_j^{u_j} \bar\pi_j^{\,e_j - u_j} \prod_k q_k^{f_k / 2} ,
$$
since the norms must multiply to $n$. Each $q_k$ appears with norm $q_k^2$, so all $f_k$ must be even. Conversely, each choice of the unit $\varepsilon$ and of $0 \leq u_j \leq e_j$ gives a point, and by unique factorization different choices give different points. So $r_2(n) = 4 \prod (e_j + 1)$ when all $f_k$ are even, and 0 otherwise.

## Finding x and y fast

The Gaussian gcd finds $p = x^2 + y^2$ in about $\log p$ steps.

::: algorithm alg:sqs-two-squares (A prime as a sum of two squares)
1. given a prime $p \equiv 1 \pmod 4$
2. find $c$ with $\left(\frac{c}{p}\right) = -1$, trying $c = 2, 3, 4, \dots$
3. let $a = c^{(p-1)/4} \bmod p$
4. let $x + yi$ be a gcd of $p$ and $a + i$, by @alg:sqs-gaussian-gcd
5. return $(|x|, |y|)$
:::

By Euler's criterion $a^2 = c^{(p-1)/2} \equiv -1 \pmod p$. So $p \mid a^2 + 1 = (a + i)(a - i)$. By @thm:sqs-gaussian-primes, $p = \pi \bar\pi$ with $N(\pi) = p$, and $\pi$ divides $a + i$ or $a - i$. In the second case $\bar\pi$ divides $a + i$. Either way the gcd $\gamma$ has a factor of norm $p$. But $p \nmid a + i$, since $(a + i)/p$ has imaginary part $1/p$. So $\gamma$ is not an associate of $p$, and $N(\gamma) = p$. For $p = 13$ and $a = 5$, one division gives $13 = 3 (5 + i) + (-2 - 3i)$, and the next has remainder 0. So $13 = 2^2 + 3^2$. The Go package `squares` follows the algorithm.

```go file=examples/T1/squares/squares.go region=gcd
    for w != (Gauss{}) {
        k := Quo(z, w)            // the lattice point nearest to z/w
        z, w = w, z.Sub(k.Mul(w)) // the remainder has norm at most N(w)/2
    }
    return z
```

::: check chk:sqs-gaussian
1. Compute $N(3 + 4i)$ and factor $3 + 4i$ into Gaussian primes.
2. Which of 2, 3, 7 and 13 are Gaussian primes?
3. Divide $7 + 5i$ by $2 + i$ with remainder, as in @prop:sqs-gaussian-division.
:::
