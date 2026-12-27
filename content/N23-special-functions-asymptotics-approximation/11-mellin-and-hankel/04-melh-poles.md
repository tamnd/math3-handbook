---
title: Expansions and poles
---

## From an expansion to poles

The transform of $e^{-x}$ is $\Gamma(s)$ for $\operatorname{Re} s > 0$, but $\Gamma$ continues to the left, with a pole at each integer $-n \le 0$. Its residue $\frac{(-1)^n}{n!}$ is the coefficient of $x^n$ in the power series of $e^{-x}$. This is no accident.

We need one integral. For $\operatorname{Re} s > -\lambda$ and an integer $k \ge 0$ the substitution $x = e^{-u}$ gives
$$ \int_0^1 x^\lambda (\ln x)^k \, x^{s-1} \, dx = (-1)^k \int_0^\infty u^k e^{-(s + \lambda) u} \, du = \frac{(-1)^k \, k!}{(s + \lambda)^{k+1}} . $$ {#eq:melh-term-integral}

::: theorem thm:melh-direct (Poles from an expansion at 0) {lean="none: Mathlib has no continuation of mellin from an expansion at 0"}
Let $f$ be locally integrable on $(0, \infty)$, and let $a < b$ be real with $f(x) = O(x^{-a})$ as $x \to 0+$ and $f(x) = O(x^{-b})$ as $x \to \infty$. Let $M > -a$ be real, and suppose that
$$ f(x) = \sum_{j=1}^{J} c_j \, x^{\lambda_j} (\ln x)^{k_j} + O(x^M) \qquad (x \to 0+) $$ {#eq:melh-expansion}
with complex numbers $c_j \ne 0$, real numbers $\lambda_j < M$, integers $k_j \ge 0$, and pairs $(\lambda_j, k_j)$ that are all different. Then $f^*$ has a meromorphic continuation to the strip $-M < \operatorname{Re} s < b$, and the difference
$$ f^*(s) - \sum_{j=1}^{J} c_j \, \frac{(-1)^{k_j} \, k_j!}{(s + \lambda_j)^{k_j + 1}} $$ {#eq:melh-singular-parts}
is holomorphic there.
:::

::: proof
Let $S(x)$ be the sum in @eq:melh-expansion. First we show $\lambda_j \ge -a$ for all $j$. Since $M > -a$, $S(x) = O(x^{-a})$ as $x \to 0+$. The terms of $S$ have different orders of growth, so $|S(x)|$ is at least half the modulus of its largest term for small $x$. So this term is $O(x^{-a})$, and its exponent, the smallest of all $\lambda_j$, is at least $-a$. Hence all points $-\lambda_j$ lie in $-M < \operatorname{Re} s \le a$.

Now let $a < \operatorname{Re} s < b$. Then
$$ f^*(s) = \int_0^1 \big( f(x) - S(x) \big) x^{s-1} \, dx + \int_0^1 S(x) \, x^{s-1} \, dx + \int_1^\infty f(x) \, x^{s-1} \, dx . $$
The first integral is the Mellin transform of a locally integrable function that is $O(x^M)$ at 0 and 0 for $x > 1$. By @prop:melh-strip it is holomorphic for $\operatorname{Re} s > -M$. In the same way the third integral is holomorphic for $\operatorname{Re} s < b$. The second is the sum in @eq:melh-singular-parts, by @eq:melh-term-integral, because $\operatorname{Re} s > a \ge -\lambda_j$. So the right side is meromorphic for $-M < \operatorname{Re} s < b$, and it is the continuation.
:::

If $f$ has an expansion of this kind for each $M$, then $f^*$ is meromorphic for $\operatorname{Re} s < b$. The next line is the dictionary:
$$ c \, x^\lambda (\ln x)^k \text{ at } 0 \quad \longleftrightarrow \quad c \, \frac{(-1)^k \, k!}{(s + \lambda)^{k+1}} \text{ near } s = -\lambda . $$ {#eq:melh-dictionary}

*The other end.* Let $f(x)$ be a finite sum of terms $c \, x^\lambda (\ln x)^k$ plus $O(x^{-M})$ as $x \to \infty$, with a real $M > b$ and all $\lambda > -M$. Then $f^*$ continues to the right, to $a < \operatorname{Re} s < M$, and the term gives the singular part
$$ - c \, \frac{(-1)^k \, k!}{(s + \lambda)^{k+1}} . $$ {#eq:melh-dictionary-infinity}
We apply the theorem to $f(\frac1x)$, whose transform is $f^*(-s)$. The term becomes $c \, (-1)^k x^{-\lambda} (\ln x)^k$ at 0, with the singular part $c \, k! \, (s - \lambda)^{-k-1}$, and $s \mapsto -s$ gives @eq:melh-dictionary-infinity. So an expansion at 0 belongs to the poles on the left of the fundamental strip, and an expansion at $\infty$ to the poles on the right, with a minus sign. @fig:melh-dictionary shows this.

::: figure fig:melh-dictionary {fig=n23-melh-dictionary width=1}
The dictionary for $f(x) = \frac{1}{1 + x}$. The shaded strip is the fundamental strip. The poles on its left belong to the terms $1, -x, x^2, -x^3$ of the expansion at 0, and those on its right to the terms $\frac1x, -\frac{1}{x^2}, \frac{1}{x^3}, -\frac{1}{x^4}$ of the expansion at $\infty$. The term $c x^\lambda$ stands above the point $-\lambda$, and the residue below it.
:::

::: example ex:melh-both-ends (The transform of $\frac{1}{1+x}$ from both ends)
At 0 we have $\frac{1}{1 + x} = \sum_{n=0}^{K} (-1)^n x^n + O(x^{K+1})$. So $f^*$ has the poles $s = 0, -1, -2, \dots$, all simple, with the residue $(-1)^n$ at $-n$. At $\infty$ we have $\frac{1}{1 + x} = \sum_{n=1}^{K} (-1)^{n-1} x^{-n} + O(x^{-K-1})$. The term with $x^{-n}$ gives a pole at $s = n$ with the residue $-(-1)^{n-1} = (-1)^n$.

So we know all poles of the transform without computing it: the residue is $(-1)^n$ at each integer $n$. The function $\frac{\pi}{\sin \pi s}$ has the same poles and residues, as it must.
:::

## From poles to an expansion

Now we go back. We know $f^*$ and look for the behavior of $f$ at 0. We move the line of integration in @eq:melh-inversion to the left, and each pole that the line passes gives a residue (@fig:melh-shift).

::: figure fig:melh-shift {fig=n23-melh-shift width=0.8}
The path in the proof of @thm:melh-converse. The line $\operatorname{Re} s = c$ in the fundamental strip (shaded) moves to $\operatorname{Re} s = -M$. The integrals over the horizontal sides at $\operatorname{Im} s = \pm T$ tend to 0. The crosses are poles between the two lines.
:::

::: theorem thm:melh-converse (An expansion from poles) {lean="none: Mathlib has the inversion of mellin but no theorem that moves the line over poles"}
Let $f$ be continuous on $(0, \infty)$, and let $f^*(s)$ converge absolutely for $a < \operatorname{Re} s < b$. Let $M > -a$ be real. Suppose that

- $f^*$ has a meromorphic continuation to an open set that contains the strip $-M \le \operatorname{Re} s < b$;
- it has finitely many poles in this strip, and none on the line $\operatorname{Re} s = -M$;
- for some $c \in (a, b)$ there are $C$, $t_0 > 0$ and $r > 1$ with $|f^*(s)| \le C |s|^{-r}$ for $-M \le \operatorname{Re} s \le c$ and $|\operatorname{Im} s| \ge t_0$.

Then for every $x > 0$
$$ f(x) = \sum_{p} \operatorname{Res}_{s = p} \big( f^*(s) \, x^{-s} \big) + \frac{1}{2\pi i} \int_{-M - i\infty}^{-M + i\infty} f^*(s) \, x^{-s} \, ds , $$ {#eq:melh-converse}
where $p$ runs over the poles with $-M < \operatorname{Re} p \le a$. The term with the integral is at most $C_M \, x^M$ in modulus, with $C_M = \frac{1}{2\pi} \int_{-\infty}^\infty |f^*(-M + it)| \, dt < \infty$. In particular $f(x)$ is the sum of the residues plus $O(x^M)$ as $x \to 0+$.
:::

::: proof
On the lines $\operatorname{Re} s = c$ and $\operatorname{Re} s = -M$ the function $f^*$ is continuous, and it is $O(|t|^{-r})$ for large $|t|$. So it is integrable on both, and $C_M < \infty$. By @thm:melh-inversion, $f(x)$ is the integral over $\operatorname{Re} s = c$.

Let $T \ge t_0$ be larger than $|\operatorname{Im} p|$ for all poles $p$. We apply @thm:res-residue-theorem to $f^*(s) x^{-s}$ and the rectangle with the corners $-M \pm iT$ and $c \pm iT$, in the positive sense. Its right side goes up and its left side goes down. In $a < \operatorname{Re} s < b$ there are no poles, so the poles inside are those of the statement. On the horizontal sides $|x^{-s}| \le x^M + x^{-c}$ and $|f^*(s)| \le C T^{-r}$. So these sides contribute at most $2 (c + M) \, C \, T^{-r} (x^M + x^{-c})$, which tends to 0 as $T \to \infty$. This gives @eq:melh-converse. On the left line $|x^{-s}| = x^M$, and the bound follows.
:::

If $f^*$ has the singular part $\frac{A}{(s + \lambda)^{k+1}}$ at $-\lambda$, then with $x^{-s} = x^\lambda e^{-(s + \lambda) \ln x}$ its residue is
$$ \operatorname{Res}_{s = -\lambda} \frac{A \, x^{-s}}{(s + \lambda)^{k+1}} = A \, x^\lambda \, \frac{(-\ln x)^k}{k!} . $$ {#eq:melh-residue}
For $A = c \, (-1)^k k!$ this is $c \, x^\lambda (\ln x)^k$. So @thm:melh-converse reads the dictionary @eq:melh-dictionary from right to left. The number $\lambda$ may now be complex. For real $\tau$ a pair of poles at $-\lambda \pm i\tau$ gives terms $x^{\lambda} e^{\mp i \tau \ln x}$, which oscillate in $\ln x$. We meet them in @sec:melh-sums.

*The other end.* For an expansion at $\infty$ the line moves to the right, to $\operatorname{Re} s = M$. The rectangle now lies on the right of the line $\operatorname{Re} s = c$, so $f(x)$ is minus the sum of the residues, plus $O(x^{-M})$ as $x \to \infty$. The minus sign cancels the one in @eq:melh-dictionary-infinity.

The size of $f^*$ on vertical lines is a condition that cannot be left out. It is also the harder part in practice. The direct theorem gives poles but no bound. A bound comes from outside: from Stirling's formula for a factor $\Gamma$, or from the smoothness of $f$. If $f$ has two continuous derivatives and the transforms of $f$, $x f'$ and $x(xf')'$ converge absolutely in a strip, then the transform of $x (x f')'$ is $s^2 f^*(s)$. It is bounded on closed strips inside, and so $f^*(s) = O(|s|^{-2})$ there. To the left of the strip one needs more, for example an expansion of $f$ at 0 that may be differentiated two times.

The integral of Barnes in @sec:hygf-barnes has the same mechanism. The line there separates two families of poles. A move to one side gives the power series of $F(a, b; c; z)$ at 0, and a move to the other side gives its expansion at $\infty$.

::: check chk:melh-poles
1. The function $f$ is continuous, and it is $O(x^{-1})$ at 0 and $O(e^{-x})$ at $\infty$. As $x \to 0+$, $f(x) = \frac2x - 3 \ln x + 5 + O(x)$. Where are the poles of $f^*$ in $\operatorname{Re} s > -1$, and what are the singular parts?
2. The function $f$ has $f^*(s) = \frac{\Gamma(s)}{s}$ for $\operatorname{Re} s > 0$. Find the terms of $f(x)$ at 0 up to $O(x^{3/2})$.
3. Which poles does the transform of $e^{-x^2}$ have, and which powers of $x$ do they show?
:::
