---
title: Predicativity and the ordinal Γ₀
---

Two children play a game. In turn they name a number, and it has to be larger than the last one. When "one more" becomes boring, somebody finds a new word: a million, a million millions. The game does not end, but the words run out again and again.

Play it with ordinals. Sums and powers of $\omega$ lead to each ordinal below $\varepsilon_0$, but not to $\varepsilon_0$ itself, since $\omega^{\varepsilon_0} = \varepsilon_0$. So you need a new word, and later another one, at each upright arrow of @fig:pdic-opening.

::: figure fig:pdic-opening {fig=f13-pdic-opening width=0.95}
Both lines show the same ordinals, not to scale. An arrow goes from $\alpha$ below to $\omega^{\alpha}$ above. Most arrows lean to the right. The upright ones stand at the ordinals with $\omega^{\alpha} = \alpha$. They are $\varepsilon_0, \varepsilon_1, \varepsilon_2$ and so on, and a new function has to list them.
:::

Now let functions make the words, and number the functions by ordinals that already have a name. Is there a first ordinal that no name reaches? There is. It is called $\Gamma_0$, and this chapter is about it.

The rule of the game, to use only what has a name already, is also a rule for definitions. Some mathematicians demanded that a set is defined only with sets that are there before it. Such definitions are called predicative. In the 1960s S. Feferman and K. Schütte found, independently, that $\Gamma_0$ is the limit of the well-orders that systems of this kind can justify. And the same ordinal is hidden in a theorem about finite trees, which you can draw on paper.

@sec:pdic-opening goes some steps beyond $\varepsilon_0$. @sec:pdic-veblen builds the functions and $\Gamma_0$, and @sec:pdic-codes turns all ordinals below $\Gamma_0$ into finite codes. @sec:pdic-girard-hirst asks what one step up costs. @sec:pdic-ramified puts sets in levels, @sec:pdic-elimination removes the cuts from their derivations, and @sec:pdic-gamma shows that this way stays below $\Gamma_0$. @sec:pdic-kruskal proves the theorem of Kruskal and finds $\Gamma_0$ in it. @sec:pdic-computing has the programs.

## Goals

After this chapter you can:

- compute with the functions $\varphi_{\alpha}$ and compare two of their values;
- write an ordinal below $\Gamma_0$ in its normal form, and as a finite code;
- explain why the step from an order $X$ to the order $\omega^X$ costs one jump;
- find the rank of a formula with sets in levels, and the height of a derivation after its cuts are removed;
- say what the limit $\Gamma_0$ means for predicative mathematics, what is proved about it, and what is disputed;
- prove that among infinitely many finite trees one embeds in a later one.

## Prerequisites

From F3 you need normal functions and their fixed points (@thm:tfr-fixed-point), and the arithmetic of ordinals with the normal form of Cantor (@thm:oar-cantor-normal-form). From this volume you need the codes of Chapter 3, infinite derivations and the elimination of cuts (@sec:gent-omega-rule, @sec:gent-elimination), and for @sec:pdic-girard-hirst the theories $\mathsf{RCA}_0$ and $\mathsf{ACA}_0$ of Chapter 10. @sec:pdic-kruskal can be read right after @sec:pdic-codes.
