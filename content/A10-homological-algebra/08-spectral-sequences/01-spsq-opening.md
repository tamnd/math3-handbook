---
title: Three layers instead of two
---

## A complex in layers

Let $K$ be a field. Let $C$ be the complex of vector spaces with $C^0$ and $C^1$ of dimension $4$, the bases
$$ x_0, \ x_0', \ x_1, \ x_2 \in C^0 , \qquad y_0, \ y_1, \ y_1', \ y_2 \in C^1 , $$
and the differential
$$ dx_0 = y_1 + y_2 , \qquad dx_0' = y_1' , \qquad dx_1 = y_1 , \qquad dx_2 = 0 . $$ {#eq:spsq-opening}
The index of a basis element is its *layer*. Let $F^pC$ be spanned by the elements of the layers $p, p + 1, \dots$ The differential stays in a layer or falls to a later one, so we have a chain of subcomplexes
$$ C = F^0C \supseteq F^1C \supseteq F^2C \supseteq F^3C = 0 . $$
The layer $p$ is the quotient $F^pC/F^{p+1}C$. In it only the part of $d$ remains that stays in the layer. So layer $0$ has the zero differential, layer $1$ has $x_1 \mapsto y_1$, and layer $2$ has the zero differential again.

With one subcomplex we would take the long exact sequence. Here there are two, and there are two ways to go on. We can apply the long exact sequence twice, first to $F^2C \subseteq F^1C$ and then to $F^1C \subseteq C$. This works, but with many layers one connecting morphism after the other has a source that we know only from the step before. The second way treats all layers at the same time.

## The count goes down in rounds

*Round 1.* Take the cohomology of each layer. The pair $x_1, y_1$ goes away. The dimension of what is left falls from $8$ to $6$. The classes are those of $x_0, x_0', y_0$ in layer $0$, of $y_1'$ in layer $1$, and of $x_2, y_2$ in layer $2$.

*Round 2.* These classes still have differentials, which fall by one layer. We have $dx_0' = y_1'$. For $x_0$ we have $dx_0 = y_1 + y_2$, and in the cohomology of layer $1$ this is the class of $y_1$, which is $0$. So one pair goes away, $x_0'$ with $y_1'$, and $4$ classes are left.

*Round 3.* The class of $x_0$ is not finished. Its differential was $0$ in layer $1$ because $y_1 = dx_1$. So we correct $x_0$ by an element of layer $1$:
$$ d(x_0 - x_1) = y_2 . $$ {#eq:spsq-corrected}
In layer $0$ the element $x_0 - x_1$ has the same class as $x_0$, and its differential falls by two layers. The pair $x_0, y_2$ goes away. Two classes are left, those of $y_0$ and $x_2$.

There are no more layers to fall, so the process stops. The count is
$$ 8 \to 6 \to 4 \to 2 . $$ {#eq:spsq-count}

::: example ex:spsq-opening (The cohomology of the whole)
The differential @eq:spsq-opening has rank $3$. So $\dim H^0(C) = 4 - 3 = 1$, with the basis $x_2$. Also $\dim H^1(C) = 4 - 3 = 1$, with the class of $y_0$ as a basis. The classes that survive the three rounds are a basis of the cohomology.
:::

The count in @eq:spsq-count uses very little. We did not need the differential of $C$ in full. In each round we needed one map between groups that the round before had left, and this map is a connecting morphism, or the shadow of one.

## What has to be explained

A table is a good place for the classes. A class of layer $p$ in degree $n$ gets the place $(p, q)$ with $q = n - p$. So $p + q$ is the degree of the class. In round $r + 1$ the differential raises $p$ by $r$ and the degree by $1$, so it changes $q$ by $1 - r$. Four questions remain.

1. What is the structure of the list of rounds? @sec:spsq-pages defines it.
2. Where do the differentials of the later rounds come from? In @eq:spsq-corrected we changed a representative, and one has to show that the result does not depend on the choice. @sec:spsq-couples does this once for all cases.
3. What do the surviving classes say about the cohomology? @sec:spsq-convergence.
4. What can one conclude if the differentials are not known? Often a lot, because many places of the table are empty. @sec:spsq-five-term and @sec:spsq-extension.

::: check chk:spsq-opening
1. Change @eq:spsq-opening to $dx_0 = y_1$, and leave the rest. Which counts take the place of @eq:spsq-count, and what is the cohomology?
2. A complex has one subcomplex, so it has two layers. How many rounds can remove classes? Which of them is the connecting morphism?
3. In which places $(p, q)$ are the six classes after round 1?
:::
