---
title: The family tree
---

Ben was not right when he said that Lan's kite is a pulled square. But he was not far off: a square is a kite! In this section you see how one shape can belong to many families. You also draw the lines that join opposite corners of a shape.

## One shape, many families

Each meaning in this chapter says "at least" or lists what a shape must have. It never says what a shape must not have. So a shape that has more than it needs still belongs to the family. A square has four right angles, so it is a rectangle. A square has four equal sides, so it is a rhombus. @fig:shp-family-tree puts all the families of quadrilaterals in one picture.

::: figure fig:shp-family-tree {fig=s7-shp-family-tree width=0.95}
The family tree of quadrilaterals. Each arrow goes from a family to a smaller family inside it.
:::

Read an arrow as "every ... is a ...", from its end back to its start. The arrow from parallelogram to rectangle says: every rectangle is a parallelogram. Follow the arrows back from square, and you visit every family of the tree. So a square is a rectangle, a rhombus, a parallelogram, a kite, a trapezoid and a quadrilateral.

::: proposition prop:shp-square-family (A square is a rectangle and a rhombus)
Every square is a rectangle, and every square is a rhombus.
:::

::: proof (Why it works)
A square has four right angles, and a rectangle needs four right angles. So a square is a rectangle. A square has four equal sides, and a rhombus needs four equal sides. So a square is a rhombus.
:::

::: proposition prop:shp-rect-para (A rectangle is a parallelogram)
Every rectangle is a parallelogram.
:::

::: proof (Why it works)
Take a rectangle ABCD with AB at the bottom. The sides DA and BC both meet AB at a right angle, so both are perpendicular to AB. Two lines that are perpendicular to one line point in the same direction, as when you slide a set square along a ruler in Chapter 1. So DA and BC are parallel. In the same way AB and DC are both perpendicular to BC, so they are parallel. Two pairs of parallel sides make a parallelogram.
:::

::: proposition prop:shp-rhombus-para (A rhombus is a parallelogram and a kite)
Every rhombus is a parallelogram, and every rhombus is a kite.
:::

::: proof (Why it works)
Take a rhombus ABCD. Its four sides are equal, so AB and BC are two equal sides next to each other, and so are CD and DA. So it is a kite. Now draw the line segment AC. The triangle ABC has two equal sides, BA and BC, so its angles BAC and BCA are equal by @prop:shp-iso-base. The triangles ABC and ADC have the same three sides, so one fits on the other, and the angle BCA is equal to the angle DCA. So the angle BAC is equal to the angle DCA. These two angles make a Z with AB, AC and DC. When the angles of a Z are equal, its top and bottom strokes are parallel, so AB and DC are parallel. In the same way AD and BC are parallel.
:::

The other arrows are short. A parallelogram has two pairs of parallel sides, so it has at least one pair: it is a trapezoid. A trapezoid and a kite have four sides, so they are quadrilaterals.

::: pitfall pit:shp-backwards (The arrows go one way)
Every square is a rectangle. But not every rectangle is a square: a page of a book has four right angles, but its sides are not all equal. In the same way, every rhombus is a kite, but Lan's kite is not a rhombus. An arrow of the tree never goes back.
:::

## Diagonals

A **diagonal** of a polygon is a line segment that joins two corners that are not next to each other. A quadrilateral has two diagonals. The two cross sticks of Lan's kite lie along its diagonals. @fig:shp-diagonals shows the diagonals of five quadrilaterals.

::: figure fig:shp-diagonals {fig=s7-shp-diagonals width=0.9}
The diagonals of five quadrilaterals, dashed. Strokes show equal halves, and a small square shows a right angle where the diagonals cross.
:::

Measure the diagonals in the figure, or draw your own shapes and measure. You find these facts.

- In a parallelogram, each diagonal cuts the other one into two equal halves.
- In a rectangle, the two diagonals are equal too. So the four halves are equal.
- In a rhombus, the diagonals cross at a right angle.
- In a kite, the diagonals cross at a right angle, and one diagonal cuts the other in half.
- A square is a rectangle and a rhombus, so its diagonals have all these properties.

The family tree saves work here. A fact about every parallelogram is also a fact about every rectangle, every rhombus and every square, because they are all parallelograms.

A polygon with more sides has more diagonals. From each corner, a diagonal goes to every other corner except the two next to it. So a polygon with $n$ corners has $n - 3$ diagonals from each corner. @fig:shp-count-diagonals shows all the diagonals of three polygons.

::: figure fig:shp-count-diagonals {fig=s7-shp-count-diagonals width=0.65}
All the diagonals of a quadrilateral, a pentagon and a hexagon.
:::

::: example ex:shp-count-diagonals (Count the diagonals of a hexagon)
A hexagon has 6 corners. From each corner there are $6 - 3 = 3$ diagonals, so we count $6 \times 3 = 18$. But we counted each diagonal two times, once from each end. So a hexagon has $18 \div 2 = 9$ diagonals. In the same way, a pentagon has $5 \times 2 \div 2 = 5$ diagonals, and an octagon has $8 \times 5 \div 2 = 20$.
:::

## Game: Guess my shape

This is a game for two or more players. Copy the six cards of @fig:shp-game onto card, and cut them out.

::: figure fig:shp-game {fig=s7-shp-game width=0.85}
The six cards of the game: a square, a rectangle, a rhombus, a parallelogram, a trapezoid and a kite.
:::

1. One player takes a card in secret.
2. The other players ask questions about sides, angles or diagonals. The answer must be yes or no. "Is it a square?" is not allowed.
3. After each answer, the players turn over the cards that do not fit.
4. When one card is left, the players say its name. Count the questions, then let the next player take a card. The player who finds a card with the fewest questions wins.

Kim takes a card. Ben asks: "Does it have a right angle?" "No." "Does it have two pairs of parallel sides?" "Yes." "Are all its sides equal?" "No." "It is the parallelogram, card S!" Ben needed three questions.

::: check chk:shp-family
1. Is every rhombus a square? Is every square a rhombus?
2. Which families of the tree does a rectangle belong to?
3. How many diagonals does a polygon with 7 sides have?
:::
