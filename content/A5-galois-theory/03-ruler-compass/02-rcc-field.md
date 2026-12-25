---
title: Constructible numbers form a field
---

S16 showed that the four operations and the square root turn constructible lengths into constructible lengths (@thm:cns-field). We first extend this to complex numbers. Then we prove the converse: one step with ruler and compass never does more than take a square root.

## Sums, products and square roots

::: proposition prop:rcc-field (The constructible numbers form a field) {lean="none: the proof rests on the link between the steps of ruler and compass and quadratic extensions, which is long and left to a later pass"}
The constructible numbers form a subfield of $\mathbb{C}$. If $z$ is constructible, then so are both square roots of $z$ and the complex conjugate $\bar z$.
:::

::: proof
First let $a$ and $b$ be constructible real numbers. If both are positive, then $a + b$, $ab$, $a/b$ and $\sqrt a$ are constructible lengths by @thm:cns-field, and $\lvert a - b\rvert$ is one too. The point $-a$ is the second point where the circle with centre 0 through $a$ meets the real axis. So signs cost nothing, and the constructible real numbers form a subfield of $\mathbb{R}$ in which every positive element has a constructible square root.

Now let $z = a + bi$ and $w = c + di$ be constructible, with $a, b, c, d$ real. By @prop:rcc-coordinates, $a, b, c, d$ are constructible. The numbers
$$ z \pm w = (a \pm c) + (b \pm d)i, \qquad zw = (ac - bd) + (ad + bc)i, \qquad \frac1z = \frac{a}{a^2 + b^2} - \frac{b}{a^2 + b^2}\,i $$
have constructible coordinates, so they are constructible, and so is $\bar z = a - bi$. For the square root, let $r = \sqrt{a^2 + b^2}$, a constructible real number. Put
$$ x = \sqrt{\frac{r + a}{2}}, \qquad y = \pm\sqrt{\frac{r - a}{2}} , $$
with the sign of $y$ equal to the sign of $b$ (either sign if $b = 0$). Both radicands are at least 0, since $r \geq \lvert a\rvert$, so $x$ and $y$ are constructible. Then $x^2 - y^2 = a$ and $(2xy)^2 = r^2 - a^2 = b^2$ with $2xy$ of the sign of $b$, so $(x + iy)^2 = a + bi$. The other square root is $-(x + iy)$.
:::

@fig:rcc-square-root shows the two square roots in the plane. The real one is the construction of S16 (@prop:cns-root) placed on the axes. The complex one halves the angle and takes the square root of the length, which is the formula above in polar form.

::: figure fig:rcc-square-root {fig=a5-rcc-square-root width=0.95}
Left: the circle with diameter from $-a$ to 1 meets the imaginary axis at $i\sqrt a$, here with $a = 2.5$. This is the right triangle of @prop:cns-root. Right: a square root of $z = re^{i\varphi}$ is $\sqrt r\,e^{i\varphi/2}$, made by bisecting the angle and taking the square root of the length.
:::

Every rational number is constructible, since $\mathbb{Q}$ is the smallest subfield of $\mathbb{C}$. So are numbers such as $\sqrt{2 + \sqrt 3}$, $\sqrt[4]{5} = \sqrt{\sqrt 5}$ and $\sqrt{1 + i}$.

## One step adds at most a square root

The converse needs a field that records the coordinates. For a subfield $F$ of $\mathbb{R}$, say that a point lies over $F$ when both of its coordinates lie in $F$.

::: proposition prop:rcc-new-point-degree (A new point has degree 1 or 2) {lean="none: the proof rests on the link between the steps of ruler and compass and quadratic extensions, which is long and left to a later pass"}
Let $F$ be a subfield of $\mathbb{R}$, and let every point we have lie over $F$. Then a point made in one more step lies over $F(\sqrt d)$ for some $d \in F$ with $d \geq 0$. In particular $[F(\sqrt d) : F]$ is 1 or 2.
:::

::: proof
The line through two points $(x_1, y_1)$ and $(x_2, y_2)$ over $F$ has the equation
$$ (y_2 - y_1)(x - x_1) - (x_2 - x_1)(y - y_1) = 0 , $$
of the form $ax + by = c$ with $a, b, c \in F$. A circle with centre $(p, q)$ over $F$ and radius the distance between two points over $F$ has $r^2 \in F$. Its equation $x^2 + y^2 - 2px - 2qy + (p^2 + q^2 - r^2) = 0$ has its coefficients in $F$. Now take the three cases of @fig:rcc-moves.

Two lines that meet in one point give two linear equations with coefficients in $F$. Cramer's rule solves them in $F$, so the point lies over $F$ and $d = 1$ will do.

A line $ax + by = c$ and a circle. Say $b \neq 0$; the case $a \neq 0$ is the same with $x$ and $y$ swapped. Put $y = (c - ax)/b$ into the equation of the circle. This gives $Ax^2 + Bx + C = 0$ with $A, B, C \in F$ and $A = 1 + a^2/b^2 \neq 0$. A real solution is
$$ x = \frac{-B \pm \sqrt d}{2A}, \qquad d = B^2 - 4AC \geq 0 , $$
so $x$ and then $y$ lie in $F(\sqrt d)$.

Two circles. Subtract their equations. The terms $x^2 + y^2$ cancel and leave a linear equation over $F$. The circles have different centres, since circles with one centre either coincide or do not meet. So the linear equation is not trivial, and it is the line through their common points. Those points are the meeting points of this line with either circle, which is the previous case.

Finally, $\sqrt d$ is a root of $x^2 - d \in F[x]$. So $[F(\sqrt d) : F] \leq 2$, with equality exactly when $\sqrt d \notin F$.
:::

## Towers of quadratic extensions

A construction is a chain of steps, and each step makes an extension of degree 1 or 2. The steps of degree 1 change nothing, and the others form a chain of extensions of degree 2.

::: definition def:rcc-quadratic-tower (Tower of quadratic extensions)
A **tower of quadratic extensions** is a chain of subfields of $\mathbb{C}$
$$ \mathbb{Q} = K_0 \subset K_1 \subset \dots \subset K_n $$
with $[K_i : K_{i-1}] = 2$ for $i = 1, \dots, n$. By the tower law, $[K_n : \mathbb{Q}] = 2^n$.
:::

::: lean def:rcc-quadratic-tower
:::

An extension of degree 2 is always made by a square root, as long as $2 \neq 0$ in the field. Let $[L : K] = 2$ and take $\alpha \in L \setminus K$. Then $L = K(\alpha)$, and $\alpha$ has a minimal polynomial $x^2 + bx + c$ over $K$. Completing the square, $(\alpha + b/2)^2 = b^2/4 - c$. So $L = K(\sqrt d)$ with $d = b^2/4 - c \in K$, where $\sqrt d$ stands for $\alpha + b/2$.

::: theorem thm:rcc-tower (Constructible means a tower of square roots) {lean="none: the proof rests on the link between the steps of ruler and compass and quadratic extensions, which is long and left to a later pass"}
A complex number $z$ is constructible exactly when there is a tower of quadratic extensions $\mathbb{Q} = K_0 \subset \dots \subset K_n$ with $z \in K_n$.
:::

::: proof
Let $z = x + iy$ be constructible, made by a construction whose new points are $P_1, \dots, P_m$ in order, with $P_m = z$. Put $F_0 = \mathbb{Q}$, and let $F_j$ be the field generated over $F_{j-1}$ by the coordinates of $P_j$. Each $F_j$ is a subfield of $\mathbb{R}$. The points $0, 1, P_1, \dots, P_{j-1}$ lie over $F_{j-1}$, so by @prop:rcc-new-point-degree, $[F_j : F_{j-1}]$ is 1 or 2. Drop the steps of degree 1. What is left is a tower of quadratic extensions with top $F_m \subset \mathbb{R}$, and $x, y \in F_m$. Since $F_m \subset \mathbb{R}$, the field $F_m(i)$ has degree 2 over $F_m$. It contains $z$, so it extends the tower to one with $z$ at the top.

Conversely, we show by induction on $i$ that every element of $K_i$ is constructible. For $i = 0$ this holds by @prop:rcc-field, since $K_0 = \mathbb{Q}$. Let $i \geq 1$. By the remark before the theorem, $K_i = K_{i-1}(\sqrt d)$ with $d \in K_{i-1}$. By induction $d$ is constructible, and so is $\sqrt d$ by @prop:rcc-field. Every element of $K_i$ has the form $a + b\sqrt d$ with $a, b \in K_{i-1}$, so it is constructible by @prop:rcc-field.
:::

So the constructible numbers form the smallest subfield of $\mathbb{C}$ that is closed under square roots. @fig:rcc-tower follows one tower up three levels, with a new point at each level.

::: figure fig:rcc-tower {fig=a5-rcc-tower width=0.95}
Left: the tower $\mathbb{Q} \subset \mathbb{Q}(\sqrt 3) \subset \mathbb{Q}(\sqrt 3, \sqrt{2 + \sqrt 3}) \subset \mathbb{Q}(\sqrt 3, \sqrt{2 + \sqrt 3}, i)$, with degree 2 at each step. Right: a point new at each level: $\sqrt 3$, then $\sqrt{2 + \sqrt 3} = 2\cos 15^\circ$, then $e^{i\pi/12}$ on the unit circle.
:::

::: example ex:rcc-tower-15 (The angle of 15 degrees)
By the half-angle formula, $\cos^2 15^\circ = \frac{1 + \cos 30^\circ}{2} = \frac{2 + \sqrt 3}{4}$. So $2\cos 15^\circ = \sqrt{2 + \sqrt 3}$, and $2\sin 15^\circ = \sqrt{2 - \sqrt 3} = 1/\sqrt{2 + \sqrt 3}$, since the product of the two radicands is 1. Take $K_1 = \mathbb{Q}(\sqrt 3)$ and $K_2 = K_1(\sqrt{2 + \sqrt 3})$. Since $\sqrt{2 + \sqrt 3} = (\sqrt 6 + \sqrt 2)/2$, the field $K_2$ is $\mathbb{Q}(\sqrt 2, \sqrt 3)$, of degree 4 over $\mathbb{Q}$ (@ex:fext-degrees). So $[K_2 : K_1] = 2$. Then $K_3 = K_2(i)$ contains $e^{i\pi/12} = \cos 15^\circ + i\sin 15^\circ$, and the angle of $15^\circ$ is constructible.
:::

## Reading a tower from a formula

A formula in nested square roots gives a tower: list the square roots from the inside out. Each one lies in the field generated by the ones before it, so each step has degree 1 or 2. The package `construct` does this.

::: algorithm alg:rcc-tower-check (The tower of a nested square root)
1. walk the expression from the inside out
2. | at each square root $\sqrt r$, skip it if $r$ is the square of a rational number or was met before
3. | otherwise append $r$ to the list
4. return the list $r_1, \dots, r_k$ and the bound $2^k$
:::

```go file=examples/A5/construct/construct.go region=tower
// Tower lists the radicands of the square roots that e needs, inner ones
// first, so that the i-th square root lies in the field generated over Q by
// the ones before it. A radicand that is the square of a rational number
// needs no step, and a radicand met twice is listed once. The degree of e
// over Q divides 2^k, where k is the length of the list.
func Tower(e Expr) []string {
    var out []string
    seen := map[string]bool{}
    var walk func(Expr)
    walk = func(e Expr) {
        switch x := e.(type) {
        case Bin:
            walk(x.L)
            walk(x.R)
        case Sqrt:
            walk(x.X)
            if n, ok := x.X.(Num); ok && rationalSquareRoot(n.R) {
                return
            }
            if s := x.X.String(); !seen[s] {
                seen[s] = true
                out = append(out, s)
            }
        }
    }
    walk(e)
    return out
}

// DegreeBound returns 2^k for the k steps of Tower(e).
func DegreeBound(e Expr) int { return 1 << len(Tower(e)) }

```

The field $\mathbb{Q}(\sqrt{r_1}, \dots, \sqrt{r_k})$ built in this order is the top of a chain in which each step has degree 1 or 2. So the degree of the number over $\mathbb{Q}$ divides $2^k$. It may be smaller, since a square root in the list may already lie in the field before it.

::: example ex:rcc-gauss-17 (Gauss's formula for the 17-gon)
Gauss found in 1796 that
$$ 16\cos\frac{2\pi}{17} = -1 + \sqrt{17} + \sqrt{34 - 2\sqrt{17}} + 2\sqrt{17 + 3\sqrt{17} - \sqrt{34 - 2\sqrt{17}} - 2\sqrt{34 + 2\sqrt{17}}} . $$
@alg:rcc-tower-check lists four radicands: $17$, $34 - 2\sqrt{17}$, $34 + 2\sqrt{17}$ and the long one. So the bound is $2^4 = 16$, and the test `TestTowerHeptadecagon` checks the value to nine places. The true degree is 8. The product of the second and third square roots is $\sqrt{34^2 - 4 \cdot 17} = 8\sqrt{17}$, so the third lies in the field of the first two. Chapter 7 explains where the formula comes from.
:::

::: check chk:rcc-field
1. Write $\sqrt{i}$ and $\sqrt{-3 + 4i}$ in the form $x + iy$ with the formula of @prop:rcc-field.
2. A line through two points over $F$ and the circle $x^2 + y^2 = 2$ meet. Over which field do the meeting points of $y = x$ and this circle lie?
3. Give a tower of quadratic extensions whose top contains $\sqrt{1 + \sqrt 2}$.
:::
