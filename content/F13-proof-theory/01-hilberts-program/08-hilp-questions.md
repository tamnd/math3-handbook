---
title: The questions of this book
---

Hilbert's program asked one question about a theory $T$: is it consistent? After Gödel the answer needs a second theory, the one in which we prove it. This turns one question into several, and they have interesting answers even if nobody doubts that $T$ is consistent.

- *By which induction can we prove that $T$ is consistent?* $\mathsf{PRA}$ does not prove $\mathrm{Con}_T$ for a theory that contains it. We add a principle of induction along a longer order until it does. How long must the order be?
- *Which ordinals does $T$ prove to be well-ordered?* If $T$ proved induction along an order that is long enough for the first question, it would prove its own consistency. So the two questions are connected, and there is a border.
- *Which functions does $T$ prove to be total?* A theory can know a program and still not prove that the program stops for each input. The functions that $T$ can handle have a limited growth.
- *Which true combinatorial statements does $T$ miss?* The sentence $\mathrm{Con}_T$ speaks about proofs. Are there also statements about numbers, trees or colours that $T$ does not prove?
- *Over which weaker theory is $T$ conservative, and for which sentences?* This is the question @eq:hilp-remaining-question.

For $\mathsf{PA}$ this book answers all five. The table has the answers with the sections that prove them, and @fig:hilp-questions shows the way. The words that you do not know yet are explained in those sections.

| Question | Answer for $\mathsf{PA}$ | Section |
| --- | --- | --- |
| Which induction proves that it is consistent? | $\mathsf{PRA}$ and the principle that no primitive recursive sequence of ordinals below $\varepsilon_0$ goes down for ever | 4.8 |
| Which ordinals does it prove to be well-ordered? | those below $\varepsilon_0$, and not $\varepsilon_0$ itself | 4.6, 4.7 |
| Which functions does it prove to be total? | those that a program computes within time $F_{\alpha}(n + 1)$ for some $\alpha < \varepsilon_0$, where $F_{\alpha}$ is the fast-growing hierarchy | 5.7 |
| Which true statements does it miss? | the theorem of Goodstein, the end of the hydra game, the principle of Paris and Harrington | 6.3, 6.5, 6.7 |
| Over which weaker theory is it conservative? | over arithmetic with intuitionistic logic, for sentences $\forall x \, \exists y \, \theta$ with $\theta$ bounded | 7.4 |

::: figure fig:hilp-questions {fig=f13-hilp-questions width=1.0}
The five questions about a theory and the chapters of this book that answer them for Peano arithmetic. Chapter 4 answers the first two, Chapter 5 the third and Chapter 6 the fourth. Chapter 7 answers the last one. Chapters 8 to 12 ask the same questions for weaker and for stronger theories.
:::

One ordinal, $\varepsilon_0$, stands in the first three rows, and it is also behind the fourth. This is not an accident. All answers come from one method. One takes a proof in $\mathsf{PA}$, makes it into a proof without detours, and measures the height of the result by an ordinal. The method starts in Chapter 2 with logic only.

There is also a question that the table does not have: is a consistency proof with $\varepsilon_0$ still finitary? Gentzen's induction speaks about orders that one can compute with, and each step of it is a finite check. But the induction as a whole goes beyond $\mathsf{PRA}$. Whether to call it finite is a matter of words. How much it goes beyond $\mathsf{PRA}$ is a matter of mathematics, and that is what we study.

::: check chk:hilp-questions

1. Suppose that $T$ contains $\mathsf{PRA}$ and proves the principle of induction that is used for $\mathrm{Con}_T$ in the first row. What follows?
2. In which row of the table is a statement about $\mathsf{PA}$ for which Gödel's theorems already give one example?
:::
