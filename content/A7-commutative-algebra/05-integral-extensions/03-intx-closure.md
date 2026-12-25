---
title: Integral closure
---

By @prop:intx-tower the integral elements of $B$ form a ring. This ring is the main object of the chapter.

::: definition def:intx-closure (Integral closure)
Let $A \subseteq B$. The **integral closure** of $A$ in $B$ is the subring of the elements of $B$ that are integral over $A$. The ring $A$ is integrally closed in $B$ when its integral closure in $B$ is $A$ itself. For a domain $A$ with field of fractions $K$, the integral closure of $A$ means its integral closure $\overline{A}$ in $K$.
:::

::: lean def:intx-closure
:::

::: definition def:intx-normal (Integrally closed domain)
A domain $A$ is an **integrally closed domain** when it is integrally closed in its field of fractions, that is, when $\overline{A} = A$. Another name is normal domain.
:::

::: lean def:intx-normal
:::

The integral closure $C$ of $A$ in $B$ is integrally closed in $B$. Indeed, an element of $B$ integral over $C$ is integral over $A$ by part 4 of @prop:intx-tower, so it lies in $C$. For a number field $K$, the integral closure of $\mathbb{Z}$ in $K$ is the ring of the integers of $K$ that Dedekind chose (@sec:intx-opening), written $\mathcal{O}_K$.

## Unique factorization domains

::: proposition prop:intx-ufd-normal (A unique factorization domain is integrally closed)
Every unique factorization domain is an integrally closed domain.
:::

::: proof
Let $A$ be a unique factorization domain with field of fractions $K$. Let $x \in K$ be integral over $A$, with an equation @eq:intx-integral-equation. Write $x = a/b$ with $a, b \in A$, $b \neq 0$, and no prime element dividing both. Multiplying the equation by $b^n$ gives
$$ a^n = -b\,(a_1 a^{n-1} + a_2 a^{n-2} b + \dots + a_n b^{n-1}) . $$
If $b$ is not a unit, a prime element $p$ divides $b$, hence $a^n$, hence $a$. This contradicts the choice of $a$ and $b$. So $b$ is a unit and $x \in A$.
:::

::: lean prop:intx-ufd-normal
:::

So $\mathbb{Z}$, $k[x_1, \dots, x_n]$ and $\mathbb{Z}[i]$ are integrally closed. In particular a rational number that is integral over $\mathbb{Z}$ is an integer, and $\tfrac12$ is not integral. The ring $k[x^2, x^3]$ is not integrally closed, since $x = x^3/x^2$ lies in its field of fractions and is a root of $T^2 - x^2$ (@exr:intx-cusp).

Over an integrally closed domain, the minimal polynomial of an integral element has its coefficients in the domain. This is the tool for all explicit computations.

::: lemma lem:intx-minpoly (Minimal polynomials of integral elements)
Let $A$ be an integrally closed domain with field of fractions $K$, let $L$ be a field that contains $K$, and let $b \in L$ be integral over $A$. Then $b$ is algebraic over $K$, and its minimal polynomial $m_b$ over $K$ lies in $A[x]$.
:::

::: proof
Let $f \in A[x]$ be monic with $f(b) = 0$. So $b$ is algebraic over $K$, and $m_b$ divides $f$ in $K[x]$ by A5, @def:fext-minimal-polynomial. In a splitting field $M$ of $m_b$ over $L$, write $m_b = (x - b_1) \cdots (x - b_r)$. Each $b_j$ is a root of $f$, so it is integral over $A$. The coefficients of $m_b$ are, up to sign, the elementary symmetric polynomials in $b_1, \dots, b_r$. By part 3 of @prop:intx-tower they are integral over $A$. They lie in $K$, so they lie in $A$.
:::

::: lean lem:intx-minpoly
:::

## Quadratic fields

Let $d \neq 0, 1$ be a squarefree integer. Every element of $\mathbb{Q}(\sqrt d)$ is $x = r + s\sqrt d$ with rational $r$ and $s$. Its conjugate is $\bar x = r - s\sqrt d$, and its trace and norm are
$$ t = x + \bar x = 2r , \qquad n = x\bar x = r^2 - ds^2 . $$ {#eq:intx-trace-norm}
So $x$ is a root of $X^2 - tX + n$. For $s \neq 0$ this is its minimal polynomial over $\mathbb{Q}$. Up to the end of the proof of @prop:intx-quadratic, $n$ is this norm, not a degree.

::: proposition prop:intx-quadratic (Integers of quadratic fields)
Let $d \neq 0, 1$ be squarefree. The integral closure of $\mathbb{Z}$ in $\mathbb{Q}(\sqrt d)$ is
$$ \mathcal{O} = \begin{cases} \mathbb{Z}[\sqrt d] & \text{if } d \equiv 2, 3 \pmod 4, \\ \mathbb{Z}\bigl[\tfrac{1 + \sqrt d}{2}\bigr] & \text{if } d \equiv 1 \pmod 4. \end{cases} $$ {#eq:intx-quadratic}
:::

::: proof
The case $d \equiv 0 \pmod 4$ does not occur, since $d$ is squarefree. For $d \equiv 1 \pmod 4$, the number $(1 + \sqrt d)/2$ has $t = 1$ and $n = (1 - d)/4$, so it is a root of the monic integer polynomial $X^2 - X + (1 - d)/4$. The number $\sqrt d$ is a root of $X^2 - d$. So the ring on the right of @eq:intx-quadratic is integral, by part 3 of @prop:intx-tower.

Conversely, let $x = r + s\sqrt d$ be integral over $\mathbb{Z}$. If $s = 0$, then $x$ is a rational number integral over $\mathbb{Z}$, so $x \in \mathbb{Z}$ by @prop:intx-ufd-normal. If $s \neq 0$, @lem:intx-minpoly gives $t, n \in \mathbb{Z}$. Put $w = 2s$, so that $4n = t^2 - dw^2$ and $dw^2 \in \mathbb{Z}$. Write $w = u/v$ in lowest terms with $v > 0$. Then $v^2$ divides $du^2$, so $v^2$ divides $d$, and $v = 1$ since $d$ is squarefree. So $t, w \in \mathbb{Z}$ with
$$ t^2 \equiv d w^2 \pmod 4 . $$
Squares are $0$ or $1$ modulo $4$. If $d \equiv 2, 3 \pmod 4$ and $w$ is odd, then $t^2 \equiv d$ is impossible. So $w$ is even, then $t$ is even, and $x = t/2 + (w/2)\sqrt d \in \mathbb{Z}[\sqrt d]$. If $d \equiv 1 \pmod 4$, then $t^2 \equiv w^2$, so $t \equiv w \pmod 2$, and
$$ x = \frac{t + w\sqrt d}{2} = \frac{t - w}{2} + w \cdot \frac{1 + \sqrt d}{2} \in \mathbb{Z}\Bigl[\frac{1 + \sqrt d}{2}\Bigr] . $$
:::

::: lean prop:intx-quadratic
:::

For $d = -1$ and $d = -5$ the ring of integers is $\mathbb{Z}[i]$ and $\mathbb{Z}[\sqrt{-5}]$. For $d = -3$ it is $\mathbb{Z}[\omega]$, as in @sec:intx-opening, and for $d = 5$ it is $\mathbb{Z}[(1 + \sqrt 5)/2]$, so $\mathbb{Z}[\sqrt 5]$ is not integrally closed (@fig:intx-quadratic).

::: figure fig:intx-quadratic {fig=a7-intx-quadratic width=0.95}
The rings of integers of $\mathbb{Q}(\sqrt{-1})$, $\mathbb{Q}(\sqrt{-3})$, $\mathbb{Q}(\sqrt{-5})$ and $\mathbb{Q}(\sqrt 2)$. The first three are drawn in the complex plane. For $\mathbb{Q}(\sqrt 2)$ the point $a + b\sqrt 2$ is drawn at $(a, b)$. For $d = -3$ the hollow points are the integers outside $\mathbb{Z}[\sqrt{-3}]$.
:::

The proof turns into a test: $x$ is integral exactly when its trace and its norm are integers. For $s = 0$ the test also works, since then $t = 2x$ and $n = x^2$, and a rational $x$ with $x^2 \in \mathbb{Z}$ is an integer.

::: algorithm alg:intx-quadratic (Is $(a + b\sqrt d)/c$ integral over $\mathbb{Z}$?)
Input: integers $a, b, c, d$ with $c > 0$ and $d$ not a square. Output: the trace $t$ and the norm $n$ of $x = (a + b\sqrt d)/c$, and whether $x$ is integral over $\mathbb{Z}$.

```go file=examples/A7/integral/integral.go region=quadratic
t = Trace(x) // the sum of x and its conjugate
n = Norm(x)  // the product of x and its conjugate
// x is a root of the monic X^2 - tX + n, and x is integral exactly when t and n are integers
return t, n, t.IsInt() && n.IsInt()
```
:::

The tests in `examples/A7/integral` find $t = n = 1$ for $\omega$, the norm $\tfrac34$ for $\sqrt{-3}/2$, and the norm $\tfrac32$ for $(1 + \sqrt{-5})/2$. They also run the test on every $(a + b\sqrt d)/c$ with $c \le 6$ and $\lvert a \rvert, \lvert b \rvert \le 12$, for fifteen values of $d$, and compare the answer with @eq:intx-quadratic.

## Integral closure is local

::: proposition prop:intx-normal-local (Integral closure and localization)
1. Let $A \subseteq B$, let $C$ be the integral closure of $A$ in $B$, and let $S \subseteq A$ be a multiplicative set. Then $S^{-1}C$ is the integral closure of $S^{-1}A$ in $S^{-1}B$.
2. For a domain $A$ the following are equivalent: $A$ is integrally closed; $A_{\mathfrak{p}}$ is integrally closed for every prime $\mathfrak{p}$; $A_{\mathfrak{m}}$ is integrally closed for every maximal ideal $\mathfrak{m}$.
:::

::: proof
1. Localization keeps injective maps injective (A6, @prop:injf-localization-exact), so $S^{-1}A \subseteq S^{-1}C \subseteq S^{-1}B$. Let $c \in C$ satisfy @eq:intx-integral-equation and $s \in S$. Dividing by $s^n$ gives
$$ \Bigl(\frac cs\Bigr)^n + \frac{a_1}{s}\Bigl(\frac cs\Bigr)^{n-1} + \dots + \frac{a_n}{s^n} = 0 , $$
so $c/s$ is integral over $S^{-1}A$. Conversely, let $b/s \in S^{-1}B$ be integral over $S^{-1}A$, with an equation whose coefficients have the denominators $s_1, \dots, s_n$. Multiply it by $(st)^n$ with $t = s_1 \cdots s_n$. This gives $(tb)^n + \alpha_1 (tb)^{n-1} + \dots + \alpha_n = 0$ in $S^{-1}B$ with $\alpha_i \in A$. So some $u \in S$ kills the left side in $B$, by @eq:lclz-equivalence. Multiplying by $u^{n-1}$ shows that $utb$ is a root of $X^n + u\alpha_1 X^{n-1} + \dots + u^n \alpha_n$. So $utb \in C$, and $b/s = utb/(uts) \in S^{-1}C$.
2. Let $K$ be the field of fractions of $A$ and $C$ the integral closure of $A$ in $K$. For a prime $\mathfrak{p}$ and $S = A \setminus \mathfrak{p}$ we have $S^{-1}K = K$, so by part 1 the integral closure of $A_{\mathfrak{p}}$ is $C_{\mathfrak{p}}$. If $C = A$, then $C_{\mathfrak{p}} = A_{\mathfrak{p}}$ for every $\mathfrak{p}$. The second condition implies the third. If $C_{\mathfrak{m}} = A_{\mathfrak{m}}$ for every maximal $\mathfrak{m}$, then the $A$-module $C/A$ has $(C/A)_{\mathfrak{m}} = C_{\mathfrak{m}}/A_{\mathfrak{m}} = 0$, so $C/A = 0$ by @prop:lclz-exact-local.
:::

::: lean prop:intx-normal-local
:::

So among domains, being integrally closed is a local property (@def:lclz-local-property), as Chapter 2 announced. The ring must be a domain from the start: the local rings of $k \times k$ are fields, but $k \times k$ is not a domain. Chapter 10 uses this to reduce questions about rings of integers to local rings.

::: check chk:intx-closure
1. Is $(3 + \sqrt{-7})/2$ integral over $\mathbb{Z}$? Is $(1 + \sqrt{-7})/4$?
2. Which of $\mathbb{Z}[\sqrt 3]$, $\mathbb{Z}[\sqrt{13}]$ and $\mathbb{Z}[\sqrt{-6}]$ are integrally closed?
3. Show that $\mathbb{Z}_{(2)}[\sqrt{-3}]$ is not integrally closed, while $\mathbb{Z}_{(3)}[\sqrt{-3}]$ is. Use part 1 of @prop:intx-normal-local.
:::
