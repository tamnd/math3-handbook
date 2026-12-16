---
title: Summary
---

- Naive comprehension, "each property defines a set", is false. Russell's set $\{x : x \notin x\}$ gives a contradiction, and Cantor's paradox of the set of all sets is the same argument. The axioms allow $\{x \in A : \varphi(x)\}$ only inside a set $A$ that exists.
- The language of set theory has $\in$ and $=$ only (@def:zfc-formula). A class is a formula with one free variable (@def:zfc-class). A class with no set that has the same elements is a proper class, such as $\mathbf{V}$ or the Russell class.
- Extensionality and separation give the unique empty set (@prop:zfc-empty-unique), $A \cap B$, $A \setminus B$ and $\bigcap \mathcal{F}$ for nonempty $\mathcal{F}$ (@prop:zfc-intersection-set). No set contains all sets (@thm:zfc-no-universal-set).
- Pairing, union and power set give $\{a, b\}$, $\bigcup A$, $A \cup B$ and $\mathcal{P}(A)$. Infinity gives an inductive set (@def:zfc-inductive), and so $\omega$.
- Replacement says that the image of a set under a class function is a set (@def:zfc-replacement). With $\emptyset$ it proves separation, and with power set it proves pairing (@prop:zfc-replacement-separation, @prop:zfc-pairing-from-replacement).
- Foundation says that each nonempty set has an $\in$-minimal element (@def:zfc-foundation). So no set is a member of itself, and there are no loops $a \in b \in a$ (@thm:zfc-no-self-member). Choice gives a choice function for each set of nonempty sets (@def:zfc-choice). ZF and ZFC are the lists of @def:zfc-zfc.
- The hereditarily finite sets are the sets in the stages $H_0 = \emptyset$, $H_{n+1} = \mathcal{P}(H_n)$ (@def:zfc-hereditarily-finite). Ackermann's map $d$, with $d(n) = \{d(i) : \text{bit } i \text{ of } n \text{ is } 1\}$, is a bijection from $\mathbb{N}$ onto $\mathrm{HF}$ (@thm:zfc-ackermann), and @alg:zfc-ackermann and @alg:zfc-hf-ops compute with the codes. Each axiom except infinity holds in $\mathrm{HF}$ (@thm:zfc-hf-model).
- In Mathlib the type `ZFSet` satisfies the axioms as theorems: `ZFSet.ext`, `ZFSet.mem_pair`, `ZFSet.mem_sUnion`, `ZFSet.mem_powerset`, `ZFSet.mem_sep`, `ZFSet.omega_succ` and `ZFSet.regularity`.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathbf{V}$ | the class of all sets | @sec:zfc-language |
| $\{x \in A : \varphi(x)\}$ | the set of the elements of $A$ that satisfy $\varphi$ | @sec:zfc-separation |
| $\bigcap \mathcal{F}$ | the intersection of a nonempty set of sets | @sec:zfc-separation |
| $\bigcup A$ | the union of the elements of $A$ | @sec:zfc-pairing-union |
| $\mathcal{P}(A)$ | the power set of $A$ | @sec:zfc-pairing-union |
| $S(x)$ | the successor $x \cup \{x\}$ | @sec:zfc-infinity-replacement |
| $\omega$ | the least inductive set | @sec:zfc-infinity-replacement |
| $F[A]$ | the image of the set $A$ under the class function $F$ | @sec:zfc-infinity-replacement |
| $H_n$ | the $n$-th stage of the hereditarily finite sets | @sec:zfc-hereditarily-finite |
| $\mathrm{HF}$ | the class of hereditarily finite sets | @sec:zfc-hereditarily-finite |
| $d(n)$ | the set with Ackermann code $n$ | @sec:zfc-hereditarily-finite |
| $c(x)$ | the Ackermann code of a hereditarily finite set | @sec:zfc-hereditarily-finite |
