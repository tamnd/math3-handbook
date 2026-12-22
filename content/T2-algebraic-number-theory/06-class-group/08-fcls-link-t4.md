---
title: "Link: rational points on elliptic curves"
---

This section is for the readers of T4 Elliptic Curves. The later chapters do not depend on it. T4 proves Mordell's theorem in full for curves with a rational point of order $2$. In the general case it uses two facts of algebraic number theory without proof. One of them is @thm:fcls-finite.

## The weak Mordell-Weil theorem {#sec:fcls-link-weak link=T4}

Let $E$ be an elliptic curve over a number field $K$, given by $y^2 = (x - e_1)(x - e_2)(x - e_3)$ with $e_i \in \mathcal{O}_K$. The weak Mordell-Weil theorem says that $E(K)/mE(K)$ is finite for every $m \geq 2$ (@thm:mord-weil, part (a)). For $m = 2$ the proof maps a point $(x, y)$ to the classes of $x - e_1$ and $x - e_2$ in $K^\times/K^{\times2}$. T4 states that this map is injective on $E(K)/2E(K)$, with a suitable definition at the points of order $2$. Its values are classes of numbers $\alpha$ with $v_{\mathfrak{p}}(\alpha)$ even for all primes $\mathfrak{p}$ outside a finite set $S$, the primes that divide $2\Delta$. So it remains to show that the group of these classes is finite.

Enlarge $S$ by finitely many primes whose classes generate $\operatorname{Cl}(K)$. This makes the group larger, and it is enough to show that the larger group is finite. By @prop:fcls-s-integers the ring $R = \mathcal{O}_{K,S}$ is a principal ideal domain. Let $\alpha \in K^\times$ have even valuations outside $S$. Then $\alpha R = J^2$ for a fractional ideal $J = \beta R$ of $R$. So $\alpha = u\beta^2$ with a unit $u$ of $R$, and $\alpha$ and $u$ have the same class. So every class of our group comes from $R^\times/R^{\times2}$. By a theorem of Chapter 7 the group $R^\times$ is finitely generated, so $R^\times/R^{\times2}$ is finite.

So the finiteness of the class group enters through one sentence: finitely many primes in the denominators make all ideals principal. For general $m$ the proof has the same form over the field of the $m$-torsion points [@silverman2009, Section VIII.1].
