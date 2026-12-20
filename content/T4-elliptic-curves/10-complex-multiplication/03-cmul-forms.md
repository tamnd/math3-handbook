---
title: Binary quadratic forms
---

Gauss classified lattices before they had a name, through the forms $ax^2 + bxy + cy^2$ [@gauss1801]. They are the [[quadratic-form|quadratic forms]] of A1 in two variables, with integer coefficients.

::: definition def:cmul-form (Binary quadratic form)
A **binary quadratic form** is a polynomial $f(x, y) = ax^2 + bxy + cy^2$ with $a, b, c \in \mathbb{Z}$, written $[a, b, c]$. Its *discriminant* is $D = b^2 - 4ac$. The form is *primitive* when $\gcd(a, b, c) = 1$, and *positive definite* when $a > 0$ and $D < 0$.
:::

The discriminant satisfies $D \equiv b^2 \equiv 0$ or $1 \pmod 4$. A positive definite form takes only positive values at $(x, y) \neq (0, 0)$, since $4af(x, y) = (2ax + by)^2 - Dy^2$. From now on every form is primitive and positive definite. Such a form has the root
$$ \tau_f = \frac{-b + \sqrt{D}}{2a} \in \mathbb{H} , \qquad f(x, y) = a(x - \tau_f y)(x - \bar\tau_f y) = a|x - \tau_f y|^2 $$ {#eq:cmul-tau-f}
for real $x$ and $y$. The form is determined by $D$ and $\tau_f$, since $\operatorname{Im}\tau_f = \sqrt{|D|}/(2a)$ and $\operatorname{Re}\tau_f = -b/(2a)$. Conversely, an imaginary quadratic $\tau \in \mathbb{H}$ has exactly one equation $a\tau^2 + b\tau + c = 0$ with $a > 0$ and $\gcd(a, b, c) = 1$. So $\tau = \tau_f$ for exactly one form.

## Equivalent forms

For $g = \begin{pmatrix} p & q \\ r & s \end{pmatrix}$ in the [[modular-group|modular group]] $\mathrm{SL}_2(\mathbb{Z})$ (@def:ell-modular-group) put
$$ (f \circ g)(x, y) = f(px + qy, \ rx + sy) . $$
The form $f \circ g$ has the same discriminant, since $\det g = 1$, and it is primitive, since $f = (f \circ g) \circ g^{-1}$. Two forms are *equivalent* when $f' = f \circ g$ for some $g$. This is an equivalence relation, since $(f \circ g) \circ h = f \circ (gh)$. By @eq:cmul-tau-f,
$$ (f \circ g)(x, y) = a|(p - \tau_f r)x - (\tau_f s - q)y|^2 , \qquad \tau_{f \circ g} = \frac{s\tau_f - q}{-r\tau_f + p} = g^{-1}\tau_f . $$ {#eq:cmul-tau-action}
Two moves generate the reduction below. With $S$ and $T$ as in N5,
$$ f \circ S = [c, -b, a] , \quad \tau \mapsto -1/\tau ; \qquad f \circ T^k = [a, \ b + 2ak, \ ak^2 + bk + c] , \quad \tau \mapsto \tau - k . $$ {#eq:cmul-moves}

::: definition def:cmul-reduced (Reduced form)
A primitive positive definite form $[a, b, c]$ is a **reduced binary quadratic form** when $|b| \le a \le c$, and $b \ge 0$ if $|b| = a$ or $a = c$.
:::

Since $|\tau_f|^2 = c/a$, the inequality $|b| \le a$ says $|\operatorname{Re}\tau_f| \le 1/2$, and $a \le c$ says $|\tau_f| \ge 1$. So $f$ is reduced exactly when $\tau_f$ lies in the fundamental domain $F$ of @prop:ell-fundamental-domain, off its right edge $\operatorname{Re}\tau = 1/2$ and off the right half of its arc. Call this set $F'$.

::: theorem thm:cmul-reduced-unique (Reduced forms)
Every primitive positive definite form is equivalent to exactly one reduced form.
:::

::: proof
Existence. By the first claim of @prop:ell-fundamental-domain, which N5 proves, there is $g \in \mathrm{SL}_2(\mathbb{Z})$ with $g\tau_f \in F$. By @eq:cmul-tau-action the form $f \circ g^{-1}$ has the root $g\tau_f$. If this root has real part $1/2$, the move $\tau \mapsto \tau - 1$ takes it to the left edge. If it lies on the arc with positive real part, the move $\tau \mapsto -1/\tau = -\bar\tau$ takes it to the left half of the arc. The result is a form with root in $F'$, a reduced form.

Uniqueness. Let $f$ and $f'$ be reduced and equivalent. Then $\tau_f$ and $\tau_{f'}$ lie in $F'$ and are equivalent. By the second claim of @prop:ell-fundamental-domain, which N5 cites from [@serre1973, Chapter VII], distinct equivalent points of $F$ lie on the boundary and differ by $T^{\pm1}$ or $S$. The map $T^{\pm1}$ joins the two edges, and $S$ joins $\tau$ and $-\bar\tau$ on the arc. In each case one of the two points lies outside $F'$, unless they coincide. So $\tau_f = \tau_{f'}$, and $f = f'$ since both have discriminant $D$.
:::

@exr:cmul-reduced-unique-proof proves the uniqueness without the cited claim.

## Reduction

The existence proof becomes an algorithm, with the two moves of @eq:cmul-moves.

::: algorithm alg:cmul-reduce (Reduction of a form)
Input: a positive definite form $[a, b, c]$.
1. loop:
2. | $k \gets \lfloor (a - b)/(2a) \rfloor$; $(b, c) \gets (b + 2ak, \ ak^2 + bk + c)$
3. | if $a > c$: $(a, b, c) \gets (c, -b, a)$, and repeat the loop
4. | if $a = c$ and $b < 0$: $b \gets -b$
5. | return $[a, b, c]$
:::

Step 2 is the move $T^k$, and the choice of $k$ puts $b$ in $(-a, a]$. Step 3 is the move $S$, and step 4 is $S$ on a form with $a = c$. Each swap in step 3 replaces $a$ by a smaller positive integer $c$, so the loop ends. At the end $-a < b \le a \le c$, with $b \ge 0$ if $a = c$, so the form is reduced. The package `examples/T4/cm` implements it.

```go file=examples/T4/cm/forms.go region=reduce
// Reduce returns the reduced form equivalent to a positive definite form f.
func Reduce(f Form) Form {
    a, b, c := f.A, f.B, f.C
    for {
        k := floorDiv(a-b, 2*a) // b + 2ak lies in (-a, a]
        b, c = b+2*a*k, c+b*k+a*k*k
        if a > c {
            a, b, c = c, -b, a
            continue
        }
        if a == c && b < 0 {
            b = -b
        }
        return Form{a, b, c}
    }
}

```

Take $[21, 34, 14]$, of discriminant $34^2 - 4 \cdot 21 \cdot 14 = 1156 - 1176 = -20$.

1. Here $k = \lfloor -13/42 \rfloor = -1$, so $b = 34 - 42 = -8$ and $c = 21 - 34 + 14 = 1$. The form $[21, -8, 1]$ has $a > c$, and the swap gives $[1, 8, 21]$.
2. Now $k = \lfloor -7/2 \rfloor = -4$, so $b = 8 - 8 = 0$ and $c = 16 - 32 + 21 = 5$. The form $[1, 0, 5]$ is reduced.

The roots move as in @fig:cmul-reduction. In the same way $[3, 4, 3]$ goes to $[3, -2, 2]$, then to $[2, 2, 3]$, which is reduced.

::: figure fig:cmul-reduction {fig=t4-cmul-reduction width=0.85}
The reduction of $[21, 34, 14]$ (solid) and of $[3, 4, 3]$ (dashed), both of discriminant $-20$, as paths of their roots. The solid path goes from $-0.810 + 0.106i$ through $0.190 + 0.106i$ and $-4 + 2.236i$ to $\sqrt{-5}$. The dashed path goes from $-0.667 + 0.745i$ through $0.333 + 0.745i$ to $(-1 + \sqrt{-5})/2$. Both end in $F$ (shaded).
:::

## The class number

::: proposition prop:cmul-h-small (Few reduced forms)
Let $D < 0$. A reduced form $[a, b, c]$ of discriminant $D$ has $3a^2 \le |D|$, so there are finitely many. The only reduced form of discriminant $-3$ is $[1, 1, 1]$, and the only one of discriminant $-4$ is $[1, 0, 1]$. The reduced forms of discriminant $-20$ are $[1, 0, 5]$ and $[2, 2, 3]$.
:::

::: proof
From $|b| \le a \le c$ we get $|D| = 4ac - b^2 \ge 4a^2 - a^2 = 3a^2$. For each $a$ there are at most $2a$ values of $b$, and $c = (b^2 - D)/(4a)$. Here $b \equiv D \pmod 2$. For $D = -3$ and $D = -4$ we need $a = 1$ and $b \in \{0, 1\}$. This gives $[1, 1, 1]$ and $[1, 0, 1]$. For $D = -20$, $a \le 2$ and $b$ is even. For $a = 1$, $b = 0$ and $c = 5$. For $a = 2$, $b \in \{0, 2\}$, and $b = 0$ gives $c = 20/8$, which is not an integer, while $b = 2$ gives $c = 3$.
:::

::: definition def:cmul-class-number (Class number)
Let $D < 0$ with $D \equiv 0, 1 \pmod 4$. The **class number of a discriminant** $D$, written $h(D)$, is the number of primitive reduced forms of discriminant $D$.
:::

By @thm:cmul-reduced-unique, $h(D)$ is the number of classes of primitive positive definite forms of discriminant $D$. So $h(-3) = h(-4) = 1$ and $h(-20) = 2$.

@fig:cmul-fundamental-domain shows the roots of all reduced forms with $-100 \le D \le -3$.

::: figure fig:cmul-fundamental-domain {fig=t4-cmul-fundamental-domain width=0.8}
The roots $\tau_f$ of the 132 primitive reduced forms of the 50 discriminants $-100 \le D \le -3$, in the fundamental domain $F$ (shaded). The marker shows $a$, from 1 to 5. 38 roots lie on the left edge and 11 on the arc.
:::

@fig:cmul-class-numbers plots $h(D)$ for $-2000 \le D \le -3$. Exactly 13 of these discriminants have class number 1:
$$ D = -3, -4, -7, -8, -11, -12, -16, -19, -27, -28, -43, -67, -163 . $$ {#eq:cmul-class-one-list}
A search with `ClassNumber` up to $|D| = 5000$ finds no others. Section 10.4 states that there are none at all.

::: figure fig:cmul-class-numbers {fig=t4-cmul-class-numbers width=0.95}
The class number $h(D)$ for the 1000 discriminants $-2000 \le D \le -3$, plotted against $|D|$. The 13 discriminants with $h(D) = 1$ are ringed, the last at $|D| = 163$. The largest value is $h(-1991) = 56$.
:::

::: check chk:cmul-forms
1. Reduce $[5, 8, 4]$ by @alg:cmul-reduce.
2. Is $[2, -2, 3]$ reduced? Find the reduced form equivalent to it.
3. Find $h(-8)$.
:::
