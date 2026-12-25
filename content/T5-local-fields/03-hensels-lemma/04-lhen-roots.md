---
title: Roots
---

For roots we have the stronger form of T2, where the derivative can lie in $\mathfrak{m}$. It holds over every complete field, with the same proof.

::: proposition prop:lhen-newton (Newton's method) {lean="none: Mathlib has the statement only for the p-adic integers"}
Let $K$ be complete, $f \in \mathcal{O}[x]$ and $a \in \mathcal{O}$ with
$$ \lvert f(a) \rvert < \lvert f'(a) \rvert^2 . $$ {#eq:lhen-newton}
Then $f(x)$ has exactly one root $\xi \in \mathcal{O}$ with $\lvert \xi - a \rvert < \lvert f'(a) \rvert$. It satisfies $\lvert \xi - a \rvert = \lvert f(a)/f'(a) \rvert$ and $\lvert f'(\xi) \rvert = \lvert f'(a) \rvert$. Let $t = \lvert f(a) \rvert/\lvert f'(a) \rvert^2$. The sequence $a_0 = a$, $a_{n + 1} = a_n - f(a_n)/f'(a_n)$ is defined, and $\lvert \xi - a_n \rvert \leq \lvert f'(a) \rvert\,t^{2^n}$.
:::

::: proof
The proof of @thm:padl-hensel uses three facts on $\mathbb{Z}_p$: the strong triangle inequality, completeness, and the expansion
$$ f(x + h) = f(x) + f'(x)h + g h^2 , \qquad g \in \mathcal{O} \text{ for } x, h \in \mathcal{O} . $$ {#eq:lhen-taylor}
All three hold for $\mathcal{O}$. The expansion comes from the binomial theorem, and no division by $2$ occurs. So the proof carries over word for word.
:::

If $\bar a$ is a simple root of $\bar f$, then $\lvert f'(a) \rvert = 1$ and $\lvert f(a) \rvert < 1$. So a simple root in $k$ lifts to exactly one root in $\mathcal{O}$. The condition @eq:lhen-newton depends on $a$, and a better $a$ can satisfy it when a first one does not.

::: example ex:lhen-newton-cubic (Newton's method for the cubic)
For $P(x) = x^3 + x^2 - 2x + 8$ over $\mathbb{Z}_2$ we have $P'(x) = 3x^2 + 2x - 2$.

| $a$ | $P(a)$ | $P'(a)$ | $t$ | root, mod $256$ | $\lvert \xi - a \rvert$ |
| --- | --- | --- | --- | --- | --- |
| $0$ | $8$ | $-2$ | $\frac12$ | $44$ | $\frac14$ |
| $1$ | $8$ | $3$ | $\frac18$ | $169$ | $\frac18$ |
| $2$ | $16$ | $14$ | $\frac14$ | $42$ | $\frac18$ |

So all three roots exist, and $0$ and $2$ are good enough to separate the two even roots. The start $a = 4$ has $P(4) = 80$ and $P'(4) = 54$, so $t = \frac14$, and it gives the root $44$ again. The start $a = 6$ gives the root $42$. @fig:lhen-newton counts the correct digits.
:::

::: figure fig:lhen-newton {fig=t5-lhen-newton width=0.95}
The number of correct digits $v_2(\xi - a_n)$ of the Newton steps for $P(x)$, from the starts $0$, $1$ and $2$. The dots are the exact numbers. The hollow marks are the digits that @prop:lhen-newton promises. From $1$ the method is better than the promise, since the coefficient of $h^2$ in @eq:lhen-taylor is even there.
:::

## Roots of unity

::: proposition prop:lhen-roots-of-unity (Roots of unity of order prime to $p$) {lean="none: the proof needs Hensel's lemma over a general local field, which this library has not stated yet"}
Let $K$ be a local field whose residue field has $q$ elements and characteristic $p$. The equation $x^{q - 1} = 1$ has $q - 1$ solutions in $K$, one in each nonzero class modulo $\mathfrak{m}$. They are all the roots of unity in $K$ whose order is prime to $p$.
:::

::: proof
A solution has absolute value $1$, so it lies in $\mathcal{O}$. The reduction of $f(x) = x^{q - 1} - 1$ has all $q - 1$ elements of $k^\times$ as roots. Each is simple, since $f'(a) = (q - 1)a^{q - 2} \equiv -a^{q - 2}$ is a unit. By @prop:lhen-newton each lifts to exactly one root.

Now let $\zeta^n = 1$ with $n$ prime to $p$. The element $\zeta^{q - 1}$ is a root of $x^n - 1$, and it is $1$ modulo $\mathfrak{m}$. The element $1$ is a root with the same reduction. The derivative $nx^{n - 1}$ is a unit at $1$, so both roots are equal by the uniqueness in @prop:lhen-newton. This gives $\zeta^{q - 1} = 1$.
:::

So $\mathbb{Q}_p$ contains the roots of unity of order $p - 1$, and $\mathbb{F}_q((t))$ contains those of $\mathbb{F}_q$. Chapter 4 makes these roots into a system of digits, the representatives of Teichmüller. The proposition says nothing on roots of unity of order $p$. The field $\mathbb{Q}_2$ contains $-1$, and in characteristic $p$ no element of order $p$ exists, because $x^p - 1 = (x - 1)^p$.

## Powers

::: proposition prop:lhen-powers (Elements near $1$ are powers) {lean="none: this library has the statement only for the p-adic integers"}
Let $K$ be complete, and let $m \geq 1$ be an integer that is not $0$ in $K$. If $\lvert u - 1 \rvert < \lvert m \rvert^2$, then there is exactly one $v \in K$ with $v^m = u$ and $\lvert v - 1 \rvert < \lvert m \rvert$. It satisfies $\lvert v - 1 \rvert = \lvert u - 1 \rvert/\lvert m \rvert$. So for a nontrivial absolute value the group $K^{\times m}$ of $m$-th powers is open in $K^\times$.
:::

::: proof
We have $\lvert m \rvert \leq 1$, so $u \in \mathcal{O}$. Apply @prop:lhen-newton to $f(x) = x^m - u$ and $a = 1$, with $f(1) = 1 - u$ and $f'(1) = m$. If $y = z^m \neq 0$, then the disc of all $yu$ with $\lvert u - 1 \rvert < \lvert m \rvert^2$ contains only $m$-th powers.
:::

If $p$ does not divide $m$, then $\lvert m \rvert = 1$, and every element of $1 + \mathfrak{m}$ is an $m$-th power. @fig:lhen-powers shows two cases where $p$ divides $m$. If the characteristic of $K$ divides $m$, the claim can be false. In $\mathbb{F}_p((t))$ the $p$-th powers are the series in $t^p$, and $1 + t^n$ is no $p$-th power if $p$ does not divide $n$.

::: figure fig:lhen-powers {fig=t5-lhen-powers width=0.95}
The units of $\mathbb{Z}_2$ modulo $16$ and the units of $\mathbb{Z}_3$ modulo $27$. Filled cells are squares in $\mathbb{Z}_2$ and cubes in $\mathbb{Z}_3$. The heavy frames are the discs $\lvert u - 1 \rvert < \lvert 2 \rvert_2^2$ and $\lvert u - 1 \rvert < \lvert 3 \rvert_3^2$, where @prop:lhen-powers finds a root.
:::

::: example ex:lhen-fourth-power (17 is a fourth power in $\mathbb{Q}_2$)
Here $\lvert 17 - 1 \rvert_2 = \frac1{16} = \lvert 4 \rvert_2^2$, so @prop:lhen-powers with $m = 4$ does not apply. In two steps it works. For $m = 2$ the condition is $\lvert u - 1 \rvert_2 < \frac14$. So $17 = w^2$ with $\lvert w - 1 \rvert_2 = \frac1{16} : \frac12 = \frac18$. This is again less than $\frac14$, so $w = v^2$ and $17 = v^4$. One such $v$ is $45$ modulo $64$. The number $5$ is not a square in $\mathbb{Q}_2$, because odd squares are $1$ modulo $8$. It has $\lvert 5 - 1 \rvert_2 = \frac14 = \lvert 2 \rvert_2^2$, so the strict inequality in the proposition cannot be weakened.
:::

::: check chk:lhen-roots
1. For which of the starts $a = 0, 1, 2, 3$ does $f(x) = x^2 - x + 4$ satisfy @eq:lhen-newton over $\mathbb{Z}_2$? Which roots do they give modulo $4$?
2. How many roots of unity of order prime to $p$ does the completion of $\mathbb{F}_3(t)$ at $t^2 + 1$ contain?
3. Let $K$ be a local field with residue field $\mathbb{F}_4$. Is every element of $1 + \mathfrak{m}$ a cube? Is every unit a cube?
:::
