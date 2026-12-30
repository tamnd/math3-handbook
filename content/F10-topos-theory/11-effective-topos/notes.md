---
title: Notes
---

## History

Kleene defined realizability by numbers in 1945, to give the intuitionistic reading of arithmetic an exact form [@kleene1945]. Troelstra's lecture notes of 1973 collect the many forms of realizability that followed, with their metamathematics [@troelstra1973]. The combinators $\mathsf{k}$ and $\mathsf{s}$ come from combinatory logic, which Barendregt treats with the lambda calculus [@barendregt1984]. Feferman's explicit mathematics has operations that satisfy the axioms of a partial combinatory algebra [@feferman1975]. Scott described the graph model in 1976 [@scott1976].

Hyland, Johnstone and Pitts defined triposes and built a topos from each of them [@hylandjohnstonepitts1980]. Hyland studied the topos of Kleene's algebra in detail: its logic, its numbers, and its sheaves for double negation [@hyland1982]. Later Hyland found that the modest sets form a small category that is complete in a strong internal sense [@hyland1988]. This gave models of polymorphic types. Pitts looked back at tripos theory twenty years after its start [@pitts2002]. Van Oosten wrote a history of realizability from Kleene to the toposes [@vanoosten2002].

## Where it goes

Inside $\mathsf{Eff}$, each function from numbers to numbers is computable, and this gives a short road to computability theory. Bauer develops this theory from a few axioms that hold in $\mathsf{Eff}$ [@bauer2006]. Chapter 12 looks at the toposes that Mathlib has.

## Other books

[@vanoosten2008] is the standard text: it treats partial combinatory algebras, triposes, assemblies, the effective topos and many other realizability toposes. [@troelstra1973] treats realizability for arithmetic and analysis. [@maclanemoerdijk1992] does not build realizability toposes, but its treatment of the internal logic of a topos is the logic that this chapter uses. [@rogers1967] has the facts on computable functions that the chapter takes for granted.
