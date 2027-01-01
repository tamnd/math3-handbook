---
title: Lifting a homotopy
---

A covering map $p \colon \tilde{X} \to X$ lifts every homotopy (@thm:covr-homotopy-lifting). Section 1.4 used this to prove that $p_* \colon \pi_n(\tilde{X}) \to \pi_n(X)$ is an isomorphism for $n \ge 2$ (@prop:hhgp-covering). The proof lifts a map of a cube, and it lifts a homotopy of such maps. The fibres of a covering are discrete, and a discrete space has no higher homotopy groups. So the fibres show up only in $\pi_1$ and $\pi_0$.

The Hopf map $\eta \colon S^3 \to S^2$ of @eq:hhgp-hopf-map has circles as its fibres. The points $(z', w')$ of $S^3$ with $[z' : w'] = [z : w]$ are the points $(\lambda z, \lambda w)$ with $|\lambda| = 1$. So $S^3$ is a union of disjoint circles, one over each point of $S^2 = \mathbb{C}P^1$. @fig:fibr-hopf-tori in the opening of this chapter shows some of them.

The map $\eta$ is not a covering, since its fibres are not discrete. But it lifts homotopies too, and the smallest case shows why. Let $U_1 \subseteq S^2$ be the open set of the points $[z : w]$ with $w \ne 0$. The rule
$$ \sigma_1([z : w]) = \frac{(z/w, \, 1)}{|(z/w, \, 1)|} $$
does not depend on the choice of $(z, w)$, and it gives a map $\sigma_1 \colon U_1 \to S^3$ with $\eta \circ \sigma_1 = \mathrm{id}$. Let $\gamma$ be a path in $U_1$, and let $e$ be a point of $S^3$ over $\gamma(0)$. Then $e = \lambda \, \sigma_1(\gamma(0))$ for one $\lambda \in S^1$, and $\tilde{\gamma}(t) = \lambda \, \sigma_1(\gamma(t))$ is a path in $S^3$ that starts at $e$ and lies over $\gamma$. A path that leaves $U_1$ is cut into short pieces. Each piece lies in $U_1$ or in the set $U_0$ where $z \ne 0$, and $U_0$ has the map $\sigma_0([z : w]) = (1, w/z) / |(1, w/z)|$. The pieces are lifted one after the other. Section 2.2 does the same for maps of cubes, and @fig:fibr-lifting shows a homotopy and its lift.

::: figure fig:fibr-lifting {fig=g10-fibr-lifting width=0.9}
A homotopy and its lift. Below, a space $B$ and a homotopy $g_t$ of paths in it, drawn for five values of $t$. Above, a space $E$ with a map $p \colon E \to B$, the vertical projection. The lift $\tilde{g}_0$ of $g_0$ is given (thick curve). The lifts $\tilde{g}_t$ lie over the curves $g_t$, and they start from $\tilde{g}_0$.
:::

What does a map with this lifting property say about the homotopy groups of the total space $E$, the base $B$ and a fibre $F$? Take a map $f \colon (I^n, \partial I^n) \to (S^2, b_0)$ and a point $e_0$ over $b_0$. Section 2.3 lifts $f$ to a map $\tilde{f} \colon I^n \to S^3$ that sends $J^{n-1}$ to $e_0$. The face $I^{n-1}$ of the cube goes to $S^2$ at $b_0$, so $\tilde{f}$ sends it into the fibre $\eta^{-1}(b_0)$, which is a circle. So $\tilde{f}$ is a map of triples, and it gives an element of the relative group $\pi_n(S^3, S^1, e_0)$ of Section 1.5. We show that this gives an isomorphism $\pi_n(S^2) \cong \pi_n(S^3, S^1)$. Then the exact sequence of the pair (@thm:hhgp-pair-sequence) becomes a sequence
$$ \cdots \to \pi_n(S^1) \to \pi_n(S^3) \to \pi_n(S^2) \to \pi_{n-1}(S^1) \to \cdots . $$
Since $\pi_n(S^1) = 0$ for $n \ge 2$, it gives $\pi_n(S^3) \cong \pi_n(S^2)$ for $n \ge 3$ and $\pi_2(S^2) \cong \pi_1(S^1) \cong \mathbb{Z}$.

This chapter builds this tool and uses it. Section 2.2 defines Hurewicz and Serre fibrations and proves that fibre bundles are Serre fibrations. Section 2.3 proves the long exact sequence of a fibration. Section 2.4 applies it to the Hopf bundles, to the groups $SO(n)$ and $U(n)$, and to the Stiefel manifolds. Section 2.5 turns each map into a fibration, up to homotopy equivalence. Section 2.6 moves the fibres along paths. Section 2.7 builds the dual theory of cofibrations and the Puppe sequence, and Section 2.8 builds the fibre sequence. Section 2.9 computes the first homotopy groups of the classical groups, with a Go program that solves the exact sequences.

::: check chk:fibr-opening
1. Find the fibre of $\eta$ over $[1 : 1]$, and show that it is a circle.
2. Lift the path $\gamma(t) = [1 : t]$, $t \in I$, to a path in $S^3$ that starts at $(1, 0)$, and to one that starts at $(i, 0)$.
3. The fibre of $\eta$ is a circle, and $\pi_1(S^1) \cong \mathbb{Z}$. Which group of $S^2$ does the sequence above make isomorphic to $\mathbb{Z}$?
:::
