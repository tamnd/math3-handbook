---
title: Real quadratic fields
---

For $d > 0$ there are infinitely many units, and the forms take values of both signs. Both facts make the count of classes harder. They also help each other: the reduced forms come in cycles, and one turn around a cycle is a unit.

## The units

::: proposition prop:qfld-units (Units of a real quadratic field) {lean="none: this library has only the solutions of the Pell equation, not the units of the ring of integers"}
Let $d > 0$ be a fundamental discriminant. There is a least unit $\varepsilon > 1$ in $\mathcal{O}_K$, and every unit is $\pm\varepsilon^k$ with exactly one $k \in \mathbb{Z}$. We have $\varepsilon = (x + y\sqrt d)/2$, where $y$ is the least positive integer for which $dy^2 - 4$ or $dy^2 + 4$ is a square $x^2$. If both are squares, which happens only for $d = 5$, then $x^2 = dy^2 - 4$.
:::

::: proof
By @thm:pell-existence there are positive integers with $x^2 - dy^2 = 1$, so there is a unit $x + y\sqrt d > 1$. Let $\eta = (x + y\sqrt d)/2$ be any unit $> 1$. Then $\eta' = \pm\eta^{-1}$, so $\lvert \eta' \rvert < 1$. Hence $x = \eta + \eta' > 0$ and $y\sqrt d = \eta - \eta' > 0$. So $x, y \geq 1$, and below any bound there are only finitely many such units. Let $\varepsilon$ be the least one.

Let $\eta > 0$ be a unit, and let $\varepsilon^k \leq \eta < \varepsilon^{k + 1}$. Then $\eta\varepsilon^{-k}$ is a unit in the interval $[1, \varepsilon)$, so it is $1$. For $\eta < 0$ take $-\eta$.

By @eq:qfld-integers the units $> 1$ are the numbers $(x + y\sqrt d)/2$ with $x, y \geq 1$ and $x^2 - dy^2 = \pm 4$. The parity condition holds, since $x^2 \equiv dy^2 \pmod 4$. Let $\varepsilon^k = (x_k + y_k\sqrt d)/2$. Then $y_{k+1} = (x_1y_k + y_1x_k)/2$. For $x_1 \geq 2$ this gives $y_{k+1} > y_k$, so $\varepsilon$ has the least $y$. If $x_1 = 1$, then $dy_1^2 = 5$, so $d = 5$ and $\varepsilon = (1 + \sqrt 5)/2$. If $dy^2 + 4$ and $dy^2 - 4$ are both squares, they differ by $8$, so they are $9$ and $1$, and $d = 5$ again.
:::

This is more than @thm:pell-all-solutions, which treats only the norm $1$ and only $\mathbb{Z}[\sqrt d]$. We call $\varepsilon$ the *fundamental unit* of $K$. For $d = 5, 8, 12, 13$ it is
$$ \frac{1 + \sqrt 5}{2}, \qquad 1 + \sqrt 2, \qquad 2 + \sqrt 3, \qquad \frac{3 + \sqrt{13}}{2}, $$
with the norms $-1, -1, 1, -1$. For $d = 40$ it is $3 + \sqrt{10}$ with norm $-1$. For $d = 61$ it is $\varepsilon = (39 + 5\sqrt{61})/2$ with norm $-1$. Here $\varepsilon^3 = 29718 + 3805\sqrt{61}$ is the first power in $\mathbb{Z}[\sqrt{61}]$.

Let $\eta$ be the least unit $> 1$ of norm $1$. It is $\varepsilon$ or $\varepsilon^2$, and the positive units of norm $1$ are the powers of $\eta$.

## Reduced forms and reduced bases

For $d > 0$ a form $[a, b, c]$ of discriminant $d$ is *reduced* if
$$ ac < 0 \quad\text{and}\quad b > \lvert a + c \rvert . $$ {#eq:qfld-reduced-real}
There are finitely many such forms, because $b^2 + 4\lvert ac \rvert = d$. We translate the condition to the roots $\theta = (b + \sqrt d)/(2a)$ and $\theta' = (b - \sqrt d)/(2a)$ of @eq:qfld-root.

::: lemma lem:qfld-reduced-real (Reduced forms by their roots) {lean="none: Mathlib does not describe the reduced indefinite forms through their roots, and the proof is a long chain of inequalities"}
A form $[a, b, c]$ of discriminant $d > 0$ is reduced exactly when $\theta\theta' < 0$ and $\lvert \theta \rvert > 1 > \lvert \theta' \rvert$, and also exactly when $0 < \sqrt d - b < 2\lvert a \rvert < \sqrt d + b$.
:::

::: proof
We have $\theta\theta' = c/a$, so $ac < 0$ means $\theta\theta' < 0$, and also $\lvert b \rvert < \sqrt d$. Let this hold. Then $\lvert \theta \rvert = (\sqrt d + b)/(2\lvert a \rvert)$ and $\lvert \theta' \rvert = (\sqrt d - b)/(2\lvert a \rvert)$, so the inequalities $\lvert \theta \rvert > 1 > \lvert \theta' \rvert$ become $0 < \sqrt d - b < 2\lvert a \rvert < \sqrt d + b$. Conversely, these last inequalities give $b < \sqrt d$ and $b > 0$. So $b^2 < d$ and $ac < 0$, and the same values of $\lvert \theta \rvert$ and $\lvert \theta' \rvert$ give the second equivalence. For the first one we compute
$$ (\lvert \theta \rvert - 1)(1 - \lvert \theta' \rvert) = \lvert \theta \rvert + \lvert \theta' \rvert - 1 - \lvert \theta\theta' \rvert = \frac{\sqrt d - \lvert a \rvert - \lvert c \rvert}{\lvert a \rvert} . $$
So $\lvert \theta \rvert > 1 > \lvert \theta' \rvert$ means that $\lvert \theta \rvert > \lvert \theta' \rvert$ and $\sqrt d > \lvert a \rvert + \lvert c \rvert$. The first condition is $b > 0$. The second one is $b^2 - 4ac > (a - c)^2$, that is, $b^2 > (a + c)^2$. Together they say $b > \lvert a + c \rvert$.
:::

Fix a nonzero fractional ideal $\mathfrak{a}$. We call a basis $(u, v)$ of $\mathfrak{a}$ a *reduced basis* if
$$ 0 < u < v, \qquad \lvert u' \rvert > \lvert v' \rvert, \qquad u'v' < 0 . $$ {#eq:qfld-reduced-basis}
Let $\sigma = \pm 1$ be the sign of $u'$. Then $(u, \sigma v)$ is oriented, because $\sigma(u'v - uv') > 0$. Its form has $\theta = \sigma v/u$, so by the lemma it is reduced. It has $a = \operatorname{N}(u)/\operatorname{N}\mathfrak{a}$ and $c = \operatorname{N}(v)/\operatorname{N}\mathfrak{a}$. Conversely, let $(\alpha, \beta)$ be an oriented basis with a reduced form, and let $\alpha > 0$ after a change of both signs. Then $\theta = \beta/\alpha$ has the sign of $a$, which is the sign of $\alpha'$, so $(\alpha, \lvert \beta \rvert)$ is a reduced basis. So the reduced forms in the class of $\mathfrak{a}$ are the forms of the reduced bases of $\mathfrak{a}$.

::: theorem thm:qfld-cycles (Cycles of reduced forms) {lean="none: Mathlib has no theory of the cycles of reduced indefinite forms"}
Let $d > 0$ be a fundamental discriminant. Every class of forms of discriminant $d$ contains a reduced form. For a reduced form $[a, b, c]$ there is exactly one reduced form $[c, b', c']$ of discriminant $d$ with $b' \equiv -b \pmod{2c}$, its *right neighbor*. The step to the right neighbor permutes the reduced forms of each class in one cycle, and the number of forms in the cycle is even. So the number $h^+(d)$ is finite, and it is the number of the cycles.
:::

::: proof
*Existence.* Among the first coefficients of the forms in the class let $a$ have the least absolute value. A shift gives a form $[a, b, c]$ with $\lvert b \rvert \leq \lvert a \rvert$, and $\lvert c \rvert \geq \lvert a \rvert$ by the choice of $a$. If $ac > 0$, then $d \leq a^2 - 4a^2 < 0$, which is false. So $d = b^2 + 4\lvert ac \rvert \geq 4a^2$. Now shift again, so that $\sqrt d - 2\lvert a \rvert < b < \sqrt d$. Then $b > 0$ and $2\lvert a \rvert \leq \sqrt d < \sqrt d + b$. By @lem:qfld-reduced-real the form is reduced.

*Neighbors.* For a reduced form $[c, b', c']$ the lemma gives $\sqrt d - 2\lvert c \rvert < b' < \sqrt d$. In this interval there is exactly one number in the class of $-b$ modulo $2c$. So there is at most one right neighbor. To find it, let $(u, v)$ be a reduced basis with the form $[a, b, c]$. Put
$$ w = u + kv, \qquad k = \Bigl\lfloor \frac{\lvert u' \rvert}{\lvert v' \rvert} \Bigr\rfloor \geq 1 . $$ {#eq:qfld-successor}
Then $w > v$. Since $u'$ and $v'$ have opposite signs, $w' = u' + kv'$ has absolute value $\lvert u' \rvert - k\lvert v' \rvert$, which lies between $0$ and $\lvert v' \rvert$, and it has the sign of $u'$. It is not $0$, because $w \neq 0$. So $(v, w)$ is a reduced basis. Its form is equivalent to $[a, b, c]$ and has the first coefficient $c$. The oriented basis $(v, -\sigma w)$ is, up to the common sign $\sigma$, the basis $(\sigma v, -u - kv)$. This is the exchange $(\alpha, \beta) \mapsto (\beta, -\alpha)$ and a shift, so the middle coefficient is $-b$ modulo $2c$.

*Only one successor and one predecessor.* If $(v, w)$ is any reduced basis with the given $v$, then $w = \pm u + kv$ with $k \in \mathbb{Z}$. For the sign $-$, the number $w' = -u' + kv'$ has the sign opposite to $v'$ only if $k < 0$, and then $w < 0$. So the sign is $+$, and $0 < \lvert u' \rvert - k\lvert v' \rvert < \lvert v' \rvert$ gives the $k$ of @eq:qfld-successor. In the same way $(u, v)$ has exactly one predecessor $(t, u)$, with $t = v - \lfloor v/u \rfloor u$. So there is a chain $\dots, e_{-1}, e_0, e_1, \dots$ of positive numbers for which all $(e_j, e_{j+1})$ are reduced bases of $\mathfrak{a}$. From $e_{j+2} \geq e_j + e_{j+1} > 2e_j$ we see that $e_j \to \infty$ for $j \to \infty$ and $e_j \to 0$ for $j \to -\infty$.

*There is only one chain.* We claim: if $(u, v)$ is a reduced basis and $\xi \in \mathfrak{a}$ is not $0$ with $\lvert \xi \rvert < v$, then $\lvert \xi' \rvert \geq \lvert u' \rvert$. Let $\xi = xu + yv$. If $y = 0$, this holds. If $y \neq 0$, then $x$ and $y$ have opposite signs, since otherwise $\lvert \xi \rvert \geq v$. As $u'$ and $v'$ have opposite signs too, $\lvert \xi' \rvert = \lvert x \rvert\lvert u' \rvert + \lvert y \rvert\lvert v' \rvert > \lvert u' \rvert$.

Now let $(u, v)$ be any reduced basis of $\mathfrak{a}$, and let $e_j \leq u < e_{j+1}$. The claim for $(e_j, e_{j+1})$ and $\xi = u$ gives $\lvert u' \rvert \geq \lvert e_j' \rvert$. The claim for $(u, v)$ and $\xi = e_j < v$ gives $\lvert e_j' \rvert \geq \lvert u' \rvert$. So $u' = \pm e_j'$, hence $u = \pm e_j$, and $u = e_j$ since both are positive. By the uniqueness of the successor $v = e_{j+1}$.

*The cycle.* When do two reduced bases $(u, v)$ and $(u_1, v_1)$ of $\mathfrak{a}$ have the same form? Then $v/u = v_1/u_1$, so $(u_1, v_1) = (\lambda u, \lambda v)$ with $\lambda > 0$. From $\lambda\mathfrak{a} = \mathfrak{a}$ we see that $\lambda$ is a unit, and $\operatorname{N}(u_1) = \operatorname{N}(u)$ gives $\operatorname{N}(\lambda) = 1$. Conversely every positive unit of norm $1$ keeps the form. Multiplication by $\eta$ maps the chain to itself and keeps the order, so there is $n \geq 1$ with $\eta e_j = e_{j+n}$ for all $j$. All positive units of norm $1$ are powers of $\eta$. So the forms of $(e_0, e_1), \dots, (e_{n-1}, e_n)$ are different, and then they repeat. They are all reduced forms of the class. The sign of $e_j'$ changes at each step, and $\eta' > 0$, so $n$ is even.
:::

The reduced forms of one class with the neighbor step are a **cycle of reduced forms**. The proof also shows what one turn does: it multiplies the basis by $\eta$. Since $e_{j+1}/e_j = \lvert \theta_j \rvert$ for the root $\theta_j$ of the $j$-th form, we get
$$ \eta = \prod_{j=1}^{n} \frac{b_j + \sqrt d}{2\lvert a_j \rvert} $$ {#eq:qfld-unit-product}
for the $n$ forms $[a_j, b_j, c_j]$ of any cycle. Also $e_{j+2}/e_{j+1} = k_j + e_j/e_{j+1}$ with the numbers $k_j$ of @eq:qfld-successor. So the periodic sequence $(k_j)$ is the continued fraction of the roots, read backward. This is a second proof that a period of a continued fraction gives a unit, as in @thm:pell-from-cf.

::: algorithm alg:qfld-cycles (Cycles of reduced forms) {lean="none: the algorithm computes the cycles of reduced indefinite forms, which Mathlib does not have"}
Input: a fundamental discriminant $d > 0$; for the first function also a reduced form. Output: the right neighbor of the form; the list of all cycles, whose length is $h^+(d)$.

```go file=examples/T2/quadratic/quadratic.go region=cycles
// Next returns the right neighbor of the reduced form f of discriminant d > 0.
func Next(f Form, d int64) Form {
    s, m := isqrt(d), 2*abs(f.C)
    b := s - mod(s+f.B, m) // the largest b <= s with b = -f.B mod 2c
    return Form{f.C, b, (b*b - d) / (4 * f.C)}
}

// Cycles returns the cycles of the reduced forms of the fundamental
// discriminant d > 0. Their number is the narrow class number.
func Cycles(d int64) [][]Form {
    var cycles [][]Form
    seen := map[Form]bool{}
    for b := mod(d, 2); b*b < d; b += 2 {
        n := (d - b*b) / 4 // a and c have opposite signs, and |ac| = n
        for a := int64(1); a <= n; a++ {
            for _, f := range []Form{{a, b, -n / a}, {-a, b, n / a}} {
                if n%a != 0 || b <= abs(f.A+f.C) || seen[f] {
                    continue
                }
                var cycle []Form
                for g := f; !seen[g]; g = Next(g, d) {
                    seen[g] = true
                    cycle = append(cycle, g)
                }
                cycles = append(cycles, cycle)
            }
        }
    }
    return cycles
}
```
:::

## Class number and narrow class number

::: proposition prop:qfld-narrow (Class number and narrow class number) {lean="none: the proof that the narrow class number is the class number or twice it, by the sign of the norm of the fundamental unit, needs the exact sequence of the narrow class group, which Mathlib does not have"}
Let $d > 0$ be a fundamental discriminant. If $\operatorname{N}(\varepsilon) = -1$, then $h^+(d) = h(d)$. If $\operatorname{N}(\varepsilon) = 1$, then $h^+(d) = 2h(d)$.
:::

The proof is @exr:qfld-narrow. It uses the class of $\sqrt d\,\mathcal{O}_K$, whose form is $-f$ for the principal form $f$. For $\operatorname{N}(\varepsilon) = -1$ the forms $[1, b, c]$ and $[-1, b, -c]$ lie in the same cycle.

::: example ex:qfld-cycles (The discriminants 40, 12 and 229)
For $d = 40$ there are eight reduced forms, in two cycles (@fig:qfld-cycles):
$$ \begin{gathered} [1, 6, -1], [-1, 6, 1]; \\ [2, 4, -3], [-3, 2, 3], [3, 4, -2], [-2, 4, 3], [3, 2, -3], [-3, 4, 2] . \end{gathered} $$
So $h^+(40) = 2$. The first cycle has the unit $\bigl(\frac{6 + \sqrt{40}}{2}\bigr)^2 = (3 + \sqrt{10})^2 = 19 + 6\sqrt{10} = \eta$. Since $\operatorname{N}(3 + \sqrt{10}) = -1$, we have $h(40) = 2$ too.

For $d = 12$ the cycles are $[1, 2, -2], [-2, 2, 1]$ and $[-1, 2, 2], [2, 2, -1]$. Here $\varepsilon = 2 + \sqrt 3$ has norm $1$. So $h^+(12) = 2$ and $h(12) = 1$. Every ideal of $\mathbb{Z}[\sqrt 3]$ is principal, but $\sqrt 3\,\mathbb{Z}[\sqrt 3]$ has no generator of positive norm.

For $d = 229$ there are $14$ reduced forms in three cycles, with $2$, $6$ and $6$ forms. Since $\varepsilon = (15 + \sqrt{229})/2$ has norm $-1$, we have $h(229) = h^+(229) = 3$.
:::

::: figure fig:qfld-cycles {fig=t2-qfld-cycles width=0.95}
The two cycles of reduced forms for $d = 40$. An arrow goes from a form to its right neighbor. The first coefficients change their sign at each step.
:::

## Solutions of norm equations

In T1 the solutions of $x^2 - dy^2 = n$ fall into finitely many families under multiplication with units (@prop:pell-general-classes). Ideals tell how many families there are. Two elements of $\mathcal{O}_K$ of the same norm $n \neq 0$ generate the same ideal exactly when their quotient is a unit of norm $1$. So the families of elements of norm $n$, under the units of norm $1$, correspond to the ideals of norm $\lvert n \rvert$ that have a generator of norm $n$.

For example let $x^2 - 2y^2 = 7$ in $\mathbb{Z}[\sqrt 2]$. There are two ideals of norm $7$, the two primes above $7$, and all ideals of this ring are principal. The unit $1 + \sqrt 2$ has norm $-1$, so each of them has a generator of norm $7$. These are the two families of @ex:pell-general-7.

::: check chk:qfld-real
1. Find the fundamental units for $d = 24$ and $d = 60$ from @prop:qfld-units.
2. Find all reduced forms of discriminant $13$ and their cycle. Check @eq:qfld-unit-product.
3. Does $x^2 - 10y^2 = 2$ have a solution in integers? Use the cycles for $d = 40$ to decide the same for $x^2 - 10y^2 = -1$ and for $2x^2 + 4xy - 3y^2 = 3$.
:::
