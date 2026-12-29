---
title: Summary
---

- Paths compose and invert by path induction (@def:pths-concatenation). Here $p \bullet \mathrm{refl} \equiv p$ holds by definition, and $\mathrm{lu}$ and $\mathrm{assoc}$ are paths (@pit:pths-book-concatenation). They satisfy the pentagon (@prop:pths-pentagon), and paths cancel (@prop:pths-cancel).
- Maps act on paths (@prop:pths-ap-laws, @def:pths-apd). A homotopy is a family of paths, not a path (@def:pths-homotopy), and it has a naturality square (@prop:pths-naturality, @cor:pths-homotopy-id).
- Transport respects composites (@prop:pths-transport-laws). A path over a path lies in the last fiber (@def:pths-over). In a family of paths, transport conjugates (@thm:pths-transport-paths).
- A path in a $\Sigma$-type is a path with a path over it (@thm:pths-sigma-paths). Transport of a function conjugates it (@prop:pths-transport-functions).
- Loop spaces (@def:pths-pointed, @def:pths-loops), whiskering (@def:pths-whiskering) and the horizontal composites (@lem:pths-interchange) prove that 2-loops commute (@thm:pths-eckmann-hilton, @prop:pths-eckmann-hilton-sets).
- Codes compute identity types in six steps (@def:pths-codes, @lem:pths-encode-decode), for sums (@thm:pths-coproduct) and for $\mathbb{N}$ (@prop:pths-nat-codes).
- An action groupoid has the orbits as components and the stabilizers as loop groups (@prop:pths-action-groupoid). It is a picture and proves no theorem of type theory.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $p \bullet q$ | the concatenation of the paths $p$ and $q$, first $p$ then $q$ | @sec:pths-concatenation |
| $p^{-1}$ | the inverse of the path $p$ | @sec:pths-concatenation |
| $\mathrm{lu}_q$ | the left unit law $\mathrm{refl} \bullet q = q$ | @sec:pths-concatenation |
| $\mathrm{assoc}_{p,q,r}$ | the associativity path $p \bullet (q \bullet r) = (p \bullet q) \bullet r$ | @sec:pths-concatenation |
| $\mathrm{ap}_f(p)$ | the action of the function $f$ on the path $p$ | @sec:pths-action |
| $\mathrm{apd}_f(p)$ | the dependent action of $f$ on the path $p$ | @sec:pths-action |
| $f \sim g$ | the type of homotopies from $f$ to $g$ | @sec:pths-action |
| $p_*(u)$ | the transport of $u$ along $p$ | @sec:pths-transport |
| $(u =^P_p v)$ | the type of paths over $p$ from $u$ to $v$ in the family $P$ | @sec:pths-transport |
| $A \simeq B$ | the type of equivalences from $A$ to $B$ | @sec:pths-sigma |
| $\mathrm{pair}^{=}$ | the map from a path and a path over it to a path in a $\Sigma$-type | @sec:pths-sigma |
| $\mathcal{U}_\bullet$ | the type of pointed types | @sec:pths-loops |
| $\Omega(A, a)$ | the loop space of the pointed type $(A, a)$ | @sec:pths-loops |
| $\Omega^n(A, a)$ | the $n$-th loop space of $(A, a)$ | @sec:pths-loops |
| $\Omega(f)$ | the pointed map of loop spaces of a pointed map $f$ | @sec:pths-loops |
| $\alpha \bullet_r r$ | the right whiskering of the 2-path $\alpha$ by the path $r$ | @sec:pths-loops |
| $q \bullet_l \beta$ | the left whiskering of the 2-path $\beta$ by the path $q$ | @sec:pths-loops |
| $\alpha \star \beta$ | the horizontal composite of the 2-paths $\alpha$ and $\beta$ | @sec:pths-loops |
| $\alpha \star' \beta$ | the second horizontal composite of the 2-paths $\alpha$ and $\beta$ | @sec:pths-loops |
| $X /\!\!/ G$ | the action groupoid of a group $G$ that acts on a set $X$ | @sec:pths-groupoid-models |
