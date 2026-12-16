---
title: Summary
---

- Euclid's postulates hold in the rational plane, where the two circles of his first proposition do not meet (@ex:hax-rational-plane). Playfair's axiom says that through a point off a line there is at most one parallel (@def:hax-playfair).
- An incidence geometry has points and lines with the axioms I1 to I3 (@def:hax-incidence-geometry), and a model is a structure in which the axioms hold (@def:hax-model). The Fano plane has no parallels (@prop:hax-fano-no-parallels), so Playfair's axiom does not follow from I1 to I3 (@prop:hax-parallels-independent).
- The axioms of order B1 to B4 and Pasch's axiom (@def:hax-betweenness, @def:hax-pasch) give plane separation: each line cuts the plane into two sides (@thm:hax-plane-separation). A ray from the vertex into the interior of an angle meets the opposite segment (@thm:hax-crossbar).
- The axioms of congruence C1 to C6 end with SAS (@def:hax-congruence), and a Hilbert plane satisfies the axioms of incidence, order and congruence (@def:hax-hilbert-plane). In a Hilbert plane the base angles of an isosceles triangle are equal, ASA and SSS hold, and an exterior angle is greater than each opposite interior angle (@thm:hax-isosceles, @thm:hax-asa, @thm:hax-sss, @thm:hax-exterior-angle).
- With the axiom of Archimedes (@def:hax-archimedes), the angle sum of each triangle is at most $180$ (@thm:hax-saccheri-legendre). Playfair's axiom holds exactly when the angle sum is $180$, when a rectangle exists, and when two triangles are similar and not congruent (@thm:hax-parallel-equivalents).
- The Cartesian plane is a Hilbert plane with Playfair's axiom (@thm:hax-cartesian-model), and with the axioms of Archimedes and completeness it is the only model (@thm:hax-categorical). The rational plane is not a Hilbert plane (@ex:hax-rational-not-hilbert), and the taxicab plane shows that SAS is independent (@prop:hax-taxicab-sas).
- The plane over a finite field with $q$ elements is a finite affine plane with $q^2$ points (@prop:hax-plane-over-field). In each finite affine plane there is an order $n$ with $n$ points on each line and $n^2$ points in all (@prop:hax-finite-affine-counts). @alg:hax-check-axioms tests the axioms of a finite structure.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\ell \parallel m$ | the lines $\ell$ and $m$ are parallel | @sec:hax-incidence |
| $\angle BAC$ | the angle with vertex $A$ and the rays $AB$ and $AC$ | @sec:hax-betweenness |
| $AB \cong CD$ | two segments, angles or triangles are congruent | @sec:hax-congruence |
| $d_T(P, Q)$ | the taxicab distance of the points $P$ and $Q$ | @sec:hax-cartesian |
