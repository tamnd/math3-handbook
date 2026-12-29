---
title: Summary
---

- A homotopy is a family of paths. An inverse with two homotopies gives a bi-invertible map and back (@lem:eqvt-biinv-inverse), but for $\mathrm{id}_A$ it can carry a family of loops.
- A contractible type has a center and a contraction. Singleton types, retracts of contractible types and sums of contractible types over a contractible base are contractible (@prop:eqvt-singleton, @prop:eqvt-retract-contractible, @prop:eqvt-sigma-contractible).
- The homotopy fiber $\mathrm{fib}_f(b)$ collects the points over $b$ with a path (@def:eqvt-fibre). The fibers of a projection are the values of the family, and the fibers of a map fill its domain (@prop:eqvt-fibre-projection, @prop:eqvt-total-fibres).
- A half adjoint equivalence adds the triangle law (@def:eqvt-half-adjoint). Each inverse with two homotopies becomes one by a change of the second homotopy (@thm:eqvt-adjointify).
- Half adjoint equivalences have contractible fibers, and contractible maps are bi-invertible (@thm:eqvt-contractible-fibres). So the three definitions give each other. That they are equivalent types waits for Chapter 4.
- Equivalences satisfy two out of three (@prop:eqvt-two-of-three), act on $\Sigma$ in the base and on $+$ (@prop:eqvt-type-formers), and act on path types (@thm:eqvt-ap-equivalence). On $\Pi$ in the base they give only pointwise paths without function extensionality.
- A family of maps consists of equivalences exactly when its total map is an equivalence (@thm:eqvt-total).
- A family over $A$ with a point over $a$ has a contractible total space exactly when the maps from $a = x$ are equivalences. It is contractible also exactly when the family has based path induction up to a path (@thm:eqvt-fundamental-identity).
- A square is a pullback square exactly when its maps on fibers are equivalences (@prop:eqvt-pullback-fibres), and pullback squares paste (@prop:eqvt-pullback-paste).
- No proof of this chapter uses function extensionality or univalence without saying so. Function extensionality occurs only as a named hypothesis, in the remark after @prop:eqvt-type-formers and in @exr:eqvt-qinv-id.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathrm{singl}(a)$ | the singleton type $\sum_{x : A} (a = x)$ of the paths from $a$ | @sec:eqvt-contractible |
| $\mathrm{fib}_f(b)$ | the homotopy fiber of the map $f$ over the point $b$ | @sec:eqvt-fibres |
| $\mathrm{isHAE}(f)$ | the type of half adjoint equivalence data on the map $f$ | @sec:eqvt-adjoint |
| $\mathrm{isContrMap}(f)$ | the type of contractions of all fibers of the map $f$ | @sec:eqvt-adjoint |
| $\mathrm{tot}(g)$ | the total map of a family of maps $g$ | @sec:eqvt-families |
| $A \times_C B$ | the homotopy pullback of two maps into $C$ | @sec:eqvt-pullbacks |
