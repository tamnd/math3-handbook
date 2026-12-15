---
title: Sums of arithmetic functions
---

The values of $\tau(n)$ jump about (@fig:arf-opening), but their sums are regular. This section finds the size of
$$
D(x) = \sum_{n \leq x} \tau(n) \qquad \text{and} \qquad \Phi(x) = \sum_{n \leq x} \varphi(n)
$$
for real $x \geq 1$, with explicit bounds on the error. The sums run over the integers $n$ with $1 \leq n \leq x$. The tools are a change in the order of summation and a comparison with an integral.

## The divisor problem

The sum $D(x)$ counts the pairs $(d, e)$ of positive integers with $de \leq x$: each $n \leq x$ contributes the $\tau(n)$ pairs with $de = n$. These are the lattice points on or under the hyperbola $de = x$. Count them by columns. For a fixed $d \leq x$, the possible $e$ are $1, \dots, \lfloor x/d \rfloor$. So
$$
D(x) = \sum_{d \leq x} \Big\lfloor \frac{x}{d} \Big\rfloor .
$$
Now $\lfloor x/d \rfloor$ is $x/d$ minus a number in $[0, 1)$, so $D(x)$ is close to $x$ times the harmonic sum $H(x) = \sum_{n \leq x} 1/n$.

::: lemma lem:arf-harmonic (The harmonic sum)
For real $x \geq 1$, $\ \log x < H(x) \leq 1 + \log x$.
:::

::: proof
Let $m = \lfloor x \rfloor$. Since $1/t$ decreases, $1/n > \int_n^{n+1} dt/t$ for each $n \geq 1$, and $1/n < \int_{n-1}^{n} dt/t$ for $n \geq 2$. Summing over $n \leq m$ gives
$$
H(x) > \int_1^{m+1} \frac{dt}{t} = \log(m + 1) > \log x , \qquad H(x) \leq 1 + \int_1^m \frac{dt}{t} = 1 + \log m \leq 1 + \log x .
$$
:::

::: theorem thm:arf-divisor-sum (The sum of the divisor function)
For real $x \geq 1$,
$$
x \log x - x < D(x) \leq x \log x + x .
$$
So the average $D(x)/x$ of $\tau(n)$ for $n \leq x$ differs from $\log x$ by less than 1.
:::

::: proof
Write $\lfloor x/d \rfloor = x/d - \theta_d$ with $0 \leq \theta_d < 1$. Then $D(x) = x H(x) - \sum_{d \leq x} \theta_d$, and the sum of the $\theta_d$ lies in $[0, x)$. With @lem:arf-harmonic, $D(x) \leq x H(x) \leq x \log x + x$ and $D(x) > x H(x) - x > x \log x - x$.
:::

The error bound $x$ is crude. Dirichlet found a better count in 1849 [@dirichlet1849]. The region $de \leq x$ is symmetric in $d$ and $e$, and each point has $d \leq \sqrt{x}$ or $e \leq \sqrt{x}$. So it is enough to count the two strips near the axes, and to subtract the square where they overlap, as in @fig:arf-hyperbola.

::: proposition prop:arf-hyperbola (The hyperbola method)
Let $x \geq 1$ and $s = \lfloor \sqrt{x} \rfloor$. Then
$$
D(x) = 2 \sum_{d \leq s} \Big\lfloor \frac{x}{d} \Big\rfloor - s^2 .
$$
:::

::: proof
Let $A$ be the set of the pairs $(d, e)$ with $de \leq x$ and $d \leq s$, and $B$ the set of those with $e \leq s$. If $d > s$ and $e > s$, then $d, e \geq s + 1 > \sqrt{x}$ and $de > x$. So every pair lies in $A$ or in $B$, and $D(x) = |A| + |B| - |A \cap B|$. By the count by columns, $|A| = \sum_{d \leq s} \lfloor x/d \rfloor$, and $|B| = |A|$ by symmetry. A pair with $d, e \leq s$ has $de \leq s^2 \leq x$, so $A \cap B$ is the whole square $\{1, \dots, s\}^2$, with $s^2$ points.
:::

This counting trick is the **hyperbola method**. It computes $D(x)$ in about $\sqrt{x}$ steps instead of $x$. It also gives a sharper estimate. In the sum over $d \leq s$ the error from the floors is less than $s \leq \sqrt{x}$, not $x$, and with a finer form of @lem:arf-harmonic Dirichlet obtained
$$
D(x) = x \log x + (2\gamma - 1) x + R(x), \qquad |R(x)| \leq C \sqrt{x} ,
$$
for a constant $C$. Here $\gamma = 0.5772\ldots$ is Euler's constant, the limit of $H(x) - \log x$ (@sec:arf-link-limits). @exr:arf-dirichlet-divisor asks for the details, and @fig:arf-tau-average shows the result.

::: figure fig:arf-hyperbola {fig=t1-arf-hyperbola width=0.5}
The 111 lattice points with $de \leq 30$. Here $s = 5$. The strip $d \leq 5$ (blue and dark) has $30 + 15 + 10 + 7 + 6 = 68$ points, the strip $e \leq 5$ (orange and dark) has 68 too, and they share the $5 \times 5$ square (dark). So $D(30) = 2 \cdot 68 - 25 = 111$.
:::

::: figure fig:arf-tau-average {fig=t1-arf-tau-average width=0.85}
The quantity $(D(x) - x \log x)/x$ for $x \leq 1000$. By @thm:arf-divisor-sum it lies between $-1$ and 1. In fact it settles near $2\gamma - 1 = 0.1544\ldots$ (dashed), and the swings shrink like $1/\sqrt{x}$.
:::

How small can $R(x)$ be made? The bound $C\sqrt{x}$ has been lowered many times, to powers $x^{\theta}$ with $\theta$ a little below $1/3$. Hardy proved in 1916 that no exponent below $1/4$ works. The best exponent is unknown, and finding it is the Dirichlet divisor problem. [@hardy2008, Section 18.2] proves the estimate with $\sqrt{x}$.

## The sum of Euler's function

For $\varphi$ the main term comes from Möbius inversion. We use two facts from N1: the series $\sum_{d \geq 1} \mu(d)/d^2$ converges absolutely, and
$$
\sum_{d=1}^{\infty} \frac{\mu(d)}{d^2} = \frac{6}{\pi^2} .
$$
The second fact follows from $\sum_{m \geq 1} 1/m^2 = \pi^2/6$, a result of Euler. Multiply the two absolutely convergent series and collect the terms with $md = n$; the coefficient of $1/n^2$ is $\sum_{d \mid n} \mu(d) = \varepsilon(n)$, so the product is 1.

::: proposition prop:arf-phi-sum (The sum of Euler's function)
For real $x \geq 1$,
$$
\Big| \Phi(x) - \frac{3}{\pi^2} x^2 \Big| \leq x (2 + \log x) .
$$
:::

::: proof
By @prop:arf-phi-mobius, $\varphi(n) = \sum_{de = n} \mu(d) \, e$. Sum over $n \leq x$ and collect the terms with a fixed $d$; then $e$ runs over $1, \dots, \lfloor x/d \rfloor$:
$$
\Phi(x) = \sum_{d \leq x} \mu(d) \sum_{e \leq x/d} e = \sum_{d \leq x} \mu(d) \, \frac{\lfloor y_d \rfloor (\lfloor y_d \rfloor + 1)}{2}, \qquad y_d = \frac{x}{d} .
$$
Write $\lfloor y \rfloor = y - \theta$ with $0 \leq \theta < 1$. Then $\lfloor y \rfloor (\lfloor y \rfloor + 1)/2 = y^2/2 + E$ with $E = y(1 - 2\theta)/2 + (\theta^2 - \theta)/2$, so $|E| \leq y/2 + 1/8 \leq y$ for $y \geq 1$. Hence
$$
\Phi(x) = \frac{x^2}{2} \sum_{d \leq x} \frac{\mu(d)}{d^2} + E', \qquad |E'| \leq \sum_{d \leq x} \frac{x}{d} \leq x (1 + \log x) ,
$$
by @lem:arf-harmonic. Finally let $m = \lfloor x \rfloor$. The tail satisfies $\big| \sum_{d > m} \mu(d)/d^2 \big| \leq \sum_{d > m} \frac{1}{d(d-1)} = \frac{1}{m} \leq \frac{2}{x}$. So replacing the partial sum by $6/\pi^2$ changes the main term by at most $\frac{x^2}{2} \cdot \frac{2}{x} = x$.
:::

So $\Phi(x)$ is $3x^2/\pi^2$ up to an error of order $x \log x$, and the average of $\varphi(n)/n$ over $n \leq x$ is close to $6/\pi^2$. The true error is far smaller: for $x \leq 1000$ it stays below $0.7x$.

## Coprime pairs

What is the chance that two integers are coprime? Let $C(N)$ be the number of pairs $(a, b)$ with $1 \leq a, b \leq N$ and $\gcd(a, b) = 1$. For a fixed $b$ there are $\varphi(b)$ values $a \leq b$ coprime to $b$, and $a = b$ occurs only for $b = 1$. So the pairs with $a \leq b$ number $\Phi(N)$, the pairs with $a \geq b$ as well, and only $(1, 1)$ is in both:
$$
C(N) = 2 \Phi(N) - 1 .
$$
By @prop:arf-phi-sum, $C(N)/N^2$ differs from $6/\pi^2 = 0.6079\ldots$ by at most $(5 + 2\log N)/N$. So a pair chosen at random from $\{1, \dots, N\}^2$ is coprime with probability close to $6/\pi^2$, about 61 percent. @fig:arf-coprime-grid shows the case $N = 40$, with $C(40) = 979$ pairs, 61.2 percent.

::: figure fig:arf-coprime-grid {fig=t1-arf-coprime-grid width=0.5}
A dot at each coprime pair $(a, b)$ with $1 \leq a, b \leq 40$: 979 of the 1600 points. The rows and columns of even numbers keep only the odd partners, and the diagonal is empty except at $(1, 1)$.
:::

::: check chk:arf-averages
1. Compute $D(10)$ from the table of @sec:arf-functions, and again with @prop:arf-hyperbola.
2. Check the bounds of @thm:arf-divisor-sum at $x = 10$.
3. Compute $\Phi(10)$ and $C(10)$, and compare $C(10)/100$ with $6/\pi^2$.
:::
