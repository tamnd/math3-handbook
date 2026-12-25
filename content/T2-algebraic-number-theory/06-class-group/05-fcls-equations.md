---
title: Equations again
---

Chapter 3 ended with the equations $y^2 + 5 = x^3$ and $y^2 + 26 = x^3$ (@sec:idfn-equations). The class number decided what the ideals say about them. Now that we know the class number of many fields, we treat a whole family at once. In this section we write the equation as
$$ x^2 + d = y^3 , $$
as most books do. So here the variable $y$ is cubed, while in Chapter 3 it was $x$.

## The theorem

::: theorem thm:fcls-cubes (The equation $x^2 + d = y^3$) {lean="none: the equation x squared plus d equals y cubed needs the factorization of ideals in an imaginary quadratic field whose class number is prime to 3 and a case analysis, which Mathlib does not have"}
Let $d > 1$ be squarefree with $d \not\equiv 3 \pmod 4$, and let $3 \nmid h_K$ for $K = \mathbb{Q}(\sqrt{-d})$. Then the equation $x^2 + d = y^3$ has an integer solution exactly when $d = 3a^2 + 1$ or $d = 3a^2 - 1$ for a positive integer $a$. In this case there are exactly two solutions,
$$ x = \pm a(a^2 - 3d), \qquad y = a^2 + d . $$ {#eq:fcls-cubes-solution}
:::

::: proof
Since $-d \equiv 2$ or $3 \pmod 4$, we have $\mathcal{O}_K = \mathbb{Z}[\sqrt{-d}]$ (@ex:nfld-quadratic). Let $x^2 + d = y^3$, and put $\delta = x + \sqrt{-d}$ and $\delta' = x - \sqrt{-d}$. So $\delta\delta' = y^3$.

*The number $y$ is odd.* If $y$ is even, then $x^2 \equiv -d \equiv 2$ or $3 \pmod 4$, and these are not squares modulo $4$.

*The ideals $(\delta)$ and $(\delta')$ are coprime.* Let a prime $\mathfrak{p}$ over the prime number $p$ divide both. Then $\mathfrak{p}$ contains $y^3$ and $\delta - \delta' = 2\sqrt{-d}$, so $p$ divides $y$ and $\operatorname{N}(2\sqrt{-d}) = 4d$. Since $y$ is odd, $p$ is odd and divides $d$. Then $p$ divides $x^2 = y^3 - d$, so $p^2$ divides $x^2$ and $y^3$, and $p^2 \mid d$. But $d$ is squarefree.

*A cube root.* The product of the coprime ideals $(\delta)$ and $(\delta')$ is $(y)^3$. So $(\delta) = \mathfrak{a}^3$ for an ideal $\mathfrak{a}$ (@prop:idfn-product-power). The ideal $\mathfrak{a}^3$ is principal and $3$ is prime to $h_K$. So $\mathfrak{a}$ is principal (@lem:idfn-power-principal). This is the only place where the proof uses the class number. Let $\mathfrak{a} = (\gamma)$. Then $\delta$ is a unit times $\gamma^3$. Since $d > 1$, a unit $u + v\sqrt{-d}$ of $\mathbb{Z}[\sqrt{-d}]$ has $u^2 + dv^2 = 1$, so $v = 0$. The units are $1$ and $-1$, and both are cubes. So we can choose $\gamma = a + b\sqrt{-d}$ with $\delta = \gamma^3$.

*Two coefficients.* We expand:
$$ x + \sqrt{-d} = (a + b\sqrt{-d})^3 = a(a^2 - 3b^2d) + b(3a^2 - b^2d)\sqrt{-d} . $$
So $b(3a^2 - b^2d) = 1$, and $b = \pm1$. For $b = 1$ we get $d = 3a^2 - 1$, and for $b = -1$ we get $d = 3a^2 + 1$. In both cases $x = a(a^2 - 3d)$ and $y = \operatorname{N}(\gamma) = a^2 + d$. If $a = 0$, then $d = 1$ or $d = -1$, which is excluded.

*Conversely*, let $d = 3a^2 \mp 1$ with $a > 0$, and let $b = \pm 1$ with the corresponding sign. Then $(a + b\sqrt{-d})^3 = x + \sqrt{-d}$ with $x = a(a^2 - 3d)$, and the norms give $x^2 + d = (a^2 + d)^3$.

*The number of solutions.* The number $d$ is not of both forms, because one form is $1$ and the other is $2$ modulo $3$. In each form $d$ determines $a^2$. So the only choices are $a$ and $-a$, and they give the two signs of $x$. The number $x$ is not $0$, since $a^2 = 3d$ contradicts $d > a^2$.
:::

So the class number does the work of unique factorization. The proof does not ask for $h_K = 1$. It needs only that no class has order $3$, and by Cauchy's theorem (@thm:act-cauchy) this is the same as $3 \nmid h_K$.

::: example ex:fcls-cubes (Four equations)
1. For $d = 5$ we have $h_K = 2$. The number $5$ is not of the form $3a^2 \pm 1$, so $x^2 + 5 = y^3$ has no solution. This is the first equation of Chapter 3.
2. For $d = 13$ we have $h_K = 2$ and $13 = 3 \cdot 2^2 + 1$. So $a = 2$, $y = 4 + 13 = 17$ and $x = \pm2(4 - 39) = \mp70$. The only solutions are $(\pm70, 17)$, and $4900 + 13 = 4913 = 17^3$.
3. For $d = 14$ we have $h_K = 4$ (@ex:fcls-minus-14). There is no solution.
4. For $d = 74$ we have $h_K = 10$ and $74 = 3 \cdot 5^2 - 1$. So $a = 5$, $y = 99$ and $x = \pm5(25 - 222) = \mp985$. The only solutions are $(\pm985, 99)$.
:::

@fig:fcls-cubes shows the curves for $d = 13$ and $d = 74$. Each curve has infinitely many real points, and the theorem says that only two of them have integer coordinates.

::: figure fig:fcls-cubes {fig=t2-fcls-cubes width=0.95}
The curves $x^2 + 13 = y^3$ and $x^2 + 74 = y^3$ with the $y$-axis drawn horizontally, and their integer points. By @thm:fcls-cubes there are no integer points outside the pictures.
:::

## The program

::: algorithm alg:fcls-cubes (The integer solutions of $x^2 + d = y^3$) {lean="none: the algorithm rests on the theorem for x squared plus d equals y cubed, whose proof needs a factorization of ideals that Mathlib does not have"}
Input: a squarefree integer $d > 1$. Output: the solutions of @eq:fcls-cubes-solution with $x \geq 0$, and whether @thm:fcls-cubes shows that there are no others.

```go file=examples/T2/classgroup/classgroup.go region=cubes
// Cubes returns the solutions x >= 0, y of x^2 + d = y^3 that come from
// d = 3a^2 + 1 or d = 3a^2 - 1, for squarefree d > 1: y = a^2 + d and
// x = |a(a^2 - 3d)|. It reports whether the list is complete by thm:fcls-cubes,
// that is, whether d is not 3 modulo 4 and 3 does not divide the class number
// of Q(sqrt -d).
func Cubes(d int64) (sol [][2]int64, complete bool) {
    for a := int64(1); 3*a*a-1 <= d; a++ {
        if d == 3*a*a+1 || d == 3*a*a-1 {
            x := a * (a*a - 3*d)
            sol = append(sol, [2]int64{max(x, -x), a*a + d})
        }
    }
    return sol, d%4 != 3 && len(Classes(-d))%3 != 0
}
```
:::

There are $79$ squarefree numbers $d$ with $1 < d \leq 200$ and $d \not\equiv 3 \pmod 4$. For $63$ of them $3 \nmid h_K$, so the theorem solves the equation. Among these, only $d = 2, 13, 74, 146, 193$ have solutions:

| $d$ | $h_K$ | $a$ | $x$ | $y$ |
| --- | --- | --- | --- | --- |
| $2$ | $1$ | $1$ | $\pm5$ | $3$ |
| $13$ | $2$ | $2$ | $\pm70$ | $17$ |
| $74$ | $10$ | $5$ | $\pm985$ | $99$ |
| $146$ | $16$ | $7$ | $\pm2723$ | $195$ |
| $193$ | $4$ | $8$ | $\pm4120$ | $257$ |

The first row is the theorem of Fermat and Euler that T1 proves with a division with remainder (@prop:dio-mordell-minus-two).

## The cases that are left out

Neither hypothesis can be dropped, as $d = 26$ and $d = 11$ show. For $16$ of the $79$ numbers, the first of them $d = 26$, $29$ and $38$, the class number is divisible by $3$. Then the ideal $\mathfrak{a}$ need not be principal. For $d = 26$ there are extra solutions, and @exr:fcls-fails-26 finds the wrong step.

For $d \equiv 3 \pmod 4$ the ring $\mathcal{O}_K$ is larger than $\mathbb{Z}[\sqrt{-d}]$, and $\gamma$ can have half integers as coordinates. Let $d \equiv 3 \pmod 8$ and $d > 3$. Then a congruence modulo $8$ shows that $y$ is odd, the units are still $1$ and $-1$, and only the last step changes.

::: example ex:fcls-eleven (The equation $x^2 + 11 = y^3$)
Here $h_K = 1$. If $y$ is even, then $x^2 \equiv -11 \equiv 5 \pmod 8$, which is impossible. So $y$ is odd, the ideals $(\delta)$ and $(\delta')$ are coprime as before, and $\delta = \gamma^3$ with $\gamma = \frac12(u + v\sqrt{-11})$, where $u$ and $v$ are both even or both odd. The coefficient of $\sqrt{-11}$ gives
$$ v(3u^2 - 11v^2) = 8 . $$
So $v$ divides $8$. The values $v = 1, 4, 8, -2, -4, -8$ give $3u^2 = 19, 178, 705, 40, 174, 703$, and none of these numbers is three times a square. For $v = -1$ we get $3u^2 = 3$, so $u = \pm1$, $y = \operatorname{N}(\gamma) = 3$ and $x = \pm4$. For $v = 2$ we get $3u^2 = 48$, so $u = \pm4$, $y = 15$ and $x = \pm58$. So the integer solutions are $(\pm4, 3)$ and $(\pm58, 15)$. The second pair comes from $11 = 3 \cdot 2^2 - 1$ by @eq:fcls-cubes-solution, and the first pair comes from half integers.
:::

If $d \equiv 7 \pmod 8$, then $y$ can be even, and $(\delta)$ and $(\delta')$ need not be coprime. For $d = 7$ there are the solutions $(\pm1, 2)$ and $(\pm181, 32)$. The case needs a product of a cube and an ideal over $2$, and we leave it out.

::: check chk:fcls-equations
1. Which $d \leq 30$ satisfy all hypotheses of @thm:fcls-cubes and have a solution? The table of @sec:fcls-opening gives the class numbers.
2. Where does the proof use that $d$ is squarefree?
3. For $d = 1$, find all integer solutions of $x^2 + 1 = y^3$. Which steps of the proof change?
:::
