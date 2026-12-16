---
title: Filters, ultrafilters, clubs and Fodor's lemma
---

Let $f$ send each nonzero countable limit ordinal $\alpha$ to an ordinal $f(\alpha) < \alpha$. Each value is smaller than its argument, so $f$ presses the limit ordinals down. Fodor's lemma says that $f$ cannot spread them out: some single value $\gamma$ is taken on a set that is large in a precise sense. @fig:club-opening shows the picture. This chapter makes the words "large set" precise, and proves Fodor's lemma.

::: figure fig:club-opening {fig=f3-club-opening width=0.9}
A regressive function on the limit ordinals. Above each limit ordinal $\alpha$, an arrow goes down from the diagonal to the height $f(\alpha) < \alpha$. Fodor's lemma says that some value $\gamma$, here in colour, has a stationary set of arguments.
:::

A family of large sets is a filter. The first three sections study filters on an arbitrary set: the principal filters, the cofinite sets, and the ultrafilters, which decide for each set whether it is large. Ultrafilters exist by Zorn's lemma. They give limits of bounded sequences and a short proof of Ramsey's theorem for pairs. The last sections work on a regular uncountable cardinal $\kappa$, such as $\omega_1$. There the closed unbounded sets, or clubs, generate a filter. The sets that meet each club are the stationary sets, and Fodor's lemma is a theorem about them. Ulam's theorem closes the chapter: no ultrafilter on $\omega_1$ is both nonprincipal and closed under countable intersections.

## Goals

After this chapter you can:

- decide whether a family of sets is a filter, an ideal or an ultrafilter, and list the filters on a finite set with @alg:club-filters and @alg:club-ultrafilters;
- prove that each ultrafilter on a finite set is principal, and that each filter extends to an ultrafilter;
- take the limit of a bounded sequence along an ultrafilter, and prove Ramsey's theorem for pairs with a nonprincipal ultrafilter;
- prove that fewer than $\kappa$ clubs in a regular uncountable $\kappa$ meet in a club, and that the diagonal intersection of $\kappa$ clubs is a club;
- tell stationary sets from clubs, and prove Fodor's lemma;
- prove Ulam's theorem with the Ulam matrix;
- read the Mathlib names `Filter`, `Ultrafilter`, `IsClub`, `IsStationary` and `exists_isStationary_preimage_singleton`.

## Prerequisites

You need finite and countable sets from F1, Chapter 10 (@def:finite-set, @def:countable). You need ordinals, limit ordinals and suprema from Chapter 3 (@def:wo-ordinal, @def:wo-limit, @prop:wo-sup), normal functions from Chapter 4 (@def:tfr-normal, @thm:tfr-fixed-point), and the alephs from Chapter 6 (@def:crd-aleph). You need Zorn's lemma and countable unions from Chapter 7 (@thm:cho-zorn, @prop:cho-countable-union), and cofinality and regular cardinals from Chapter 8 (@def:cof-cofinality, @def:cof-regular, @thm:cof-successor-regular).
