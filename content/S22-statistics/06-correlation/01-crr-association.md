---
title: "Association in a scatter plot"
---

In S14 we drew [[scatter-plot|scatter plots]] of pairs of values and laid a [[trend-line|trend line]] through them by eye. Here we describe in words what such a plot shows. The next section turns the words into a number.

## Pairs of values

In this chapter, the data are $n$ pairs $(x_1, y_1), (x_2, y_2), \dots, (x_n, y_n)$. Each pair belongs to one person, day or object. In @fig:crr-opening, $x_i$ is the highest temperature of day $i$ in degrees Celsius, and $y_i$ is the number of cold drinks sold on that day. The list $x_1, \dots, x_n$ has the mean $\bar{x}$ and the standard deviation $\sigma_x$. The list $y_1, \dots, y_n$ has the mean $\bar{y}$ and the standard deviation $\sigma_y$.

The order of the pairs does not matter, but the pairing does. If we mix up the drinks of the days, the two lists keep their means and standard deviations, but the plot changes completely. A correlation is a property of the pairs, not of the two lists.

## Direction

::: definition def:crr-direction (Positive and negative association)
Two variables have a **positive association** when large values of one go with large values of the other, and small values with small values. They have a **negative association** when large values of one go with small values of the other.
:::

In a scatter plot, a positive association shows as a cloud that rises from left to right, and a negative association as a cloud that falls. The temperature and the drinks in @fig:crr-opening have a positive association. The outside temperature and the gas that a house burns for heating in winter have a negative association: on cold days the house burns more.

The definition speaks of a tendency, not of a rule for each pair. In @fig:crr-opening, the day of 27 degrees is warmer than the day of 26 degrees, but the shop sold fewer drinks on it: 120 against 130. The association is still positive, because most of the warmer days have more sales.

## Form and strength

The form of a plot is the shape of the cloud. Many clouds follow a line. Others follow a curve, or split into two groups, or have no shape at all. In this chapter we look at clouds that follow a line, and we ask how closely they follow it.

The strength of a linear association is the closeness of the points to a line. @fig:crr-strength shows four invented clouds of 30 points each. In panel (d) the points lie in a narrow band about a rising line, and the association is strong. In panel (c) the band is wide, and the association is weaker. Panel (a) is fairly strong and negative. Panel (b) has no direction at all.

::: figure fig:crr-strength {fig=s22-crr-strength width=1}
Four invented clouds of 30 points. The number under each panel is the correlation coefficient of Section 2. The closer it is to 1 or to $-1$, the closer the points lie to a line.
:::

A strong association lets us predict. On a day of 30 degrees, the shop of @fig:crr-opening can expect about 150 drinks, and the true number will not be far from it. In panel (c) of @fig:crr-strength, a prediction from $x$ is much less sure.

::: example ex:crr-describe (Three descriptions)
Describe the direction, the form and the strength of each plot.

1. The age of a used car and its price. Older cars cost less, and the points fall from left to right along a gentle curve. The association is negative and fairly strong.
2. The height and the mass of 30 pupils of one class. Taller pupils tend to be heavier, but two pupils of the same height can differ by 10 kg. The association is positive and linear, of medium strength.
3. The day of the month on which a pupil was born and the score in a maths test. The cloud has no direction. There is no association.
:::

::: pitfall pit:crr-scales (The look depends on the scales)
The same points look closer to a line when we squeeze the scale of $y$ or stretch the range of the axes. Two plots of the same data can give two different impressions of strength. This is one reason to measure the strength with a number that does not depend on the drawing.
:::

::: remark rem:crr-two-roles
In many plots, one variable may help to explain the other: the temperature may help to explain the sales, but not the other way round. We then put the explaining variable across. For the association itself the roles do not matter: hot days go with high sales, and high sales go with hot days. The correlation coefficient of the next section will not change when we swap $x$ and $y$.
:::

::: check chk:crr-association
Say whether you expect a positive association, a negative association or none. (a) The mass of a parcel and the price of sending it. (b) The shoe size of an adult and the number of letters in the first name of the adult. (c) The speed of a car on a fixed trip and the time the trip takes.
:::
