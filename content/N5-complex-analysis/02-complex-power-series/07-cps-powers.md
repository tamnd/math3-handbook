---
title: Powers and roots
---

For $x > 0$ and real $a$, N1 defined the [[real-power]] $x^a = e^{a \ln x}$ (@def:real-power). With a branch of the logarithm the same formula works for complex numbers, and the choice of the branch becomes a choice of the power.

::: definition def:cps-power (Complex powers)
Let $L$ be a branch of the logarithm on an open set $U$, and let $a \in \mathbb{C}$. The function $z \mapsto e^{a L(z)}$ on $U$ is a branch of the **complex power** $z^a$. For $z \ne 0$, the **principal power** is
$$ z^a = e^{a \operatorname{Log} z} . $$ {#eq:cps-principal-power}
The **principal square root** is $\sqrt{z} = z^{1/2} = e^{\frac12 \operatorname{Log} z} = \sqrt{|z|} \, e^{i \operatorname{Arg}(z)/2}$, with $\sqrt{0} = 0$.
:::

::: lean def:cps-power
:::

A branch $e^{aL(z)}$ of the power is holomorphic on $U$, as a composition of holomorphic functions, and the chain rule gives
$$ \frac{d}{dz} e^{a L(z)} = \frac{a}{z} \, e^{a L(z)} = a \, e^{(a - 1) L(z)} . $$
So the derivative of $z^a$ is $a z^{a-1}$, where both powers use the same branch. The principal power is holomorphic on the slit plane $\mathbb{C}^-$.

## All the values

By @eq:cps-all-logs, the logarithms of $z \ne 0$ are $\operatorname{Log} z + 2\pi i k$, so the values that branches of $z^a$ can take at $z$ are
$$ e^{a(\operatorname{Log} z + 2\pi i k)} = z^a \, e^{2\pi i k a} , \qquad k \in \mathbb{Z} , $$ {#eq:cps-all-powers}
with the principal power $z^a$. Two of them agree when $(k - k') a$ is an integer (@thm:cps-exp-periodic). If $a$ is an integer, all values agree with the usual power $z^a$. If $a = p/q$ in lowest terms, there are exactly $q$ values, the principal value times the $q$-th roots of unity. Otherwise there are infinitely many values.

::: example ex:cps-i-to-i (The number $i^i$)
The principal logarithm of $i$ is $i\pi/2$, so the principal value is $i^i = e^{i \cdot i\pi/2} = e^{-\pi/2} = 0.2079$, a real number. By @eq:cps-all-powers all values are $e^{-\pi/2 - 2\pi k}$ for integers $k$, and all of them are real. The value for $k = -1$ is $e^{3\pi/2} = 111.3$.
:::

## The principal square root

The principal square root halves the principal argument. Since $\operatorname{Arg} z \in (-\pi, \pi)$ on the slit plane, the root $\sqrt{z}$ has an argument in $(-\pi/2, \pi/2)$, so it lies in the right half plane $\operatorname{Re} w > 0$.

::: proposition prop:cps-sqrt (The square root maps the slit plane onto a half plane)
The principal square root maps the slit plane $\mathbb{C}^-$ one to one onto the half plane $H = \{ w : \operatorname{Re} w > 0 \}$, and its inverse is $w \mapsto w^2$. Its derivative is $1/(2\sqrt{z})$.
:::

::: proof
We saw that $\sqrt{z} \in H$, and $(\sqrt z)^2 = z$. Let $w \in H$, and write $w = |w| e^{i\varphi}$ with $\varphi \in (-\pi/2, \pi/2)$. Then $w^2 = |w|^2 e^{2i\varphi}$ with $2\varphi \in (-\pi, \pi)$, so $w^2 \in \mathbb{C}^-$, $\operatorname{Arg}(w^2) = 2\varphi$, and $\sqrt{w^2} = |w| e^{i\varphi} = w$. So the two maps are inverse to each other. The derivative is $\frac12 z^{-1/2} = 1/(2\sqrt z)$ by the rule above.
:::

::: lean prop:cps-sqrt
:::

@fig:cps-sqrt shows a polar grid of the slit plane and its image.

::: figure fig:cps-sqrt {fig=n5-cps-sqrt width=0.75}
(a) The slit plane $\mathbb{C} \setminus (-\infty, 0]$, with the circles $|z| = 1, 2, 3, 4$ and the rays at the angles $k\pi/4$ for $k = -3, \dots, 3$. (b) Their images under $\sqrt{z}$: half circles of radii $1$, $1.414$, $1.732$ and $2$, and rays at the angles $k\pi/8$ in the right half plane. The two sides of the cut go to the two halves of the imaginary axis.
:::

The principal square root is not continuous on the negative axis, and @exr:cps-no-sqrt shows that no square root is continuous on a whole circle about $0$.

::: pitfall pit:cps-power-rules
The rules $(zw)^a = z^a w^a$ and $(z^a)^b = z^{ab}$ fail for principal powers: $\sqrt{-1} \cdot \sqrt{-1} = -1$, while $\sqrt{(-1)(-1)} = 1$. The rule $z^a z^b = z^{a+b}$ does hold for one branch, since $e^{aL} e^{bL} = e^{(a+b)L}$.
:::

## The binomial series

N1 proved Newton's binomial series $(1 + x)^a = \sum_n \binom{a}{n} x^n$ for real $a$ and $|x| < 1$ (@thm:binomial-series). The binomial coefficient
$$ \binom{a}{n} = \frac{a(a - 1) \cdots (a - n + 1)}{n!} $$
makes sense for a complex $a$, and so does the series of the [[binomial-series]].

::: proposition prop:cps-binomial (The binomial series)
For $a \in \mathbb{C}$ and $|z| < 1$, with the principal power,
$$ (1 + z)^a = \sum_{n=0}^{\infty} \binom{a}{n} z^n . $$ {#eq:cps-binomial}
:::

::: proof
If $a$ is a nonnegative integer, the sum is finite, and @eq:cps-binomial is the binomial formula. Otherwise $\binom{a}{n} \ne 0$ for all $n$, and
$$ \left| \binom{a}{n} \Big/ \binom{a}{n+1} \right| = \frac{n + 1}{|a - n|} \to 1 , $$
so the series has the radius $1$. Call its sum $B(z)$. Since $(n + 1) \binom{a}{n+1} = (a - n) \binom{a}{n}$, the coefficient of $z^n$ in $(1 + z) B'(z)$ is
$$ (n + 1) \binom{a}{n+1} + n \binom{a}{n} = a \binom{a}{n} , $$
and $(1 + z) B' = a B$ on the disc. The principal power $P(z) = (1 + z)^a$ is holomorphic and nonzero on the disc, with $(1 + z) P' = a P$. Then
$$ \left( \frac{B}{P} \right)' = \frac{B' P - B P'}{P^2} = \frac{1}{P} \left( B' - \frac{a B}{1 + z} \right) = 0 , $$
so $B/P$ is constant on the disc (@thm:hol-zero-derivative). At $z = 0$ both $B$ and $P$ are $1$, so $B = P$.
:::

::: lean prop:cps-binomial
:::

For $a = 1/2$ the proposition gives the series of the principal square root,
$$ \sqrt{1 + z} = 1 + \frac{z}{2} - \frac{z^2}{8} + \frac{z^3}{16} - \frac{5 z^4}{128} + \cdots , \qquad |z| < 1 . $$

::: check chk:cps-powers
1. Compute the principal value of $2^i$, and all values of $1^{1/4}$.
2. Show that $|z^a| = |z|^{\operatorname{Re} a} e^{-\operatorname{Im} a \operatorname{Arg} z}$ for the principal power.
3. Find the first three terms of the series of $(1 + z)^i$.
:::
