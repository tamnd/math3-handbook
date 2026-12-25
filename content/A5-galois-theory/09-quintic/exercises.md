---
title: Exercises
---

::: exercise exr:quin-x5-6x-3-roots {level=1}
Show that $x^5 - 6x + 3$ has exactly three real roots, and find an interval of length 1 with integer ends around each.
:::

::: exercise exr:quin-x5-5x-12-irreducible {level=1}
Is $f = x^5 - 5x + 12$ irreducible over $\mathbb{Q}$? Eisenstein's criterion does not apply to $f$ at any prime. Compute $f(x - 2)$ and apply it there.
:::

::: exercise exr:quin-which-transpositions {level=1}
1. For which of the ten transpositions $\tau$ of $S_5$ do $(1\ 2\ 3\ 4\ 5)$ and $\tau$ generate $S_5$?
2. Show that $(1\ 2\ 3\ 4\ 5\ 6)$ and $(1\ 4)$ do not generate $S_6$. (Find three pairs of points that every element of the group maps to pairs of the same set.)
:::

::: exercise exr:quin-conjugation-type {level=1}
Let $f \in \mathbb{Q}[x]$ be separable of degree 5, with $r$ real roots. Show that $r$ is 1, 3 or 5, and give the cycle type of complex conjugation on the roots in each case.
:::

::: exercise exr:quin-x5-6x-3-group {level=2}
Prove that the Galois group of $x^5 - 6x + 3$ over $\mathbb{Q}$ is $S_5$. What is the degree of its splitting field?
:::

::: exercise exr:quin-s4-not-generated {level=2}
1. Show that $(1\ 2\ 3\ 4)$ and $(1\ 3)$ generate a group of order 8 in $S_4$, the symmetries of a square with vertices $1, 2, 3, 4$ in order.
2. Show that $(1\ 2\ 3\ 4)$ and $(1\ 2)$ generate $S_4$.
3. Which step of the proof of @prop:quin-cycle-transposition fails in part 1?
:::

::: exercise exr:quin-x5-x-1 {level=2}
Let $f = x^5 - x - 1$.

1. Show that $f$ has exactly one real root.
2. Explain why the proof of @thm:quin-example gives no transposition for $f$.
3. Modulo 2, check that $f = (x^2 + x + 1)(x^3 + x^2 + 1)$. Since $f$ is squarefree mod 2, Dedekind's theorem (@thm:cgal-dedekind) then gives an element of the group with cycle type $(2, 3)$. Assuming this and that $f$ is irreducible, show that the group of $f$ is $S_5$.
:::

::: exercise exr:quin-x5-2-two-roots {level=2}
Let $\alpha = \sqrt[5]{2}$ and $\zeta = e^{2\pi i/5}$. Show that $\mathbb{Q}(\alpha, \alpha\zeta)$ is the splitting field of $x^5 - 2$, of degree 20. Which roots does an automorphism that fixes $\alpha$ and $\alpha\zeta$ fix? Compare with @thm:quin-galois-prime.
:::

::: exercise exr:quin-cos11 {level=2}
Let $\zeta = e^{2\pi i/11}$ and $c = \zeta + \zeta^{-1}$. Using $1 + \zeta + \dots + \zeta^{10} = 0$, show that $c^5 + c^4 - 4c^3 - 3c^2 + 3c + 1 = 0$. Deduce that this quintic is irreducible over $\mathbb{Q}$, given that $[\mathbb{Q}(\zeta) : \mathbb{Q}] = 10$.
:::

::: exercise exr:quin-septic {level=2}
Let $f = x^7 - 18x^5 + 24x^3 + 128x - 2$ and $g = f + 2$. Check that $g(\pm 1) = \pm 135$, $g(\pm 3) = \mp 1155$ and $g(\pm 5) = \pm 25515$. Deduce that $f$ has at least five real roots, and that $f$ is irreducible. Given that $f$ has exactly five real roots, what is its Galois group?
:::

::: exercise exr:quin-compute-search {level=2 compute=true}
Use `RealRoots`, `Eisenstein` and `Search` of the package `examples/A5/quintic`.

1. Count the real roots of $x^5 - 4x + 2$, $x^5 - x - 1$ and the septic of @exr:quin-septic by Sturm sequences.
2. Run `Search(20)`. It lists the $x^5 + ax + b$ with $\lvert a\rvert, \lvert b\rvert \le 20$ that are Eisenstein at some prime and have exactly three real roots. How many are there? Why does each have group $S_5$?
3. Without the Eisenstein condition, how many of these trinomials have three real roots? Is each of them irreducible?
:::

::: exercise exr:quin-lean-s5 {level=2 lean=true}
Mathlib proves that $S_n$ is not solvable for $n \ge 5$ in the lemma `Equiv.Perm.not_isSolvable`, which takes a type $X$ and a proof of $5 \le \#X$ as a cardinal. Use it to prove the following.

```lean
example (n : ℕ) (hn : 5 ≤ n) : ¬ Group.IsSolvable (Equiv.Perm (Fin n)) := by
  sorry
```
:::

::: lean exr:quin-lean-s5
:::

::: exercise exr:quin-transitive-transposition {level=3}
Let $p$ be a prime and $G \subseteq S_p$ a transitive subgroup that contains a transposition. Show that $G = S_p$. (Write $i \sim j$ when $i = j$ or $(i\ j) \in G$. Show that $\sim$ is an equivalence relation, that $G$ permutes its classes, and that the classes have equal size.)
:::

::: exercise exr:quin-cycle-gcd {level=3}
Let $n \ge 2$, $\sigma = (1\ 2\ \dots\ n)$ and $1 \le a < b \le n$. Show that $\sigma$ and $(a\ b)$ generate $S_n$ exactly when $\gcd(b - a, n) = 1$.
:::

::: exercise exr:quin-solvable-prime {level=3}
Let $p$ be a prime and $G \subseteq S_p$ a solvable transitive subgroup.

1. Let $N$ be a minimal normal subgroup of $G$. Show that $N$ is abelian, and that every element of $N$ other than $e$ has the same prime order $q$. (The last nontrivial term of the derived series of $N$ is normal in $G$.)
2. Show that the orbits of $N$ have equal size, so that $N$ is transitive. Deduce that $q = p$ and $\lvert N\rvert = p$.
3. Deduce that $G$ lies in the normalizer of a subgroup of order $p$, the group of maps $k \mapsto ak + b$ of $\mathbb{Z}/p$, and that only the identity of $G$ fixes two points.
:::

::: exercise exr:quin-general-discriminant {level=3}
Let $t_1, \dots, t_n$ be variables over $K$ of characteristic 0, and let $\delta = \prod_{i < j}(t_i - t_j)$. Show that $\sigma(\delta) = \operatorname{sgn}(\sigma)\delta$ for $\sigma \in S_n$. Deduce that the fixed field of $A_n$ in $K(t_1, \dots, t_n)$ is $E(\delta)$ with $E = K(e_1, \dots, e_n)$, and that $\delta^2 \in E$.
:::

::: exercise exr:quin-abel1826b {level=4 source=abel1826b}
Abel [@abel1826b] proved that the general quintic is not solvable by radicals. Grant his lemma: every radical in a formula for a root is a rational function of the roots $t_1, \dots, t_5$. Assume also that $K$ contains the roots of unity, and write $E = K(e_1, \dots, e_5)$.

1. Let $r \in K(t_1, \dots, t_5)$ with $r^p = u \in E$ for a prime $p$, and $r \notin E$. Show that each $\sigma \in S_5$ sends $r$ to $\zeta^{k(\sigma)}r$ for a $p$-th root of unity $\zeta$, and that $\sigma \mapsto k(\sigma)$ is a homomorphism onto $\mathbb{Z}/p$.
2. Deduce that $p = 2$ and that $r$ is a multiple of $\delta$ by an element of $E$, with $\delta$ as in @exr:quin-general-discriminant.
3. Repeat the argument over $E(\delta)$ with $A_5$ in place of $S_5$. Why does the tower stop at $E(\delta)$, which does not contain $t_1$? Compare with @fig:quin-tower-fails.
:::

::: exercise exr:quin-ruffini1799 {level=4 source=ruffini1799}
Ruffini [@ruffini1799] gave the first proof that the general quintic is not solvable by radicals. He assumed, without proof, that every radical in a solution is a rational function of the roots. Abel proved this step in 1826.

1. Show that the step holds for the formula of the quadratic: $\sqrt{b^2 - 4c}$ is $\pm(t_1 - t_2)$ for the roots $t_1, t_2$ of $x^2 + bx + c$.
2. For $x^3 - 2$, the radical $\sqrt[3]{2}$ lies in the splitting field. Give a radical tower for $\sqrt[3]{2}$ over $\mathbb{Q}$ whose top is not inside the splitting field of $x^3 - 2$.
3. Explain how @prop:kumm-radical-galois-closure and Galois's criterion avoid the gap in Ruffini's proof.
:::
