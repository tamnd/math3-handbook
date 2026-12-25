---
title: Summary
---

- A monoidal signature has letters and boxes, and each box has a source word and a target word (@def:strd-signature). A string diagram is a finite sequence of layers $(u, f, v)$ that fit (@def:strd-diagram).
- The interchange move exchanges two neighbouring layers when one box stands to the right of the other, and the words decide this (@def:strd-interchange). It covers boxes with an empty source or target.
- The diagrams modulo the move are the free strict monoidal category on the signature (@thm:strd-free).
- In each monoidal category a diagram has exactly one value for each choice of brackets on the source and the target (@thm:strd-value).
- Equations between pictures are true in each monoidal category (@cor:strd-sound), and the move finds all equations that hold in each one (@cor:strd-complete).
- The value of a progressive plane graph does not change under a deformation (@thm:strd-joyal-street, stated).
- Boxes and equations present a strict monoidal category (@prop:strd-presentation). A scalar passes each box, but not each strand.
- The class of a diagram is finite, so equality is decidable (@prop:strd-decidable). For $a \to ()$ above $() \to b$ it has 3 diagrams.
- For functors the regions are categories. An adjunction is a pair of bent strands that can be pulled straight (@prop:strd-adjunction), and its monad laws are one move and two zigzags.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\Sigma$ | a monoidal signature with the letters $S$ and the boxes $B$ | @sec:strd-diagrams |
| $s(f)$, $t(f)$ | the source and the target of a box $f$ | @sec:strd-diagrams |
| $(u, f, v)$ | the layer with the box $f$, the word $u$ on its left and $v$ on its right | @sec:strd-diagrams |
| $x \cdot d \cdot y$ | the diagram $d$ with the strands of $x$ on the left and of $y$ on the right | @sec:strd-diagrams |
| $d \sim e$ | $d$ and $e$ differ by finitely many interchange moves | @sec:strd-interchange |
| $\mathcal{D}(\Sigma)$ | the free strict monoidal category on $\Sigma$ | @sec:strd-interchange |
| $X_a$, $X_f$ | the object of $a$ and the morphism of $f$ in an assignment $X$ | @sec:strd-interchange |
| $d(X)$ | the value of the diagram $d$ for an assignment $X$ | @sec:strd-value |
| $d_{v, w}(X)$ | the value of $d$ from the bracketed word $v$ to $w$ | @sec:strd-value |
| $\sim_R$ | the relation of diagrams that differ by moves and by equations in $R$ | @sec:strd-calculus |
| $\mathcal{D}(\Sigma \mid R)$ | the strict monoidal category of the diagrams with the equations $R$ | @sec:strd-calculus |
