---
title: Two graphs and a hidden coin
---

## The other graph

Two graphs are isomorphic if a bijection between their vertices takes edges to edges and non-edges to non-edges (@def:graph-isomorphism). To convince you that two graphs are isomorphic, I send you the bijection. To convince you that they are *not*, I have nothing so short to send. In @fig:ipsp-graphs the path has two vertices of degree $1$ and the star has three. But many pairs of graphs that are not isomorphic agree in their degrees. So do not ask me for a reason. Test if I can see the difference.

1. You toss a coin in secret. If it shows $0$, take the first graph, and if it shows $1$, take the second.
2. You give the vertices new names in a random order and send me the resulting graph $H$.
3. I tell you which graph you took.

Suppose that the two graphs are not isomorphic. Then $H$ is isomorphic to exactly one of them. I can search through all bijections, and my answer is right each time.

Suppose that they are isomorphic. Then $H$ does not help me. Each graph that you can send comes from the first graph and from the second with the same probability. So whatever I do, I am right with probability $\frac12$. After twenty independent repetitions the probability is $2^{-20}$, less than one in a million.

::: example ex:ipsp-path-star (Path and star)
Let the first graph be the path $1 - 2 - 3 - 4$, and let the second be the star with the centre $1$. There are $4! = 24$ orders of the names. The path has two symmetries, the identity and the reversal. So the $24$ orders give $12$ different paths, each of them twice. The star has $3! = 6$ symmetries, and it has $\frac{24}{6} = 4$ different copies, one for each centre. No graph is in both lists. In @fig:ipsp-graphs the copy is the path $3 - 1 - 4 - 2$, so the coin was $0$.

Now let the second graph be the path $3 - 1 - 4 - 2$ itself. Both coins lead to the same $12$ graphs, each with probability $\frac{1}{12}$. If you send $3 - 1 - 4 - 2$, the coin is $0$ or $1$ with probability $\frac12$ each.
:::

## What is new here

This short conversation differs in three ways from a certificate (@def:npc-verifier).

*Coins.* You accept a false claim with a small probability. This holds for each pair of graphs and for each liar, because the probability is over your coins only.

*Questions.* My answer depends on your message. A list of all my answers in advance would need one entry for each graph $H$ that you can send.

*A secret.* I do not see your coin. If I see it, the test is worth nothing.

One thing is as before: you have only polynomial time, and nobody bounds the work of the person who proves.

Three questions follow. Is the secret necessary? @sec:ipsp-public-coins and @sec:ipsp-set-size show how to remove it for graphs. Which sets have such conversations, and how much do we gain if the conversation is long? @sec:ipsp-sum-check and @sec:ipsp-shamir answer this.

::: check chk:ipsp-opening
1. You take the graph with coin $0$ or $1$, but you forget to give the vertices new names. What goes wrong for two isomorphic graphs that are not equal?
2. You always use the same order for the new names, and I know it. Which part of the argument fails?
3. The complete graph on four vertices is the first graph, and the graph on four vertices without edges is the second. How many different graphs $H$ can you send?
:::
