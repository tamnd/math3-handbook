---
title: Which covers more?
---

Kim makes two shapes with square tiles of the same size, as in @fig:csq-cover. Shape (a) is long, and shape (b) has a corner. Which shape covers more of the table? To see, count the tiles. Shape (a) has 9 tiles, and shape (b) has 10 tiles. So shape (b) covers more.

::: figure fig:csq-cover {fig=s3-csq-cover width=0.9}
Two shapes made of tiles of one size: (a) 9 tiles; (b) 10 tiles.
:::

You cannot always put one shape on top of the other to compare them. But you can cover each shape with squares of one size, and count the squares.

::: proposition prop:csq-compare (Count squares of one size)
To compare two shapes, cover each shape with squares of the same size, with no gaps and no overlaps. The shape that needs more squares covers more.
:::

::: proof (Why it works)
Each square covers the same amount of the table. A shape with more squares has more of these same amounts, so it covers more. A gap would leave a part of the shape out of the count, and an overlap would count a part two times.
:::

::: example ex:csq-floors (Two floors)
The kitchen floor has 30 square tiles, and the floor of the bathroom has 24 tiles of the same size. The kitchen floor is bigger, because it needs 6 more tiles.
:::

::: pitfall pit:csq-two-sizes (Squares of two sizes)
Ben covers one book with big squares and another book with small squares. He counts 8 big squares and 20 small squares, and he says that the second book is bigger. That is not a fair test. A small square covers less than a big one. Use squares of one size for both books.
:::

::: check chk:csq-cover
1. One shape has 12 squares, and another has 15 squares of the same size. Which shape covers more?
2. Draw two different shapes of 5 squares on squared paper. Does one cover more than the other?
3. Why must the squares have no gaps between them?
:::
