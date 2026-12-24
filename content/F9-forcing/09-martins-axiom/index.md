---
title: "Iterated forcing and Martin's axiom"
---

A countable set of real numbers has measure zero. The whole line does not. If CH is false, then there are sets of reals between these two, with $\aleph_1$ elements. Must such a set have measure zero? In some models of ZFC the answer is yes, in others it is no. This chapter studies an axiom that answers this question and many others like it, always in the same direction: small uncountable sets behave as countable sets do. Where does such an axiom come from, and how do we know that it is safe to use?

::: figure fig:itma-opening {fig=f9-itma-opening width=0.95}
The sizes from $\aleph_0$ to $2^{\aleph_0}$. For countable sets and for sets of the size of the line the answers are theorems. For the sizes between them ZFC leaves the three questions open, and Martin's axiom gives the answer of the countable case.
:::

In @fig:itma-opening the left end is known from analysis. A countable set is meagre and has measure zero, and a sequence of functions on $\omega$ has a common bound at almost all places. The axiom moves these facts to the right, up to the size of the line but not to the line itself. It is a statement on posets: a filter that meets countably many dense sets always exists, and now we ask for filters that meet more.

Section 9.1 meets a question about $\aleph_1$ reals and finds the axiom in its answer. Section 9.2 states Martin's axiom, MA, and finds its limits. Section 9.3 applies it to unions of small sets of reals. Section 9.4 applies it to Suslin lines, to products of posets and to the powers of cardinals. All this is mathematics in ZFC with one more hypothesis. Then we build a model in which the hypothesis is true. Section 9.5 forces two times in a row, and Section 9.6 forces as many times as we like. Section 9.7 uses an iteration in which each small poset gets its turn, and it gives MA together with the failure of CH. So Suslin's hypothesis is independent of ZFC. Section 9.8 measures the sizes between $\aleph_0$ and the continuum with four cardinals, and it describes two stronger axioms. In Section 9.9 a program plans the turns. The last section is a link to algebra: the same two worlds, $\mathbf{V} = \mathbf{L}$ and MA, disagree about a question on abelian groups.

## Goals

After this chapter you can:

- state Martin's axiom, and say why it speaks only about posets with the countable chain condition and about fewer than $2^{\aleph_0}$ dense sets;
- turn a question about small sets of reals into a poset with dense sets, and prove that the poset has the countable chain condition;
- code each subset of a small set by one real, and deduce $2^{\aleph_1} = 2^{\aleph_0}$;
- prove that a Suslin line does not exist under MA with the negation of CH;
- force with a name of a poset, and split a generic filter into its two steps;
- define an iteration with finite support, and prove that it keeps the countable chain condition;
- plan an iteration that treats each small poset, and prove that MA with the negation of CH is consistent if ZFC is;
- compare the cardinals $\mathfrak{p}$, $\mathfrak{t}$, $\mathfrak{b}$ and $\mathfrak{d}$.

## Prerequisites

Sections 9.2 to 9.4 use posets, dense sets and filters (@def:fpos-poset, @def:fpos-dense, @def:fpos-generic) and the countable chain condition (@def:cnch-ccc). Section 9.4 also needs the trees of @sec:gchl-suslin and products of posets (@def:pcar-product). From Section 9.5 on you need names and the forcing theorem (@thm:fnam-truth, @thm:fnam-definability), nice names (@prop:fnam-nice-names), and the theorem that posets with the countable chain condition preserve cardinals (@thm:cnch-ccc-cardinals). Section 9.8 uses proper posets (@def:pcar-proper) for two definitions only. From F3 you need cardinals and cofinality (@thm:crd-hessenberg, @cor:cof-cof-power). From N3 you need meagre sets (@def:baire-meagre) and sets of measure zero (@def:leb-measure-zero).
