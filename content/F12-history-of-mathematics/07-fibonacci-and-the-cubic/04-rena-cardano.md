---
title: Cardano's rule and its proof
---

Chapter XI of the Ars Magna states the rule in words. It begins: "Deducito tertiam partem numeri rerum ad cubum, cui addes quadratum dimidij numeri aequationis, & totius accipe radicem" [@cardano1545, fol. 30r]. Raise a third of the number of things to the cube, add the square of half the number of the equation, and take the root of the whole. The rule then adds half the number to this root and takes it away, which gives a "Binomium cum sua Apotome", a binomial and its apotome. The cube root of the apotome, taken from the cube root of the binomial, is the thing. In the example the binomial is $\sqrt{108} + 10$ and the apotome is $\sqrt{108} - 10$. Both names come from Book X of Euclid.

In our letters the rule says: for $x^3 + px = q$, put
$$ D = \left(\frac q2\right)^2 + \left(\frac p3\right)^3, \qquad x = \sqrt[3]{\sqrt D + \frac q2} - \sqrt[3]{\sqrt D - \frac q2} . $$ {#eq:rena-rule}
For @eq:rena-six-twenty we get $p/3 = 2$, $q/2 = 10$ and $D = 8 + 100 = 108$, which is the answer that Cardano prints. The program does the same four steps in floating point.

```go file=examples/F12/cubic/cubic.go region=cardano
d := math.Sqrt(q*q/4 + p*p*p/27) // square root of (q/2)^2 + (p/3)^3
u := math.Cbrt(d + q/2)          // cube root of the binomium
v := math.Cbrt(d - q/2)          // cube root of the apotome
return u - v                     // u^3 - v^3 = q and uv = p/3
```

For $p = 6$ and $q = 20$ it returns 2 to fifteen places.

## The theorem

The comments of the listing name the two facts that make the rule work. We state them with the uniqueness of the root, which the rule takes for granted.

::: theorem thm:rena-cardano (Cardano's rule) {lean="none: proved here by hand, and the plan found no Mathlib statement of the rule"}
Let $p > 0$ and $q > 0$, and let $D = (q/2)^2 + (p/3)^3$.

1. The equation $x^3 + px = q$ has exactly one real root, and this root is positive.
2. If $u > 0$ and $v > 0$ satisfy $u^3 - v^3 = q$ and $uv = p/3$, then $u - v$ is this root.
3. Exactly one pair of positive numbers $u, v$ satisfies $u^3 - v^3 = q$ and $uv = p/3$. It is given by $u^3 = \sqrt D + q/2$ and $v^3 = \sqrt D - q/2$.
:::

::: proof
The plan has three steps. The map $x \mapsto x^3 + px$ is increasing, so it takes the value $q$ once. An identity shows that $u - v$ is a root. Last, $u^3$ and $-v^3$ are the roots of a quadratic.

For part 1, let $g(x) = x^3 + px$. For $x < y$,
$$ g(y) - g(x) = (y - x)\left(y^2 + xy + x^2 + p\right), \qquad y^2 + xy + x^2 = \left(y + \frac x2\right)^2 + \frac{3x^2}{4} \ge 0 . $$
Since $p > 0$, the second factor is positive, so $g(y) > g(x)$. Thus $g$ is strictly increasing and takes the value $q$ at most once. Let $s = \sqrt[3]{q}$. Then $g(0) = 0 < q$ and $g(s) = q + ps > q$. By @thm:intermediate-value there is a root between 0 and $s$. For $x \le 0$ we have $g(x) \le g(0) = 0 < q$, so the root is positive.

For part 2, expand the cube:
$$ (u - v)^3 + 3uv(u - v) = u^3 - 3u^2v + 3uv^2 - v^3 + 3u^2v - 3uv^2 = u^3 - v^3 . $$ {#eq:rena-identity}
With $x = u - v$, $uv = p/3$ and $u^3 - v^3 = q$ this reads $x^3 + px = q$. By part 1, $u - v$ is the only root.

For part 3, let $U = \sqrt D + q/2$ and $V = \sqrt D - q/2$. Since $D > (q/2)^2$, we have $\sqrt D > q/2$, so $U > V > 0$. Now $U - V = q$, and $UV = D - (q/2)^2 = (p/3)^3$. Let $u$ and $v$ be the positive real cube roots of $U$ and $V$. Then $u^3 - v^3 = q$ and $(uv)^3 = (p/3)^3$. Two positive numbers with the same cube are equal, so $uv = p/3$. This gives a pair. For the uniqueness, let $u, v > 0$ be any pair. The numbers $u^3$ and $-v^3$ have the sum $q$ and the product $-(p/3)^3$. So they are the roots of $T^2 - qT - (p/3)^3 = 0$, and these are $q/2 \pm \sqrt D$. The root $u^3$ is positive and $-v^3$ is negative, so $u^3 = \sqrt D + q/2$ and $-v^3 = q/2 - \sqrt D$.
:::

The proof does not use the size of $D$ in any other way. So the rule always works for a cube and things equal to a number, and the square root is always of a positive number. The case of @sec:rena-imaginary, where $D < 0$, needs a different type of cubic.

## The cut of the cube

Cardano proves the rule on fol. 29v and 30r for $x^3 + 6x = 20$. He takes two cubes on the sides $AC$ and $CK$ whose difference is 20. The product of $AC$ and $CK$ is 2, a third of the number of things. He cuts $CB$ equal to $CK$ from $AC$ and claims that the rest $AB$ is the thing. His figure is a square cut by lines. His words complete "corpora D A, D C, D E D F", solids on its parts, after chapter VI [@cardano1545, fol. 29v]. In our letters $AC = u$, $CB = v$ and $AB = x$. We give the same argument with a solid cube. Bombelli cuts a cube in the same way for the cube equal to things and a number. He cuts the cube a.b.c.e "in otto pezzi, de i quali due saranno cubi", into eight pieces, of which two are cubes [@bombelli1572, p. 295].

Take a cube of side $u$ and a corner $O$ of it. On each of the three edges at $O$, mark the point at distance $x = u - v$ from $O$. The three planes through these points, each parallel to a face, cut the cube into eight boxes. @fig:rena-cube shows them. Each edge of a box is $x$ or $v$, so the boxes are of four kinds:

1. one cube of side $x$, at the corner $O$;
2. one cube of side $v$, at the opposite corner;
3. three boxes with edges $x$, $x$ and $v$;
4. three boxes with edges $x$, $v$ and $v$.

::: figure fig:rena-cube {fig=f12-rena-cube width=0.7}
The cube of side $u = x + v$ cut into eight boxes, for $x = 2$ and $v = \sqrt 3 - 1$, the numbers of @eq:rena-six-twenty. The dark cube has side $x$, and the small cube at the far corner has side $v$. Three boxes have the edges $x, x, v$ and three have $x, v, v$. Our own drawing.
:::

The volumes add up to the whole cube: $u^3 = x^3 + 3x^2v + 3xv^2 + v^3$. Take the small cube away. The six boxes that remain have the volume $3xv(x + v) = 3uv\,x$, so $u^3 - v^3 = x^3 + 3uv\,x$. This is @eq:rena-identity read as volumes. If the two cubes differ by $q$ and the product $uv$ is $p/3$, then the side $x$ satisfies $x^3 + px = q$. @fig:rena-cube-flat lays the eight boxes out in two layers, so that you can read each volume.

::: figure fig:rena-cube-flat {fig=f12-rena-cube-flat width=0.95}
The cube of @fig:rena-cube in two layers. The front layer has the depth $x$, and the back layer has the depth $v$. Each layer is a square of side $u$, cut at $x$ and $v$. The number in each cell is the volume of its box for $x = 2$ and $v = \sqrt 3 - 1$.
:::

For @eq:rena-six-twenty the numbers are $x^3 = 8$, $x^2v = 2.9282032303$, $xv^2 = 1.0717967697$ and $v^3 = 0.3923048454$. The six boxes have the volume $12 = 6x$, and the whole cube has $20.3923048454 = 10 + \sqrt{108}$.

## The general cubic

A cubic $x^3 + ax^2 + bx + c = 0$ loses its square term under the shift $x = y - a/3$ (@prop:rrt-depress). Section 7.2 did this for the Flos. S17 then proves the rule for $t^3 + pt + q = 0$ with any real $p, q$ and $D \ge 0$ (@thm:rrt-cardano), and it works our example as @ex:rrt-cardano-example. Its $q$ stands on the left side of the equation, so it is our $-q$. A5 gives all three roots over $\mathbb{C}$ for every $p$ and $q$ (@prop:kumm-cardano), with the cube roots of unity, and turns them into steps (@alg:kumm-cardano).

*What the restatement loses.* For Cardano a coefficient counts things or squares, and a count is positive. So $x^3 + px = q$ and $x^3 = px + q$ are two different problems, and each has its own chapter. The Index of the Ars Magna lists thirteen chapters for the cubics that have a cube, a number and at least one more term [@cardano1545, fol. 2r and 2v]. The table gives the type of each chapter in Cardano's order, with the folio in the Index.

| Chapter | Type | Folio |
| --- | --- | --- |
| XI | cube and things equal to a number | 29 |
| XII | cube equal to things and a number | 31 |
| XIII | cube and a number equal to things | 31 |
| XIIII | cube equal to squares and a number | 33 |
| XV | cube and squares equal to a number | 33 |
| XVI | cube and a number equal to squares | 35 |
| XVII | cube, squares and things equal to a number | 35 |
| XVIII | cube and things equal to squares and a number | 37 |
| XIX | cube and squares equal to things and a number | 41 |
| XX | cube equal to squares, things and a number | 41 |
| XXI | cube and a number equal to squares and things | 42 |
| XXII | cube, things and a number equal to squares | 43 |
| XXIII | cube, squares and a number equal to things | 44 |

The count is not an accident. Put the cube on the left. The number must be present, or $x$ divides out, and squares or things must be present, or a cube root solves it. Squares and things are each absent, on the left or on the right. With the number on the right this gives $3 \cdot 3 - 1 = 8$ types. With the number on the left, squares or things must stand on the right, which gives $9 - 4 = 5$ types. The function CompoundTypes in examples/F12/cubic makes the same list of thirteen.

The modern formula is one line for all of them, after the shift. It hides three things that Cardano's chapters show. His proofs are about lengths, areas and solids, so they hold only for positive numbers. Each type needs its own figure. And part 1 fails for some types. Chapter XIII has $x^3 + q = px$, and $x^3 + 3 = 4x$ has the two positive roots $1$ and $(\sqrt{13} - 1)/2$.

::: check chk:rena-cardano

1. Apply the rule to $x^3 + 3x = 4$. Show that $u = (1 + \sqrt 5)/2$, and that the rule gives $x = 1$.
2. Why does part 3 of @thm:rena-cardano fail for $p < 0$?
3. Which chapter of the Ars Magna has the cubic $x^3 = 15x + 4$?
:::
