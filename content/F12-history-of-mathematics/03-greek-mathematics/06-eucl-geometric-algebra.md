---
title: Geometric algebra, a contested word
---

Chapter 1 restated Elements II.5 in three parts and told the debate on "geometric algebra" as Høyrup tells it (@sec:srcm-restatement). This section reads the texts on which the debate turns. They are the application of areas, its link to II.5, and Heath's own words about Book II.

## The application of areas

Proposition I.44 constructs, on a given straight line and with a given angle, a parallelogram equal in area to a given triangle. In his note on it, Heath gives a passage of Proclus that reports Eudemus [@heath1908, vol. I, p. 343]. According to Eudemus, these things "are ancient and are discoveries of the Muse of the Pythagoreans, I mean the application of areas". The passage goes on to name the two variants, the exceeding and the falling short. It says that later geometers took these three names for the three [[conic-section|conic sections]], the parabola, the hyperbola and the ellipse (p. 343). The source is late. Proclus lived from 410 to 485 CE, and Eudemus was a pupil of Aristotle, more than seven centuries earlier [@heath1908, vol. I, p. 29].

**Application of areas** is the construction, on a given line, of a rectangle or parallelogram equal to a given area. The figure may also exceed the line, or fall short of it, by a figure of a given shape. Heath places the method within "what has been fitly called the geometrical algebra of the Greeks". He says that the application of a rectangle equal to a given area to a given line "is the geometrical equivalent of algebraical division of the product of two quantities by a third" [@heath1908, vol. I, p. 347].

## Falling short by a square

Elements VI.28 applies to a given line a parallelogram that falls short by a figure similar to a given one. It adds a condition: the given area must not be greater than the figure of that shape on the half of the line [@heath1908, vol. II, p. 260]. Heath singles out the case in which the defect is a square. It "corresponds to the equation" $ax - x^2 = b^2$, and it can be solved without Book VI by II.5 (p. 265).

In this case the problem reads as follows. Given a line $AB$ of length $a$ and a square of side $c$, find a point $D$ on $AB$ such that the rectangle with sides $AD$ and $DB$ equals the square. The rectangle then falls short of the whole line by the square on $DB$.

::: example ex:eucl-ii5 (Falling short by a square, with II.5)
Let $AB = 4$ and $c^2 = 3$. Let $C$ be the midpoint of $AB$, so $CB = 2$. For a point $D$ between $C$ and $B$, II.5 says that the rectangle $AD \cdot DB$ together with the square on $CD$ equals the square on $CB$. So we need a point with $CD^2 = CB^2 - c^2 = 4 - 3 = 1$. By I.47, $CD$ is the other leg of a right triangle with hypotenuse $CB$ and one leg $c$. So $CD = 1$, $AD = 3$ and $DB = 1$, and indeed $3 \cdot 1 = 3$.

In modern words, put $x = AD$. The problem is $x(a - x) = c^2$, and II.5 is the identity
$$ x(a - x) + \left( x - \frac a2 \right)^2 = \left( \frac a2 \right)^2. $$ {#eq:eucl-ii5}
So $x = a/2 \pm \sqrt{(a/2)^2 - c^2}$. With $a = 4$ and $c^2 = 3$ the roots are 3 and 1. The second root puts $D$ between $A$ and $C$, and gives the same rectangle with its sides exchanged.
:::

@fig:eucl-ii5 draws the figure of II.5 for these lengths. The construction needs a right triangle with hypotenuse $a/2$ and leg $c$, so it needs $c \le a/2$. This is the condition of VI.28 for the case of a square. In the modern formula it is the condition that the number under the root is not negative. The figure gives one point $D$ on one side of $C$, and the formula gives two roots. When $c > a/2$ the formula gives two complex roots, and the text gives no construction at all.

::: figure fig:eucl-ii5 {fig=f12-eucl-ii5 width=0.7}
The figure of II.5 with $AB = 4$ and $AD = 3$. $C$ is the midpoint of $AB$, and $CEFB$ is the square on $CB$ with its diagonal $BE$. The rectangle $AKHD$ (dashed outline) has the sides $AD$ and $DH = DB$. It equals the tinted gnomon, and the gnomon together with the small square on $LH = CD$ makes the square on $CB$. After Heath [@heath1908, vol. I, p. 382].
:::

The steps are those of [[completing-the-square|completing the square]], and they are the steps of the scribe in @prop:meso-cut-and-paste. Whether this likeness comes from an inheritance or from a common problem is part of the debate.

## What Heath said

The word "geometric algebra" did not start with Heath. Høyrup traces it to Zeuthen in 1886, who used it because the Greek methods fulfilled functions analogous to those of algebra, not because they translated algebra [@hoyrup2017aims, pp. 132-133]. Heath took over the concept with the same care (p. 134). In his notes on Book II, after a list of the algebraic forms of II.1 to II.10, he writes [@heath1908, vol. I, pp. 372-373]:

> It is important however to bear in mind that the whole procedure of Book II. is geometrical; rectangles and squares are shown in the figures, and the equality of certain combinations to other combinations is proved by those figures.

Earlier in the same note, Heath says that Book II gives geometrical proofs of algebraic formulas. Høyrup argues that Unguru read this sentence as a claim about Euclid's intention. In Høyrup's reading Heath claims only that the propositions can serve in this way [@hoyrup2017aims, p. 151].

## What each side explains

The reading as algebra explains some facts about the texts. Van der Waerden wrote that he could find no interesting geometric problem that leads to propositions like II.1 to II.4 (p. 153). Freudenthal called II.5 and VI.28 badly motivated as geometry, and saw them as algebraic tools inside Greek geometry (p. 154). He also pointed out that VI.28 is stated as a problem to solve, a quadratic problem for a magnitude and not for a number (p. 155).

The reading as geometry explains other facts. The texts speak of lines, rectangles and squares and prove their claims by figures, as Heath himself says. They do not write an equation. A problem like VI.28 comes with a condition of possibility and gives a figure, not a list of roots. Unguru held that to read such texts as algebra is "historically inadmissible" (p. 153).

What could decide between the readings? A Greek text in which a geometer states one of these problems with numbers and solves it by the steps of II.5 would support the reading as algebra. A path of transmission from the Old Babylonian procedures of Chapter 2 to Greek geometers would bear on the question of inheritance. The texts in this section show only that the propositions can do the work of the formulas. They do not show that their authors thought of them in that way. This book uses the term "application of areas" for the Greek method, and it uses "geometric algebra" only as the name of a modern reading.

::: check chk:eucl-geometric-algebra

1. Solve $x(6 - x) = 5$ by the steps of @ex:eucl-ii5, and give both roots.
2. With $a = 4$, what is the largest value of $c$ for which the construction works? What is $D$ then?
3. In Heath's note on p. 347, which operation of algebra corresponds to the application of areas?
:::
