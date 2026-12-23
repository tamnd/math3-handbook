---
title: Notes
---

## History

A. P. Morse proved the theorem for functions in 1939 [@morse1939], and Sard for maps to $\mathbb{R}^n$ in 1942 [@sard1942]. Our proof of @lem:msrd-flat follows Norton, who used it to compare the Hausdorff dimension of a critical set with the smoothness of the function [@norton1986]. Bates and Moreira gave versions for maps whose last derivatives satisfy a Lipschitz or a Hölder condition [@bates1993; @moreira2001].

Whitney embedded abstract manifolds in $\mathbb{R}^{2n+1}$ as closed sets in 1936 [@whitney1936], and in $\mathbb{R}^{2n}$ in 1944 [@whitney1944].

## Where it goes

Chapter 2 uses regular values for families of maps. Chapters 3 and 4 use @thm:msrd-preimage-boundary for homotopies and for the degree. Morse theory starts from @prop:msrd-sublevel. In infinite dimension there is no Lebesgue measure. Smale proved a form of Sard's theorem for Fredholm maps between Banach manifolds, in which the critical values form a set of first category [@smale1965b].

Mathlib [@mathlib2026] has the case $m = n$ of the theorem as `MeasureTheory.addHaar_image_eq_zero_of_det_fderivWithin_eq_zero`, and an embedding of a compact manifold in some $\mathbb{R}^N$ as `exists_embedding_euclidean_of_compact`. The class `ContDiffPointwiseHolderAt` is made for functions as in @exr:msrd-hoelder. We found neither @lem:msrd-flat nor @thm:msrd-morse-sard there.

## Other books

Milnor's short book proves Sard's theorem for smooth maps and manifolds with boundary as preimages, in Sections 2 and 3 [@milnor1965]. Hirsch has a chapter on transversality with the theorem of this chapter [@hirsch1976, Chapter 3]. Guillemin and Pollack work with manifolds in Euclidean space, and Chapter 1 of their book has the embedding theorem [@guillemin1974, Chapter 1].

