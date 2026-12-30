---
title: "Races and areas"
---

An infinite geometric series can describe a race or an area. In this section the pictures come first, and the series explains them.

## Achilles and the tortoise

Chapter 10 told Zeno's story of Achilles and the tortoise in @sec:inf-zeno [@huggett2024]. In @ex:inf-achilles the catch-ups took $1 + 0.1 + 0.01 + \dots$ seconds. @thm:igs-sum gives this time at once: $\frac{1}{1 - 0.1} = \frac{10}{9}$ s. The same steps work for every race of this kind.

::: example ex:igs-race (Every race of Achilles)
Achilles runs $v$ m each second, the tortoise $w$ m each second with $0 < w < v$, and the tortoise starts $d$ m ahead. The first catch-up takes $\frac{d}{v}$ s. In that time the tortoise moves $\frac{dw}{v}$ m, so the second catch-up takes $\frac{d}{v} \cdot \frac{w}{v}$ s. Each catch-up takes $\frac{w}{v}$ of the time before. So the times form a geometric series with $a = \frac{d}{v}$ and $r = \frac{w}{v} < 1$, and the total time is
$$ \frac{d/v}{1 - w/v} = \frac{d}{v - w} \text{ s}. $$
This is the start divided by the difference of the speeds. Algebra gives the same answer: $vt = d + wt$ when $t = \frac{d}{v - w}$. For $v = 10$, $w = 1$ and $d = 10$ the time is $\frac{10}{9}$ s, as in @ex:inf-achilles.
:::

The endless list of catch-ups takes a finite time, because the times form a geometric series with a ratio less than 1.

## Areas that add up

::: example ex:igs-triangle (One third of a triangle)
Cut a triangle into four equal triangles by joining the midpoints of its sides. Make the bottom left one dark, the middle one grey and the bottom right one white. Cut the top one again in the same way, and go on for ever (@fig:igs-triangle). The dark parts add to $\frac14 + \frac{1}{16} + \frac{1}{64} + \dots = \frac{1/4}{3/4} = \frac13$. The picture shows this without the formula. At each step the dark, the grey and the white triangles are equal. The top triangles shrink to a point, so the dark, grey and white parts are equal, and each is one third of the whole.
:::

::: figure fig:igs-triangle {fig=s20-igs-triangle width=0.55}
A triangle cut into four parts at each step. At each level one small triangle is dark, one is grey, one is white, and the top one is cut again. The dark parts are $\frac14 + \frac1{16} + \frac1{64} + \dots$ of the whole.
:::

## The area of a parabola

Archimedes found the area between a parabola and a chord. In the Quadrature of the Parabola he fills the area with triangles (@fig:igs-parabola). We do the same for the parabola $y = x^2$.

::: figure fig:igs-parabola {fig=s20-igs-parabola width=0.9}
The parabola $y = x^2$ and the chord from $x = -1$ to $x = 1$. (a) The first triangle has its third vertex on the parabola at $x = 0$, below the middle of the chord. (b) Two new triangles fill the two pieces that are left, each with its third vertex below the middle of its chord. Their areas are $1$ and $\frac18 + \frac18 = \frac14$.
:::

::: theorem thm:igs-parabola (The segment of a parabola)
Let $p < q$, and let $T$ be the triangle with vertices on $y = x^2$ at $x = p$, $x = \frac{p + q}{2}$ and $x = q$. Then $T$ has the area $\frac{(q - p)^3}{8}$, and the region between the chord from $(p, p^2)$ to $(q, q^2)$ and the parabola has the area $\frac43$ of the area of $T$, that is $\frac{(q - p)^3}{6}$.
:::

::: proof
Put $w = q - p$ and $c = \frac{p + q}{2}$. The chord is the line $y = (p + q)x - pq$, and the chord minus the parabola is $(x - p)(q - x)$. At $x = c$ this is $\frac{w^2}{4}$. This vertical segment cuts $T$ into two triangles, with widths that add to $w$, so $T$ has the area $\frac12 \cdot \frac{w^2}{4} \cdot w = \frac{w^3}{8}$.

The region lies between the chord and the line $y = 2cx - c^2$, which is parallel to the chord and touches the parabola at $x = c$, because $x^2 - (2cx - c^2) = (x - c)^2 \ge 0$. So the region lies in a parallelogram with vertical sides at $p$ and $q$, of area $w \cdot \frac{w^2}{4} = \frac{w^3}{4}$. This is twice the area of $T$.

Now fill the region step by step. Step 1 puts in $T$. Step 2 puts a triangle of the same kind in each of the two pieces that are left, with the width $\frac{w}{2}$. So each has $\frac18$ of the area of $T$, and the two have $\frac14$ of it. Each next step does the same. After $n$ steps the triangles have the area
$$ P_n = T\left(1 + \frac14 + \dots + \frac{1}{4^{n-1}}\right) = \frac43\,T\left(1 - \frac{1}{4^n}\right), $$
where $T$ also stands for the area of $T$. There are $2^n$ pieces left, each of width $\frac{w}{2^n}$, and by the parallelogram each has an area of at most $\frac{1}{4}\left(\frac{w}{2^n}\right)^3$. So the region has an area $U$ with $P_n \le U \le P_n + \frac{2T}{4^n}$. Both bounds differ from $\frac43 T$ by at most $\frac{4T}{3 \cdot 4^n}$, and so does $U$. This is true for every $n$, and these numbers get smaller than every positive number. So $U = \frac43 T = \frac{w^3}{6}$.
:::

In @fig:igs-parabola the chord goes from $x = -1$ to $x = 1$, so $T$ has the area 1 and the region has the area $\frac43$. Archimedes did not add an endless series. His Proposition 23 is a finite identity: if the areas $A, B, C, \dots, Z$ are each four times the next, then $A + B + C + \dots + Z + \frac13 Z = \frac43 A$. His Proposition 24 then shows that the area can be neither more nor less than $\frac43 A$, with two arguments by contradiction [@heath1897, pp. 249 to 252]. The term $\frac13 Z$ is the gap $\frac{ar^n}{1 - r}$ of @sec:igs-formula, for $r = \frac14$.

## A curve of endless length

::: example ex:igs-koch (The Koch snowflake)
Start with an equal-sided triangle of side $s$ and area $A_0$. At each step, cut each side into three equal parts and build an equal-sided triangle outwards on the middle part (@fig:igs-koch). Each side becomes four sides, each one third as long. After $n$ steps there are $3 \cdot 4^n$ sides of length $\frac{s}{3^n}$, so the perimeter is $3s\left(\frac43\right)^n$. By @thm:gsq-size it grows without end.

Step $n$ adds $3 \cdot 4^{n-1}$ small triangles, each with side $\frac{s}{3^n}$ and so with area $\frac{A_0}{9^n}$. The new area of step $n$ is $\frac{3 \cdot 4^{n-1}}{9^n} A_0 = \frac{A_0}{3}\left(\frac49\right)^{n-1}$. All the steps add
$$ \frac{A_0}{3}\left(1 + \frac49 + \frac{16}{81} + \dots\right) = \frac{A_0}{3} \cdot \frac{9}{5} = \frac35 A_0. $$
So the snowflake has the area $\frac85 A_0$, but its edge has no finite length.
:::

::: figure fig:igs-koch {fig=s20-igs-koch width=1}
The first four shapes of the snowflake: the triangle and the shapes after one, two and three steps. The perimeters are $3s$, $4s$, $\frac{16}{3}s$ and $\frac{64}{9}s$, and the areas are $A_0$, $\frac43 A_0$, $\frac{40}{27}A_0$ and $\frac{376}{243}A_0$.
:::

::: check chk:igs-pictures
1. In @ex:igs-race, let $v = 10$, $w = 1$ and $d = 120$. Write the first three catch-up distances. Where and when does Achilles catch the tortoise?
2. In @thm:igs-parabola, find the area between $y = x^2$ and the chord from $x = 1$ to $x = 4$.
3. Check the area $\frac{40}{27}A_0$ of the snowflake after two steps.
:::
