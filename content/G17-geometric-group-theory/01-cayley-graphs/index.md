---
title: "Cayley graphs and the word metric"
---

You can walk on the integers with steps of size $1$, or with steps of size $2$ and $3$. Close up, the two graphs of these walks look different: the first is a line, and the second is a band of crossing edges (@fig:wmet-opening). From far away, both look like one long line. This chapter turns that remark into geometry. It gives each group with a finite set of generators a distance, and it asks which facts about the group you can read from the distance.

::: figure fig:wmet-opening {fig=g17-wmet-opening width=1.0}
Two Cayley graphs of $\mathbb{Z}$, from $-7$ to $7$. (a) The generator $1$. (b) The generators $2$ and $3$, with solid lines for $2$ and dashed lines for $3$. The numbers under the points are the distances from $0$. The heavy path in (b) goes from $0$ to $7$ in three steps.
:::

A3 drew the Cayley graph of a group and read words as walks. G5 built a space with a given fundamental group. Here both ideas become tools: relations turn into loops and discs, and subgroups of finite index turn into finite coverings.

## Goals

After this chapter you can:

- compute word lengths and balls, and compare the metrics of two sets of generators;
- recognize a Cayley graph by a group that acts on it;
- build the Cayley complex of a presentation, and read a relation as a loop filled with discs;
- find the area of a word, and say what the Dehn function tells about the word problem;
- pass finite generation and finite presentation to subgroups of finite index;
- compute in the Heisenberg group, the lamplighter group and the group $\mathrm{BS}(1, 2)$, and find distorted subgroups;
- prove that a group is residually finite, and use it to decide the word problem.

## Prerequisites

From A3 you need cosets and Cayley graphs (@def:cos-cayley-graph, @prop:cos-words), free groups (@def:pres-free-group, @thm:pres-universal), presentations (@def:pres-presentation, @thm:pres-dyck) and the word problem (@def:pres-word-problem). From G5 you need graphs as spaces (@def:svk-graph, @thm:svk-graph-free), attached discs (@thm:svk-attach-cell) and covering spaces (@def:covr-covering, @prop:covr-injective, @thm:covr-orbit).

In this volume $G$ is a group, $1$ is its identity, and $S$ is a set of generators, finite unless we say something else. The free group on $S$ is $F(S)$, and $F_n$ is the free group of rank $n$. The letters $a$ and $b$ are the generators of $F_2$. Groups act from the left, and $[x, y] = xyx^{-1}y^{-1}$.
