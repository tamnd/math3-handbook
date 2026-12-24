---
title: A town with rules
---

## The odd rule

Let $1, \dots, 6$ be the people of the town. Under the odd rule a list of six clubs is easy to find: each person is a club with one member. All sizes are 1, and two clubs have no common member. The clubs on the left of @fig:ldim-opening are larger. They are the six sets with five members. Two of them have four common members, so the rule holds again.

Can there be seven clubs? A search by hand is long, since there are 32 sets of odd size. We need a reason that covers all of them at once.

Write a club $S$ as a row of six numbers. The entry at place $i$ is 1 if $i$ is a member of $S$, and 0 if not. For two clubs $S$ and $T$, multiply the rows entry by entry and add. A product is 1 exactly when the person is in both clubs. So the sum is $\lvert S \cap T \rvert$. For $S = T$ it is $\lvert S \rvert$.

Now count only even and odd, so $1 + 1 = 0$. Then the odd rule says: the product of a row with itself is 1, and the product of two different rows is 0. These are the rules for a list of perpendicular unit vectors. In a real space with six coordinates there are at most six such vectors. The next section shows that the same is true when we count modulo 2, and it gives the bound $n$ for $n$ people.

## The even rule

Under the even rule, each row has the product 0 with itself. No nonzero real vector does this, but over $\mathbb{F}_2$ it is common. Put the six people into three couples, and let each couple join a club together or not at all. There are $2^3 = 8$ such clubs, and the empty club is one of them. The right part of @fig:ldim-opening shows them. All sizes and all intersections are even.

::: example ex:ldim-six (Six people)
For six people the odd rule allows at most 6 clubs, and the even rule at most 8. We prove both bounds in @sec:ldim-oddtown. The clubs in couples show that 8 is possible. Is there room for one more club beside the six sets with one member? A new club $S$ must have an even intersection with each $\{i\}$, so $i \notin S$ for all $i$. Then $S$ is empty, and its size 0 is even. So this list cannot grow, and by the theorem no other list is longer.
:::

A list that cannot grow is not always a largest one. Under the odd rule take the two clubs $\{1, 2, 3, 4, 5\}$ and $\{6\}$. A third club $S$ must have an even number of members among $1, \dots, 5$, and it must not contain 6. Then its size is even. So this list of two clubs cannot grow either. A bound for all lists needs a proof that does not depend on how the list was made.

## What the rows know

@fig:ldim-opening has two tables, and the method reads such a table in two ways. As a list of rows it is a list of vectors in a space whose dimension is the number of people. As a matrix $A$ it has the product $A A^{\mathsf T}$, whose entry for the clubs $S$ and $T$ is $\lvert S \cap T \rvert$. The rank of $A A^{\mathsf T}$ is at most the rank of $A$, and this is at most the number of columns. So if the rule makes $A A^{\mathsf T}$ a matrix of full rank, then there are at most as many clubs as people.

The field is a choice. The integers $\lvert S \cap T \rvert$ can be read in $\mathbb{R}$, or modulo a prime $p$. A rule on parity asks for $\mathbb{F}_2$. In @sec:ldim-intersections a rule modulo $p$ uses the prime $p$. The same matrix can have different ranks over different fields, so each proof must say which field it uses.

::: check chk:ldim-opening
1. Five clubs of a town with five people have the sizes $1, 1, 1, 1, 5$. Can the odd rule hold?
2. In a town with 7 people under the even rule, how many clubs do three couples and one single person give, if the couples stay together?
3. What are the diagonal entries of $A A^{\mathsf T}$ for a table $A$ of clubs?
:::
