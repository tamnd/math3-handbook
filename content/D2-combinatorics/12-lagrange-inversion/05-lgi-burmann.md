---
title: The Bürmann form and its uses
---

The counts of the last section were coefficients of $T$ and of its powers. Many classes are built from trees by a further construction. A mapping is a set of cycles of rooted trees, and its series is $1/(1 - T)$ by @eq:lbl-mappings. Such a class has the series $H(T)$ for a known series $H$, and this section finds the coefficients of $H(T)$.

## The Lagrange-Bürmann formula

::: theorem thm:lgi-burmann (The Lagrange-Bürmann formula) {lean="none: rests on Lagrange inversion"}
Let $\phi$ be a formal power series with $\phi(0) \ne 0$, let $T = x \, \phi(T)$ with $T(0) = 0$, and let $H$ be a formal power series.

1. For $n \ge 1$,
$$ [x^n] \, H(T) = \frac{1}{n} [w^{n-1}] \, H'(w) \, \phi(w)^n . $$ {#eq:lgi-burmann}
2. For $n \ge 0$,
$$ [x^n] \, \frac{H(T)}{1 - x \, \phi'(T)} = [w^n] \, H(w) \, \phi(w)^n . $$ {#eq:lgi-burmann-second}
:::

::: proof
1. Write $H(w) = \sum_k h_k w^k$. For $n \ge 1$ the constant $h_0$ does not count, and $T^k$ has no term $x^n$ for $k > n$. So by @eq:lgi-powers,
$$ [x^n] \, H(T) = \sum_{k=1}^{n} h_k \frac{k}{n} [w^{n-k}] \, \phi^n = \frac{1}{n} [w^{n-1}] \Bigl( \sum_{k \ge 1} k \, h_k w^{k-1} \Bigr) \phi^n , $$
and the sum in the brackets is $H'(w)$.

2. Let $F(x) = \sum_m f_m x^m$ be the left side. Its denominator has the constant term 1, so $F$ is a power series. Put $x = \psi(w)$, where $\psi = w/\phi$ as in @sec:lgi-formula. Then $T(\psi(w)) = w$, and
$$ F(\psi(w)) = \frac{H(w)}{1 - \psi(w) \, \phi'(w)} . $$
The quotient rule gives $\psi' = (\phi - w\phi')/\phi^2 = (1 - \psi \phi')/\phi$, so the denominator is $\phi \, \psi'$. Multiply by $\psi'/\psi^{n+1}$:
$$ \sum_m f_m \, \psi^{m-n-1} \psi' = \frac{H(w)}{\phi(w) \, \psi(w)^{n+1}} = \frac{H(w) \, \phi(w)^n}{w^{n+1}} . $$
By @prop:lgi-residue the residue of the left side is $f_n$, as in the proof by residues. The residue of the right side is $[w^n] \, H(w) \, \phi(w)^n$.
:::

The first form is the **Lagrange-Bürmann formula**, after H. H. Bürmann, who found it in the 1790s. The second form often looks simpler. Differentiating $T = x \, \phi(T)$ gives $T'(1 - x \, \phi'(T)) = \phi(T) = T/x$, so the factor $1/(1 - x \, \phi'(T))$ is $x T'/T$.

::: example ex:lgi-raney-numbers (Sequences of m-ary trees)
Let $B = 1 + T$ with $T = x \, (1 + T)^m$, the series of the $m$-ary trees by their internal nodes, as in @sec:lgi-plane-trees. The sequences of $k$ such trees have the series $B^k = H(T)$ with $H(w) = (1 + w)^k$. By @eq:lgi-burmann, for $n \ge 1$,
$$ [x^n] \, B^k = \frac{k}{n} [w^{n-1}] \, (1 + w)^{mn + k - 1} = \frac{k}{n} \binom{mn + k - 1}{n - 1} = \frac{k}{mn + k} \binom{mn + k}{n} . $$
For $m = 3$ and $k = 2$ the pairs of ternary trees with $n = 1, 2, 3$ internal nodes in all number $2, 7, 30$. For $k = 1$ the formula gives $C^{(m)}_n$ again.
:::

## Mappings and Abel's identity

::: corollary cor:lgi-mappings (Mappings) {lean="none: rests on Lagrange-Bürmann"}
Let $T = x \, e^T$. Then
$$ \frac{1}{1 - T} = \sum_{n \ge 0} n^n \frac{x^n}{n!} , \qquad e^{bT} = \sum_{n \ge 0} b \, (b + n)^{n-1} \frac{x^n}{n!} , \qquad \frac{e^{bT}}{1 - T} = \sum_{n \ge 0} (b + n)^n \frac{x^n}{n!} $$
for each number $b$, where the term $n = 0$ of the second sum is 1.
:::

::: proof
Here $\phi(w) = e^w$ and $x \, \phi'(T) = x \, e^T = T$. So @eq:lgi-burmann-second with $H(w) = e^{bw}$ gives $[x^n] \, e^{bT}/(1 - T) = [w^n] \, e^{(b + n) w} = (b + n)^n/n!$. The case $b = 0$ is the first series. For the second, @eq:lgi-burmann with $H'(w) = b \, e^{bw}$ gives $[x^n] \, e^{bT} = \frac{1}{n} \cdot \frac{b \, (b + n)^{n-1}}{(n - 1)!}$ for $n \ge 1$.
:::

The first series says that there are $n^n$ mappings of $[n]$. This is no surprise, but it checks the decomposition of Chapter 8 into cycles of rooted trees: the structure that @eq:lbl-mappings describes has the right number of objects. The second series with $b = 1$ is $e^T = T/x$, and it gives the $(n + 1)^{n-1}$ rooted forests of Chapter 8. The same method counts the connected mappings.

::: example ex:lgi-connected-mappings (Connected mappings)
A connected mapping is one cycle of rooted trees, so its series is $C = \log \frac{1}{1 - T}$. With $H(w) = -\log(1 - w)$ and $H'(w) = 1/(1 - w)$, @eq:lgi-burmann gives
$$ n! \, [x^n] \, C = (n - 1)! \, [w^{n-1}] \, \frac{e^{nw}}{1 - w} = (n - 1)! \sum_{j=0}^{n-1} \frac{n^j}{j!} . $$
For $n = 1, 2, 3, 4$ this is $1, 3, 17, 142$.
:::

::: theorem thm:lgi-abel (Abel's identity) {lean="none: rests on Lagrange-Bürmann"}
For all numbers $a, b$ and $n \ge 0$,
$$ \sum_{k=0}^{n} \binom{n}{k} \, a \, (a + k)^{k-1} \, (b + n - k)^{n-k} = (a + b + n)^n , $$ {#eq:lgi-abel}
where the term $k = 0$ is $(b + n)^n$.
:::

::: proof
By @cor:lgi-mappings, $e^{aT}$ and $e^{bT}/(1 - T)$ have the coefficients $a \, (a + k)^{k-1}$ and $(b + m)^m$ times $x^k/k!$ and $x^m/m!$. Their product is $e^{(a + b) T}/(1 - T)$, with the coefficients $(a + b + n)^n$. The product of two exponential series multiplies the coefficients with the binomial convolution of Chapter 8, and this is @eq:lgi-abel.
:::

For $n = 2$ the left side is $(b + 2)^2 + 2a \, (b + 1) + a \, (a + 2)$, which is $(a + b + 2)^2$. For $a = 1$ and $b = 0$ the left side counts the pairs of a rooted forest on a set $K \subseteq [n]$ and a mapping of the other labels. The right side counts the maps from $[n]$ to $[n + 1]$: the points whose path under the map reaches $n + 1$ form the forest, with the roots mapped to $n + 1$. Replace $a, b$ by $a/z, b/z$ and multiply by $z^n$. This gives $\sum_k \binom{n}{k} a \, (a + kz)^{k-1} \bigl(b + (n - k) z\bigr)^{n-k} = (a + b + nz)^n$, and for $z = 0$ it is the binomial theorem.

## The Lambert W function

The series $T$ of the rooted labelled trees is the compositional inverse of $w \, e^{-w}$. The inverse of $w \, e^{w}$ is the same series with two signs changed.

::: proposition prop:lgi-lambert (The Lambert W function) {lean="none: rests on Lagrange inversion"}
The series
$$ W(x) = -T(-x) = \sum_{n \ge 1} (-n)^{n-1} \frac{x^n}{n!} = x - x^2 + \frac{3}{2} x^3 - \frac{8}{3} x^4 + \dots $$ {#eq:lgi-lambert}
is the compositional inverse of $w \, e^w$: it satisfies $W(x) \, e^{W(x)} = x$.
:::

::: proof
From $T(y) = y \, e^{T(y)}$ with $y = -x$ we get $-W(x) = -x \, e^{-W(x)}$, that is, $W e^W = x$. The coefficient of $x^n$ in $-T(-x)$ is $-(-1)^n n^{n-1}/n! = (-n)^{n-1}/n!$.
:::

The function $W$ with $W(x) \, e^{W(x)} = x$ is the **Lambert W function**. Its coefficients have the absolute values $n^{n-1}/n!$, and by Stirling's formula of Chapter 11 these behave like $e^n/(\sqrt{2\pi} \, n^{3/2})$. So the series converges for $\lvert x \rvert \le 1/e$, and $T(1/e) = 1$, since $T = 1$ solves $T = e^{-1} e^{T}$. The factor $n^{-3/2}$ is the mark of a square root singularity at $x = 1/e$, where $\psi(w) = w \, e^{-w}$ has the derivative 0. As a real function, $w \mapsto w \, e^w$ decreases on $(-\infty, -1]$ and increases on $[-1, \infty)$, with the least value $-1/e$. So $W$ has two real branches on $[-1/e, 0)$, and the series gives the upper one, as @fig:lgi-lambert shows.

::: figure fig:lgi-lambert {fig=d2-lgi-lambert width=0.9}
The two real branches of $W$: the curve $x = w \, e^w$ for $w \ge -1$ in the first colour, and for $w \le -1$ in the second colour. They meet at $(-1/e, -1)$. The dashed and the dotted curve are the sums of the series @eq:lgi-lambert up to $x^4$ and up to $x^{12}$. Between the grey lines $x = \pm 1/e$ they follow the upper branch, and outside they turn away.
:::

The function $W$ solves many equations in closed form. For example, $y \log y = x$ with $y > 1$ has the solution $y = e^{W(x)} = x/W(x)$. The equation $2^y = 3y$ becomes $u \, e^u = -(\log 2)/3$ with $u = -y \log 2$, and its two real solutions come from the two branches of $W$.

::: check chk:lgi-burmann
1. Find $[x^3] \, e^{2T}$ for $T = x \, e^T$ in two ways: by @cor:lgi-mappings, and from $T = x + x^2 + \frac{3}{2} x^3 + \dots$.
2. Check @eq:lgi-abel for $n = 1$.
3. Find the first three terms of the inverse of $w \, e^{2w}$.
:::
