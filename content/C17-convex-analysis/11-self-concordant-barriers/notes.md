---
title: Notes
---

## History

Nesterov and Nemirovski introduced self-concordant barriers [@bubeckeldan2015, Section 2]. They built the universal barrier of a convex domain, with the parameter $O(n)$ [@nemirovski1996, Section 16.2.1]. Bubeck and Eldan report that Güler showed that on a proper cone the universal barrier is $\log n!$ plus the logarithm of the Laplace transform of the dual cone [@bubeckeldan2015, Section 2.1]. We did not open the paper of Güler [@guler1996]. Bubeck and Eldan defined the entropic barrier as a conjugate of this logarithm [@bubeckeldan2015, Section 2.1]. They proved the parameter $(1 + \varepsilon_n) n$ with $\varepsilon_n \le 100 \sqrt{\log(n)/n}$ for each convex body in $\mathbb{R}^n$ with $n \ge 80$ [@bubeckeldan2015, Theorem 1]. They also gave as a new result that on a proper cone the universal barrier has the parameter $n$, so that each convex body has an $(n + 1)$-barrier [@bubeckeldan2015, Section 2.1]. They report that Hildebrand and Fox found these bounds independently, with the canonical barrier. They also report that Güler had conjectured the bound since the mid-1990s [@bubeckeldan2015, Section 2.1 and footnote 1]. Their bound for third moments is our @lem:scbr-third-moment; they prove it by localization, and we compare with an exponential density. Chewi proved that the entropic barrier of each convex body has the parameter $n$ [@chewi2023]. Lee and Yue proved the same for the universal barrier of each proper convex domain, in their terms [@leeyue2021].

## Where it goes

Chapter 12 follows the central path of a conic program with the barriers of this chapter. From a decrement of at most $\frac19$, the parameter $t$ of the path can grow by the factor $1 + \frac{5}{36}/(\frac19 + \sqrt\nu)$ per Newton step. So the gap reaches $\varepsilon$ after $O(\sqrt\nu \log(\nu/\varepsilon))$ steps. A small parameter thus means a fast method, and @sec:scbr-lower-bounds says how small it can be. The barriers of @sec:scbr-entropic exist for each set, but their gradients are integrals, and for most sets nobody can compute them exactly. By its title, the paper of Güler and Tunçel characterizes the barrier parameter of homogeneous cones; we did not open it [@gulertuncel1998].

## Other books

Nesterov and Nemirovski's monograph treats self-concordant barriers and path-following methods for convex programs; we did not open it [@nesterov1994]. Chapter 5 of Nesterov's lectures treats self-concordant functions and barriers, with a path-following method [@nesterov2018]. Renegar's book, *A Mathematical View of Interior-Point Methods in Convex Optimization*, treats general convex programs [@renegar2001]. Nemirovski's lecture notes are free. They state the universal barrier and its parameter $O(n)$ without proof [@nemirovski1996, Section 16.2.1].
