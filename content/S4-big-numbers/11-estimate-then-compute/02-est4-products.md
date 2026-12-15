---
title: Estimating products
---

Now go back to the hall of @fig:est4-opening, with 38 rows of 24 seats. You can estimate $38 \times 24$ in two ways.

## A product between two products

38 lies between 30 and 40. 24 lies between 20 and 30. So the seats fit between two rectangles. Look at @fig:est4-between.

::: figure fig:est4-between {fig=s4-est4-between width=0.7}
Three rectangles with the same corner. The rectangle 30 by 20 (600) fits inside the rectangle 38 by 24 (912), and that fits inside the rectangle 40 by 30 (1200).
:::

The rectangle 30 by 20 has $30 \times 20 = 600$ squares. It fits inside the rectangle 38 by 24. The rectangle 38 by 24 fits inside the rectangle 40 by 30, which has $40 \times 30 = 1200$ squares. So $38 \times 24$ is more than 600 and less than 1200.

::: proposition prop:est4-between (A product lies between two products)
If you make both numbers of a product smaller, the product gets smaller. If you make both numbers bigger, the product gets bigger. So $30 \times 20 = 600$ is less than $38 \times 24$, and $40 \times 30 = 1200$ is more than $38 \times 24$.
:::

::: proof (Why it works)
A product is the number of squares in a rectangle, as in S3, Chapter 9. In @fig:est4-between, the rectangle 30 by 20 fits inside the rectangle 38 by 24, so it has fewer squares. The rectangle 38 by 24 fits inside the rectangle 40 by 30, so it has fewer squares than that one. The same is true for any two rectangles where one is narrower and lower than the other.
:::

The two products 600 and 1200 are sure, but they are far apart. Ben's answer 912 lies between them. Lan's answer 9120 does not, so it is wrong.

## Round each number

For a nearer estimate, round each number to the nearest ten: 38 is near 40, and 24 is near 20. Then $40 \times 20 = 800$, as Kim found. The exact product is 912.

For bigger numbers, round each number so that it has one digit that is not 0. Then you can multiply in your head, as in Chapter 4.

::: example ex:est4-product (Estimate a big product)
A truck carries 27 boxes. Each box holds 4836 nails. About how many nails does the truck carry?

*Answer.* 4836 is near 5000, and 27 is near 30. So the truck carries about $5000 \times 30 = 150\,000$ nails. The exact product is $4836 \times 27 = 130\,572$.
:::

The estimate is not near the exact product in its last digits. But it shows that the answer has 6 digits and starts near $100\,000$. It is not $13\,000$ and not a million.

::: pitfall pit:est4-count-zeros (Count all the zeros)
Ben estimates $5000 \times 30$. He finds $5 \times 3 = 15$ and writes $15\,000$. But 5000 has three zeros and 30 has one zero. So 15 needs four zeros: $5000 \times 30 = 150\,000$. A wrong number of zeros makes the estimate ten times too big or too small.
:::

::: check chk:est4-products
1. Between which two products of tens does $47 \times 33$ lie?
2. Estimate $47 \times 33$ by rounding each number to the nearest ten.
3. Estimate $612 \times 48$.
:::
