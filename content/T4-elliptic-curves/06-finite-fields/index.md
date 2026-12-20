---
title: Curves over finite fields and Hasse's bound
---

Over the field $\mathbb{F}_{101}$ the curve $y^2 = x^3 + x + 1$ has 104 affine points and the point $O$, so 105 points in all (@fig:ecff-opening). A random choice of $x$ gives a square $x^3 + x + 1$ about half the time, and then two points. So we expect about $p + 1$ points over $\mathbb{F}_p$, and 105 is close to $102$.

::: figure fig:ecff-opening {fig=t4-ecff-opening width=0.8}
The 104 affine points of $y^2 = x^3 + x + 1$ over $\mathbb{F}_{101}$, drawn in the grid $0 \le x, y \le 100$. The picture is symmetric about the line $y = 50.5$, since $(x, y)$ and $(x, 101 - y)$ lie on the curve together. The point $(0, 1)$ is marked.
:::

How close? Helmut Hasse proved in 1933 that the error is at most $2\sqrt{p}$. Here $2\sqrt{101} \approx 20.1$ and the error is 3. Emil Artin had guessed the bound in his thesis of 1924, from many examples. The proof uses the map $(x, y) \mapsto (x^p, y^p)$ on the points over the algebraic closure. It is a homomorphism of the group, and the points over $\mathbb{F}_p$ are the points it fixes.

The same map gives the points over every extension $\mathbb{F}_{p^n}$ from the one number $p + 1 - \#E(\mathbb{F}_p)$. It makes the zeta function of the curve a rational function, and Hasse's bound becomes the analogue of the Riemann hypothesis. The chapter also finds the shape of the group: a product of at most two cyclic groups.

## Goals

After this chapter you can:

- count the points of a curve over $\mathbb{F}_p$ with the Legendre symbol;
- prove that the Frobenius map is a homomorphism whose fixed points are $E(\mathbb{F}_q)$;
- prove Hasse's bound from the degree of $\varphi - 1$, with the degree facts of Chapter 9 taken on credit;
- find the order of a point by baby steps and giant steps in the Hasse interval;
- decide whether a curve is supersingular, and prove it for $y^2 = x^3 - x$ and $y^2 = x^3 + 1$;
- compute $\#E(\mathbb{F}_{p^n})$ and the zeta function from $\#E(\mathbb{F}_p)$.

## Prerequisites

From Chapter 2 you need [[elliptic-curve-field|elliptic curves over a field]] (@def:glaw-elliptic-curve), the group law (@thm:glaw-group-law) and the addition formulas (@prop:glaw-formulas). From Chapter 3 you need the torsion subgroup $E[n]$ (@def:tors-torsion-point) and reduction modulo $p$ (@def:tors-reduction). From A5 you need the [[frobenius-automorphism|Frobenius automorphism]] (@def:ffld-frobenius) and the subfields of the algebraic closure of $\mathbb{F}_p$ (@prop:aclo-fpbar). From A3 you need finite abelian groups (@thm:fab-structure). From T1 you need the [[legendre-symbol|Legendre symbol]] (@def:qres-legendre, @thm:qres-euler-criterion) and [[baby-step-giant-step|baby steps and giant steps]] (@alg:ord-bsgs).
