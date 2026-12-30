---
title: Two sorts of Paramecium
---

Gause grew two species of ciliates, *Paramecium caudatum* and *Paramecium aurelia*, in tubes of $5 \text{ cm}^3$ with a medium of salts and bacteria as food. He changed the medium every day, and he counted the cells in a sample of $0.5 \text{ cm}^3$ [@gause1934, pages 97 to 99]. The cells of *P. aurelia* are smaller, so he counted volume and not cells: one cell of *P. aurelia* has on average 0.39 of the volume of one cell of *P. caudatum* [@gause1934, page 100]. Can two species that eat the same food live together in one tube?

## What the tubes showed

By itself each species grew along an S-shaped curve to a steady level. In the number of cells, Gause writes that the level of *P. aurelia* "is considerably higher than that of *P. caudatum*". In volume, *P. aurelia* "only slightly surpasses *P. caudatum*" [@gause1934, page 101]. He gives no single number for these levels on that page. In a mixed culture the two species first grew together. By the eighth day the total volume of the two was about 210 in Gause's units, the largest total that the food could carry [@gause1934, page 102]. After that, *P. caudatum* declined, and *P. aurelia* took its place. Gause reports that "the process of competition under our conditions has always resulted in one species being entirely displaced by another" [@gause1934, page 103].

The two species ate the same bacteria in the same tube. A model must explain why one species wins, and it must also say when two species can live together, since many species do.

## A model with two numbers of competition

Let $x$ and $y$ be the sizes of the two species. In the logistic equation @eq:popu-logistic of Chapter 1 the growth per head of one species falls in a straight line with its own size. Let it fall also with the size of the other species:
$$ x' = r_1 x \Big( 1 - \frac{x + \alpha_{12} y}{K_1} \Big) , \qquad y' = r_2 y \Big( 1 - \frac{y + \alpha_{21} x}{K_2} \Big) . $$ {#eq:lvco-raw}
Here $r_1, r_2 > 0$ are the growth rates of small populations, and $K_1, K_2 > 0$ are the carrying capacities of each species by itself. The numbers $\alpha_{12}, \alpha_{21} > 0$ convert one individual of the other species into the number of individuals of the own species that have the same effect. This is the Lotka-Volterra competition model.

Measure each species in units of its own carrying capacity, and the time in units of $1/r_1$. Put $u = x/K_1$, $v = y/K_2$ and $s = r_1 t$. Then @eq:lvco-raw becomes
$$ \frac{du}{ds} = u (1 - u - a v) , \qquad \frac{dv}{ds} = \rho v (1 - v - b u) , $$ {#eq:lvco-scaling}
with the numbers
$$ a = \alpha_{12} \frac{K_2}{K_1} , \qquad b = \alpha_{21} \frac{K_1}{K_2} , \qquad \rho = \frac{r_2}{r_1} . $$
The six numbers of @eq:lvco-raw reduce to three. The number $a$ is the effect of the second species at its own capacity on the first species, as a fraction of the capacity of the first. For example, $\alpha_{12} = 0.5$, $K_1 = 100$ and $K_2 = 300$ give $a = 1.5$: a full population of the second species uses more food than the first species needs at its own capacity.

## What the two numbers decide

@sec:lvco-two-competitors proves that $a$ and $b$ decide the outcome for every start with $x, y > 0$, and that $\rho$ plays no part. There are four cases.

| Case | Outcome |
| --- | --- |
| $a < 1 < b$ | the first species wins, and $(x, y) \to (1, 0)$ |
| $b < 1 < a$ | the second species wins, and $(x, y) \to (0, 1)$ |
| $a < 1$ and $b < 1$ | both live on, at the inner equilibrium |
| $a > 1$ and $b > 1$ | the start decides which species wins |

In the third case each species harms itself more than it harms the other. In the fourth case each species harms the other more than itself, and a curve through the inner equilibrium divides the starts into two parts. So the model allows that one species always wins, that both live on, and that the first species to arrive wins. In Gause's tubes *P. aurelia* won. With $x$ for *P. caudatum*, this fits the second row, and it also fits the fourth row with a start that favours *P. aurelia*. The pages above do not give the numbers $a$ and $b$.

The same question for many species leads to the rest of the chapter. @sec:lvco-planar-monotone shows why the plane is so simple for competitors. @sec:lvco-exclusion counts the kinds of food. @sec:lvco-averages and @sec:lvco-lyapunov treat $n$ species with linear interactions. @sec:lvco-rosenzweig-macarthur turns to a predator and its prey, and @sec:lvco-may-leonard to three competitors in a circle, where the plane no longer helps.

## What the models leave out

The models of this chapter keep only the sizes of the species. They leave out:

- space, so that every individual meets every other one at the same rate (Chapter 9 adds space);
- age and stage, which Chapter 3 adds;
- chance, which matters when a species is rare, as Chapter 1 showed for a single species;
- delays in the response of growth to food, which Chapter 1 treated for a single species;
- change in the species themselves, by evolution, and change of the conditions, by the season.

::: check chk:lvco-opening
1. Take @eq:lvco-raw with $r_1 = 2$, $r_2 = 1$, $K_1 = 200$, $K_2 = 100$, $\alpha_{12} = 1$ and $\alpha_{21} = 3$. Compute $a$, $b$ and $\rho$, and read off the case from the table.
2. Check by the chain rule that $u = x/K_1$, $v = y/K_2$ and $s = r_1 t$ turn @eq:lvco-raw into @eq:lvco-scaling.
3. In the scaled model, what are the sizes of the two species at the four equilibria $(0, 0)$, $(1, 0)$, $(0, 1)$ and the inner one, in the units of @eq:lvco-raw?
:::
