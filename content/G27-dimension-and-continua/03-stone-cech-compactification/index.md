---
title: The Stone-Čech compactification
---

A space that is not compact can sit densely in many compact spaces. The open interval $(0, 1)$ sits in a circle, in the closed interval and in the closure of a sine curve, and each of them lets different bounded functions extend (@fig:stch-opening).

::: figure fig:stch-opening {fig=g27-stch-opening width=0.95}
Three compactifications of $(0, 1)$. On the left, the circle adds one point. In the middle, the interval $[0, 1]$ adds two. On the right, the closure of the curve $t \mapsto (t, \sin(1/t))$ adds a segment at $t = 0$ and a point at $t = 1$, and the function $\sin(1/t)$ extends to it.
:::

The Stone-Čech compactification $\beta X$ is the largest one, and each bounded function extends to it. This chapter builds it from maximal families of zero sets and studies it. Questions about $\beta \mathbb{N} \setminus \mathbb{N}$ soon reach beyond the usual axioms of set theory.

## Goals

After this chapter you can:

- show that a compactification is $\beta X$ exactly when $X$ is C*-embedded in it;
- build $\beta X$ from z-ultrafilters, and find the closures of zero sets in it;
- prove that $\beta \mathbb{N}$ has $2^{\mathfrak{c}}$ points and no convergent sequences except the eventually constant ones;
- prove that the remainder of the half-line is a Hausdorff continuum, and that $\beta [0, \omega_1) = [0, \omega_1]$;
- build the Wallman compactification, and show that it is $\beta X$ for normal $X$.

## Prerequisites

From G1 you need [[completely-regular-space|completely regular spaces]] (@def:ury-completely-regular, @prop:ury-hierarchy), [[normal-space|normal spaces]] and the Urysohn lemma (@def:sax-normal, @thm:ury-urysohn), the Tietze extension theorem (@thm:ury-tietze), the embedding in a cube (@thm:ury-cube-embedding) and compactness by closed sets (@thm:tcpt-fip). You need the [[stone-cech-compactification|Stone-Čech compactification]] with its uniqueness (@def:tych-stone-cech, @thm:tych-stone-cech), the model of $\beta \mathbb{N}$ by ultrafilters (@thm:tych-beta-n), and the [[one-point-compactification|one-point compactification]] (@thm:tcpt-one-point). From F3 you need [[zorn-lemma|Zorn's lemma]] (@thm:cho-zorn), [[set-ultrafilter|ultrafilters]] (@def:club-ultrafilter, @thm:club-ultrafilter-exists) and the cardinal $\mathfrak{c}$ (@prop:crd-continuum).
