---
title: Scale, area and volume
---

Mai's room is 4 m by 3 m, and her plan at $1 : 50$ is 8 cm by 6 cm. Is the area of the room 50 times the area of the plan? The area of the plan is $8 \times 6 = 48$ cm². The area of the room is $400 \times 300 = 120{,}000$ cm². And $120{,}000 \div 48 = 2500$. So the area is $2500 = 50 \times 50$ times larger, not 50 times.

## Area

@fig:scl-area shows why. A square of side 1 cm is enlarged with the scale factor 2 and with the scale factor 3.

::: figure fig:scl-area {fig=s9-scl-area width=1}
A square of side 1 enlarged with the scale factors 2 and 3. The square of side 2 holds $2 \times 2 = 4$ copies of the small square. The square of side 3 holds $3 \times 3 = 9$ copies.
:::

::: proposition prop:scl-area (Area at a scale)
A rectangle is enlarged or reduced with the scale factor $k$. Then the area of the copy is $k \times k$ times the area of the rectangle.
:::

::: proof
Let the rectangle have the length $a$ and the width $b$, so its area is $a \times b$. The copy has the length $k \times a$ and the width $k \times b$. Its area is $(k \times a) \times (k \times b)$. By the laws of multiplication, this is $(k \times k) \times (a \times b)$.
:::

The same is true for any shape, because a shape can be filled with small squares, and each small square has its area multiplied by $k \times k$. A later volume proves this with care.

::: example ex:scl-carpet (A carpet on a plan)
On a plan at $1 : 50$, a carpet covers 12 cm². What is the area of the real carpet?

The scale factor from the plan to the room is 50. So the area is $50 \times 50 = 2500$ times larger: $2500 \times 12 = 30{,}000$ cm². 1 m² is $100 \times 100 = 10{,}000$ cm², so the carpet covers 3 m².
:::

## Volume

A model of a box is a box too. @fig:scl-volume shows a cube of side 1 and a cube of side 2.

::: figure fig:scl-volume {fig=s9-scl-volume width=1}
A cube of side 1 and its enlargement with the scale factor 2. The large cube holds $2 \times 2 \times 2 = 8$ copies of the small cube: 2 layers of 4.
:::

::: proposition prop:scl-volume (Volume at a scale)
A box is enlarged or reduced with the scale factor $k$. Then the volume of the copy is $k \times k \times k$ times the volume of the box.
:::

::: proof
Let the box have the length $a$, the width $b$ and the height $c$, so its volume is $a \times b \times c$. The copy has the sides $k \times a$, $k \times b$ and $k \times c$. Its volume is $(k \times a) \times (k \times b) \times (k \times c) = (k \times k \times k) \times (a \times b \times c)$.
:::

::: example ex:scl-model-tank (A model water tank)
A model of a water tank is made at $1 : 10$. The model holds 2 L. How much does the real tank hold?

The scale factor from the model to the tank is 10. So the volume is $10 \times 10 \times 10 = 1000$ times larger: $1000 \times 2 = 2000$ L.
:::

So lengths, areas and volumes change by three different factors: $k$, $k \times k$ and $k \times k \times k$. A model ship at $1 : 100$ has lengths 100 times smaller, a deck $10{,}000$ times smaller, and a hull that holds $1{,}000{,}000$ times less.

::: pitfall pit:scl-area-factor (Area is not multiplied by the scale factor)
A photo 10 cm by 15 cm is enlarged with the scale factor 2. Leo says that the new photo needs twice as much paper. But both sides double, so it is 20 cm by 30 cm, and its area is $600$ cm², 4 times $150$ cm².
:::

::: check chk:scl-area
1. A square of side 3 cm is enlarged with the scale factor 4. Find the area of the copy, and how many times larger it is.
2. A room covers 24 cm² on a plan at $1 : 100$. What is the real area, in square metres?
3. A cube of side 5 cm is reduced with the scale factor $\tfrac{1}{5}$. What is the volume of the copy, and how many copies fill the first cube?
:::
