---
title: Stewart's theorem
---

The ratio lemma gives the point where a cevian meets the side. Often we also need the length of the cevian. The law of cosines gives it, but one formula for all cevians saves the work each time.

## The theorem

::: theorem thm:lgt-stewart (Stewart's theorem) {lean="none: G24 writes no Lean; the proof is a computation with vectors"}
Let $D$ be a point of the line $BC$ of the triangle $ABC$, and let $d = \lvert AD \rvert$. With directed lengths on the line $BC$,
$$ b^2 \, \overline{BD} + c^2 \, \overline{DC} = \overline{BC} \, \bigl( d^2 + \overline{BD} \cdot \overline{DC} \bigr) . $$ {#eq:lgt-stewart-directed}
If $D$ is between $B$ and $C$, with $m = \lvert BD \rvert$ and $n = \lvert DC \rvert$, this is
$$ b^2 m + c^2 n = a \bigl( d^2 + mn \bigr) . $$ {#eq:lgt-stewart}
:::

This is **Stewart's theorem**. @fig:lgt-stewart shows the lengths. The directed form holds for every point of the line, also for $D = B$ and $D = C$, where it says $c^2 = c^2$ and $b^2 = b^2$.

::: figure fig:lgt-stewart {fig=g24-lgt-stewart width=0.7}
The cevian $AD$ of length $d$ cuts the side $BC$ of length $a$ into the parts $m$ and $n$.
:::

::: proof
Take the direction of the line $BC$ from $B$ to $C$, so $\overline{BC} = a$. Write $D = B + s(C - B)$. Then $\overline{BD} = sa$ and $\overline{DC} = (1 - s)a$ (@lem:rax-directed-rules). Put $\mathbf{u} = B - A$ and $\mathbf{v} = C - A$. Then $D - A = (1 - s)\mathbf{u} + s\mathbf{v}$ and $\lvert \mathbf{v} - \mathbf{u} \rvert^2 = a^2$, so $2\,\mathbf{u} \cdot \mathbf{v} = b^2 + c^2 - a^2$. So
$$ d^2 = (1 - s)^2 c^2 + s^2 b^2 + s(1 - s)(b^2 + c^2 - a^2) = (1 - s)c^2 + s b^2 - s(1 - s)a^2 . $$
Multiply by $a$ and move the last term. This gives $sa\,b^2 + (1 - s)a\,c^2 = a\bigl(d^2 + sa \cdot (1 - s)a\bigr)$, which is @eq:lgt-stewart-directed. For $D$ between $B$ and $C$ the three directed lengths are $m$, $n$ and $a$.
:::

If $D$ lies beyond $C$, then $\overline{DC} = -n$ and @eq:lgt-stewart-directed reads $b^2 m - c^2 n = a(d^2 - mn)$. A proof by the law of cosines needs the two positions apart, and the vectors need no cases.

## The median and the bisector

For the midpoint $M$ of $BC$, put $m = n = a/2$ in @eq:lgt-stewart. This gives $b^2 + c^2 = 2\lvert AM \rvert^2 + a^2/2$, which is the theorem of Apollonius (@thm:cop-apollonius).

::: corollary cor:lgt-bisector (The length of the bisector) {lean="none: G24 writes no Lean; the corollary is Stewart's theorem with the bisector ratio"}
Let the bisector of the angle $A$ meet $BC$ at $D$, and let $s = \tfrac12 (a + b + c)$. Then
$$ \lvert AD \rvert^2 = bc \Bigl( 1 - \frac{a^2}{(b + c)^2} \Bigr) = \frac{4bc\,s(s - a)}{(b + c)^2} . $$
:::

::: proof
By @thm:smr-angle-bisector, $m = ac/(b + c)$ and $n = ab/(b + c)$. Then $b^2 m + c^2 n = abc$ and $mn = a^2 bc/(b + c)^2$. Put these into @eq:lgt-stewart and divide by $a$. This gives $bc = \lvert AD \rvert^2 + a^2 bc/(b + c)^2$. For the second form, $(b + c)^2 - a^2 = (b + c - a)(b + c + a) = 4(s - a)s$.
:::

::: example ex:lgt-cevians-13 (Three cevians of one triangle)
The triangle $ABC$ has $a = 14$, $b = 15$, $c = 13$. Find the lengths of the median, the bisector and the altitude from $A$.
:::

*How the figure leads to the idea.* Each cevian has its foot on $BC$ at a known place. These are the midpoint, the point of the bisector theorem, and the foot of the altitude. Stewart's theorem needs only the two parts $m$ and $n$.

::: proof
The median: $m = n = 7$, and $225 \cdot 7 + 169 \cdot 7 = 14(d^2 + 49)$ gives $d^2 = 148$, so $d = 2\sqrt{37}$. The bisector: $b + c = 28$ and $a^2/(b + c)^2 = 1/4$, so @cor:lgt-bisector gives $d^2 = 195 \cdot \tfrac34 = 146.25$ and $d = \tfrac32 \sqrt{65}$. The altitude: put $m = \overline{BD}$ and $n = \overline{DC}$ for its foot $D$, so $m + n = 14$ in every case. Then $c^2 - m^2 = b^2 - n^2$, so $n - m = 56/14 = 4$, $m = 5$ and $n = 9$. Both values are positive, so $D$ is inside the side. Stewart gives $225 \cdot 5 + 169 \cdot 9 = 14(d^2 + 45)$, so $d^2 = 144$ and $d = 12$. This agrees with $\sqrt{c^2 - m^2} = \sqrt{169 - 25}$.
:::

::: check chk:lgt-stewart
1. In the triangle with $a = 6$, $b = 4$, $c = 5$, the point $D$ of $BC$ has $\lvert BD \rvert = 2$. Find $\lvert AD \rvert$.
2. In the same triangle, the point $E$ of the line $BC$ beyond $C$ has $\lvert CE \rvert = 2$. Find $\lvert AE \rvert$ with @eq:lgt-stewart-directed.
3. For which triangles is the bisector from $A$ equal to the median from $A$?
:::
