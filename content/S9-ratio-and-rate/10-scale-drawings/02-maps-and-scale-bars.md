---
title: Maps and scale bars
---

A map is a scale drawing of land. The scale of a map is small: a town map may have the scale $1 : 10{,}000$, a map for walkers $1 : 25{,}000$, and a road map $1 : 250{,}000$. The larger the number $n$, the more land fits on one sheet, and the less detail the map can show.

## Distances on a map

@fig:scl-map shows a part of a map for walkers at $1 : 25{,}000$. The path from the village to the lake is 6.4 cm long on the map.

::: figure fig:scl-map {fig=s9-scl-map width=1}
A part of a map at $1 : 25{,}000$, with a village, a lake and a straight path between them. The path is 6.4 cm long on the map. A scale bar at the bottom shows 0, 250 m, 500 m, 1 km and 1.5 km.
:::

By @prop:scl-lengths, the real path is $25{,}000 \times 6.4 = 160{,}000$ cm. Change the unit: $160{,}000$ cm is 1600 m, which is 1.6 km. A faster way is to use the length of 1 cm on the map. 1 cm is $25{,}000$ cm, which is 250 m. So 6.4 cm is $6.4 \times 250 = 1600$ m.

::: example ex:scl-road-map (A road map)
On a road map at $1 : 250{,}000$, two towns are 9 cm apart. How far apart are they?

1 cm on the map is $250{,}000$ cm, which is 2500 m, or 2.5 km. So 9 cm is $9 \times 2.5 = 22.5$ km. This is the distance in a straight line. A road that bends is longer.
:::

::: example ex:scl-back-to-map (From the ground to the map)
A lake is 1.2 km long. How long is it on a map at $1 : 20{,}000$?

1.2 km is $120{,}000$ cm. On the map it is $120{,}000 \div 20{,}000 = 6$ cm.
:::

## The scale bar

Most maps also show the scale as a line with marks.

::: definition def:scl-bar (Scale bar) {lean="none: the name of a picture; the propositions of this chapter state the facts"}
A **scale bar** is a line on a map or a plan, marked with the real lengths that its parts show.
:::

A scale bar is a double number line drawn on the map. The marks are the real lengths, and the lengths of the parts of the line are the map lengths. To use it, measure a length on the map with a ruler or a strip of paper, and lay it along the bar. @fig:scl-bar shows how.

::: figure fig:scl-bar {fig=s9-scl-bar width=1}
A scale bar for $1 : 25{,}000$. Each 2 cm of the bar is 500 m. A strip of paper marked with the length of the path, 6.4 cm, reaches past the 1.5 km mark, to 1.6 km.
:::

::: proposition prop:scl-bar-copy (A scale bar survives a copy)
A map with a scale bar is copied larger or smaller, with all its lengths multiplied by the same number. Then the scale bar of the copy still gives the right real lengths, but the written scale $1 : n$ no longer does.
:::

::: proof
Let the copy multiply all lengths by $c$, with $c$ larger than 0. A path of length $d$ on the map has the length $c \times d$ on the copy. The bar is a length on the map too, so a part of the bar of length $b$ becomes $c \times b$. The ratio of the path to the part of the bar is $c \times d : c \times b$, which is equivalent to $d : b$ by @prop:eqr-same-mix. So the path covers the same marks of the bar as before, and the bar gives the same real length. But the path on the copy is $c \times d$, and $n \times (c \times d)$ is not $n \times d$ when $c$ is not 1. So the written scale gives a wrong length.
:::

@fig:scl-copy shows a map copied at twice the size.

::: figure fig:scl-copy {fig=s9-scl-copy width=1}
A map and a copy at twice the size. On the copy, the path is twice as long, 6 cm in place of 3 cm, but the scale bar is also twice as long. On both, the path reaches the same mark, 750 m.
:::

::: pitfall pit:scl-old-scale (The scale of a copied map)
Leo copies a map at $1 : 25{,}000$ at twice the size. On the copy he measures a path of 4 cm, and he says that it is $4 \times 250 = 1000$ m. But on the copy, 1 cm is only 125 m, and the scale of the copy is $1 : 12{,}500$. The path is 500 m. The scale bar would have told him the right answer.
:::

::: check chk:scl-map
1. A map has the scale $1 : 50{,}000$. How many metres on the ground is 1 cm on the map? How far is 7 cm on the map?
2. Two hills are 3 km apart. How far apart are they on a map at $1 : 25{,}000$?
3. A scale bar has 4 cm marked as 1 km. Write the scale as a ratio $1 : n$.
:::
