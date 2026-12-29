---
title: Summary
---

- The map $\mathrm{idtoeqv} : (A = B) \to (A \simeq B)$ is defined by path induction and sends $\mathrm{refl}_A$ to $\mathrm{id}_A$. Its first component is transport in $X \mapsto X$ (@lem:uafe-idtoeqv-transport).
- The axiom, one constant for each universe, makes $\mathrm{idtoeqv}$ an equivalence with inverse $\mathrm{ua}$. Transport along $\mathrm{ua}(e)$ is $e$ up to a path, never by computation, and transport back is $e^{-1}$ up to a path (@lem:uafe-transport-ua, @ex:uafe-exchange).
- $\mathrm{ua}(\mathrm{id}_A) = \mathrm{refl}_A$, and $\mathrm{ua}(e) \bullet \mathrm{ua}(e') = \mathrm{ua}(e' \circ e)$, first $e$ and then $e'$ (@prop:uafe-ua-laws). The loop $\mathrm{ua}(\mathrm{exch})$ of $\mathcal{U}_0$ is not $\mathrm{refl}$ (@prop:uafe-universe-not-set, @fig:uafe-two-loops).
- The equivalences out of $A$ form a contractible type, so a statement about all $e : A \simeq B$ follows from its case $\mathrm{id}_A$ (@thm:uafe-equivalence-induction).
- Composing with an equivalence afterwards is an equivalence of function types (@lem:uafe-postcompose). A product of contractible types is contractible (@thm:uafe-weak-funext), and $\mathrm{happly} : (f = g) \to (f \sim g)$ is an equivalence (@thm:uafe-funext). No step uses extensionality. Composing with an equivalence first, and an equivalence at each point of a product, give equivalences (@cor:uafe-precompose, @cor:uafe-pi-fibrewise).
- For a fixed map, $\mathrm{biinv}(f)$, $\mathrm{isHAE}(f)$ and $\mathrm{isContrMap}(f)$ are contractible once they have an element, and the maps between them are equivalences (@thm:uafe-equivalence-property). Two equivalences with the same values are equal (@cor:uafe-equal-maps). Inverses with two homotopies are different (@rem:uafe-qinv).
- The choice map is an equivalence (@prop:uafe-choice). Maps out of $\mathbf{0}$, $\mathbf{1}$, $A + B$ and $\Sigma$-types, and maps into a pullback, have their universal properties (@prop:uafe-universal, @prop:uafe-pullback-universal). The same holds for dependent maps out of the type formers (@cor:uafe-universal-dependent).
- Families over $A$ and maps into $A$ correspond, by fibers and total spaces (@thm:uafe-families-maps).
- Transport of a structure along $\mathrm{ua}(e)$ is computed by any map that is right at the identity (@prop:uafe-transport-structure). Along the exchange, "and" goes to "or" (@ex:uafe-and-or).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathrm{ua}$ | the inverse of idtoeqv given by univalence | @sec:uafe-univalence |
| $e' \circ e$ | the composite of the equivalences $e$ and $e'$, first $e$ | @sec:uafe-univalence |
| $\mathrm{happly}$ | the map that takes a path $h : f = g$ to the homotopy $x \mapsto \mathrm{ap}_{\mathrm{ev}_x}(h)$ | @sec:uafe-funext |
| $\mathrm{funext}$ | the inverse of happly that univalence gives, from homotopies to paths between functions | @sec:uafe-funext |
| $\mathrm{linv}(f)$ | the type of left inverses of $f$ with their homotopies | @sec:uafe-property |
| $\mathrm{rinv}(f)$ | the type of right inverses of $f$ with their homotopies | @sec:uafe-property |
| $e^{-1}$ | the left inverse map of an equivalence $e$ | @sec:uafe-univalence |
