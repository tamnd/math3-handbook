---
title: A proof that proves too much
---

Take the machine $D$ from the proof of the time hierarchy (@thm:tihi-time-hierarchy). It gets a word $w$, runs the machine with the code $w$ on $w$ for a limited time, and gives the opposite answer. So $D$ is different from every fast machine.

Now all machines get an oracle $A$, and $D$ also. When the simulated machine asks a question, $D$ asks the same question. Nothing else changes, and $D$ is again different from every fast machine with the oracle $A$. We proved a theorem on $\mathrm{EXP}$, and we got one theorem for each set $A$ without further work.

This looks like a gift, but it is also a limit. Suppose that a cleverer diagonal shows $\mathrm{P} \neq \mathrm{NP}$, and that it also only runs machines and changes answers. Then it would show $\mathrm{P}^A \neq \mathrm{NP}^A$ for each $A$. For $A = \mathrm{TQBF}$ this is false (@thm:phie-baker-gill-solovay). So no such diagonal exists. We learned this without any idea of what the proof looks like.

The same test finds a mistake in a popular argument. "A machine for $\mathrm{SAT}$ must try all $2^n$ assignments, because it cannot know which one is right. So $\mathrm{SAT} \notin \mathrm{P}$." The first sentence treats the formula as a closed box: we may put in an assignment and see one bit. For a real closed box this is correct, and it is how the set $B$ of @sec:phie-two-oracles hides its word. But a formula is not a closed box, because a machine can read it.

The test also works in the other direction. Suppose that somebody shows $\mathrm{P} = \mathrm{NP}$ by a clever simulation of machines that guess. If the simulation also runs with the set $B$, it contradicts $\mathrm{P}^B \neq \mathrm{NP}^B$. A correct proof of $\mathrm{P} = \mathrm{NP}$ must look into the machines or into the formulas.

::: check chk:barr-opening
1. A proof shows $\mathrm{P} \neq \mathrm{PSPACE}$, and each line stays correct with every oracle. Find the contradiction.
2. Where does the argument "we must try all $2^n$ assignments" fail for formulas in $2$-CNF?
3. Is it a contradiction that $\mathrm{P}^A \neq \mathrm{EXP}^A$ holds for each $A$?
:::
