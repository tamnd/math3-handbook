---
title: Solutions
---

::: answer chk:nets-parts
1. A triangular prism has 5 faces, 6 vertices and 9 edges. Check: $5 + 6 - 9 = 2$.
2. Here $n = 5$. It has $5 + 2 = 7$ faces, $2 \times 5 = 10$ vertices and $3 \times 5 = 15$ edges.
3. It has 8 triangles and the bottom, so $8 + 1 = 9$ faces.
4. $6 + 8 - 14 = 0$, and Euler's formula says that the answer must be 2. So her count is wrong. A box has 12 edges.
:::

::: answer chk:nets-cube
1. Yes, it folds. It is the first net in the first row of @fig:nets-eleven. The first and the third squares of the row are in a row of three, so the third square is opposite the first by @prop:nets-opposite.
2. No. A row of six squares has five squares in a row, so by @prop:nets-not-net it does not fold. The first and the fifth square make the same face.
3. A net of a cube has 6 squares, one for each face. It has 5 edges inside, where two squares join.
:::

::: answer chk:nets-boxes
1. Two faces of 5 cm by 3 cm (the top and the bottom), two of 5 cm by 2 cm (the front and the back), and two of 3 cm by 2 cm (the ends).
2. It has 3 rectangles. They are all 10 cm long, and they are 3 cm, 4 cm and 5 cm wide.
3. It has 5 triangles, one on each side of the bottom.
4. The label is as long as the circumference: $2 \times 3.14 \times 4 = 25.12$ cm.
:::

::: answer chk:nets-surface
1. $6 \times 5 \times 5 = 150\ \text{cm}^2$.
2. $2 \times (10 \times 5 + 10 \times 4 + 5 \times 4) = 2 \times (50 + 40 + 20) = 220\ \text{cm}^2$.
3. The bottom is $4 \times 4 = 16\ \text{cm}^2$. Each triangle is $4 \times 3 \div 2 = 6\ \text{cm}^2$. The surface area is $16 + 4 \times 6 = 40\ \text{cm}^2$.
4. Each face is $150 \div 6 = 25\ \text{cm}^2$. Since $5 \times 5 = 25$, each edge is 5 cm.
:::

::: answer chk:nets-wrap
1. The bottom is $10 \times 10 = 100\ \text{cm}^2$, and each of the four sides is $10 \times 6 = 60\ \text{cm}^2$. The card is $100 + 4 \times 60 = 340\ \text{cm}^2$.
2. By @prop:nets-tower, $4 \times 5 + 2 = 22\ \text{cm}^2$.
3. The boxes are 8 by 1 by 1, 4 by 2 by 1 and 2 by 2 by 2. Their surface areas are $34$, $28$ and $24\ \text{cm}^2$. The cube 2 by 2 by 2 has the least.
:::

::: solution exr:nets-count
(a) $n = 10$: $10 + 2 = 12$ faces, $20$ vertices and $30$ edges. Check: $12 + 20 - 30 = 2$. (b) $n = 6$: $6 + 1 = 7$ faces, $7$ vertices and $12$ edges. Check: $7 + 7 - 12 = 2$.
:::

::: solution exr:nets-which-fold
P, R and S fold into a cube. Q does not: its row of four goes round the cube, and both squares above the row fold over to make the top, so they overlap. T has four squares round a point, so it does not fold by @prop:nets-not-net. In U, let the middle square be the bottom. The square at the bottom left and the square at the bottom right fold to the left and the right. The square at the top right hangs from the back and also folds to the right. So U does not fold.
:::

::: solution exr:nets-cube-area
(a) $6 \times 2 \times 2 = 24\ \text{cm}^2$. (b) $6 \times 4 \times 4 = 96\ \text{cm}^2$. (c) $6 \times 10 \times 10 = 600\ \text{cm}^2$.
:::

::: solution exr:nets-box-area
(a) $2 \times (40 + 24 + 15) = 158\ \text{cm}^2$. (b) $2 \times (100 + 20 + 20) = 280\ \text{cm}^2$. (c) $2 \times (5 + 10 + 8) = 46\ \text{m}^2$.
:::

::: solution exr:nets-opposite
A, B and C are in a row of three, so A is opposite C. B, C and D are in a row of three, so B is opposite D. The last two letters, E and F, must be a pair, so E is opposite F.
:::

::: solution exr:nets-solids-area
(a) The two ends are $4 \times 3 \div 2 = 6\ \text{cm}^2$ each. The three rectangles are 10 cm long, and their widths add up to $3 + 4 + 5 = 12$ cm, so they make $10 \times 12 = 120\ \text{cm}^2$. The surface area is $2 \times 6 + 120 = 132\ \text{cm}^2$. (b) The bottom is $10 \times 10 = 100\ \text{cm}^2$. Each triangle is $10 \times 12 \div 2 = 60\ \text{cm}^2$. The surface area is $100 + 4 \times 60 = 340\ \text{cm}^2$. (c) Each L is $6 \times 4 - 3 \times 2 = 18\ \text{cm}^2$. The sides of the L add up to $6 + 2 + 3 + 2 + 3 + 4 = 20$ cm, so the rectangles round the prism make $20 \times 2 = 40\ \text{cm}^2$. The surface area is $2 \times 18 + 40 = 76\ \text{cm}^2$.
:::

::: solution exr:nets-pyramid-parts
The bottom has $n$ sides, and there is one triangle on each side. So there are $n$ triangles and the bottom, $n + 1$ faces. The bottom has $n$ vertices, and there is one more at the top, so $n + 1$ vertices. The bottom has $n$ edges, and one more edge goes from each vertex of the bottom to the top, so $n + n = 2 \times n$ edges.
:::

::: solution exr:nets-missing
(a) Each face is $96 \div 6 = 16\ \text{cm}^2$, and $4 \times 4 = 16$, so each edge is 4 cm. (b) The top and the bottom are $2 \times 5 \times 4 = 40\ \text{cm}^2$. The other four faces make $112 - 40 = 72\ \text{cm}^2$. They go round the box, which is $5 + 4 + 5 + 4 = 18$ cm, so the height is $72 \div 18 = 4$ cm.
:::

::: solution exr:nets-card
(a) $6 \times 20 \times 20 = 2400\ \text{cm}^2$. (b) Yes. The sheet is $80 \times 60 = 4800\ \text{cm}^2$, which is more than enough. Each net in the first row of @fig:nets-eleven is 4 squares long and 3 squares high, so it fits in a rectangle 80 cm by 60 cm.
:::

::: solution exr:nets-tank
The bottom is $2 \times 1.5 = 3\ \text{m}^2$. The two long sides are $2 \times 2 \times 1 = 4\ \text{m}^2$, and the two short sides are $2 \times 1.5 \times 1 = 3\ \text{m}^2$. With no lid, Ben paints $3 + 4 + 3 = 10\ \text{m}^2$.
:::

::: solution exr:nets-l-cubes
Four cubes have $4 \times 6 = 24$ squares. The cubes touch in 3 places, and each place hides 2 squares. The outside has $24 - 6 = 18$ squares, so the surface area is $18\ \text{cm}^2$.
:::

::: solution exr:nets-double
The small cube has $6 \times 2 \times 2 = 24\ \text{cm}^2$, and the big cube has $6 \times 4 \times 4 = 96\ \text{cm}^2$. This is 4 times as big. Each face of the big cube is 2 times as long and 2 times as wide, so its area is $2 \times 2 = 4$ times as big. All six faces grow in the same way.
:::

::: hint exr:nets-24
List the boxes by their sides: 1 by 1 by 24, 1 by 2 by 12, and so on. The three sides must multiply to 24.
:::

::: solution exr:nets-24
The boxes are 1 by 1 by 24 ($98\ \text{cm}^2$), 1 by 2 by 12 ($76\ \text{cm}^2$) and 1 by 3 by 8 ($70\ \text{cm}^2$). The others are 1 by 4 by 6 ($68\ \text{cm}^2$), 2 by 2 by 6 ($56\ \text{cm}^2$) and 2 by 3 by 4 ($52\ \text{cm}^2$). The box 2 by 3 by 4 has the least surface area, and the row 1 by 1 by 24 has the most.
:::

::: hint exr:nets-painted-4
Look at the vertices, the edges, the faces and the inside of the big cube, as in @ex:nets-painted. Each edge now has 2 small cubes in its middle.
:::

::: solution exr:nets-painted-4
The 8 cubes at the vertices have paint on 3 faces. Each of the 12 edges has 2 cubes in its middle, with paint on 2 faces: $12 \times 2 = 24$. Each of the 6 faces has $2 \times 2 = 4$ cubes in its middle, with paint on 1 face: $6 \times 4 = 24$. Inside there is a cube of $2 \times 2 \times 2 = 8$ cubes with no paint. Check: $8 + 24 + 24 + 8 = 64$.
:::

::: hint exr:nets-seven-cuts
Each edge of the cube is either cut or kept as a join of the net. How many joins does a net of six squares have?
:::

::: solution exr:nets-seven-cuts
Lay the net down one square at a time. Each new square joins the squares that are already down along one edge. If it joined them along two edges, the squares would make a loop, and with only six squares a loop has four squares round a point. By @prop:nets-not-net this cannot happen in a net. So the 5 squares after the first give 5 joins. Each of the other $12 - 5 = 7$ edges of the cube must be cut.
:::
