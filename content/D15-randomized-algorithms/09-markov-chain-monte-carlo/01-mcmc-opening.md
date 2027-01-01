---
title: Colour a cycle at random
---

Take the cycle $C_5$ with the vertices $1, \dots, 5$ and the three colours $a$, $b$, $c$. A colouring is proper if the two ends of each edge have different colours. We write a colouring as a word, so $ababc$ gives the colour $a$ to the vertex $1$, $b$ to the vertex $2$, and so on. There are $2^5 - 2 = 30$ proper colourings (@exr:mcmc-c5-count). We want one of them at random, with the chance $1/30$ for each.

For $C_5$ we can list the $30$ colourings and pick one. For a graph with a thousand vertices the list is far too long. So we try a local rule:

1. Pick a vertex $v$ at random, with the same chance for each vertex.
2. Give $v$ a random colour that no neighbour of $v$ has, with the same chance for each such colour.

The colour that $v$ has now is allowed, so the step can keep it. Each step gives a proper colouring again. The rule defines a Markov chain on the $30$ proper colourings. Does a long run give each colouring with the chance $1/30$?

::: example ex:mcmc-c5 (A run on the cycle with five vertices)
We run the rule for $20$ steps from $ababc$, with the generator `rand.NewPCG(2026, 90)` of Go in the program `TestNumbersOpening` in `examples/D15/mcmc`. In $17$ of the steps the colouring stays the same. Either the two neighbours of the chosen vertex have different colours, or the draw gives the old colour again. Step $7$ picks the vertex $3$ and gives $abcbc$, step $18$ gives $ababc$ again, and step $19$ gives $acabc$. So the run meets only three colourings.
:::

A longer run does not help much. Read the colouring around the cycle and write $+1$ for a step from $a$ to $b$, from $b$ to $c$ or from $c$ to $a$, and $-1$ for a step in the other direction. The sum of the five steps is $\pm 3$ (it is a multiple of $3$ and odd), and the winding number is this sum divided by $3$. A vertex can change its colour only if its two neighbours have the same colour. Then the step into $v$ and the step out of $v$ have opposite signs, and the change swaps them. So the winding number never changes.

::: example ex:mcmc-c5-classes (Two classes of fifteen)
For $ababc$ the steps are $+1, -1, +1, +1, +1$, and the winding number is $1$. A colouring with the winding number $1$ has four steps $+1$ and one step $-1$. There are $5$ places for the step $-1$ and $3$ colours for the vertex $1$, so $15$ colourings have the winding number $1$, and $15$ have $-1$. The program finds that the chain has exactly two closed classes, these two sets of $15$ (@fig:mcmc-c5). A run that starts at $ababc$ never meets $acbac$.
:::

With $4$ or more colours the problem goes away. On $C_5$ with $5$ colours there are $4^5 - 4 = 1020$ proper colourings, and the chain reaches each of them from each other. @sec:mcmc-rules proves this for all graphs with enough colours. Then the chain converges to the uniform law, by the convergence theorem of P1 (@thm:markov-convergence). The real question is how fast. The program finds that after $13$ steps the law of the state is within $1/4$ of the uniform law in total variation, from every start. @sec:mcmc-colourings proves a bound of $45$ steps, and the method of the proof works for large graphs too.

This chapter builds chains of this kind for many laws (@sec:mcmc-rules), bounds their mixing times from above (@sec:mcmc-path-coupling, @sec:mcmc-colourings, @sec:mcmc-hardcore) and from below (@sec:mcmc-bottleneck), and gives exact samples (@sec:mcmc-cftp).

::: check chk:mcmc-opening

1. What is the winding number of $abcbc$? Can the rule move from $abcbc$ to $acbcb$?
:::
