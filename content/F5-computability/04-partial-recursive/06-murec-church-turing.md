---
title: "The Church-Turing thesis"
---

Chapter 1 began with algorithms in the informal sense: finite lists of instructions that a person could carry out with pencil and paper, step by step, with no insight and no luck. It then defined the computable functions by one machine. The question left open was whether the definition catches all algorithms.

::: definition def:murec-church-turing (Church-Turing thesis) {lean="none: it is a thesis, not a mathematical statement"}
The **Church-Turing thesis** says that a partial function $f \colon \mathbb{N}^k \rightharpoonup \mathbb{N}$ can be computed by an algorithm exactly when it is computable, that is, partial recursive, or Turing computable, or computable by a register program.
:::

One direction is a theorem in all but name: a register program is an algorithm, so every computable function is computed by an algorithm. The other direction is the claim. It compares a precise notion with an informal one, and an informal notion has no definition to prove things from. So the thesis is not a theorem. It is an analysis of a concept, in the way that the definition of a continuous function by $\varepsilon$ and $\delta$ is. One accepts it because it fits every case one has met, and because the arguments for it are good.

## The evidence

The evidence comes in three kinds.

1. *Agreement of the models.* Between 1934 and 1937 four definitions were given by people who worked apart. Two are the general recursive functions of Herbrand and Gödel [@godel1934], defined by systems of equations, and the λ-definable functions of Church and Kleene [@church1936a]. The others are the machines of Turing [@turing1937] and the combinatory processes of Post [@post1936]. Kleene and Turing proved that the first three give the same functions, and Post's model is close to Turing's. Later models, the register machines of Minsky and of Shepherdson and Sturgis [@minsky1961; @shepherdson1963] among them, gave the same class again, as @thm:murec-equivalence shows for three of them. @fig:murec-thesis draws the map.
2. *Turing's analysis.* Turing did not start from a formalism. He started from a person computing with paper and pencil. He argued that such a person can observe only a bounded number of symbols at once, can be in only finitely many states of mind, and changes only what is observed [@turing1937]. Each of these limits is a property of the human, not of the machine. A machine that obeys them is his machine. This is an argument that the thesis is right, not only that it has not failed yet.
3. *No counterexample.* Every algorithm met in mathematics and in programming since then has been written as a program of one of these models. Every attempt to add a stronger step, such as nondeterminism, several tapes, or random access to memory, has been compiled back into the old ones, as Chapter 2 did with several tapes.

::: figure fig:murec-thesis {fig=f5-murec-thesis width=1.0}
The models of computation of the 1930s and later, with their years, all giving the same class of partial functions. Solid lines are equivalences proved by compilers. Kleene proved the one for general recursive and λ-definable functions in 1936, and Turing the one for λ-definable functions and his machines in 1937. Chapter 2 and @sec:murec-equivalence do it for the models of this volume. Each line is a theorem; the thesis is the step from the box in the middle to the informal notion of an algorithm.
:::

## What the thesis is not

The thesis is often stated more strongly than this, and the stronger forms are different claims.

- It is about functions that an *algorithm* computes, a procedure that a person could carry out in principle. It is not about what a physical device can do. Whether every physical process can be simulated by a Turing machine is a question about physics, often called the physical Church-Turing thesis, and it is open.
- It is not about speed. The models of @thm:murec-equivalence simulate each other with a large loss of time, as the table of @sec:murec-to-machines shows. The claim that they all agree up to a polynomial in the time is a different thesis, and Chapter 14 comes back to it.
- It does not say that every function is computable. Chapter 1 counted the programs and found functions that no program computes, and Chapter 6 finds natural ones.
- It says nothing about minds. Turing's analysis is about a person following rules, not about a person thinking.

## Gandy's principles

Turing's analysis is about one person who works step by step. A machine may work in parallel, with many parts changing at once, and Gandy asked what then limits it. He stated four principles for discrete deterministic mechanisms [@gandy1980]. In outline, a state has a finite description by finitely many parts, and the parts are put together in a bounded number of levels. A state is fixed by its parts of bounded size. The next state of each part depends only on a bounded neighborhood of it, which is local causation. He proved that a mechanism that satisfies the principles computes only Turing computable functions. So the thesis covers parallel machines too, as long as their parts are finite and act locally.

A cellular automaton is the simplest example. A row of cells, each $0$ or $1$, changes all at once, and each cell's new value depends on its own value and its two neighbors. @fig:murec-gandy shows one step of the rule called rule 110, which changes every cell in parallel. Cook proved that this rule can simulate any Turing machine [@cook2004]. His simulation needs an infinite row that repeats a fixed pattern far out on both sides, which still has a finite description. So rule 110 computes every computable function, and, since one step on such a row is itself computable, no more, as Gandy's theorem says of all mechanisms of this kind.

::: figure fig:murec-gandy {fig=f5-murec-gandy width=1.0}
One step of rule 110 on a row of $16$ cells. Above, the rule as a table: each of the eight neighborhoods of three cells gives the new value of the middle cell. The bits $0, 1, 1, 0, 1, 1, 1, 0$ read from the neighborhood $111$ down to $000$ spell $110$ in binary. Below, a row and the row after one step; every cell is updated at once from its three cells above, with $0$ beyond the ends. The rule is local and the row is finite, as Gandy's principles require.
:::

## How the volume uses the thesis

A proof that a function is computable should, strictly, give a program. The programs are long, and @sec:murec-to-machines showed how long. So the rest of the volume often describes an algorithm in words, as a list of steps on finite data, and says that the function is computable *by the thesis*. Such a phrase means: a program can be written from this description, and the reader can write it with the tools of Chapters 1 to 4, macros and codings and minimization. It is a promise that can be kept, not an appeal to faith. When the program matters, the text writes it out, as Chapter 6 does for the universal program.

::: check chk:murec-church-turing
1. Which direction of the thesis is a theorem, and why?
2. Rule 110 maps $110$ to $1$ and $100$ to $0$. Using the table of @fig:murec-gandy, compute one step of the row $0\,0\,0\,1\,0\,0\,0$, with $0$ beyond the ends.
3. A text says that a function is computable "by the thesis". What must one do to remove the appeal?
:::
