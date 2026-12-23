---
title: "Lipschitz functions and Rademacher's theorem"
---

Press a sheet of paper into a ball and open it again. The sheet has many folds, and yet it is flat near almost every one of its points. A map that stretches no distance by more than a fixed factor is like this sheet. It can have folds and corners, but at almost every point it looks like a linear map.

This is the theorem of Rademacher. It makes Lipschitz maps the right maps for geometry with measures: they are easy to extend and to glue, they are stable under limits, and calculus works for them almost everywhere.

::: figure fig:lipf-opening {fig=n20-lipf-opening width=0.95}
(a) The graph of $g(x, y) = \frac{x^2 y}{x^2 + y^2}$ over the unit disc. It consists of lines through the origin. (b) The slope of $g$ at $0$ in the direction of angle $\theta$, which is $\cos^2 \theta \sin \theta$. For a linear function with the slope $0$ at the angles $0$ and $\frac{\pi}{2}$ the curve would be the dashed line.
:::

"Almost every point" leaves a set of measure zero, and we ask about this set too. On the line every null set is the place of the corners of some Lipschitz function. In the plane this is false for real functions.

Three more theorems turn Lipschitz maps into tools. A Lipschitz map on a subset extends to the whole space with the same constant. It is equal to a map of class $C^1$ outside a set of small measure. And it falls into countably many pieces on which it is almost linear, where the word "almost" has a factor $t > 1$ of your choice.

## Goals

After this chapter you can:

- extend a real Lipschitz function from any subset of a metric space, and describe all extensions;
- extend a Lipschitz map between Euclidean spaces with the same constant, and say why the norm matters;
- prove Rademacher's theorem in two ways, and Stepanov's theorem from it;
- cut an open set into the cubes of Whitney, and extend a function of class $C^1$ from a closed set;
- replace a Lipschitz map by a map of class $C^1$ outside a set of small measure;
- cut a Lipschitz map into pieces that are linear up to a factor $t$;
- say what is known about the null set of Rademacher's theorem.

## Prerequisites

From N9: Rademacher's theorem for real functions on $\mathbb{R}^m$ (@prop:phj-rademacher). From N11: weak derivatives (@def:esb-weak-derivative) and Morrey's inequality (@thm:esm-morrey). From N6: the regularity of Borel measures (@thm:rmk-regular), Egorov's theorem (@thm:mfn-egorov), Vitali's covering lemma (@thm:ldiff-vitali-lemma), Lebesgue points (@thm:ldiff-lebesgue-differentiation), points of density (@thm:ldiff-density) and the fundamental theorem of calculus (@thm:ldiff-ftc). From A2: the square root of a positive operator (@thm:spec-square-root). No result of Chapter 1 is needed.

The norm $|\cdot|$ on $\mathbb{R}^n$ and on $\mathbb{R}^N$ is the Euclidean norm, and for a matrix $|M|$ is the largest value of $|Mv|$ over the unit vectors $v$. The letter $n$ or $m$ is the dimension of the domain, and $N \ge 1$ that of the target. We write $B(x, r)$ and $\overline{B}(x, r)$ for the open and the closed ball, and $\overline{B}(x, 0) = \{x\}$. The Lebesgue measure of a set $A$ is $|A|$. For a set that is not measurable $|A|$ is the outer measure. A statement holds at almost every point of an arbitrary set $A$ if the points of $A$ where it fails form a set of measure $0$. The distance of a point $x$ from a nonempty set $F$ is $d(x, F)$.
