---
title: The scale of a drawing
---

A photo of a cat on a phone is small, but the cat in the photo has the same shape as the real cat. Every length in the photo is the real length divided by the same number. A drawing made like this has a name.

## Scale drawings and scales

::: definition def:scl-drawing (Scale drawing) {lean="none: the name of a kind of picture; the propositions of this chapter state the facts about the lengths"}
A **scale drawing** is a drawing of an object in which every length is the real length multiplied by the same number. Maps, plans of rooms and models of ships are scale drawings.
:::

::: definition def:scl-scale (Scale) {lean="none: school name for the ratio of two lengths; the propositions state the facts"}
The **scale** of a scale drawing is the ratio of a length on the drawing to the real length, with both lengths in the same unit. It is often written as $1 : n$: 1 unit on the drawing for $n$ units in the real world.
:::

Mai's plan has the scale $1 : 50$. Since the two lengths have the same unit, the scale has no unit. 1 cm on the plan is 50 cm in the room, 1 mm on the plan is 50 mm in the room, and 1 m on the plan would be 50 m. A scale can also be told in words with two units: "1 cm to 50 cm", or "2 cm to 1 m". To write it as a ratio, first change the units to be the same.

::: example ex:scl-words-to-ratio (From words to a ratio)
A plan says "1 cm to 2 m". Write the scale as a ratio.

2 m is 200 cm. So 1 cm on the plan is 200 cm in the real world, and the scale is $1 : 200$.
:::

::: example ex:scl-ratio-to-words (From a ratio to words)
A map has the scale $1 : 25{,}000$. What length on the ground is 1 cm on the map?

1 cm on the map is $25{,}000$ cm on the ground. $25{,}000$ cm is 250 m. So 1 cm on the map is 250 m on the ground.
:::

## From the drawing to the real thing

Every length of the drawing is in the same ratio $1 : n$ with the real length. So the real lengths are proportional to the lengths on the drawing, with the constant $n$. @fig:scl-lines shows Mai's plan on a double number line.

::: figure fig:scl-lines {fig=s9-scl-lines width=1}
The scale $1 : 50$ on a double number line. The top line is the length on the plan in centimetres, and the bottom line is the real length in centimetres. 1 cm is over 50 cm, 4 cm is over 200 cm, and 8 cm is over 400 cm.
:::

::: proposition prop:scl-lengths (Lengths at a scale)
A scale drawing has the scale $1 : n$. A length $d$ on the drawing and the real length $r$ that it shows, in the same unit, have $r = n \times d$ and $d = r \div n$.
:::

::: proof
By the definition of the scale, $d : r$ is equivalent to $1 : n$. By @prop:eqr-values, their values are equal: $\tfrac{r}{d} = \tfrac{n}{1} = n$. Multiply both sides by $d$: $r = n \times d$. Divide both sides of this by $n$: $d = r \div n$.
:::

So "times $n$" goes from the drawing to the real world, and "divided by $n$" goes back. The answer is in the unit of the length that you started with. Change it to a unit that fits the size: a room in metres, a road in kilometres.

::: example ex:scl-table (A table on the plan)
Mai's table is 2.4 cm long on her plan at $1 : 50$. How long is the real table? Her desk is 90 cm long. How long is it on the plan?

The real table is $50 \times 2.4 = 120$ cm, which is 1.2 m. The desk on the plan is $90 \div 50 = 1.8$ cm.
:::

::: example ex:scl-find-scale (Find the scale)
A wall is 6 m long. On a plan it is 12 cm long. What is the scale of the plan?

6 m is 600 cm. The scale is $12 : 600$. Divide both terms by 12: $1 : 50$.
:::

::: pitfall pit:scl-mixed-units (Same units for a scale)
A wall of 6 m is 12 cm on a plan. Leo writes the scale as $12 : 6$, which is $2 : 1$. That says the plan is twice as large as the wall. He used centimetres for one length and metres for the other. Change both to centimetres first: $12 : 600$, which is $1 : 50$.
:::

::: check chk:scl-scale
1. A plan has the scale "1 cm to 5 m". Write it as a ratio $1 : n$.
2. A plan has the scale $1 : 200$. A room is 3.5 cm long on the plan. How long is the real room, in metres?
3. A garden 15 m long is 30 cm long on a drawing. What is the scale of the drawing?
:::
