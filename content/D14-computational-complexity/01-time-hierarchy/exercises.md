---
title: Exercises
---

::: exercise exr:tihi-copy {level=1}
A machine as in @def:tihi-machine writes the word $xx$ on its output tape. Describe such a machine, and count its steps exactly for an input of length $n$. How many steps does a machine need at least?
:::

::: exercise exr:tihi-cube {level=1}
Show directly, without @prop:tihi-constructible, that $n^3$ is time-constructible, with the value $n + 1$ for $n \leq 1$. Say how many digits the numbers have when $n = 1000$.
:::

::: exercise exr:tihi-square-cube {level=1}
Show that $\mathrm{DTIME}(n^2) \neq \mathrm{DTIME}(n^3)$. Which hypotheses of @thm:tihi-time-hierarchy do you check?
:::

::: exercise exr:tihi-p-closed {level=1}
Let $A, B \in \mathrm{P}$. Show with the machines of this chapter that the complement of $A$ and the union $A \cup B$ are in $\mathrm{P}$. Show the same for $\mathrm{DTIME}(T)$ with any $T$.
:::

::: exercise exr:tihi-composition {level=2}
Let $S$ and $T$ be time-constructible. Show that $T(S(n))$ is time-constructible.
:::

::: exercise exr:tihi-to-and-fro {level=2}
A head of $M$ goes right and left in turn, for $T$ steps.

1. Show that the simulation with zones moves $2T$ symbols on its track.
2. More generally, let the head never be more than $2^q$ cells away from its start. Show that the zones after the zone $q$ never change, and that at most $2(q + 1)T$ symbols move, counted as in @ex:tihi-zones. Compare the head's distance from its start with the numbers $e_i$.
:::

::: exercise exr:tihi-p-not-fixed {level=2}
Show that $\mathrm{P} \neq \mathrm{DTIME}(n^k)$ for each $k \geq 1$. Why does this say nothing about $\mathrm{P}$ and $\mathrm{NP}$?
:::

::: exercise exr:tihi-e-exp {level=2}
Show that $\mathrm{E} \neq \mathrm{EXP}$.
:::

::: exercise exr:tihi-e-not-closed {level=2}
Show that $\mathrm{E}$ is not closed under $\le_p$: there are sets $A \le_p B$ with $B \in \mathrm{E}$ and $A \notin \mathrm{E}$. Use a set from @exr:tihi-e-exp and padding.
:::

::: exercise exr:tihi-np-e {level=2}
Show that $\mathrm{NP} \neq \mathrm{E}$. Does your proof show which class contains a set that is not in the other?
:::

::: exercise exr:tihi-exp-hard {level=2}
Let $K$ be any EXP-complete set. Show that $K \notin \mathrm{P}$. Then show more: there is a real number $a > 0$, which depends on $K$, such that $K \notin \mathrm{DTIME}(2^{n^a})$.
:::

::: exercise exr:tihi-np-fixed {level=2}
Suppose that $\mathrm{NP} \subseteq \mathrm{DTIME}(n^{10})$. Show that $\mathrm{P} \neq \mathrm{NP}$. So a very good result for all of $\mathrm{NP}$ would separate the two classes, although it is an upper bound.
:::

::: exercise exr:tihi-one-tape-speedup {level=3}
Let $M$ be a machine of F5 with one tape, on which the input is written. It decides $A$ in at most $T(n)$ steps, with $T(n) \geq n + 1$. Let $\varepsilon > 0$. Show that a machine with one tape decides $A$ in at most $\varepsilon (T(n) + n^2) + O(n)$ steps. Where does the term $n^2$ come from, and why was it not in @thm:tihi-speedup?
:::

::: exercise exr:tihi-not-constructible {level=3}
Let $t$ be the function that @thm:tihi-gap gives for $r(m) = m \, 2^m$. Show that $t$ is computable and not time-constructible. Use @eq:tihi-gap-classes.
:::

::: exercise exr:tihi-cook-padding {level=3 source=cook1973a}
Prove $\mathrm{NTIME}(n^2) \neq \mathrm{NTIME}(n^3)$ by the method of Cook, without @thm:tihi-ntime-hierarchy. Suppose that the two classes are equal. Let $D_0$ be the set of all words $x$ such that the nondeterministic machine $N_x$ does not accept $x$ on a path of at most $|x|^3$ steps.

1. Show that a deterministic machine decides $D_0$ in time $2^{O(n^3)}$.
2. For words $\alpha$ and $x$ let $z(\alpha, x, N)$ be the word $\langle \langle \alpha, x \rangle, 1^j \rangle$ of length $N$. Let $R$ be the following machine on $z(\alpha, x, N)$. If $N \geq 2^{|x|^4}$, it decides without guesses if $x \in D_0$. Otherwise it simulates $N_\alpha$ on $z(\alpha, x, 2N)$. All this has a clock for $N^3$ steps. Show that $R$ decides a set $B \in \mathrm{NTIME}(n^3)$. How often does the length double, at most, before the first case applies?
3. By assumption a machine $N_\beta$ decides $B$ in time $O(n^2)$. Show that $x \in D_0$ exactly if $z(\beta, x, N) \in B$, for all long $x$ and all $N$. Derive that $D_0 \in \mathrm{NTIME}(n^2)$, and find the contradiction.
:::

::: exercise exr:tihi-crossing {level=4 source=hartmanis1968}
Prove @thm:tihi-regular. Let $M$ be a machine with one tape and $q$ states that decides $A$ in time $T(n) = o(n \log n)$. The crossing sequence at a border between two cells is the list of the states in which the head crosses the border.

1. Let $w = w_1 w_2 w_3$ with $w_1, w_2 \neq \varepsilon$, and let the crossing sequences on $w$ at the two ends of $w_2$ be equal. Show that $M$ on $w_1 w_3$ gives the same answer, and that all other borders outside $w_2$ keep their crossing sequences.
2. Suppose that there are words with arbitrarily long crossing sequences. For each number $K$ take a shortest word $w$ on which a crossing sequence has a length of at least $K$. Show that each crossing sequence occurs at most twice at the $n$ borders to the right of the letters of $w$. Derive a contradiction to $T(n) = o(n \log n)$.
3. So all crossing sequences have a length of at most $K$ for some $K$. For a word $u$, consider the set of all words $v$ with $uv \in A$. Show that there are only finitely many different such sets, and that $A$ is regular.
:::

::: exercise exr:tihi-random-walk {level=2 compute=true}
Let the head of $M$ go left or right with probability $\frac12$ each, at random and independently in each round. Use the package `examples/D14/zones` to count the moved symbols per round for $2^{10}$, $2^{13}$, $2^{16}$ and $2^{19}$ rounds. Compare the results with the $m + 2$ symbols per round that a head needs in $2^m$ rounds in one direction. Explain why the average does not grow with the number of rounds.
:::

::: exercise exr:tihi-lean {level=2 lean=true}
Let $e(0), e(1), e(2), \dots$ be a list of decidable sets of numbers, given by one computable function of two variables. Prove in Lean that some decidable set is not in the list. This is the diagonal argument without a clock.

```lean
import Mathlib.Computability.Partrec

theorem diagonal (e : ℕ → ℕ → Bool) (he : Computable₂ e) :
    ∃ d : ℕ → Bool, Computable d ∧ ∀ i, d ≠ e i := by
  sorry
```
:::
