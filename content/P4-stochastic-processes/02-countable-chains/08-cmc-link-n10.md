---
title: "Link: stationary chains in N10"
---

This section compares Section 2.6 with the ergodic theory of N10. Nothing later depends on it.

## Stationary chains as dynamical systems {#sec:cmc-stationary-shift link=N10}

N10 studies a continuous map $f$ of a compact metric space $X$, and the Birkhoff averages $A_n \varphi(x)$ of a function $\varphi$ along the orbit of $x$ (@def:erg-birkhoff-average). A chain on a finite set $S$ with at least two states gives such a map. Let $X = S^{\mathbb{N}}$ be the space of paths, with the distance $2^{-k}$ between two paths that first differ at the time $k$. This space is compact. The shift $\theta(\omega)_n = \omega_{n+1}$ is continuous, and $\theta^k \omega$ is the path from the time $k$ on. For $\varphi(\omega) = f(\omega_0)$, the Birkhoff average $A_n \varphi(\omega)$ is the time average $\frac1n \sum_{k<n} f(\omega_k)$ of @thm:cmc-ergodic.

Let $\pi$ be a stationary law. Under $\mathbb{P}_\pi$ the path from the time $1$ on is a chain with the initial law $\pi P = \pi$, so $\theta$ does not change the law $\mathbb{P}_\pi$ on $X$. So $J(\varphi) = \int \varphi \, d\mathbb{P}_\pi$ is an invariant integral of $\theta$ (@def:erg-invariant-integral). The shift has many others. The point mass at a constant path $(x, x, \ldots)$ is one, and so is the law $\mathbb{P}_\nu$ of each other chain on $S$ with a stationary law $\nu$. So the shift is not uniquely ergodic (@def:erg-uniquely-ergodic), and its averages do not converge uniformly. For the rain chain the path with no wet day has the wet fraction $0$, but this path has the probability $0$ under $\mathbb{P}_\pi$. The ergodic theorem for chains holds for almost every path, not for every path.

N10 states Birkhoff's pointwise ergodic theorem in its link to N6. It gives the convergence of $A_n \varphi$ almost surely under $\mathbb{P}_\pi$ for each integrable function $\varphi$ of the whole path, to a limit that $\theta$ does not change. The excursion proof of @thm:cmc-ergodic treats only functions of one state, or of a few consecutive states as in @exr:cmc-pairs. In return it allows every initial law, not only $\pi$, and it shows that the limit is the constant $\pi(f)$. In the words of N10, $\mathbb{P}_\pi$ is ergodic for the shift when the chain is irreducible. Kac's formula @eq:cmc-kac is the case of Kac's lemma in that link for the set of the paths with $\omega_0 = x$, whose mass is $\pi(x)$.

The theorem of Krylov and Bogolyubov (@thm:erg-krylov-bogolyubov) gives an invariant integral of the shift for each chain on a finite set, as a limit of averages along orbits. For a chain on an infinite countable set the space of paths is not compact, and this fails. The reflected walk with $p > \frac12$ drifts to infinity, the averages of the laws of $X_0, \ldots, X_{n-1}$ give each state a mass that tends to $0$, and no stationary law exists. Positive recurrence is the condition that keeps the mass on $S$.
