---
title: Drawing to scale
---

A scale drawing can be smaller than the object, as a map, or larger, as the drawing of an insect in a book. In both cases every length is multiplied by the same number. That number has a name.

## The scale factor

::: definition def:scl-factor (Scale factor) {lean="none: school name for the factor of a similarity; the propositions state the facts about lengths"}
The **scale factor** from a shape to a copy is the number $k$ that multiplies every length of the shape to give the length in the copy. The copy is an enlargement when $k$ is larger than 1, and a reduction when $k$ is less than 1.
:::

A scale $1 : n$ goes from the real object to the drawing with the scale factor $\tfrac{1}{n}$. Mai's plan at $1 : 50$ is a reduction with the scale factor $\tfrac{1}{50} = 0.02$. A drawing of an ant at $5 : 1$ is an enlargement with the scale factor 5. @fig:scl-factor shows a shape on a grid with an enlargement and a reduction.

::: figure fig:scl-factor {fig=s9-scl-factor width=1}
An L shape (middle), its enlargement with the scale factor 2 (left), and its reduction with the scale factor $\tfrac{1}{2}$ (right). Every length of the copy is the length of the shape times the scale factor. The angles stay the same, so the copies have the same shape.
:::

The copies have the same shape as the first shape. The corners stay square, and every length changes by the same factor. A copy where one length is doubled and another is not would look stretched, and it would not be a scale drawing.

::: proposition prop:scl-factor-back (Going back)
A copy is made from a shape with the scale factor $k$, and $k$ is larger than 0. Then the shape is a copy of the copy, with the scale factor $\tfrac{1}{k}$.
:::

::: proof
Each length $\ell$ of the shape has the length $k \times \ell$ in the copy. So each length of the shape is a length of the copy times $\tfrac{1}{k}$: $\tfrac{1}{k} \times (k \times \ell) = \ell$.
:::

## Making a drawing

To draw an object to scale, measure the real lengths, choose a scale, find each length on the drawing, and draw it. @fig:scl-plan shows a plan of a classroom.

::: figure fig:scl-plan {fig=s9-scl-plan width=1}
A plan of a classroom 9 m by 6 m, with a door 1 m wide and a board 3 m long, at the scale $1 : 100$. Each real length in metres becomes the same number of centimetres: 9 cm by 6 cm, a door of 1 cm and a board of 3 cm.
:::

::: example ex:scl-classroom (A plan of a classroom)
A classroom is 9 m long and 6 m wide. Draw a plan at $1 : 100$.

1 cm on the plan is 100 cm, which is 1 m. So the room is 9 cm by 6 cm on the plan. The door of 1 m is 1 cm, and the board of 3 m is 3 cm. With the scale $1 : 100$, a length in metres becomes the same number in centimetres.
:::

## Choosing a scale

A good scale makes the drawing as large as the paper allows, and makes the sums easy. The scales $1 : 10$, $1 : 20$, $1 : 50$, $1 : 100$ and $1 : 200$ are common, because it is easy to multiply and divide by these numbers.

::: example ex:scl-fit (A garden on a page)
A garden is 12 m long and 8 m wide. Leo has a page with a space 20 cm by 15 cm for the plan. Which of the scales $1 : 50$, $1 : 100$ and $1 : 200$ fit, and which is best?

At $1 : 50$, the garden is $1200 \div 50 = 24$ cm by $800 \div 50 = 16$ cm. That is too long for 20 cm. At $1 : 100$, it is 12 cm by 8 cm. That fits. At $1 : 200$, it is 6 cm by 4 cm. That fits too, but it is small. The scale $1 : 100$ is best. @fig:scl-fit shows the three sizes.
:::

::: figure fig:scl-fit {fig=s9-scl-fit width=1}
A garden 12 m by 8 m at three scales, in a space of 20 cm by 15 cm. At $1 : 50$ it is 24 cm by 16 cm and does not fit. At $1 : 100$ it is 12 cm by 8 cm. At $1 : 200$ it is 6 cm by 4 cm.
:::

::: example ex:scl-model (A model car)
A model car is made at the scale $1 : 43$. The model is 10 cm long. How long is the real car? The real car is 1.72 m wide. How wide is the model?

The real car is $43 \times 10 = 430$ cm, which is 4.3 m. The model is $172 \div 43 = 4$ cm wide.
:::

::: pitfall pit:scl-add-not-multiply (Multiply, do not add)
Leo enlarges a rectangle of 2 cm by 5 cm. He adds 3 cm to each side and gets 5 cm by 8 cm. But the new rectangle has a different shape: $2 : 5$ is not $5 : 8$. An enlargement multiplies every length by the same number. With the scale factor 2.5, the copy is 5 cm by 12.5 cm.
:::

::: check chk:scl-draw
1. A field is 80 m by 50 m. Find its size on a plan at $1 : 1000$.
2. A rectangle 4 cm by 6 cm is enlarged with the scale factor 1.5. Find the new lengths. What scale factor takes the copy back to the first rectangle?
3. A bridge 240 m long must fit in 15 cm on a drawing. Which of the scales $1 : 1000$, $1 : 2000$ and $1 : 5000$ fit? Which is best?
:::
