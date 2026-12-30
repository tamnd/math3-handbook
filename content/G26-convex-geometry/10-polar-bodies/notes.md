---
title: Notes
---

## History

Fradelizi, Meyer and Zvavitch give the history of the volume product in their survey [@fradelizimeyerzvavitch2023, Section 1]. They say that Blaschke proved the upper bound of @thm:plbd-blaschke-santalo in the dimensions $2$ and $3$, and that Santaló extended his results to all dimensions with the same tools. They name Petty as the first to prove the case of equality, and they note that the argument of Santaló for this case had a gap. The original proofs rest on the affine isoperimetric inequality [@fradelizimeyerzvavitch2023, Section 2].

Meyer and Pajor proved the inequality with Steiner symmetrization [@meyerpajor1990], and Section 2.1 of the survey sketches their proof. @sec:plbd-inequality follows this route, with @lem:plbd-one-dimensional as the step in one variable.

The survey says that Mahler found the two lower bounds in the plane. He worked with polygons, so he could not find the cases of equality. The survey gives the case of equality to Meyer for general bodies in the plane and to Reisner for symmetric bodies. The survey says that Mahler stated the conjecture for general bodies explicitly, but not the symmetric one [@fradelizimeyerzvavitch2023, Section 3]. Iriyeh and Shibata give the symmetric one to his paper of 1939 [@mahler1939].

For unconditional bodies, the survey gives the first proof to Saint Raymond and follows the proof of Meyer [@meyer1986], as @sec:plbd-mahler does [@fradelizimeyerzvavitch2023, Section 3.4]. Reisner proved the bound for zonoids [@reisner1986], and Gordon, Meyer and Reisner gave a second proof by induction on the dimension [@gordonmeyerreisner1988]. The survey reports both [@fradelizimeyerzvavitch2023, Section 3.3].

Bourgain and Milman showed that $n \, \mathcal{P}(K)^{1/n}$ lies between two positive constants [@bourgainmilman1987]. Kuperberg gave another proof with methods of differential geometry and found an explicit constant [@kuperberg2008]. The survey describes both steps [@fradelizimeyerzvavitch2023, Section 4]. Iriyeh and Shibata proved the symmetric conjecture in $\mathbb{R}^3$ with a proof of about sixty pages [@iriyehshibata2020]. Fradelizi, Hubard, Meyer, Roldán-Pensado and Zvavitch gave a shorter proof, which rests on a result on equal parts of the body [@fradelizi2022]. The survey presents the second proof [@fradelizimeyerzvavitch2023, Section 3.5].

Barthe and Fradelizi proved the conjecture for general bodies that have many hyperplane symmetries [@barthefradelizi2013]. Section 2 of their paper treats bodies in the plane that a rotation group of order $m$ keeps fixed, and @exr:plbd-rotation follows it.

## Where it goes

Chapter 11 solves the Minkowski problem. It writes $\operatorname{vol}(K)$ as an integral of $h_K$ against the surface area measure of $K$. Part 4 of @prop:plbd-radial writes $\operatorname{vol}(K^\circ)$ as an integral of $h_K^{-n}$ against the measure of the sphere, so the two formulas join the support function to both volumes of the product. Chapter 12 studies valuations, the functions on convex bodies that are additive in the sense of $\mu(K \cup L) + \mu(K \cap L) = \mu(K) + \mu(L)$. The volume is a valuation, and Hadwiger's theorem describes all continuous valuations that do not change under rigid motions.

The John ellipsoid of Chapter 9 puts each symmetric body between an ellipsoid $E$ and $\sqrt{n} E$. @exr:plbd-john turns this into a first lower bound for the product, and the survey notes that this reduction already gives rough bounds [@fradelizimeyerzvavitch2023, Section 1]. @exr:plbd-functional-line is the case $n = 1$ of a form of the Blaschke-Santaló inequality for functions. It uses the inequality of Prékopa and Leindler that @sec:brmk-stability states.

Mathlib [@mathlib2026] has the polar of a set for a bilinear pairing as `LinearMap.polar`, with `LinearMap.polar_antitone`, `LinearMap.polar_union`, the inclusion `LinearMap.subset_bipolar` and `LinearMap.tripolar_eq_polar`. It has the gauge of a set as `gauge`, with `gauge_add_le` and `gauge_le_one_iff_mem_closure`, and the volume of a Euclidean ball as `EuclideanSpace.volume_ball`. A search of the pinned Mathlib for Santaló, volume product, Steiner symmetrization, zonoid and support function finds none of these words. The word Mahler appears only in the Mahler measure of a polynomial, and the word Hanner only in an inequality for uniformly convex spaces. So @exr:plbd-interval computes a polar in one dimension by hand.
