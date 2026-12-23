---
title: Computing
---

The theorem says that finitely many signs decide the question. In this section we turn this into two programs. The first one decides if a form has a rational zero. The second one finds a zero of a conic.

## The decision

::: algorithm alg:lhmk-decide (Is there a rational zero?)
Input: integers $a_1, \dots, a_n$, all not $0$. Output: "yes" if $Q = \langle a_1, \dots, a_n \rangle$ has a zero over $\mathbb{Q}$. If not, a place $v$ at which $Q$ has no zero.

1. If $n = 1$, answer "no" with any place.
2. If all $a_i$ have the same sign, answer "no" with the place $\infty$.
3. If $n \geq 5$, answer "yes".
4. For $p = 2$ and for each odd prime $p$ that divides some $a_i$: compute $d(Q)$ and $\varepsilon_p(Q)$ over $\mathbb{Q}_p$, and use @thm:lqfm-isotropy. If $Q$ has no zero in $\mathbb{Q}_p$, answer "no" with the place $p$.
5. Answer "yes".
:::

A form that is not diagonal is first made diagonal with @thm:form-orthogonal-basis. Then we multiply by squares to get integers.

Why is the answer correct? A "no" is always right, because a rational zero is a zero at each place. Let the answer be "yes". For $n \geq 5$ this is @cor:lhmk-meyer. For $n = 3$ and $n = 4$ the form is a unit form at each prime that step 4 does not look at, so it has a zero there by @prop:lqfm-unimodular. Then @thm:lhmk-hasse-minkowski applies. For $n = 2$ the primes outside of step 4 are not automatic. But $-a_1a_2$ is positive by step 2, and by step 4 its valuation at each prime $p$ is even. So it is a square.

@fig:lhmk-decision shows the work for each rank.

::: figure fig:lhmk-decision {fig=t5-lhmk-decision width=0.95}
The decision by the rank $n$. The number of conditions gets smaller when the rank grows. From rank $5$ on only the real place is left.
:::

For $n = 3$ we may skip one place, by @cor:lhmk-one-place. A good choice is the largest prime. For $n \geq 5$ we do not have to factor any number.

The program uses the function `Isotropic` from the package `hilbert` of Chapter 11.

```go file=examples/T5/hasse/hasse.go region=decide
// Decide says if the form with the entries a has a zero over Q. If not, then
// it also returns a place where the form has no zero.
func Decide(a []int64) (ok bool, place int64) {
    n, positive := len(a), 0
    for _, c := range a {
        if c > 0 {
            positive++
        }
    }
    if positive == 0 || positive == n {
        return false, hilbert.Inf
    }
    if n >= 5 {
        return true, 0
    }
    for _, p := range badPrimes(a) {
        if !hilbert.Isotropic(a, p) {
            return false, p
        }
    }
    return true, 0
}
```

## A zero of a conic

Now let $n = 3$. We bring the equation to the form
$$ z^2 = ax^2 + by^2 $$ {#eq:lhmk-normal-form}
with squarefree integers $a$ and $b$, as in @eq:lqfm-ternary. For $5x^2 + 7y^2 = 13z^2$ we multiply by $13$ and get $(13z)^2 = 65x^2 + 91y^2$. The idea of the next algorithm goes back to Legendre. If $b$ is not small, we replace it by a smaller number $b_1$. A zero for $(a, b_1)$ gives one for $(a, b)$.

::: algorithm alg:lhmk-conic (Descent on a conic)
Input: squarefree integers $a$ and $b$, not $0$. Output: a zero $(x, y, z)$ of @eq:lhmk-normal-form, or "none".

1. If $\lvert a \rvert > \lvert b \rvert$, exchange $a$ and $b$, and at the end exchange $x$ and $y$.
2. If $a = 1$, return $(1, 0, 1)$. If $b = 1$, return $(0, 1, 1)$. If $a = b = -1$, return "none".
3. Look for an integer $t$ with $t^2 \equiv a \pmod b$ and $\lvert t \rvert \leq \frac{\lvert b \rvert}2$. If there is no such $t$, return "none".
4. Write $t^2 - a = b\,b_1m^2$ with a squarefree integer $b_1$ and $m \geq 1$.
5. Find a zero $(x_1, y_1, z_1)$ of $z^2 = ax^2 + b_1y^2$ with this algorithm. If there is none, return "none".
6. Return $x = z_1 + tx_1$, $y = b_1my_1$, $z = tz_1 + ax_1$.
:::

::: proposition prop:lhmk-conic (The descent is correct) {lean="none: this library has no descent on conics yet"}
@alg:lhmk-conic stops after finitely many steps. If it returns a triple, then this is a zero of $z^2 = ax^2 + by^2$. If it returns "none", then there is a place $v$ with $(a, b)_v = -1$.
:::

::: proof
*It stops.* After step 2 we have $\lvert a \rvert \leq \lvert b \rvert$ and $\lvert b \rvert \geq 2$. In step 4 the number $t^2 - a$ is not $0$, because $a$ is squarefree and not $1$. So
$$ 1 \leq \lvert b_1 \rvert \leq \frac{t^2 + \lvert a \rvert}{\lvert b \rvert} \leq \frac{\lvert b \rvert}4 + 1 < \lvert b \rvert . $$
The sum $\lvert a \rvert + \lvert b \rvert$ gets smaller in each step.

*A triple is a zero.* This is immediate in step 2. In step 6 the identity
$$ (tz_1 + ax_1)^2 - a(z_1 + tx_1)^2 = (t^2 - a)(z_1^2 - ax_1^2) $$ {#eq:lhmk-descent}
gives $z^2 - ax^2 = b\,b_1m^2 \cdot b_1y_1^2 = by^2$. If $x = y = z = 0$, then $y_1 = 0$. The linear map from $(x_1, z_1)$ to $(x, z)$ has the determinant $\pm(t^2 - a) \neq 0$, so $x_1 = z_1 = 0$ too. This is a contradiction.

*The answer "none" is right.* We use induction on $\lvert a \rvert + \lvert b \rvert$. For $a = b = -1$ take $v = \infty$. Let there be no $t$ in step 3. By the Chinese remainder theorem there is a prime $p \mid b$ such that $a$ is not a square modulo $p$. Then $p$ is odd and does not divide $a$. So $(a, b)_p = \left(\frac ap\right) = -1$, because $v_p(b) = 1$. If "none" comes from step 5, then there is a $v$ with $(a, b_1)_v = -1$. Now $t^2 = a \cdot 1^2 + (b\,b_1)m^2$ shows $(a, b\,b_1)_v = 1$. So $(a, b)_v = (a, b_1)_v = -1$.
:::

The proposition is a second proof of @thm:padl-ternary. If $\langle a, b, -1 \rangle$ has a zero at each place, then all signs $(a, b)_v$ are $1$, and the algorithm returns a zero.

::: example ex:lhmk-descent (Back to the first equation)
Let $a = 65 = 5 \cdot 13$ and $b = 91 = 7 \cdot 13$. We need $t^2 \equiv 65 \pmod{91}$. Modulo $13$ this says $t \equiv 0$, and modulo $7$ it says $t^2 \equiv 2$, so $t \equiv \pm 3$. We take $t = 39$. Then
$$ 39^2 - 65 = 1456 = 91 \cdot 1 \cdot 4^2 , $$
so $b_1 = 1$ and $m = 4$. The equation $z^2 = 65x^2 + y^2$ has the zero $(x_1, y_1, z_1) = (0, 1, 1)$. Step 6 gives $x = 1$, $y = 4$ and $z = 39$. In fact $65 + 91 \cdot 16 = 1521 = 39^2$. With $z = 13 \cdot 3$ we get the solution $(1, 4, 3)$ of $5x^2 + 7y^2 = 13z^2$.
:::

One step was enough here. In general the size of $b$ goes down by a factor of nearly $4$, so the number of steps is at most about $\log_4 \lvert ab \rvert$. The hard part is to factor $b$. It is needed for the square root in step 3. Here is the program. The function `sqrtMod` tries all $t$, which is enough for small numbers.

```go file=examples/T5/hasse/hasse.go region=conic
// Conic returns a zero of z^2 = a x^2 + b y^2 for squarefree a and b.
func Conic(a, b int64) (x, y, z int64, ok bool) {
    if abs(a) > abs(b) {
        y, x, z, ok = Conic(b, a)
        return x, y, z, ok
    }
    switch {
    case a == 1:
        return 1, 0, 1, true
    case b == 1:
        return 0, 1, 1, true
    case b == -1: // then a = -1 too
        return 0, 0, 0, false
    }
    t, ok := sqrtMod(a, abs(b))
    if !ok {
        return 0, 0, 0, false
    }
    b1, m := squarefree((t*t - a) / b)
    x1, y1, z1, ok := Conic(a, b1)
    if !ok {
        return 0, 0, 0, false
    }
    return reduce(z1+t*x1, b1*m*y1, t*z1+a*x1)
}
```

::: pitfall pit:lhmk-squarefree (Squarefree or not)
The algorithm needs squarefree numbers. Let $a = 3$ and $b = 9$. The equation $z^2 = 3x^2 + 9y^2$ has the zero $(0, 1, 3)$. With $b = 9$ in step 3 we would need $t^2 \equiv 3 \pmod 9$, and this has no solution. So remove the squares first: from $b = 9$ we go to $b = 1$, and a zero $(x, y, z)$ for $b = 1$ becomes $(3x, y, 3z)$ for $b = 9$.
:::

## Other global fields

The theorem of Hasse and Minkowski is true for more fields. A *number field* is a finite extension of $\mathbb{Q}$. Its places are the classes of its absolute values, as in @def:labs-place, and each place has a completion.

::: theorem thm:lhmk-global-fields (Hasse) {lean="none: the book states this result without a proof"}
Let $K$ be a number field, or a finite extension of $\mathbb{F}_q(t)$ with odd $q$. A quadratic form over $K$ has a zero over $K$ if and only if it has a zero over the completion $K_v$ for each place $v$ of $K$.
:::

We do not prove this. Hasse did it for number fields in 1924 [@hasse1924]. The proof has the same steps, with one new difficulty. For rank $3$ a descent on the size of numbers is not enough. One needs that an element of $K$ is a norm from a quadratic extension of $K$ if it is a norm at each place. The product formula also needs a new proof, and Dirichlet's theorem must be known for $K$. T6 has all this.

For the rational function field $\mathbb{F}_q(t)$ with odd $q$ you can follow the proof of this chapter. The reciprocity law is @thm:lpos-reciprocity. You also need Dirichlet's theorem for polynomials in $\mathbb{F}_q[t]$, which this book does not prove. Forms of rank $5$ always have a zero, because no place is real.

::: check chk:lhmk-computing
1. Decide with the algorithm if $\langle 1, 1, -3, -3 \rangle$ and $\langle 1, 1, 1, -28 \rangle$ have a rational zero.
2. Use the descent for $z^2 = 2x^2 + 7y^2$.
3. Why is step 4 of @alg:lhmk-decide not needed for $n \geq 5$?
:::
