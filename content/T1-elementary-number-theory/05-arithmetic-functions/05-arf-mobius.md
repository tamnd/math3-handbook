---
title: Möbius inversion
---

The constant function $\mathbf{1}$ has $\mathbf{1}(1) = 1$, so it has a Dirichlet inverse. The inverse is the Möbius function. This one fact turns every sum over divisors around.

::: proposition prop:arf-mobius-sum (The sum of mu over the divisors)
For every $n \geq 1$,
$$
\sum_{d \mid n} \mu(d) = \begin{cases} 1 & \text{if } n = 1, \\ 0 & \text{if } n > 1. \end{cases}
$$
In other words, $\mu * \mathbf{1} = \varepsilon$.
:::

::: proof
Both sides are multiplicative, the left side by @thm:arf-multiplicative-sum. At a prime power $p^a$ with $a \geq 1$, the left side is $\mu(1) + \mu(p) = 1 - 1 = 0$, since $\mu(p^j) = 0$ for $j \geq 2$. This agrees with $\varepsilon(p^a) = 0$.
:::

::: lean prop:arf-mobius-sum
:::

For a direct view, let $n > 1$ have $r \geq 1$ distinct prime factors. The squarefree divisors of $n$ are the products of subsets of these primes, and $\binom{r}{j}$ of them have $j$ factors. So the sum is $\sum_j (-1)^j \binom{r}{j} = (1 - 1)^r = 0$.

::: theorem thm:arf-mobius-inversion (Möbius inversion)
Let $f$ and $g$ be arithmetic functions. Then
$$
g(n) = \sum_{d \mid n} f(d) \ \text{ for all } n \quad \text{if and only if} \quad f(n) = \sum_{d \mid n} \mu(d) \, g(n/d) \ \text{ for all } n .
$$
:::

::: proof
The left statement says $g = f * \mathbf{1}$, and the right one says $f = g * \mu$. If $g = f * \mathbf{1}$, then $g * \mu = f * (\mathbf{1} * \mu) = f * \varepsilon = f$ by @prop:arf-convolution-rules and @prop:arf-mobius-sum. If $f = g * \mu$, then $f * \mathbf{1} = g * (\mu * \mathbf{1}) = g$ in the same way.
:::

::: lean thm:arf-mobius-inversion
:::

This equivalence is the **Möbius inversion formula**. Möbius found it in 1832, in a paper on the inversion of series [@mobius1832]. Whenever a quantity $g(n)$ is a sum of a simpler quantity $f(d)$ over the divisors $d$ of $n$, the formula recovers $f$. @fig:arf-mobius shows the values of $\mu$ that it uses.

::: figure fig:arf-mobius {fig=t1-arf-mobius width=0.95}
The Möbius function for $n \leq 100$: a blue tick up where $\mu(n) = 1$ (31 times), a teal tick down where $\mu(n) = -1$ (30 times), and a grey dot where $\mu(n) = 0$ (39 times). The orange line is the running sum $M(n) = \mu(1) + \dots + \mu(n)$, which stays between $-4$ and 2 here.
:::

The running sum $M(x) = \sum_{n \leq x} \mu(n)$ is the Mertens function. In the figure it stays small. The statement that $M(x)/x$ tends to 0 is known to be equivalent to the prime number theorem, which Chapter 10 states.

::: proposition prop:arf-phi-mobius (Phi by inversion)
For every $n \geq 1$,
$$
\varphi(n) = \sum_{d \mid n} \mu(d) \, \frac{n}{d} = n \prod_{p \mid n} \Big( 1 - \frac{1}{p} \Big) .
$$
:::

::: proof
@thm:ord-sum-phi says $\mathrm{id} = \varphi * \mathbf{1}$, so $\varphi = \mathrm{id} * \mu$ by @thm:arf-mobius-inversion. This is the sum. Only the squarefree divisors count, and these are the products of the subsets of the primes of $n$. So the sum is $n$ times the expansion of the product $\prod_{p \mid n} (1 - 1/p)$.
:::

::: lean prop:arf-phi-mobius
:::

::: example ex:arf-mangoldt-inversion (The von Mangoldt function by inversion)
Let $n = p_1^{a_1} \cdots p_r^{a_r}$. The divisors $d$ with $\Lambda(d) \neq 0$ are the powers $p_i^j$ with $1 \leq j \leq a_i$, and each contributes $\log p_i$. So
$$
\sum_{d \mid n} \Lambda(d) = \sum_{i=1}^{r} a_i \log p_i = \log n .
$$
By inversion, $\Lambda(n) = \sum_{d \mid n} \mu(d) \log(n/d) = -\sum_{d \mid n} \mu(d) \log d$, where the last step uses $\sum_{d \mid n} \mu(d) \log n = 0$ for $n > 1$. Chapter 10 starts from this identity.
:::

## Necklaces and irreducible polynomials

F1 proved Fermat's little theorem by counting strings of beads (@fig:necklaces). Möbius inversion completes that count for any length. Fix $a$ colours. A string $s = (c_0, \dots, c_{n-1})$ is primitive if all of its $n$ rotations are different.

::: proposition prop:arf-irreducible-count (Primitive strings and necklaces)
Let $P_a(n)$ be the number of primitive strings of length $n$ in $a$ colours. Then
$$
\sum_{d \mid n} P_a(d) = a^n, \qquad P_a(n) = \sum_{d \mid n} \mu(d) \, a^{n/d} ,
$$
and $n$ divides $P_a(n)$. The quotient $P_a(n)/n$ is the number of primitive necklaces, the classes of primitive strings under rotation.
:::

::: proof
Let $s$ be a string of length $n$. Call $k$ a period of $s$ if the rotation by $k$ leaves $s$ the same, for $0 < k \leq n$. The sum of two periods, reduced modulo $n$, is again a period, or 0. Let $d$ be the least period. Dividing any period $k$ by $d$ leaves a remainder that is again a period or 0, and it is less than $d$, so it is 0. Thus the periods are the multiples of $d$, and $d \mid n$ since $n$ is a period.

So $s$ is the block $(c_0, \dots, c_{d-1})$ repeated $n/d$ times, and this block is a primitive string of length $d$. Conversely, each primitive block of length $d \mid n$, repeated, gives a string of least period $d$. Sorting all $a^n$ strings by their least period gives the first formula, and @thm:arf-mobius-inversion gives the second. The rotations of a primitive string are primitive and all different, so the primitive strings fall into classes of exactly $n$.
:::

For a prime $n = p$, the formula gives $P_a(p) = a^p - a$, and $p \mid a^p - a$ is Fermat's little theorem again. For $a = 2$ and $n = 1, \dots, 8$, the numbers of primitive necklaces are $2, 1, 2, 3, 6, 9, 18, 30$. For instance $n = 4$ gives $(16 - 4)/4 = 3$: the classes of $0001$, $0011$ and $0111$.

The same numbers count polynomials. Let $N_p(n)$ be the number of monic irreducible polynomials of degree $n$ modulo a prime $p$. A theorem on finite fields, proved in A5, says that $x^{p^n} - x$ is the product of all monic irreducible polynomials modulo $p$ whose degree divides $n$. Comparing degrees gives $\sum_{d \mid n} d \, N_p(d) = p^n$, and Möbius inversion gives
$$
N_p(n) = \frac{1}{n} \sum_{d \mid n} \mu(d) \, p^{n/d} = \frac{P_p(n)}{n} .
$$
So there are as many irreducible polynomials of degree $n$ modulo $p$ as primitive necklaces of length $n$ in $p$ colours. Modulo 2 there are 3 of degree 4: $x^4 + x + 1$, $x^4 + x^3 + 1$ and $x^4 + x^3 + x^2 + x + 1$. The tests of the package `arith` list all monic polynomials of small degree modulo 2, 3 and 5, remove the products, and compare the counts with the formula.

## A product form

Möbius inversion has a multiplicative twin. If $F$ and $G$ take positive values, then $G(n) = \prod_{d \mid n} F(d)$ for all $n$ exactly when $F(n) = \prod_{d \mid n} G(n/d)^{\mu(d)}$ for all $n$. Take logarithms and apply @thm:arf-mobius-inversion to $\log F$ and $\log G$. Chapter 10 studies the cyclotomic polynomials $\Phi_n(x)$, defined by $x^n - 1 = \prod_{d \mid n} \Phi_d(x)$. The product form gives
$$
\Phi_n(x) = \prod_{d \mid n} \big( x^{n/d} - 1 \big)^{\mu(d)}, \qquad \text{so} \quad \Phi_6(x) = \frac{(x^6 - 1)(x - 1)}{(x^3 - 1)(x^2 - 1)} = x^2 - x + 1 .
$$

::: check chk:arf-mobius
1. Compute $\sum_{d \mid 60} \mu(d)$ and $\sum_{d \mid 60} \mu(d) \, 60/d$.
2. Use @prop:arf-irreducible-count to count the primitive necklaces of length 6 in 2 colours, and list them.
3. Count the monic irreducible polynomials of degree 2 modulo 5 and of degree 3 modulo 3.
:::
