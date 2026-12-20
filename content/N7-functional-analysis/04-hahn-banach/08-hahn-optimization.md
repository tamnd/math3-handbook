---
title: "Link: separation in optimization"
---

The volume on optimization proves the separation theorems in $\mathbb{R}^n$ and builds the duality of convex programs on them. This section compares its proofs with the proofs of this chapter, and it shows what changes in infinite dimension. The later chapters do not depend on it.

## Separation in $\mathbb{R}^n$ and in normed spaces {#sec:hahn-link-c4 link=C4}

C4, Chapter 1, separates a point $y$ from a nonempty closed convex set $C$ in $\mathbb{R}^n$ by the nearest point $x = P_C(y)$ (@thm:cvxs-separation). The normal of the [[separating-hyperplane|separating hyperplane]] is $y - x$. This is @cor:hahn-closed-convex in $\mathbb{R}^n$, and @alg:hahn-separate uses the same idea. In a Hilbert space the nearest point of Chapter 2 gives the same proof. A general normed space need not have nearest points, as @ex:bsp-no-nearest shows in $c_0$, and the Minkowski functional takes their place.

C4 also separates any two nonempty disjoint convex sets in $\mathbb{R}^n$, not strictly, with no condition of openness or closedness (@prop:cvxs-disjoint-separation). In infinite dimension this fails. The dense subspace $c_{00}$ of $\ell^2$ and a point outside it are disjoint and convex, but no closed hyperplane separates them (@ex:hahn-dense-subspace). In $\mathbb{R}^n$ a nonempty convex set has interior points relative to its affine span, and C4 uses them. In infinite dimension we need an interior point in the set itself, as in @thm:hahn-separation-open.

The [[supporting-hyperplane|supporting hyperplane]] theorem of C4 (@thm:cvxs-supporting) has the same form in a normed space, for a convex set $C$ with an interior point. If $x_0$ is a boundary point of $C$, apply @thm:hahn-separation-open to the interior of $C$ and the set $\{ x_0 \}$. The interior of a convex set is convex, and the closed hyperplane $f = f(x_0)$ supports $C$ at $x_0$. The norming functionals of @thm:hahn-norming are the supporting hyperplanes of a ball.

C4 proves Farkas's lemma (@thm:cvxs-farkas) by separating $b$ from the cone $\{ A x : x \ge 0 \}$. This cone is closed (@prop:cvxs-cone-closed), and the proof depends on it. So Farkas's lemma is @cor:hahn-closed-convex, applied to the closed convex cone $\{ A x : x \ge 0 \}$ in $\mathbb{R}^m$ and the point $b$. In infinite dimension the image of a closed cone under a bounded operator need not be closed, and the lemma can fail. On $\ell^2$, let $T x = (x_k/k)_k$ and $b = (1/k)_k$. The equation $T x = b$ with $x \ge 0$ needs $x = \mathbf{1}$, which is not in $\ell^2$. The other system asks for a $y$ with $T^* y = (y_k/k)_k \ge 0$ and $\langle b, y \rangle < 0$. But $T^* y \ge 0$ forces $y \ge 0$, and then $\langle b, y \rangle = \sum_k y_k/k \ge 0$. So neither system has a solution.

The duality theorem of linear programming (@thm:lpsx-duality) rests on Farkas's lemma. The strong duality theorem for convex programs (@thm:ldual-strong-duality) assumes the [[slater-condition|Slater condition]]: some feasible point has $g_i < 0$ for all $i$. In the proof, this point gives one of the two convex sets an interior point, so that the separation is not trivial. Programs in infinite dimension, such as problems of optimal control in $L^2$, use the same argument with @thm:hahn-separation-open in place of the separation of C4. [[fenchel-duality|Fenchel duality]] (@thm:ldual-fenchel) carries over in the same way, when one of the two functions is continuous at a point where the other is finite. C17 Convex Analysis builds on this chapter: it starts from separation in infinite dimension and develops convex conjugates, subdifferentials and Fenchel duality.

::: check chk:hahn-link-c4
1. Let $A$ be an $m \times n$ matrix and $b \notin \{ A x : x \ge 0 \}$. Use @cor:hahn-closed-convex to find a $y \in \mathbb{R}^m$ with $A^T y \ge 0$ and $\langle b, y \rangle < 0$.
2. For the operator $T x = (x_k/k)_k$ on $\ell^2$, show that the range of $T$ is dense in $\ell^2$ but not closed.
3. Does the separation of two disjoint convex sets in $\mathbb{R}^n$ need an interior point in one of them?
:::
