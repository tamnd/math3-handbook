---
title: Length times width
---

In S3 you covered rectangles with squares and counted them. You also found a short way: count the rows, count the squares in one row, and multiply. In this section the sides of the rectangle can be any lengths, such as 2.5 cm or $\frac{3}{4}$ m.

## Rows of squares

Look at @fig:arect-decimal (a). The rectangle is 5 cm long and 3 cm wide. It has 3 rows, and each row has 5 squares of 1 cm by 1 cm. So it has $3 \times 5 = 15$ squares, and its area is 15 square centimetres, or $15\ \text{cm}^2$. We call one side the length and the other side the width. Usually the length is the longer side, but it does not matter which one is which.

::: figure fig:arect-decimal {fig=s7-arect-decimal width=0.95}
(a) A rectangle 5 cm by 3 cm: 15 squares. (b) A rectangle 4 cm by 2.5 cm: 8 whole squares and 4 half squares, which are shaded darker. (c) A square centimetre cut into 100 square millimetres.
:::

Now look at (b). This rectangle is 4 cm long and 2.5 cm wide. There are 2 full rows of 4 squares, which make 8 squares. On top there is a row of 4 half squares, which make 2 squares. The area is $8 + 2 = 10\ \text{cm}^2$. Now multiply the two lengths: $4 \times 2.5 = 10$. We get the same number.

::: proposition prop:arect-area (Area of a rectangle)
The area of a rectangle is its length times its width:
$$\text{area} = \text{length} \times \text{width}.$$
Both lengths must be in the same unit. If they are in centimetres, the area is in square centimetres; if they are in metres, the area is in square metres. For a square, the area is side times side.
:::

::: proof (Why it works)
For whole centimetres, the rectangle has as many rows as the width, and each row has as many squares as the length, as in S3. Now let the sides have one decimal place, such as 4 cm and 2.5 cm. Measure them in millimetres: 40 mm and 25 mm. These are whole numbers, so the rectangle is 25 rows of 40 square millimetres, and its area is $25 \times 40 = 1000\ \text{mm}^2$. @fig:arect-decimal (c) shows that $1\ \text{cm}^2$ is 10 rows of 10 square millimetres, or $100\ \text{mm}^2$. So the area is $1000 \div 100 = 10\ \text{cm}^2$. We changed each length to 10 times as many millimetres, so the count of small squares is $10 \times 10 = 100$ times length times width. Then we divided by 100 again. The answer is length times width.
:::

The same argument works for two decimal places: measure in squares of a tenth of a millimetre. So the rule holds for all the lengths that you can measure with a ruler.

::: example ex:arect-card (A postcard)
A postcard is 15 cm long and 10.5 cm wide. Its area is $15 \times 10.5 = 157.5\ \text{cm}^2$. To multiply, split 10.5 into 10 and 0.5: $15 \times 10 = 150$ and $15 \times 0.5 = 7.5$, so the product is $150 + 7.5 = 157.5$.
:::

::: example ex:arect-square-tile (A square tile)
A square tile has sides of 1.2 m. Its area is $1.2 \times 1.2 = 1.44\ \text{m}^2$. This is a little less than one and a half square metres. Do not add the sides: $1.2 + 1.2 = 2.4$ is not an area.
:::

## Sides that are fractions

A side can also be a [[fraction]] of a metre. Look at @fig:arect-fraction (a). The big square has sides of 1 m, so its area is $1\ \text{m}^2$. We cut it into 2 equal columns and 3 equal rows. That gives 6 equal parts, so each part is $\frac{1}{6}\ \text{m}^2$. The shaded rectangle in the corner is $\frac{1}{2}$ m long and $\frac{1}{3}$ m wide, and it is one of these parts. So its area is $\frac{1}{6}\ \text{m}^2$, and $\frac{1}{2} \times \frac{1}{3} = \frac{1}{6}$.

::: figure fig:arect-fraction {fig=s7-arect-fraction width=0.8}
Rectangles inside a square metre. (a) $\frac{1}{2}$ m by $\frac{1}{3}$ m is 1 of 6 equal parts. (b) $\frac{3}{4}$ m by $\frac{2}{3}$ m covers 6 of 12 equal parts.
:::

In (b) the square is cut into 4 columns and 3 rows, so into 12 equal parts. The shaded rectangle is $\frac{3}{4}$ m long and $\frac{2}{3}$ m wide. It covers 2 rows of 3 parts, so 6 of the 12 parts, and its area is $\frac{6}{12} = \frac{1}{2}\ \text{m}^2$. Length times width gives $\frac{3}{4} \times \frac{2}{3} = \frac{6}{12} = \frac{1}{2}$, the same answer. This is the picture of "a part of a part" from S5, Chapter 9.

::: pitfall pit:arect-units (Use the same unit for both sides)
A strip of cloth is 2 m long and 50 cm wide. Ben writes $2 \times 50 = 100$. But 100 what? The two lengths are in different units. Change 50 cm to 0.5 m: the area is $2 \times 0.5 = 1\ \text{m}^2$. Or change 2 m to 200 cm: the area is $200 \times 50 = 10\,000\ \text{cm}^2$. Both answers are right, and Section 2 shows why they are the same area.
:::

::: check chk:arect-formula
1. Find the area of a rectangle 7 cm long and 4.5 cm wide.
2. Find the area of a square with sides of 0.5 m. What part of a square metre is it?
3. A rectangle is $\frac{1}{2}$ m long and $\frac{1}{4}$ m wide. Draw it inside a square metre and find its area.
4. A door is 2 m high and 80 cm wide. Find its area in square metres.
:::
