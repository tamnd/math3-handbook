---
title: "Graphs that mislead"
---

A graph turns numbers into lengths and areas, and the eye compares these, not the numbers on the axes. In 1954 the writer Darrell Huff collected such tricks in a small book, *How to Lie with Statistics* [@huff1954]. His chapter "The Gee-Whiz Graph" is about cut axes, and his chapter "The One-Dimensional Picture" is about pictures that grow in two directions. This section explains both tricks with a little algebra.

## The cut axis

A reader compares two bars of a bar chart by the ratio of their lengths. This works only when each bar starts at 0.

::: definition def:mis-truncated (Truncated axis)
A bar chart has a **truncated axis** when its value axis starts at a number $c > 0$ in place of 0. Then a bar for the value $v$ has the drawn length $v - c$, not $v$.
:::

::: example ex:mis-sales (Sales that grow a little)
The numbers of this example are invented. A shop sells 52, 53, 54 and 55 thousand items in four years. The sales grow by 3 thousand, that is by $\frac{3}{52} \approx 5.8\%$ (@fig:mis-axis). In the left panel the axis starts at 0, and the four bars look almost equal. In the right panel the axis starts at 51. The first bar has the drawn length $52 - 51 = 1$ and the last bar has the drawn length $55 - 51 = 4$. The last bar looks 4 times as tall as the first.
:::

::: figure fig:mis-axis {fig=s22-mis-axis width=1}
The invented sales of a shop in four years: 52, 53, 54 and 55 thousand items. (a) The axis starts at 0. (b) The axis starts at 51, and the growth of 5.8% looks like a growth by a factor of 4.
:::

The right panel shows no false number, but the eye reads the lengths, and the lengths are wrong. A cut axis always makes a rise look larger.

::: proposition prop:mis-truncated (A cut axis makes a rise look larger)
Let $0 < c < a < b$. Two bars for the values $a$ and $b$ on an axis that starts at $c$ have the ratio of drawn lengths
$$ \frac{b - c}{a - c} > \frac{b}{a} . $$
The ratio of drawn lengths grows without limit when $c$ comes close to $a$.
:::

::: proof
Both denominators $a - c$ and $a$ are positive. So we can compare the two fractions by the difference
$$ \frac{b - c}{a - c} - \frac{b}{a} = \frac{a(b - c) - b(a - c)}{a(a - c)} = \frac{c(b - a)}{a(a - c)} . $$
Here $c > 0$, $b - a > 0$, $a > 0$ and $a - c > 0$, so the difference is positive. For the second claim, the numerator $b - c$ is at least $b - a > 0$, and the denominator $a - c$ tends to 0. So the ratio grows without limit.
:::

So the person who draws the graph can choose the size of the effect. With the values 52 and 55, the cut at 51.9 gives the factor 31.

The rule "start at 0" is a rule for bars and areas, which show a size. A line graph shows values as points against its axis, so a graph of body temperature from 36 °C to 40 °C is honest if its axis has clear labels.

## Pictures that grow in two directions

A newspaper can show a number with a small picture in place of a bar, for example a bag of money or a house.

::: definition def:mis-pictogram (Pictogram)
A **pictogram** shows a number by the size of a picture. In an honest pictogram the area of the picture, or the number of equal copies of a small picture, is proportional to the number.
:::

The usual mistake is to make the picture taller in proportion to the number, and to keep its shape. Then the picture grows in width as well.

::: proposition prop:mis-area (Areas grow with the square)
If a flat figure is enlarged by the factor $k > 0$ in every direction, its area is multiplied by $k^2$. If a solid is enlarged by the factor $k$ in every direction, its volume is multiplied by $k^3$.
:::

::: proof
For a rectangle with the sides $u$ and $v$, the enlarged rectangle has the sides $k u$ and $k v$. Its area is $k u \cdot k v = k^2 u v$. Any flat picture can be covered by small squares on a fine grid, and the enlargement turns each small square into a square with $k^2$ times its area. So the total area is multiplied by $k^2$. For a box with the sides $u$, $v$ and $w$, the volume $k u \cdot k v \cdot k w = k^3 u v w$ is multiplied by $k^3$, and the same argument with small cubes gives the claim for any solid.
:::

::: example ex:mis-wages (Two wages as two bags of money)
Huff compares the weekly wages of carpenters in two countries, 60 dollars and 30 dollars, where the second country is invented [@huff1954]. A bar chart draws two bars of one width, with the lengths 2 to 1. A pictogram draws a bag of money twice as tall for the larger wage. By @prop:mis-area the bag then has 4 times the area. If the bag is drawn as a solid with shading, it looks like a bag with 8 times the volume. @fig:mis-pictogram shows the bars and the squares.
:::

::: figure fig:mis-pictogram {fig=s22-mis-pictogram width=1}
The wages 60 and 30 of @ex:mis-wages. (a) Two bars of one width, with the heights 2 to 1. (b) Two squares with the sides 2 to 1, whose areas are 4 to 1.
:::

A picture with twice the height says "twice" with its height and "four times" with its area, and most readers see the area. An honest pictogram makes the area proportional to the number. That means the factor $\sqrt{2} \approx 1.41$ for the sides, when the number doubles. A simpler honest choice is to repeat one small picture: 60 dollars as two bags and 30 dollars as one bag.

::: pitfall pit:mis-3d (Bars drawn as boxes)
A bar chart drawn as boxes in perspective has the same problem as a pictogram. The eye sees the tops and the sides of the boxes as well as the heights. Flat bars on an axis from 0 are easier to read.
:::

For each graph, ask what the length or the area shows, where each axis starts, and which data are missing.

::: check chk:mis-graphs
1. A bar chart shows the values 80 and 90 on an axis that starts at 70. Find the ratio of the drawn lengths and the true ratio.
2. A pictogram shows the populations of two towns by two copies of the same house, one 3 times as tall as the other. What ratio of populations does the height show, and what ratio does the area show?
3. A line graph of the price of bread shows the prices from 2.00 to 2.40 euros on an axis from 1.90 to 2.50 euros. Is it dishonest? Explain.
:::
