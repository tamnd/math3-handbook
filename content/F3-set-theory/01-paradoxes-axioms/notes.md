---
title: Notes
---

## History

Russell sent his paradox to Frege in a letter of June 1902. Frege's reply admits that the paradox shakes the base of his arithmetic. Both letters are translated in van Heijenoort's source book [@vanheijenoort1967]. The book also has Cantor's letter of 1899 to Dedekind. There Cantor separates the "consistent" multiplicities, which are sets, from the "inconsistent" ones, whose elements cannot be taken together as one object without a contradiction. Russell's own answer was the theory of types of 1908 [@russell1908], the ancestor of the type theory of Lean.

Zermelo gave the other answer. In 1904 he proved that each set can be well ordered, with an explicit appeal to the axiom of choice [@zermelo1904]. The proof drew criticism, and in 1908 he replied with a list of axioms [@zermelo1908; @kanamori2012]: extensionality, the elementary sets, separation, power set, union, choice and infinity. His separation axiom used "definite" properties, a notion that he did not make exact. Skolem proposed in 1922 to read them as the formulas of first-order logic, which is the form of @def:zfc-separation [@kanamori2012].

Fraenkel noticed in 1921 that Zermelo's axioms do not give the set $\{Z_0, \mathcal{P}(Z_0), \mathcal{P}(\mathcal{P}(Z_0)), \dots\}$, where $Z_0$ is the infinite set of the axiom of infinity. In his paper of 1922 he proposed the axiom of replacement [@fraenkel1922]. Skolem pointed out the same gap in 1922. Kanamori traces this history, and the letters between Fraenkel and Zermelo, in his survey of replacement [@kanamori2012]. @exr:zfc-fraenkel builds a model of Zermelo's axioms in which the set is missing.

Mirimanoff in 1917 called a set ordinary when each descent along $\in$ is finite. He proved that a set of ordinary sets is ordinary, and concluded that the ordinary sets do not form a set [@mirimanoff1917] (@exr:zfc-mirimanoff). He also described what we now call the cumulative hierarchy of Chapter 10 [@kanamori2012]. Zermelo's axioms of 1930 were the first to take in both replacement and foundation, so the list of ZFC in @def:zfc-zfc is recognizable there [@zermelo1930; @kanamori2012].

Ackermann's coding of the hereditarily finite sets by natural numbers is from his paper of 1937 on the consistency of set theory [@ackermann1937].

## Where it goes

Chapter 2 builds ordered pairs, relations, functions and the natural numbers from the axioms of this chapter, and proves that $\omega$ satisfies induction. Chapters 3 to 5 use replacement to build the ordinals, and Chapter 4 turns foundation into the principle of $\in$-induction. Chapter 7 compares the axiom of choice with its equivalents. Chapter 10 builds the cumulative hierarchy $V_\alpha$, of which $\mathrm{HF}$ is the stage $V_\omega$, and shows that each set has a rank. Chapter 11 returns to `ZFSet` and to the type theory of Lean.

## Other books

P. Halmos's *Naive Set Theory* [@halmos1960] introduces the axioms one at a time in its first chapters, in an informal style. H. Enderton's *Elements of Set Theory* [@enderton1977] covers the same axioms at the level of this chapter. K. Kunen's *Set Theory* [@kunen2011] gives the axioms as formulas of first-order logic and goes on to models of them.
