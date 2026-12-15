---
title: Cubic centimetres and cubic metres
---

Ben's cubes and Lan's cubes may not be the same size. Then a count of 24 cubes and a count of 27 cubes cannot be compared. To give a volume that everybody understands, you need units of volume that are the same everywhere. They come from the units of length.

## The cubic centimetre

A **cubic centimetre** is the volume of a cube with edges of 1 cm. We write it $\text{cm}^3$ and read it "cubic centimetre". The small 3 shows that the unit is a cube, with three lengths of 1 cm: length, width and height. In the same way, the small 2 in $\text{cm}^2$ shows two lengths, and $\text{cm}$ with no small number is one length.

A cubic centimetre is about the size of a small die, or of a sugar lump cut a little smaller. A cup of water is about 250 cubic centimetres. Use cubic centimetres for things that you can hold in your hand.

::: example ex:cubv-ben-cm (Ben's box in cubic centimetres)
Ben's cubes have edges of 1 cm, so each cube is $1\ \text{cm}^3$. His box holds 24 of them, so its volume is $24\ \text{cm}^3$. Lan's cubes are the same, so her box is $27\ \text{cm}^3$.
:::

## The cubic metre

A **cubic metre** is the volume of a cube with edges of 1 m. We write it $\text{m}^3$. You can make one with 12 metre sticks: 4 on the floor in a square, 4 standing up at the corners and 4 on top. Three children can sit inside it. Use cubic metres for rooms, tanks, sand and earth.

::: example ex:cubv-room (The air in a room)
Look at @fig:cubv-room. The floor of a room is 4 m long and 3 m wide, so $4 \times 3 = 12$ cubes of 1 m stand on it in one layer. The room is 2.5 m high, so there is room for 2 layers and half of a third layer. The volume of the room is $12 + 12 + 6 = 30\ \text{m}^3$. In the next section you find this with one multiplication.
:::

::: figure fig:cubv-room {fig=s7-cubv-room width=0.45}
A room 4 m long, 3 m wide and 2.5 m high. The floor holds 12 squares of 1 m by 1 m.
:::

## From cubic metres to cubic centimetres

How many cubic centimetres are in a cubic metre? Build the cubic metre from cubes of 1 cm, one step at a time, as in @fig:cubv-million.

::: figure fig:cubv-million {fig=s7-cubv-million width=1}
(a) A row of 100 cubes of 1 cm makes a rod 1 m long. (b) 100 rods side by side make a layer 1 m by 1 m and 1 cm thick. (c) 100 layers make a cube of 1 m. The lines are 10 cm apart, and the thickness of 1 cm is drawn bigger so that you can see it.
:::

::: proposition prop:cubv-cubic-metre (A cubic metre in cubic centimetres)
$$1\ \mathrm{m}^3 = 100 \times 100 \times 100\ \mathrm{cm}^3 = 1\,000\,000\ \mathrm{cm}^3.$$
:::

::: proof (Why it works)
A metre is 100 cm. So a row of cubes of 1 cm along one edge of the cubic metre has 100 cubes. A layer on the floor of the cubic metre has 100 such rows, so it has $100 \times 100 = 10\,000$ cubes. The cubic metre is 100 layers high, so it holds $100 \times 10\,000 = 1\,000\,000$ cubes of 1 cm.
:::

The units of length, area and volume grow by different steps. Look at the table.

| Unit | One length | Two lengths (area) | Three lengths (volume) |
|:--|--:|--:|--:|
| Metre and centimetre | $1\ \text{m} = 100\ \text{cm}$ | $1\ \text{m}^2 = 10\,000\ \text{cm}^2$ | $1\ \text{m}^3 = 1\,000\,000\ \text{cm}^3$ |
| Centimetre and millimetre | $1\ \text{cm} = 10\ \text{mm}$ | $1\ \text{cm}^2 = 100\ \text{mm}^2$ | $1\ \text{cm}^3 = 1000\ \text{mm}^3$ |

The step for volume is the step for length three times: $100 \times 100 \times 100$, or $10 \times 10 \times 10$. To change cubic metres to cubic centimetres, multiply by 1 000 000. To change cubic centimetres to cubic metres, divide by 1 000 000.

::: pitfall pit:cubv-hundred (Multiplying by 100)
Lan writes $3\ \text{m}^3 = 300\ \text{cm}^3$, because 1 m is 100 cm. This is wrong. The 100 is the step for length. A cubic metre has 100 cm in each of its three directions, so the step for volume is $100 \times 100 \times 100$. The answer is $3\,000\,000\ \text{cm}^3$.
:::

::: check chk:cubv-units
1. Which unit would you use for the volume of a matchbox, of a classroom and of a swimming pool: $\text{cm}^3$ or $\text{m}^3$?
2. Write $4\ \text{m}^3$ in cubic centimetres, and $250\,000\ \text{cm}^3$ in cubic metres.
3. How many cubic millimetres are in $2\ \text{cm}^3$?
4. Is $\text{cm}$, $\text{cm}^2$ or $\text{cm}^3$ the right unit for the length of a pencil, the area of a stamp and the space inside a cup?
:::
