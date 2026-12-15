---
title: Equally likely outcomes
---

Leo rolls a die. It can show 1, 2, 3, 4, 5 or 6, and nothing else. Before the roll, nobody knows which number will come. Leo cannot even say which number is more likely, because the six faces of the die are the same in every way except for their dots. Each face has the same chance to land on top.

## Outcomes

An experiment of chance is an action whose result we cannot predict, such as a roll of a die, a toss of a coin or a draw from a bag. Each possible result is an outcome. To describe an experiment, we first list all its outcomes.

- A toss of a coin has two outcomes: heads (H) and tails (T).
- A roll of a die has six outcomes: 1, 2, 3, 4, 5 and 6.
- A draw from Mai's bag has six outcomes, one for each counter. If we number the counters, the outcomes are red 1, red 2, red 3, blue 1, blue 2 and green.

The list must contain every possible result, and each result must appear once. A list "1, 2, 3, 4, 5" for a die is too short. A list "even, 6, odd" counts the 6 twice, because 6 is even.

::: definition def:prb-equally-likely (Equally likely outcomes) {lean="none: the school word for outcomes of an experiment of chance that all have the same chance, decided by symmetry and not by a formula"}
The outcomes of an experiment are **equally likely outcomes** when no outcome has a better chance to happen than any other.
:::

We decide that outcomes are equally likely from the way the experiment is made. A die is a cube, and a turn of the cube takes any face to any other face, so no face is special. A coin has two sides of the same shape and mass. The counters of a bag have the same size and feel, and we shake the bag before we draw. These reasons are not proofs. They are a model of the real die, coin or bag. Chapter 8 tests the model with experiments.

::: example ex:prb-cards (A card from 1 to 10)
Ten cards carry the numbers 1 to 10. They have the same size, and they lie face down after a good shuffle. Mai takes one card. The outcomes are the ten numbers 1, 2, 3, ..., 10. No card has a better chance than another, so the ten outcomes are equally likely.
:::

::: example ex:prb-pin (A non-example: a drawing pin)
Leo drops a drawing pin on a table. It lands point up or point down, on its side. These two outcomes are not equally likely, because the pin is not the same on both sides: its round head is heavy, and its point is thin. Nobody can tell the chance of "point up" from the shape of the pin. Chapter 8 finds it with an experiment.
:::

## Spinners with parts of different sizes

A spinner is a circle with an arrow that turns about the centre. When the arrow stops, it points into one part of the circle. Parts of the same size have the same chance. A larger part has a larger chance. @fig:prb-spinners shows a spinner whose red part is half of the circle, and whose blue and green parts are a quarter each.

::: figure fig:prb-spinners {fig=s13-prb-spinners width=0.9}
(a) A spinner with three parts. Red (R) is half of the circle, and blue (B) and green (G) are a quarter each. The three colours are not equally likely. (b) The same spinner, with the red half cut into two quarters. Now the circle has four equal parts, and the four parts are equally likely outcomes.
:::

The three colours of the spinner in (a) are not equally likely: red is twice as likely as blue. But we can cut the red half into two quarters, as in (b). Then the four quarters are four equally likely outcomes, and red takes two of them. This trick works for every spinner whose parts are simple fractions of the circle.

::: example ex:prb-spinner-cut (Cutting a spinner into equal parts)
A spinner has three parts: yellow is $\tfrac{1}{2}$ of the circle, white is $\tfrac{1}{3}$ and black is $\tfrac{1}{6}$. Find equally likely outcomes for this spinner.

Step 1. Write the three fractions with a common denominator: $\tfrac{1}{2} = \tfrac{3}{6}$, $\tfrac{1}{3} = \tfrac{2}{6}$ and $\tfrac{1}{6} = \tfrac{1}{6}$.

Step 2. Cut the circle into 6 equal parts, of $60^\circ$ each.

Step 3. Yellow takes 3 of the parts, white takes 2 and black takes 1. Check: $3 + 2 + 1 = 6$.

The 6 parts are equally likely outcomes. Yellow happens in 3 of them, white in 2 and black in 1.
:::

The same idea works for the bag of the opening. The three colours are not equally likely, but the six counters are. So we list the counters, not the colours.

::: pitfall pit:prb-colours (Colours in place of counters)
Leo says: "The bag has red, blue and green counters. That makes three outcomes, so each colour has the chance $\tfrac{1}{3}$." But the bag holds 3 red counters and 1 green counter, so red is more likely than green. The colours are not equally likely outcomes. Before you count, ask: "Has each outcome of my list the same chance?". If not, cut the list into smaller outcomes that do, such as single counters or equal parts of a spinner.
:::

::: check chk:prb-outcomes
1. List the outcomes when you take one letter of the word MATHS, after the five letters are written on equal cards.
2. Are the outcomes "a sum of 2" and "a sum of 7" of two dice equally likely? Use the 36 ways of S8.
3. A spinner is $\tfrac{3}{4}$ white and $\tfrac{1}{4}$ black. Into how many equal parts should you cut it, and how many of them are white?
4. Leo lists the outcomes of a die as "small (1, 2, 3)", "large (4, 5, 6)" and "six". What is wrong with his list?
:::
