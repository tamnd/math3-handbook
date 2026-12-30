---
title: Notes
---

## History

Cantor proved in 1878 that a segment and a square have equally many points [@cantor1878]. Peano gave the first continuous map of a segment onto a square in 1890, by the ternary digits of the parameter, and his paper has no figure [@peano1890b]. Hilbert gave his curve in a note of two pages in 1891 [@hilbert1891]. He cut the square and the segment into four parts again and again, and his picture is the one of @fig:pean-hilbert. Osgood built in 1903 a simple closed curve whose outer area is positive [@osgood1903]. Lebesgue described in 1904 the curve of @ex:pean-lebesgue-curve, with the digits of the Cantor set and linear pieces over the gaps [@lebesgue1904, pp. 44-45].

Hahn announced in 1914 that a plane set is a continuous image of a segment exactly when it is bounded, closed, connected and connected in the small [@hahn1914]. He sketched the proof. Mazurkiewicz proved the same theorem in Polish papers of 1913 and 1916, and he gave a systematic account in French in the first volume of Fundamenta Mathematicae in 1920 [@mazurkiewicz1920]. In his paper a "ligne de Jordan" is a continuous image of a segment, not a simple closed curve. The theorem that every compactum is an image of the Cantor set carries the names of Alexandroff and Hausdorff. The second proof in @rem:pean-cantor-route is the route of Mathlib.

Sperner proved his lemma in 1928, and he used it for a new proof of the invariance of dimension and of domain [@sperner1928a]. So Section 1.7 returns to the purpose of the lemma, by a different path. Knaster, Kuratowski and Mazurkiewicz derived Brouwer's fixed point theorem for the simplex from Sperner's lemma in 1929, through the covering lemma of @lem:pean-kkm [@knaster1929]. The proof of @thm:pean-domain from Brouwer's theorem follows a post of Tao from 2011 [@tao2011a]. The proof of @thm:pean-arcwise follows Dudák and Vejnar [@dudak2023, Section 5], who also prove that the arc can be chosen in a Borel way.

## Where it goes

Chapter 4 defines the covering dimension, and Chapter 6 proves with the KKM lemma of Section 1.6 that $I^n$ has covering dimension $n$. Chapter 5 gives the inductive dimensions, by boundaries. Chapter 7 embeds each compactum of dimension $n$ in $\mathbb{R}^{2n+1}$. Chapter 9 studies retracts in general, after the retracts of the Cantor set in @lem:pean-cantor-retract. Chapters 10 and 11 study continua in general, and many of them are not locally connected, as the sine curve is not. Chapter 12 studies the Hilbert cube $Q$, which is an image of $I$ by @cor:pean-images-of-interval.

In Mathlib [@mathlib2026], the file `Mathlib/Topology/MetricSpace/HausdorffAlexandroff.lean` proves @thm:pean-alexandroff-hausdorff as `exists_nat_bool_continuous_surjective_of_compact`, on the space `ℕ → Bool` of binary sequences. It uses `Real.fromBinary` for the binary map, `cantorToHilbert` for the map onto $Q$, and `exists_retractionCantorSet` for the closed sets of the Cantor space. The file `Counterexamples/PeanoCurve.lean` proves `exists_peano_curve`: there is a continuous map of $I$ onto $I \times I$. It maps the Cantor set onto the square, extends the map to $\mathbb{R}$ by the theorem of Tietze, and restricts it to $I$. This is the idea of Lebesgue's curve, with the extension in place of the linear pieces. Mathlib has no Hilbert curve, no Peano continua and no invariance of domain. Its `IsAntichain.sperner` is Sperner's theorem on families of sets, not the lemma of Section 1.6.

## Other books

Nadler [@nadler1992] gives a full course on continua, with Peano continua, the Hahn-Mazurkiewicz theorem, arcs and dendrites. Dudák and Vejnar follow the proof of his Theorem 8.23 and cite his result 8.22 for the arc theorem of Section 1.4 [@dudak2023]. Hurewicz and Wallman [@hurewicz1941] is the classic account of the dimension of separable metric spaces, and Engelking [@engelking1978] treats the three dimension functions of the next chapters. Van Mill [@vanmill2001] treats absolute retracts, the Hilbert cube and infinite-dimensional examples.
