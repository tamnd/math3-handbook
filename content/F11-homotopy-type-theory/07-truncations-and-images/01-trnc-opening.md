---
title: There is one, but which?
---

A drawer holds some socks. Some questions about the drawer have an answer that does not depend on which sock you take out. "Is the drawer empty?" is one of them. "How many colors are in the drawer?" is another. Other questions depend on the sock: "Is this sock red?" has one answer for a red sock and another for a blue sock. Before you read on, make a list of five questions of each kind.

Type theory has the same split. Let $A$ be a type, for example the type of the socks. A proof of $A$ is an element of $A$, and so it names one sock. Often we want less: we want to say that $A$ has an element without naming one. Then the proof must not carry the choice. This chapter adds a type $\lVert A \rVert$, the propositional truncation of $A$, for this purpose. It has a point for each element of $A$, and any two of its points are equal. So it is a proposition in the sense of Chapter 5, and it remembers only whether $A$ has an element.

A map out of $\lVert A \rVert$ answers a question about the drawer. It must give the same answer for all socks, since all points of $\lVert A \rVert$ are equal. For this reason the rule of $\lVert A \rVert$ builds maps only into propositions. A map into another type needs more work, and @sec:trnc-known says when one exists. "Is there a sock?" is a proposition. "Which sock?" is not, and $\lVert A \rVert$ does not answer it.

The idea works at each level. The $0$-truncation $\lVert A \rVert_0$ keeps the elements of $A$ but makes $A$ a set. Suppose that two paths in $A$ join the two socks of a pair. In $\lVert A \rVert_0$ the two socks stay equal, but the two paths become one. In the drawer of @fig:trnc-drawer the socks form three pairs, one for each color. Then $\lVert A \rVert_0$ has three points, one for each pair, and $\lVert A \rVert$ has one point. In general the $n$-truncation $\lVert A \rVert_n$ keeps all paths up to height $n$ and forgets the rest.

::: figure fig:trnc-drawer {fig=f11-trnc-drawer width=0.85}
Three truncations of one type. In the middle is a type $A$ of six socks in three pairs. The two socks of a pair are joined by two different paths. On the left, $\lVert A \rVert_0$ has one point for each pair, and the two paths are gone. On the right, $\lVert A \rVert_{-1}$ has one point. Each arrow sends a sock $a$ to $\lvert a \rvert_0$ or $\lvert a \rvert_{-1}$.
:::

Three things follow from the truncations, and they fill the rest of the chapter.

1. Logic. "There is an $x$ with $P(x)$" can mean a pair $(x, u)$, or only the truncation of the type of such pairs. The two readings are different, and from @sec:trnc-propositional on we say each time which one we mean.
2. Connectedness. A type is $n$-connected if its $n$-truncation is contractible. A map is $n$-connected if its fibers are. These maps, with the $n$-truncated maps of Chapter 5, factor every map in exactly one way.
3. Quotients. The set quotient of a type by a relation is the $0$-truncation of a coequalizer of Chapter 6. Its path types are the relation, if the relation is an equivalence relation with values in propositions.

Here is the order. @sec:trnc-propositional treats $\lVert A \rVert$ and logic, and @sec:trnc-n the general $\lVert A \rVert_n$. @sec:trnc-paths computes the path types of $\lVert A \rVert_n$. @sec:trnc-connected defines connected types and maps, and @sec:trnc-images builds the factorization. @sec:trnc-quotients builds set quotients. @sec:trnc-connectivity computes the connectedness of joins and spheres, and @sec:trnc-known states what is known beyond the chapter.

::: check chk:trnc-opening

1. Is "How many socks are in the drawer?" a question whose answer ignores the choice of a sock? Is it a question about $\lVert A \rVert$?
2. In @fig:trnc-drawer, why does $\lVert A \rVert_0$ have three points and not six?
3. Let $A$ be the empty drawer. How many points do $\lVert A \rVert_0$ and $\lVert A \rVert$ have?
:::
