---
title: Free lattices and other laws
---

This section states results without proofs. Each one marks a place where the methods of this chapter stop.

The free modular lattice on three generators is finite. Dedekind described it, and it has $28$ elements [@dedekind1900; @burrissankappanavar1981, Recent Developments and Open Problems, Section 3]. So one can decide which laws in three variables hold in all modular lattices.

Free lattices with no further law need another method. Whitman gave a recursive rule that decides $s \le t$ for two lattice terms $s$ and $t$. For instance, $s_1 \wedge s_2 \le t_1 \vee t_2$ holds in the free lattice exactly when one of four simpler inequalities holds: $s_1 \le t_1 \vee t_2$, $s_2 \le t_1 \vee t_2$, $s_1 \wedge s_2 \le t_1$ or $s_1 \wedge s_2 \le t_2$. He also showed that each element has a shortest term, unique up to the commutative and associative laws [@whitman1941].

For modular lattices there is no such rule in general. Freese proved that no algorithm decides which laws in five variables hold in all modular lattices. Burris and Sankappanavar report this result and cite an abstract of Freese of 1979 [@burrissankappanavar1981, Recent Developments and Open Problems, Section 3]. His paper of 1980 has the title *Free modular lattices* [@freese1980].

The proof of @thm:mdi-prime-ideal used Zorn's lemma. Halpern and Lévy showed that the special case of Boolean algebras does not imply the axiom of choice [@halpernlevy1971]. So that case is weaker than full choice.

The Dedekind numbers grow fast. In April 2023 two groups found the value
$$ d(9) = 286386577668298411128469151667598498812366 $$
by large computations. Jäkel posted his preprint on 3 April 2023, and a journal published it later in 2023 [@jakel2023]. Van Hirtum and six coauthors posted theirs on 6 April 2023 [@vanhirtum2023]. The two values agree.

@sec:ltc-next named the next steps of the volume. Chapter 3 takes up complements: it studies the distributive lattices in which each element has a complement, the Boolean algebras of F2.

::: check chk:mdi-next

1. Which result of this chapter shows that the free modular lattice on three generators is not distributive?
2. How many monotone Boolean functions of $9$ variables are not constant?
:::
