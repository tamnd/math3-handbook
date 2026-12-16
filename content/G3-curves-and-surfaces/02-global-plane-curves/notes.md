---
title: Notes
---

## History

The isoperimetric inequality is the oldest result of the chapter. Adolf Hurwitz gave the proof with Fourier series in 1902 [@hurwitz1902] (@exr:gpc-wirtinger, @exr:gpc-hurwitz-paper). He proved the inequality first for convex curves, and then for all rectifiable closed curves, with equality only for the circle. The proof of @thm:gpc-isoperimetric compares the curve with a circle between two parallel lines. It follows Erhard Schmidt, as in [@docarmo2016, Section 1-7].

Syamadas Mukhopadhyaya proved in 1909 that a convex closed curve has at least four vertices [@mukhopadhyaya1909]. Adolf Kneser extended the theorem to all simple closed curves in 1912. Robert Osserman gave the short proof with the smallest enclosing circle in 1985 [@osserman1985] (@exr:gpc-four-vertex-survey). The converse was proved by Herman Gluck in 1971 for curvature functions that are positive. Björn Dahlberg proved it in general in 1997. He died in January 1998, and his paper was published in 2005 [@dahlberg2005]. The survey of DeTurck, Gluck, Pomerleano and Vick tells this story [@deturck2006].

Werner Fenchel proved in 1929 that a closed space curve has total curvature at least $2\pi$, with equality only for plane convex curves [@fenchel1929]. István Fáry in 1949 and John Milnor in 1950 proved independently that a knotted curve has total curvature more than $4\pi$ [@fary1949; @milnor1950].

Heinz Hopf published his proof of the theorem of turning tangents in 1935 [@hopf1935] (@exr:gpc-hopf-paper). He credits the theorem to Riemann and names G. N. Watson for the first explicit statement with a proof, in 1916. The secant map of @lem:gpc-secant and the start at a lowest point are Hopf's. Hassler Whitney proved in 1937 that the rotation index is the only invariant of regular homotopy [@whitney1937] (@exr:gpc-whitney-paper). He says that W. C. Graustein suggested the theorem and its proof, so it carries both names.

## Where it goes

Chapter 8 defines the geodesic curvature of a curve on a surface, the analogue of $\kappa_s$. Chapter 9 carries the theorem of turning tangents to a curvilinear polygon in a surface patch. There the integral of the geodesic curvature and the exterior angles add up to $2\pi$ minus the integral of the Gauss curvature. This is the local Gauss-Bonnet theorem, and @thm:gpc-hopf-piecewise is its flat case. Chapter 10 makes the sum over a whole surface into the Euler characteristic. The rotation index and the winding number are degrees of maps to a circle, and topology generalizes them to the degree of a map between closed manifolds.

## Other books

[@docarmo2016, Section 1-7] states the theorem of turning tangents and proves the isoperimetric inequality, with Schmidt's proof, and the four vertex theorem for convex curves. [@pressley2010, Chapter 3] proves the isoperimetric inequality with Wirtinger's inequality, as in @exr:gpc-wirtinger, and the four vertex theorem. Mathlib has the integrals `integral_cos` and `integral_sin` of @exr:gpc-lean, but it has no curvature of curves and no rotation index [@mathlib2026].
