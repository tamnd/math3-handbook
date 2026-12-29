---
title: Notes
---

## History

Nesterov and Nemirovski introduced self-concordant barriers [@bubeckeldan2015, Section 1], and they built the universal barrier of a convex domain with the parameter $O(n)$ [@nemirovski1996, Section 16.2.1]. Güler showed that on a proper cone the universal barrier is $\log n!$ plus the logarithm of the Laplace transform of the dual cone [@guler1996; @bubeckeldan2015, Section 2.1]. Bubeck and Eldan defined the entropic barrier as a conjugate of this logarithm [@bubeckeldan2015, Section 3]. They proved the parameter $(1 + \varepsilon_n) n$ with $\varepsilon_n \le 100 \log(n)/n$ for each convex body in $\mathbb{R}^n$ with $n \ge 80$ [@bubeckeldan2015, Theorem 1]. They also showed that on a proper cone the universal barrier has the parameter $n$, so that each convex body has an $(n + 1)$-barrier [@bubeckeldan2015, Section 2.1]. Their bound for third moments is our @lem:scbr-third-moment; they prove it by localization, and we compare with an exponential density. Chewi proved that the entropic barrier of each convex body has the parameter $n$ [@chewi2023]. Lee and Yue proved the same for the universal barrier of each convex domain with no line [@leeyue2021].

## Where it goes

Chapter 12 follows the central path of a conic program with the barriers of this chapter. From a decrement of at most $\frac19$, the parameter $t$ of the path can grow by the factor $1 + \frac{5}{36}/(\frac19 + \sqrt\nu)$ per Newton step, so the gap reaches $\varepsilon$ after $O(\sqrt\nu \log(\nu/\varepsilon))$ steps. A small parameter thus means a fast method, and @sec:scbr-lower-bounds says how small it can be. The barriers of @sec:scbr-entropic exist for each set, but their gradients are integrals, and for most sets nobody can compute them exactly. Güler and Tunçel studied the least parameter for homogeneous cones [@gulertuncel1998].

## Other books

Nesterov and Nemirovski's monograph is the first full account of self-concordant barriers and their calculus [@nesterov1994]. Nesterov's lectures treat self-concordant functions, barriers and path-following in one chapter [@nesterov2018]. Renegar develops the theory from the local inner products of a barrier [@renegar2001]. Nemirovski's lecture notes are free, and they give the universal barrier with its proof [@nemirovski1996].
