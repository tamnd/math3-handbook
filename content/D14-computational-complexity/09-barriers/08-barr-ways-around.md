---
title: Ways around
---

Three barriers stand on the way to $\mathrm{P} \neq \mathrm{NP}$. But some lower bounds are proved, and the proof of at least one of them neither relativizes nor algebrizes.

## An algorithm that proves a lower bound

Let $\mathrm{ACC}^0$ be the class of all sets that a family of circuits of polynomial size and constant depth decides, with gates $\neg$, $\wedge$, $\vee$ and $\mathrm{MOD}_m$, for a constant $m \geq 2$. The gates $\wedge$, $\vee$ and $\mathrm{MOD}_m$ may have any number of inputs. A gate $\mathrm{MOD}_m$ gives $1$ exactly if $m$ divides the number of its inputs with the value $1$. The family need not be uniform.

::: theorem thm:barr-williams (Williams) {lean="none: stated only; Mathlib has no Boolean circuits"}
There is a set in $\mathrm{NEXP}$ that is not in $\mathrm{ACC}^0$.
:::

R. Williams published this in 2014 [@williams2014]. The proof starts with an algorithm. It decides if an $\mathrm{ACC}^0$ circuit with $n$ inputs has the value $1$ somewhere, and it is faster than a test of all $2^n$ inputs. Suppose now that $\mathrm{NEXP} \subseteq \mathrm{ACC}^0$. Then one can show for a set in $\mathrm{NTIME}(2^n)$ that each accepted input has a certificate that is the table of a function with a small circuit. A machine guesses this circuit and uses the fast algorithm to check it. So it decides the set in nondeterministic time $o(2^n)$, against the hierarchy theorem for nondeterministic time.

We have seen a small case of this idea. If $\mathrm{P} = \mathrm{NP}$, then $\mathrm{EXP}$ has a set without small circuits (@cor:ckts-meyer). There too, a fast algorithm gives a lower bound.

What about the barriers? Williams discusses them in the paper. There are oracles with $\mathrm{NEXP}^A \subseteq \mathrm{ACC}^A$, where the circuits also get gates for $A$, and even with $\mathrm{NEXP}^{\tilde A} \subseteq \mathrm{ACC}^A$, which he credits to S. Aaronson. So the theorem holds neither with every oracle nor in the sense of @def:barr-algebrize. For natural proofs his claim is weaker. The proof uses a diagonal argument and no evident property of truth tables, but he says that it is hard to rule out formally that it can be made natural.

@fig:barr-table collects the results. For $\mathrm{PSPACE} \subseteq \mathrm{IP}$ Chapter 10 has the proofs: the theorem fails with some oracle, and it algebrizes.

::: figure fig:barr-table {fig=d14-barr-table width=0.95}
Five statements and three tests. The word "yes" in the first two columns means that the statement stays true with every oracle, or that it algebrizes. The third column says if the proof is natural. A dash means that the test is not meant for this statement or that this book does not apply it. The last row holds for $\mathrm{P} = \mathrm{NP}$ too, except for its third column. That column needs the assumption of @thm:barr-razborov-rudich.
:::

## Three tests for a proof

Somebody gives you a proof of $\mathrm{P} \neq \mathrm{NP}$. These tests need no understanding of its main idea (@fig:barr-tests).

1. *The oracle test.* Give all machines the oracle $\mathrm{TQBF}$. The result is now false, so some line must fail. Find it. It uses more about a step than its question and its answer, like the tableau of Cook and Levin.
2. *The polynomial test.* Let the nondeterministic machines ask the multilinear extension $\tilde A$ of $A = \mathrm{TQBF}$, and the deterministic ones only $A$. By @thm:barr-algebrization the result is again false. So a line must fail that is not the replacement of a formula by a polynomial.
3. *The table test.* If the proof bounds the size of circuits, write down the property of truth tables that it uses. Which condition of @def:barr-natural fails? If all three hold, then the proof is wrong, or it also shows that no pseudorandom family as in @thm:barr-razborov-rudich exists.

::: figure fig:barr-tests {fig=d14-barr-tests width=0.95}
The three tests as a path. A proof that leaves the path at one of the first two tests has an error. At the third test it has an error, or it refutes the assumption on pseudorandom functions.
:::

A proof of $\mathrm{P} = \mathrm{NP}$ has tests as well. With the set $B$ of @thm:phie-baker-gill-solovay, or with the pair of Part 1 of @thm:barr-algebrization, its result is false. The third test does not apply, because such a proof gives an algorithm and not a lower bound.

::: example ex:barr-test (A test for a short proof)
"A set in $\mathrm{NP}$ needs a guess. A deterministic machine in polynomial time visits only polynomially many configurations, but there are $2^{p(n)}$ guesses. So it misses the right guess for some input, and $\mathrm{P} \neq \mathrm{NP}$." With the oracle $\mathrm{TQBF}$ each sentence sounds as true as before, but the result is false. The line that fails is "it misses the right guess". It assumes that a machine must visit a guess to know about it. One question to $\mathrm{TQBF}$ speaks about all guesses at once, and perhaps a clever algorithm does so too.
:::

A proof that passes all tests can still be wrong. The tests find only some errors, but they find them fast.

::: check chk:barr-ways-around
1. The proof of @cor:ckts-meyer shows: if $\mathrm{P} = \mathrm{NP}$, then $\mathrm{EXP} \not\subseteq \mathrm{P/poly}$. Does this statement hold with every oracle?
2. Someone proves $\mathrm{P} \neq \mathrm{NP}$ with a property that only one function in $2^{2^{n/2}}$ has. Which barrier does this avoid?
3. Why does the second test use $\mathrm{TQBF}$ and not a random oracle?
:::
