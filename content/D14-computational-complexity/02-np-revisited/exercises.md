---
title: Exercises
---

::: exercise exr:npcr-tally-sparse {level=1}
Show that each tally set is sparse, and find the smallest polynomial $p$ that works for all tally sets. Give a sparse set that is not a tally set and has a word of each length.
:::

::: exercise exr:npcr-three-sat-padding {level=1}
Write down $\mathrm{pad}(\varphi, 10)$ for $\varphi = (x_1 \vee \neg x_2 \vee x_3)$ with the padding function for $\mathrm{3SAT}$ from the proof of @prop:npcr-sat-paddable. Then check the three properties of @def:npcr-paddable for this function, also for words that are not codes.
:::

::: exercise exr:npcr-primes {level=1}
Let $\mathrm{PRIMES}$ be the set of the binary numerals of the primes. Show that $\mathrm{PRIMES} \in \mathrm{NP} \cap \mathrm{coNP}$. Give a complete certificate for the prime $29$.
:::

::: exercise exr:npcr-factor {level=1}
Suppose that $\mathrm{FACTOR} \in \mathrm{P}$. Show that a machine finds the prime factorization of $N$ in time polynomial in $\log N$. How many questions $\langle N, d \rangle \in \mathrm{FACTOR}$ are sufficient for a number $N$ with $600$ decimal digits?
:::

::: exercise exr:npcr-count-sets {level=2}
How many tally sets are there, and how many sparse sets? Then keep of each set only the words of length at most $n$. How many different sets do you get from the tally sets? What bound do you get for the sparse sets with a given polynomial $p$? Compare with the number of all sets of words of length at most $n$.
:::

::: exercise exr:npcr-exp-nexp {level=2}
Show that $\mathrm{E} = \mathrm{NE}$ implies $\mathrm{EXP} = \mathrm{NEXP}$. Why does the same argument not show that $\mathrm{EXP} = \mathrm{NEXP}$ implies $\mathrm{E} = \mathrm{NE}$?
:::

::: exercise exr:npcr-tally-converse {level=2}
The second direction in the proof of @thm:npcr-tally uses two facts on the set $U_A$ of @eq:npcr-tally-set: if $A \in \mathrm{NE}$, then $U_A \in \mathrm{NP}$, and if $U_A \in \mathrm{P}$, then $A \in \mathrm{E}$. Prove the converses. So $A \in \mathrm{NE}$ exactly if $U_A \in \mathrm{NP}$, and $A \in \mathrm{E}$ exactly if $U_A \in \mathrm{P}$.
:::

::: exercise exr:npcr-graph-padding {level=2}
Show that $\mathrm{CLIQUE}$ and $\mathrm{HAMILTONIAN\ PATH}$ are paddable. A graph is given by the number of its vertices and its matrix.
(a) For $\mathrm{CLIQUE}$, complete the proof of @prop:npcr-sat-paddable. How do you find the letters of $y$ in the new graph?
(b) For $\mathrm{HAMILTONIAN\ PATH}$, add to the graph $G$ a vertex $u$ that is joined to all vertices of $G$, and a vertex $v$ that is joined to $u$. After $v$ comes a chain of triangles or paths with three vertices, one for each letter.
:::

::: exercise exr:npcr-finite {level=2}
Let $\mathrm{P} \neq \mathrm{NP}$. Show directly, without @thm:npcr-mahaney, that no finite set is NP-hard. What can you say about a set whose complement is finite?
:::

::: exercise exr:npcr-tfnp-hard {level=2}
Let $\mathrm{NP} = \mathrm{coNP}$. Show that some problem in $\mathrm{TFNP}$ is NP-hard. So the converse of @prop:npcr-tfnp is true.
:::

::: exercise exr:npcr-sparse-conp {level=2}
Let $S$ be sparse, and let each set in $\mathrm{coNP}$ reduce to $S$. Show that $\mathrm{P} = \mathrm{NP}$. Change the pruning in @alg:npcr-pruning: now the labels of the $a < a^*$ are the words in $S$.
:::

::: exercise exr:npcr-slow-growth {level=2}
For a function $h$ let $S_h$ be the set of the words $\varphi \, 0 \, 1^{n^{h(n)}}$ with $\varphi \in \mathrm{SAT}$ and $n = |\varphi| \geq 1$.
(a) Let $h$ be computable from $1^n$ in polynomial time, with $h(n) \geq \frac n{\log n}$ for $n \geq 2$. Show that $S_h \in \mathrm{P}$.
(b) The function $H$ of @eq:npcr-ladner-h grows only when $\Pi$ has found a mistake. At which place does the proof of @thm:npcr-ladner use this? What do we lose if we take $h(n) = \lceil \log \log n \rceil$ for $n \geq 4$ instead?
(c) Someone defines $H(n)$ as the least $i$ such that $N_i$ decides $S$ correctly on all words with at most $n$ letters. Find two problems with this definition.
:::

::: exercise exr:npcr-incomparable {level=3}
Let $\mathrm{P} \neq \mathrm{NP}$. Construct $A, B \in \mathrm{NP}$ with $A \not\le_p B$ and $B \not\le_p A$. Show that both sets are NP-intermediate. (Hint: cut the lengths into intervals. On an interval one of the two sets is $\mathrm{SAT}$ and the other one is empty. A process as in the proof of @thm:npcr-ladner decides when an interval ends.)
:::

::: exercise exr:npcr-density {level=3}
Let $A$ and $B$ be decidable sets with $A \le_p B$ and $B \not\le_p A$, where $A$ is not empty and not the set of all words. Construct a decidable set $C$ with $A \le_p C \le_p B$, $B \not\le_p C$ and $C \not\le_p A$. (Hint: let $C$ consist of the words $0x$ with $x \in A$ and of the words $1x$ with $x \in B$ for which $|x|$ lies in certain intervals.)
:::

::: exercise exr:npcr-clause-count {level=3}
Write the formula for the machine $N_{3,5}$ of @ex:npcr-snapshots, with $4$ bits for the $12$ states, $2$ bits for each of the two symbols and $1$ bit for the choice. Use complete decision trees as in @lem:npcr-determined for the six kinds of conditions, and one more clause for each letter of $x$. Show that there are exactly $58\,405 n + 29\,253$ clauses. Find the number for $n = 3$.
:::

::: exercise exr:npcr-uniform-diagonal {level=4 source=schoening1982}
A class $\mathcal{C}$ of sets is called *recursively presentable* if it is empty, or if there is a list $C_1, C_2, \dots$ of exactly the sets in $\mathcal{C}$ and an algorithm that computes from $i$ and $x$ if $x \in C_i$. It is *closed under finite changes* if it contains with a set $C$ each set that differs from $C$ on finitely many words.
(a) Let $\mathcal{C}_1$ and $\mathcal{C}_2$ be recursively presentable and closed under finite changes, and let $A_1 \notin \mathcal{C}_1$ and $A_2 \notin \mathcal{C}_2$ be decidable. Construct a set $A$ with $A \notin \mathcal{C}_1 \cup \mathcal{C}_2$. If $A_1 \in \mathrm{P}$, and if $A_2$ is not empty and not the set of all words, your set should satisfy $A \le_p A_2$.
(b) Show that $\mathrm{P}$ is recursively presentable. Show that the class of the NP-complete sets is recursively presentable.
(c) Derive @thm:npcr-ladner.
:::

::: exercise exr:npcr-compute-pruning {level=2 compute=true}
Use `Pruned`, `Labels` and `Random3` of the package `examples/D14/npsets` for random formulas with $m = 8, 12, 16$ variables, $\lfloor 4.3 m \rfloor$ clauses with three literals and $B = 4$ or $8$ labels in $S$. Outside $S$ let there be $9$ labels. Count the labels that the search computes, take the mean and the maximum over $50$ formulas, and compare with $2Bm$ and with the number of nodes of the tree.
:::

::: exercise exr:npcr-lean {level=2 lean=true}
Let $f$ reduce $A$ to $B$ and let $g$ reduce $B$ to $A$, both injective, and let $g$ make each word longer. Prove in Lean that there is a bijection $h$ with $x \in A$ exactly if $h(x) \in B$, and with $|h(x)| \leq \max(|f(x)|, |x|)$. Use `Function.Embedding.schroeder_bernstein_of_rel`. Which part of @thm:npcr-berman-hartmanis does this not give?

```lean
import Mathlib.SetTheory.Cardinal.SchroederBernstein

open Function in
theorem same_set {A B : Set (List Bool)} {f g : List Bool → List Bool}
    (hf : Injective f) (hg : Injective g)
    (hA : ∀ x, x ∈ A ↔ f x ∈ B) (hB : ∀ y, y ∈ B ↔ g y ∈ A)
    (hlen : ∀ y, y.length < (g y).length) :
    ∃ h : List Bool → List Bool, Bijective h ∧ (∀ x, x ∈ A ↔ h x ∈ B) ∧
      ∀ x, (h x).length ≤ max (f x).length x.length := by
  sorry
```
:::
