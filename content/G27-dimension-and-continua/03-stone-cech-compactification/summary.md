---
title: Summary
---

- Compactifications of a space are ordered by maps that fix the space. The Stone-Čech compactification is the largest, and a compactification is a Stone-Čech one exactly when the space is C*-embedded in it (@prop:stch-order, @prop:stch-c-star-criterion).
- Zero sets are closed under finite unions and countable intersections. Two disjoint zero sets are completely separated (@lem:stch-zero-sets).
- The z-ultrafilters of a Tychonoff space $X$, with the closed sets $\hat{Z}$, form a Stone-Čech compactification $\beta_z X$, and each bounded function extends by its limit along the z-ultrafilter (@thm:stch-z-construction).
- In $\beta X$, disjoint zero sets have disjoint closures, and two sets have disjoint closures exactly when they are completely separated. For normal $X$, disjoint closed sets have disjoint closures (@thm:stch-c-star).
- $\beta \mathbb{N}$ is extremally disconnected, and its only convergent sequences are the eventually constant ones (@prop:stch-beta-n-ed, @prop:stch-no-sequences).
- An independent family of $\mathfrak{c}$ subsets of $\mathbb{N}$ gives $2^{\mathfrak{c}}$ free ultrafilters. So $\lvert \beta \mathbb{N} \rvert = \lvert \mathbb{N}^* \rvert = 2^{\mathfrak{c}}$, and $\mathbb{N}^*$ has no isolated point (@thm:stch-beta-n-size).
- The remainder $H^*$ of the half-line is a Hausdorff continuum with $2^{\mathfrak{c}}$ points that contains a closed copy of $\mathbb{N}^*$, and it is not metrizable (@prop:stch-half-line).
- The Wallman space of closed ultrafilters is compact and $T_1$, and it is $\beta X$ exactly when $X$ is normal (@thm:stch-wallman). Each continuous real function on $[0, \omega_1)$ is eventually constant, so $\beta [0, \omega_1) = [0, \omega_1]$ (@thm:stch-omega-one).
- Under the continuum hypothesis, $\mathbb{N}^*$ is the only Parovičenko space, and this description is equivalent to the continuum hypothesis (@sec:stch-set-theory).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $(K, e)$ | a compactification: a compact Hausdorff space $K$ and a dense embedding $e$ | @sec:stch-compactifications |
| $Z(f)$ | the zero set of a continuous function $f$ | @sec:stch-compactifications |
| $\mathcal{Z}(X)$ | the family of the zero sets of $X$ | @sec:stch-z-ultrafilters |
| $p_x$ | the z-ultrafilter of the zero sets that contain $x$ | @sec:stch-z-ultrafilters |
| $\beta_z X$ | the space of the z-ultrafilters on $X$ | @sec:stch-z-ultrafilters |
| $\hat{Z}$, $\hat{A}$ | the z-ultrafilters that contain $Z$; the ultrafilters that contain $A$ | @sec:stch-z-ultrafilters |
| $\bar{f}$ | the extension of a bounded function $f$ to $\beta X$ | @sec:stch-z-ultrafilters |
| $\mathbb{N}^*$ | the remainder $\beta \mathbb{N} \setminus \mathbb{N}$ | @sec:stch-beta-n-size |
| $X_A$ | the pairs $(F, \mathcal{A})$ with $A \cap F \in \mathcal{A}$ | @sec:stch-beta-n-size |
| $H^*$ | the remainder $\beta H \setminus H$ of the half-line $H = [0, \infty)$ | @sec:stch-half-line |
| $wX$ | the Wallman compactification of a $T_1$ space | @sec:stch-wallman |
| $F^w$ | the closed ultrafilters that contain the closed set $F$ | @sec:stch-wallman |
| $W$ | the space $[0, \omega_1)$ of the countable ordinals | @sec:stch-wallman |
