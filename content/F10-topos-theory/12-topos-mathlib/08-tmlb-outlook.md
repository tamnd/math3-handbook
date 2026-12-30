---
title: Where the subject goes
---

This last section names four directions of current work. Each recent claim has its date and its status on 29 December 2026. A preprint is a paper that no journal has accepted yet, so its claim is not refereed.

## Higher toposes and univalence

An $(\infty,1)$-topos replaces sets by spaces, or homotopy types. Lurie's book develops the theory [@lurie2009], and Volume X1 of this series treats it. In 2019 Shulman gave a proof that each such topos has a model that interprets homotopy type theory with strict univalent universes [@shulman2019]. This links the subject to univalent foundations, the subject of Volume F23. The arXiv page of that work named no journal on our date, so it is a preprint.

Three preprints of December 2026 make claims in this area. Maruyama (1 December) and Petrowitsch (7 December) each claim a proof that homotopy type theory is the internal language of elementary $(\infty,1)$-toposes [@maruyama2026; @petrowitsch2026]. Both papers attribute the conjecture to Kapulkin and Lumsdaine, and they use different methods. Petrowitsch assumes enough inaccessible cardinals, and Maruyama assumes enough univalent universes. Dheer (14 December) claims that each $(\infty,1)$-topos is the category of sheaves on some small site [@dheer2026]. For ordinary toposes, each subtopos of $\mathsf{PSh}(\mathcal{C})$ is the topos of sheaves for a topology on $\mathcal{C}$ itself (@cor:lawt-subtoposes-presheaves). The preprint recalls that this fails for $(\infty,1)$-categories, so its proof changes the category $\mathcal{C}$. The three claims are new, and on our date their arXiv pages named no journal.

## Condensed and pyknotic sets

A condensed set is a sheaf of sets on the category of compact Hausdorff spaces, with a bound on their size. Its covers are the finite jointly surjective families. Mathlib defines `CondensedSet` as `Sheaf (coherentTopology CompHaus.{u}) (Type (u + 1))`. The levels are those of Section 12.3: the site is large, so the values sit one universe higher. The lemma `CompHaus.effectiveEpiFamily_tfae` shows that the covers of this coherent topology are the ones above. Mathlib has no bound on the size. Barwick and Haine study the same idea under the name pyknotic sets, as sheaves on the site of compact Hausdorff spaces [@barwickhaine2019]. The Mathlib file that defines `CondensedSet` cites Clausen and Scholze as well as Barwick and Haine, and it says that its definition is nearer to the pyknotic objects of the latter. The liquid tensor experiment checked a main theorem of Clausen and Scholze in Lean. The hardest part was done by June 2021 [@scholze2021], and the whole proof on 14 July 2022 [@commelin2022]. At our commit, 33 files of Mathlib contained the word "Condensed". Volume X6 continues this direction.

## Toposes as bridges

A topos can have many sites, and each site can present a different theory. Caramello's program of toposes as bridges uses this to transfer results between two theories that have the same classifying topos (Chapter 10) [@caramello2018].

## Lawvere's problems

In 2009 Lawvere posted a list of open problems in topos theory [@horakamiomaehara2025]. Kamio and Hora solved the first problem: they built a Grothendieck topos with a proper class of quotient toposes [@kamiohora2024]. Their first version appeared on arXiv on 24 July 2024, and the paper was published in *Advances in Mathematics* in 2026. A paper of Hora from 2024 describes the hyperconnected quotients of a topos by objects inside it [@hora2024]. Hora, Kamio and Maehara claim a solution of the fourth problem, on the levels of the topos of symmetric simplicial sets [@horakamiomaehara2025]. Their versions date from 5 March and 25 March 2025. On our date the arXiv page named no journal, so the claim is a preprint. This section does not give a status for the other problems of the list.

::: check chk:tmlb-outlook
Which universe levels does Mathlib choose for condensed sets, and why are the values not in `Type u`?
:::
