---
title: Notes
---

## History

Hopf and Rinow proved their theorem in 1931 for surfaces [@hopfrinow1931]. Cohn-Vossen carried it over to more general metric spaces in the paper [@cohnvossen1936]. Bishop's notes [@bishop2013, Section 8] trace the short proof from the geodesics of one point to de Rham's paper [@derham1952]. Myers and Steenrod studied the group of all maps that keep distances [@myerssteenrod1939]. Nomizu and Ozeki made each metric complete by a factor [@nomizuozeki1961]. The theorem on local isometries is also named after Ambrose [@ambrose1956].

## Where it goes

Most theorems of the next chapters start with the words "let $M$ be complete". Chapter 7 shows that a complete manifold with a positive lower bound for $\operatorname{Ric}$ is compact. Chapter 8 uses @thm:hori-covering to show that $\exp_p$ is a covering map for $K \le 0$. It also uses the geodesics of @exr:hori-deck as the axes of isometries. Chapter 10 finds the complete manifolds of constant curvature, and Chapter 12 uses rays and lines on manifolds with $\operatorname{Ric} \ge 0$. G17 studies length spaces that are not manifolds.

## Other books

[@lee2018, Chapter 6] and [@docarmo1992, Chapter 7] prove the theorem of Hopf and Rinow close to the way of Section 6.3. [@petersen2016, Section 5.7] treats completeness and rays. For length spaces see [@bridsonhaefliger1999, Chapter I.3].

Mathlib has the class `ProperSpace` for metric spaces with compact closed balls, and coverings as `IsCoveringMap`. With `IsRiemannianManifold` it can say that a distance comes from a metric. It does not yet have the theorem of Hopf and Rinow [@mathlib2026].
