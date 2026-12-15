---
title: One pattern, two ways to see it
---

Ben makes squares in a row with matchsticks, as in @fig:grw-sticks. One square needs 4 sticks. Two squares side by side share a stick, so they need 7 sticks, not 8.

::: figure fig:grw-sticks {fig=s8-grw-sticks width=1}
Rows of 1, 2, 3 and 4 squares made of matchsticks. They need 4, 7, 10 and 13 sticks.
:::

The counts are 4, 7, 10, 13. The list jumps by 3: each new square needs a top, a bottom and one side. Lan and Ben see the row of 4 squares in two ways, as in @fig:grw-two-ways.

::: figure fig:grw-two-ways {fig=s8-grw-two-ways width=1}
Two ways to count the 13 sticks of 4 squares. (a) Lan sees a first square, and then 3 sticks for each of the other 3 squares. (b) Ben sees one stick on the left, and then 3 sticks for each of the 4 squares.
:::

::: example ex:grw-lan-way (Lan's way)
Lan sees the first square of 4 sticks. Each of the other squares adds 3 sticks. A row of 4 squares has 3 more squares after the first, so it needs $4 + 3 \times 3 = 13$ sticks. A row of 10 squares needs $4 + 3 \times 9 = 31$ sticks.
:::

::: example ex:grw-ben-way (Ben's way)
Ben sees one stick on the left. Then each square adds a top, a bottom and a right side: 3 sticks. A row of 4 squares needs $1 + 3 \times 4 = 13$ sticks. A row of 10 squares needs $1 + 3 \times 10 = 31$ sticks.
:::

The two ways give the same number, as they must: they count the same sticks. When two ways agree, you can be sure of the count. Ben's way is easier to use, because the number of squares goes straight into the multiplication.

::: proposition prop:grw-sticks (Squares in a row)
A row of $n$ squares made of matchsticks needs $1 + 3 \times n$ sticks.
:::

::: proof (Why it works)
Count as Ben does. There is one stick on the left. Each of the $n$ squares adds 3 sticks: a top, a bottom and a right side. That is $3 \times n$ sticks, and with the stick on the left, $1 + 3 \times n$.
:::

::: example ex:grw-kim-way (A third way)
Kim says: "Each square has 4 sticks, so 4 squares have $4 \times 4 = 16$ sticks. But the 3 sticks between the squares are counted twice." So the row needs $16 - 3 = 13$ sticks. This way also gives 13.
:::

::: pitfall pit:grw-four-each (Four sticks for each square)
"A square needs 4 sticks, so 10 squares need 40 sticks." This counts each shared stick twice. A row of 10 squares has 9 shared sticks, so it needs $40 - 9 = 31$ sticks.
:::

::: check chk:grw-matchsticks
1. How many sticks does a row of 6 squares need? Find the answer in two ways.
2. Ben has 40 sticks. How many squares in a row can he make? Are any sticks left over?
3. A row of triangles made of matchsticks, with each triangle upside down to its neighbour, needs 3, 5, 7, 9 sticks for 1, 2, 3, 4 triangles. How many sticks do 10 triangles need?
:::
