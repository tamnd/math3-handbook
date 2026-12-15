---
title: Tree diagrams
---

A table has two sides, so it suits two stages. For three stages, or for a second stage that depends on the first, a tree is better. Mai takes two counters from a bag with two red counters and one blue counter. Does it matter whether she puts the first counter back?

## Branches and paths

::: definition def:tre-tree (Tree diagram) {lean="none: the school name for the drawing of a staged experiment as a rooted tree whose root-to-leaf paths are the outcomes"}
A **tree diagram** of an experiment in stages starts at one point. From it, one branch goes to each result of the first stage. From the end of each of these branches, one branch goes to each result of the second stage that can follow it, and so on. A path from the start to the end of a last branch is one outcome of the experiment.
:::

In @fig:tre-opening, the tree of a coin and a spinner has 2 first branches and 3 branches after each of them, so 6 paths. The tree of two coins in the front matter has 4 paths. When a second stage depends on the result of the first, the branches after each first result can differ.

::: definition def:tre-replacement (With and without replacement) {lean="none: the school names for drawing twice from a finite set with or without returning the first item"}
We take two objects from a bag, one after the other. We take them **with replacement** when we put the first object back before we take the second, and **without replacement** when we keep the first object out.
:::

@fig:tre-bag shows the two trees for Mai's bag, with the counters $\text{R}_1$, $\text{R}_2$ and B.

::: figure fig:tre-bag {fig=s13-tre-bag width=0.95}
Two counters from a bag with $\text{R}_1$, $\text{R}_2$ and B. (a) With replacement, each first branch has three second branches: 9 paths. (b) Without replacement, each first branch has two second branches: 6 paths. The dots mark the paths with two red counters.
:::

::: example ex:tre-bag (Two red counters)
With replacement, the 9 paths are equally likely, and 4 of them have two red counters, so $P(\text{two red}) = \tfrac{4}{9}$. Without replacement, the 6 paths are equally likely, and 2 of them have two red counters, so $P(\text{two red}) = \tfrac{2}{6} = \tfrac{1}{3}$. Keeping the first red counter out makes a second red less likely.
:::

A table can also show the draws without replacement, but three of its nine cells, such as $\text{R}_1 \text{R}_1$, must be crossed out. The tree leaves these branches out.

::: example ex:tre-green (Is the green counter taken?)
A bag has a red, a blue and a green counter. Leo takes two counters without replacement. Find the probability that one of them is green.

Step 1. Draw the tree. The first stage has the branches R, B and G. After each of them, two branches go to the two counters that are left.

Step 2. List the 6 paths: RB, RG, BR, BG, GR and GB. They are equally likely.

Step 3. The green counter is in RG, BG, GR and GB, so in 4 paths.

Step 4. The probability is $\tfrac{4}{6} = \tfrac{2}{3}$. Check: only the counter that stays in the bag is not taken, and it is green with the probability $\tfrac{1}{3}$.
:::

::: example ex:tre-not-tree (A non-example: branches that are not stages)
For two coins, Leo draws one point with three branches: "0 heads", "1 head" and "2 heads". This is not a tree diagram of the two stages, because its branches are not the results of the first coin and then the second coin. Its three ends are also not equally likely. The tree of the two stages has 4 paths, and 2 of them give 1 head.
:::

::: pitfall pit:tre-gone (The counter is gone)
Without replacement, Leo draws the same three branches R, B and G after each first branch. Then his tree has 9 paths, and it allows the path GG, two green counters from a bag with one green counter. After a counter is taken out, the branches of the second stage go only to the counters that are left.
:::

::: check chk:tre-tree
1. Draw a tree for a family with two children, a girl G or a boy B. Find the probability of one girl and one boy.
2. A bag has the letters A, B, C and D. Two letters are taken without replacement. How many paths does the tree have?
3. In 2, find the probability that A is taken.
4. A bag has 1 red and 3 white counters. Find the probability of two white counters, with replacement and without replacement.
:::
