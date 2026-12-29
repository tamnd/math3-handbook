---
title: Notes
---

## History

Alexandrov, Kopteva and Kutateladze give the facts of this paragraph in their survey [@alexandrovkoptevakutateladze2005]. They state the theorem for polytopes of @thm:mnkp-polytopes with the name of Minkowski, and they list his paper of 1897 on convex polyhedra and his paper of 1903 on volume and surface area [@minkowski1903]. They say that A. D. Alexandrov, and independently W. Fenchel and B. Jessen, introduced the surface area measure in 1938. They also say that Alexandrov first proved the general theorem in the form of @thm:mnkp-general and @thm:mnkp-uniqueness. They quote Grünbaum: Blaschke first described the sum of @def:mnkp-blaschke-sum for smooth bodies, and the sum of polytopes is implicit in the work of Minkowski. Their example of two tetrahedra has a Minkowski sum with 14 faces and a Blaschke sum with 8 faces. We did not open the papers of Minkowski, Alexandrov, Fenchel and Jessen, Blaschke or Kneser and Süss, so this chapter does not say what they contain.

Klain describes Minkowski's proof for polytopes in two steps [@klain2004]. A linear optimization argument gives a polytope with the given facet data. Then the cases of equality in Minkowski's inequality give its uniqueness up to translation. Sections 11.3 and 11.4 also keep the two steps apart. Section 11.3 uses the case of equality in Minkowski's first inequality, and Section 11.4 finds the polytope as the solution of a problem of maximum. Klain himself proves existence and uniqueness together, by induction on the dimension, with the plane as the first step.

Loftin, Wang and Yang survey the smooth problem [@loftinwangyang2010, Section 1]. They say that Minkowski, Lewy and Alexandrov obtained the existence and uniqueness of generalized solutions. They also say that Nirenberg and Pogorelov independently proved the existence of smooth solutions in the early 1950s. Cheng and Yau then used the a priori estimates of Calabi and Pogorelov for the regularity of the solution [@chengyau1976].

## Where it goes

Chapter 12, on valuations and Hadwiger's theorem, uses @thm:mnkp-cosine and @prop:mnkp-even-polynomials of Section 11.6 in the step of Klain for centrally symmetric bodies. There the support function of a smooth symmetric body is a difference of the support functions of two zonoids, by the cosine transform. The volume G3 asks for a closed convex surface with a given Gauss curvature, and Sections 11.4, 11.5 and 11.8 answer it. The volume G42 on asymptotic convex geometry has G26 as a prerequisite, but it has no folder yet.

A search of the pinned Mathlib for the surface area measure, the cosine transform, zonoids, projection bodies and the Minkowski problem finds none of these words. So @exr:mnkp-lean-triangle proves in Lean only the balance of the edge normals of a triangle.

## Other books

Hug and Weil prove the main results of this chapter in their open notes [@hugweil2011]. We opened the revised version of January 24, 2011. Uniqueness up to translation is their Theorem 3.5.5, and symmetric measures give symmetric bodies in their Corollary 3.5.6. Their Theorem 3.5.7 is the theorem for polytopes, and their Theorem 3.5.8 is the general existence theorem. In Section 3.6 they characterize zonoids by even measures (Theorem 3.6.2), show that projection bodies are zonoids (Corollary 3.6.3), and prove Alexandrov's projection theorem (Corollary 3.6.7). Hug and Weil later wrote a textbook for graduate students on the same subject [@hugweil2020].

The survey [@alexandrovkoptevakutateladze2005] proves the Kneser-Süss inequality only by reference and treats extremal problems for polyhedra with given normals. For the $L_p$ problems, the paper of Hug, Lutwak, Yang and Zhang [@huglutwakyangzhang2005] gives two proofs of existence for polytopes when $p > 1$. The paper of Böröczky, Lutwak, Yang and Zhang [@boroczkylutwakyangzhang2013] gives the subspace concentration condition with its proof.
