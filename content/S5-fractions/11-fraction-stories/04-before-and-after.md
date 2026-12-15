---
title: Before and after
---

In some stories an amount changes. Someone spends, gives or uses a part, and then a part of what is left. We draw the amount before the change, and then we cut the bar again.

## A part of the rest

Kim had 48 stamps. She gave $\frac{1}{3}$ of them to Ben. Then she gave $\frac{1}{4}$ of the rest to Lan. How many stamps does Kim have now?

First draw a bar of 3 units for the 48 stamps, and shade 1 unit for Ben. The rest is 2 units. Now we must cut the rest into 4 equal parts. Two units do not cut well into 4 parts, so we cut each unit of the bar into 2. The bar now has 6 small units, and the rest is 4 of them. Look at @fig:fst-before-after.

::: figure fig:fst-before-after {fig=s5-story-before-after width=0.9}
Top: Kim's 48 stamps in 3 units, with 1 unit for Ben. Bottom: the same bar in 6 units. Lan gets 1 of the 4 units of the rest, and 3 units are left.
:::

The 6 small units are 48 stamps, so 1 small unit is 8 stamps. Ben got 2 small units, Lan got 1 small unit, and 3 small units are left. Kim has $3 \times 8 = 24$ stamps now.

Check: $\frac{1}{3}$ of 48 is 16 for Ben, and the rest is 32. $\frac{1}{4}$ of 32 is 8 for Lan, and $32 - 8 = 24$. Kim has 24 stamps now.

Lan got $\frac{1}{4}$ of the rest, but only $\frac{1}{6}$ of the stamps. A part of the rest is a part of a part, as in Chapter 9.

::: proposition prop:fst-part-of-rest (A part of the rest)
Take $\frac{a}{b}$ of a whole. The rest is $1 - \frac{a}{b}$ of the whole. Then $\frac{c}{d}$ of the rest is $\frac{c}{d} \times \left(1 - \frac{a}{b}\right)$ of the whole.
:::

::: proof (Why it works)
The rest is $1 - \frac{a}{b}$ of the whole. The second part is $\frac{c}{d}$ of the rest, so it is $\frac{c}{d}$ of $1 - \frac{a}{b}$ of the whole. A fraction of a fraction is a product (Chapter 9). For Kim's stamps, $\frac{1}{4} \times \left(1 - \frac{1}{3}\right) = \frac{1}{4} \times \frac{2}{3} = \frac{2}{12} = \frac{1}{6}$, as the bar in @fig:fst-before-after shows.
:::

::: pitfall pit:fst-rest-not-whole (The rest is not the whole)
"$\frac{1}{4}$ of the rest" is not "$\frac{1}{4}$ of the stamps". If you find $\frac{1}{4}$ of 48, you get 12, and that is wrong. Lan's part is a part of the 32 stamps that were left, not a part of the 48 stamps.
:::

## Work back from the end

Ben read $\frac{2}{5}$ of a book on Monday. On Tuesday he read $\frac{1}{3}$ of the rest. Then 40 pages were left. How many pages are in the book?

Draw a bar of 5 units for the book, and shade 2 units for Monday. The rest is 3 units, so $\frac{1}{3}$ of the rest is 1 unit. Hatch it for Tuesday. Two units are left, and they are the 40 pages. Look at @fig:fst-reverse.

::: figure fig:fst-reverse {fig=s5-story-reverse width=0.9}
Ben's book in 5 units: 2 units on Monday (shaded), 1 unit on Tuesday (hatched) and 2 units left, which are 40 pages.
:::

Two units are 40 pages, so 1 unit is 20 pages. The book has $5 \times 20 = 100$ pages. Check: on Monday Ben read 40 pages, and 60 pages were left. On Tuesday he read $\frac{1}{3}$ of 60, which is 20 pages. Then $60 - 20 = 40$ pages were left. The book has 100 pages.

::: example ex:fst-water (A tank of water)
A tank was full of water. On the first day, $\frac{1}{2}$ of the water was used. On the second day, $\frac{1}{2}$ of the rest was used. Then 15 l were left. How much water does the full tank hold?

Draw a bar of 2 units, and use 1 unit on the first day. Cut each unit into 2, so the bar has 4 small units. On the second day, 1 of the 2 small units of the rest was used. One small unit is left, and it is 15 l. The full tank holds $4 \times 15 = 60$ l. Check: 60, then 30, then 15.
:::

::: check chk:fst-before-after
1. Lan had 30 stickers. She gave $\frac{1}{5}$ of them to Kim, and then $\frac{1}{2}$ of the rest to Ben. How many stickers does Lan have now?
2. Kim spent $\frac{1}{4}$ of her coins on a book and $\frac{1}{3}$ of the rest on a pen. She had 18 coins left. How many coins did she have at the start?
3. In question 2, what fraction of her coins did Kim spend on the pen?
:::
