---
title: Parts and the whole
---

Mai mixes green paint for a wall. She uses 2 cans of blue paint for every 3 cans of yellow paint. The ratio of blue to yellow is $2 : 3$. But what part of the green paint is blue? @fig:rat-paint shows the mix in two ways.

::: figure fig:rat-paint {fig=s9-rat-paint width=1}
Green paint from blue and yellow in the ratio $2 : 3$. (a) The bars: 2 boxes of blue and 3 boxes of yellow make 5 boxes of green paint. (b) The same 5 boxes in one strip: 2 of the 5 equal parts are blue.
:::

The two bars of panel (a) make 5 equal boxes in all. Put them in one strip, as in panel (b), and the strip is the whole can of green paint. Two of its 5 equal parts are blue. So the blue paint is $\tfrac{2}{5}$ of the green paint, and the yellow paint is $\tfrac{3}{5}$ of it.

## Two kinds of ratio

The ratio $2 : 3$ compares one part of the mix with the other part. The ratio $2 : 5$ compares one part with the whole mix. Both are ratios, and both are useful, but they say different things.

::: definition def:rat-part-ratios (Part-to-part and part-to-whole ratios) {lean="none: names for two uses of a ratio in a story, not statements"}
A whole is made of two or more parts. A **part-to-part ratio** compares one part with another part. A **part-to-whole ratio** compares one part with the whole.
:::

A part-to-part ratio has no whole in it. A part-to-whole ratio always has the whole as its second term. In the paint, $2 : 3$ is part to part, and $2 : 5$ and $3 : 5$ are part to whole.

::: example ex:rat-class-ratios (A group of learners)
A group of 28 learners has 12 girls and 16 boys, as in @fig:rat-class.

- Girls to boys is $12 : 16$. This is a part-to-part ratio.
- Boys to girls is $16 : 12$. This is a part-to-part ratio too, in the other order.
- Girls to the whole group is $12 : 28$. This is a part-to-whole ratio.
- Boys to the whole group is $16 : 28$. This is a part-to-whole ratio too.
:::

::: figure fig:rat-class {fig=s9-rat-class width=0.8}
A group of 28 learners: 12 girls (dark counters) and 16 boys (rings). You can read part-to-part ratios such as $12 : 16$ and part-to-whole ratios such as $12 : 28$ from the picture.
:::

## From a ratio to a fraction

A part-to-whole ratio is the same comparison as a fraction. The girls are 12 of the 28 learners, so they are $\tfrac{12}{28}$ of the group. In S5 you learned to write $\tfrac{12}{28}$ as $\tfrac{3}{7}$: divide the top and the bottom by 4. So the girls are $\tfrac{3}{7}$ of the group.

A part-to-part ratio is not a fraction of the whole. The ratio of girls to boys is $12 : 16$, but the girls are not $\tfrac{12}{16}$ of the group. They are $\tfrac{12}{16}$ of the number of boys, which is a different comparison. To get a fraction of the whole from a part-to-part ratio, first add the terms to find the whole.

::: proposition prop:rat-part-to-whole (From parts to fractions of the whole)
Two parts of a whole are in the ratio $a : b$. Then the first part is $\tfrac{a}{a + b}$ of the whole, and the second part is $\tfrac{b}{a + b}$ of the whole.
:::

::: proof
Draw the first part as $a$ equal boxes and the second part as $b$ boxes of the same size. The two parts together make the whole, so the whole is $a + b$ equal boxes. The first part is $a$ of these $a + b$ equal boxes, and that is the fraction $\tfrac{a}{a + b}$ of the whole. In the same way, the second part is $b$ of the $a + b$ boxes, and that is $\tfrac{b}{a + b}$ of the whole.
:::

The two fractions add up to 1, because $\tfrac{a}{a + b} + \tfrac{b}{a + b} = \tfrac{a + b}{a + b} = 1$. The two parts together are the whole.

::: example ex:rat-fruit-drink (A fruit drink)
A drink has orange juice and mango juice in the ratio $3 : 5$. What fraction of the drink is mango juice? How much mango juice is in 2 litres of the drink?

Step 1. Find the number of boxes in the whole. The parts are 3 boxes and 5 boxes, so the whole is $3 + 5 = 8$ boxes.

Step 2. Write the fraction. Mango juice is 5 of the 8 boxes, so it is $\tfrac{5}{8}$ of the drink.

Step 3. Find the fraction of the amount. 2 litres are 2000 mL, and $\tfrac{1}{8}$ of 2000 mL is 250 mL. So $\tfrac{5}{8}$ of 2000 mL is $5 \times 250 = 1250$ mL.

Step 4. Answer and check. There are 1250 mL of mango juice, which is 1.25 litres. The orange juice is $3 \times 250 = 750$ mL, and $1250 + 750 = 2000$ mL.
:::

## The other way: from the whole to the parts

You can go back from a part-to-whole ratio to a part-to-part ratio. In a box of 20 pens, 15 pens are blue and the others are red. Blue to all is $15 : 20$. The red pens are $20 - 15 = 5$, so blue to red is $15 : 5$, which is the same comparison as $3 : 1$. The second part is the whole take away the first part.

::: example ex:rat-from-whole (Seeds that grow)
Leo plants 40 seeds, and 30 of them grow. Write the ratio of seeds that grow to seeds that do not grow.

Step 1. Find the other part. The whole is 40 seeds and one part is 30, so $40 - 30 = 10$ seeds do not grow.

Step 2. Write the part-to-part ratio in the order of the question: $30 : 10$, which is the same as $3 : 1$.

Step 3. Answer in words. For every 3 seeds that grow, 1 seed does not grow.
:::

::: pitfall pit:rat-part-as-fraction (A part-to-part ratio is not a fraction of the whole)
The paint has blue and yellow in the ratio $2 : 3$. Leo says: "So $\tfrac{2}{3}$ of the paint is blue." This is wrong. Blue is 2 boxes out of 5 boxes, not out of 3, so blue is $\tfrac{2}{5}$ of the paint. Test the claim: if blue were $\tfrac{2}{3}$ of the paint, yellow would be the other $\tfrac{1}{3}$, and there would be twice as much blue as yellow. But the ratio $2 : 3$ says that there is less blue than yellow. Before you write a fraction, ask: what is the whole, and how many boxes does it have?
:::

::: check chk:rat-part-whole
1. A bag has 5 red sweets and 7 green sweets. Write the ratio of red to green, of red to all and of green to all.
2. A mix of nuts has almonds and peanuts in the ratio $1 : 4$. What fraction of the mix is almonds?
3. In a class, $\tfrac{3}{5}$ of the learners walk to school and the others take the bus. Write the ratio of walkers to bus riders.
:::
