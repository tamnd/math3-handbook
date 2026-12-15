---
title: Turn symmetry
---

Ben makes a paper pinwheel. He pins it to a stick through its centre and blows on it. The pinwheel turns. "When it stops, it looks the same as before," he says. "But is it the same?" In this section you meet the symmetry of turns.

## A shape that turns onto itself

Look at @fig:symm-pinwheel. Ben puts a dot on one blade. After a quarter turn about the pin, the dot is on a new blade. But the pinwheel as a whole lies in the same place as before. Without the dot, you cannot tell that it moved.

::: figure fig:symm-pinwheel {fig=s7-symm-pinwheel width=0.85}
(a) A pinwheel with one blade marked. (b) After a quarter turn, the marked blade is at the top. The pinwheel looks the same.
:::

A shape has **turn symmetry** when a turn about a point, less than a [[full-turn]], puts the shape exactly on itself. The point is the centre of the turn. The pinwheel has turn symmetry, with a quarter turn. Try to fold it: no fold matches its halves. So a shape can have turn symmetry and no line of symmetry.

## The tracing paper test

Put a sheet of tracing paper on the shape and trace it. Push a pencil point through the tracing paper at the centre, to hold it like a pin. Turn the tracing paper slowly. Each time the tracing fits on the shape again, stop and note the turn. @fig:symm-turn-test shows this test for a parallelogram.

::: figure fig:symm-turn-test {fig=s7-symm-turn-test width=0.95}
The tracing paper test. (a) The tracing lies on the parallelogram. (b) After a quarter turn it does not fit. (c) After a half turn it fits again.
:::

The parallelogram fits itself after a half turn, so it has turn symmetry. It fits again after a second half turn. That makes a full turn, and the tracing is back where it started. In one full turn, the parallelogram fits itself 2 times.

## The order of turn symmetry

In one full turn, count how many times a shape fits itself. Count the end of the full turn as one of the times. We call this number the order of the turn symmetry. The turns that fit are $180^\circ$ and $360^\circ$ for the parallelogram, so its order is 2. A shape with order 1 fits itself only at the end of a full turn. It has no turn symmetry.

Look at @fig:symm-turn-orders. Write down the smallest turn that fits for each shape, and its order.

::: figure fig:symm-turn-orders {fig=s7-symm-turn-orders width=1.0}
Four shapes, with the order of their turn symmetry and their smallest turn. The shaded arm of the spinner shows where one arm goes.
:::

| shape | smallest turn | order | smallest turn $\times$ order |
|---|---|---|---|
| letter S | $180^\circ$ | 2 | $360^\circ$ |
| spinner | $120^\circ$ | 3 | $360^\circ$ |
| square | $90^\circ$ | 4 | $360^\circ$ |
| regular hexagon | $60^\circ$ | 6 | $360^\circ$ |

The last column is always $360^\circ$, one full turn. This is not by chance.

::: proposition prop:symm-order (Smallest turn and order)
For a shape with turn symmetry, the smallest turn that fits, times the order, is $360^\circ$. So the smallest turn is $360^\circ$ divided by the order.
:::

::: proof (Why it works)
Call the smallest turn that fits $s$. If a turn fits, two of it one after the other fit too. So the turns $s$, $2 \times s$, $3 \times s$ and so on all fit. Is there a turn $t$ that fits and is not in this list? Then $t$ is between two of them, for example between $2 \times s$ and $3 \times s$. Turn by $t$, and then turn back by $2 \times s$. Both moves put the shape on itself, so the result fits too. But the result is a turn by $t - 2 \times s$, which is less than $s$. This cannot be, because $s$ is the smallest turn that fits. So the turns that fit are exactly $s$, $2 \times s$, $3 \times s$, and so on. The full turn of $360^\circ$ fits, so it is one of them. If it is $n \times s$, then the shape fits $n$ times in one full turn, and the order is $n$.
:::

::: example ex:symm-star (The order of a star)
A star has 5 points that are all the same. What is its smallest turn? Its order is 5, because each of the 5 points can go to the top. By @prop:symm-order, the smallest turn is $360^\circ \div 5 = 72^\circ$. Check with tracing paper.
:::

::: pitfall pit:symm-two-kinds (Two kinds of symmetry)
Kim says, "The isosceles triangle is symmetric, so it has turn symmetry too." Trace it and turn the tracing. It does not fit until the full turn, so its order is 1. Line symmetry and turn symmetry are two different things. The pinwheel has turn symmetry and no line of symmetry. The isosceles triangle has a line of symmetry and no turn symmetry. A square has both.
:::

::: check chk:symm-turn
1. What is the order of the turn symmetry of a rectangle that is not a square? What is its smallest turn?
2. A shape has order 8. What is its smallest turn?
3. Which capital letters among H, N, S, T and Z fit themselves after a half turn?
:::
