---
title: Exercises
---

::: exercise exr:plsh-four {level=1}
Which of these functions are plurisubharmonic on $\mathbb{C}^2$?

1. $\lvert \operatorname{Re}(z + iw) \rvert$
2. $(\operatorname{Re} z)^2 - (\operatorname{Re} w)^2$
3. $\exp(\lvert z \rvert^2 + \operatorname{Re} w)$
4. $\lvert 1 + z \bar w \rvert^2$
:::

::: exercise exr:plsh-product-square {level=1}
Find the Levi form of $v(z, w) = \lvert zw \rvert^2$. For which vectors is it 0 at a given point? What do these vectors have to do with the curves $zw = c$?
:::

::: exercise exr:plsh-log-one {level=1}
Show that $\log(1 + \lvert z \rvert^2)$ is strictly plurisubharmonic on $\mathbb{C}^n$, with a Levi form that is at least $\frac{\lvert w \rvert^2}{(1 + \lvert z \rvert^2)^2}$.
:::

::: exercise exr:plsh-product {level=1}
Let $u$ and $v$ be real functions of class $C^2$ on an open set in $\mathbb{C}^n$.

1. Express $L_{uv}$ by $L_u$, $L_v$ and the first derivatives.
2. Let $n = 1$ and $z = x + iy$. Show that $x^2$ and $(x - 1)^2$ are subharmonic, but their product is not.
3. Let $u > 0$ and $v > 0$, and let $\log u$ and $\log v$ be plurisubharmonic. Show that $uv$ is plurisubharmonic.
:::

::: exercise exr:plsh-sum-pluriharmonic {level=2}
Let $v, w \in \operatorname{PSH}(\Omega)$, and suppose that $v + w$ is pluriharmonic. Show that $v$ and $w$ are pluriharmonic and of class $C^\infty$. Use mollified functions for the second claim.
:::

::: exercise exr:plsh-liouville {level=2}
Let $v \in \operatorname{PSH}(\mathbb{C}^n)$ with $v \le M < \infty$. Show that $v$ is constant.

1. Let $n = 1$, let $m$ be a real number with $v \le m$ on the unit circle, and let $R > 1$. Compare $v$ with a function $\alpha + \beta \log \lvert z \rvert$ on $1 < \lvert z \rvert < R$, and let $R \to \infty$.
2. Treat $n \ge 2$ with lines through 0.
:::

::: exercise exr:plsh-real-part {level=2}
Let $v$ be pluriharmonic on a ball with center 0 in $\mathbb{C}^n$. Show that there is a holomorphic function $f$ on the ball with $v = \operatorname{Re} f$. Start with the functions $g_j = 2 \partial_j v$. Then show that the function $\log \lvert z \rvert$ on $\mathbb{C} \setminus \{0\}$ is not the real part of a holomorphic function.
:::

::: exercise exr:plsh-minimum {level=2}
1. Show that $\min(0, \operatorname{Re} z)$ is not subharmonic on $\mathbb{C}$.
2. Let $\Omega$ be connected, and let $u_1$ and $u_2$ be pluriharmonic on $\Omega$. Suppose that $\min(u_1, u_2)$ is plurisubharmonic. Show that $u_1 \le u_2$ on $\Omega$ or $u_2 \le u_1$ on $\Omega$.
:::

::: exercise exr:plsh-siegel {level=2}
Let $D = \{ (z, w) \in \mathbb{C}^2 : \operatorname{Re} w > \lvert z \rvert^2 \}$.

1. Show that each boundary point of $D$ is strongly pseudoconvex.
2. Is $-\log(\operatorname{Re} w - \lvert z \rvert^2)$ an exhaustion function of $D$?
3. Show that $(z, w) \mapsto \bigl( \frac{2z}{w + 1} , \frac{w - 1}{w + 1} \bigr)$ is a biholomorphic map from $D$ to $B_2$. Find with it a strictly plurisubharmonic exhaustion function of $D$.
:::

::: exercise exr:plsh-quartic {level=2}
Let $D = \{ (z, w) \in \mathbb{C}^2 : \operatorname{Im} w > \lvert z \rvert^4 \}$.

1. Show that $D$ is pseudoconvex, and find all boundary points that are not strongly pseudoconvex.
2. Find for each of these points $p$ a complex line that meets $\overline D$ in the point $p$ only. Compare with @eq:plsh-kohn-nirenberg.
:::

::: exercise exr:plsh-change {level=2}
1. Let $\rho = \lvert z \rvert^2 - 1$ be the defining function of the sphere in $\mathbb{C}^n$, $n \ge 2$, and $\rho_A = \rho + A \rho^2$ with $A \in \mathbb{R}$. Find $L_{\rho_A}(p; w)$ for $\lvert p \rvert = 1$. For which $A$ does it take negative values? What happens on the complex tangent vectors?
2. Let $F \colon U \to U'$ be biholomorphic, and let $\Omega$ and $\Omega'$ have a boundary of class $C^2$ near $p \in U$ and $p' = F(p)$, with $F(\Omega \cap U) = \Omega' \cap U'$. Show that $\Omega$ satisfies the Levi condition at $p$ exactly if $\Omega'$ satisfies it at $p'$. Show the same for strongly pseudoconvex points.
:::

::: exercise exr:plsh-convex {level=2}
Let $\Omega \subset \mathbb{C}^n$ be convex with a boundary of class $C^2$, and let $\rho$ be a defining function near $p \in \partial\Omega$. For $v \in \mathbb{C}^n = \mathbb{R}^{2n}$ let $H(v) = \frac{d^2}{dt^2} \rho(p + tv)$ at $t = 0$.

1. Show that $H(v) \ge 0$ for each real tangent vector $v$ at $p$, that is, for $d\rho(p) v = 0$.
2. Show that $L_\rho(p; w) = \frac14 \bigl( H(w) + H(iw) \bigr)$. Deduce the Levi condition at $p$ without @thm:plsh-levi.
3. Give an example with $H(v) < 0$ for a real tangent vector $v$ at a point that satisfies the Levi condition.
:::

::: exercise exr:plsh-reinhardt {level=2}
Let $\Omega \subseteq \mathbb{C}^n$ be a pseudoconvex Reinhardt domain with $0 \in \Omega$.

1. Show that $\Omega$ is logarithmically convex. Use the map $E(\zeta) = (e^{\zeta_1}, \ldots, e^{\zeta_n})$ and @thm:plsh-tube.
2. Show that $\Omega$ is complete. Use discs for the points with a coordinate 0. What does @thm:dhol-reinhardt say about $\Omega$?
:::

::: exercise exr:plsh-compute {level=2 compute=true}
For $a > -2$ let $D_a = \{ (z, w) \in \mathbb{C}^2 : \lvert z \rvert^4 + \lvert w \rvert^4 + a \lvert zw \rvert^2 < 1 \}$.

1. Show that $D_a$ is bounded with a boundary of class $C^\infty$, and find the Levi form of the defining function.
2. Compute for $a = 1$, $a = 0$ and $a = -\frac12$ the least value of the Levi form at unit complex tangent vectors, over a grid of boundary points. By symmetry it is enough to take $z \ge 0$ and $w \ge 0$. Where does the least value occur?
3. For which $a > -2$ is $D_a$ pseudoconvex, and for which $a$ is it strongly pseudoconvex? Prove your answer.
:::

::: exercise exr:plsh-removable {level=3}
Let $\Omega \subseteq \mathbb{C}^n$ be open, let $g \in \mathcal{O}(\Omega)$ be not 0 everywhere on any component, and let $E = \{ g = 0 \}$. Let $v \in \operatorname{PSH}(\Omega \setminus E)$, and suppose that each point of $E$ has a neighborhood $N$ such that $v$ is bounded above on $N \setminus E$. Put $V = v$ on $\Omega \setminus E$, and for $a \in E$ let $V(a)$ be the upper limit of $v(z)$ for $z \to a$ with $z \in \Omega \setminus E$.

1. Show that $V \in \operatorname{PSH}(\Omega)$. Use the functions $v + \frac1j \log \lvert g \rvert$ for points $a \notin E$, and a limit $a_k \to a$ for points $a \in E$.
2. Show that $V$ is the only function in $\operatorname{PSH}(\Omega)$ that is equal to $v$ on $\Omega \setminus E$.
3. Show with an example that the bound from above is necessary.
:::

::: exercise exr:plsh-disc-boundary {level=3}
Let $\Omega \subset \mathbb{C}^2$ have a boundary of class $C^2$, and let $\varphi \colon \Delta \to \mathbb{C}^2$ be holomorphic and not constant, with $\varphi(\Delta) \subset \partial\Omega$.

1. Show that no point of $\varphi(\Delta)$ is strongly pseudoconvex.
2. Let $h \in C^\infty(\mathbb{R})$ with $h(t) = 0$ for $t \le 1$, and with $h'(t) > 0$ and $h''(t) > 0$ for $t > 1$. Show that $\{ (z, w) : \lvert z \rvert^2 + h(\lvert w \rvert^2) < 1 \}$ is a bounded pseudoconvex domain with a boundary of class $C^\infty$, and find discs in its boundary.
:::

::: exercise exr:plsh-worm {level=4 source=krantzpeloso2007}
*The worm domain of Diederich and Fornaess.* Let $\mu > 0$, and let $\eta \colon \mathbb{R} \to [0, \infty)$ be of class $C^\infty$, even and convex, with $\eta(x) = 0$ exactly for $\lvert x \rvert \le \mu$. Let
$$ W = \Bigl\{ (z, w) \in \mathbb{C}^2 : w \ne 0 , \ \bigl\lvert z - e^{i \log \lvert w \rvert^2} \bigr\rvert^2 < 1 - \eta \bigl( \log \lvert w \rvert^2 \bigr) \Bigr\} . $$
For fixed $w$ this is a disc in the $z$-plane, and its center turns around 0 as $\lvert w \rvert$ grows.

1. Show that $W$ is bounded and that its boundary is of class $C^\infty$.
2. Show that $W$ is pseudoconvex. *Hint.* Near a boundary point multiply the defining function by $e^{2 \arg w}$, with a continuous branch of $\arg w$, and write the product with holomorphic functions of $z$ and $\log w^2$.
3. Show that $\partial W$ contains an annulus in the line $z = 0$. Which boundary points are certainly not strongly pseudoconvex?
:::

::: exercise exr:plsh-lean {level=2 lean=true}
Prove in Lean that $\log \lvert z \rvert$ satisfies the mean value inequality at each point $a \ne 0$ and for each radius $r > 0$. In Mathlib `Real.circleAverage f c R` is the mean over the circle with center $c$ and radius $R$. The theorem `circleAverage_log_norm_sub_const_eq_log_radius_add_posLog` is a form of @eq:plsh-log-mean. Then say why the hypothesis $a \ne 0$ is necessary in Lean, but not in our text.

```lean
import Mathlib.Analysis.SpecialFunctions.Integrals.PosLog

open Real

theorem log_norm_le_circleAverage {a : ℂ} (ha : a ≠ 0) {r : ℝ} (hr : 0 < r) :
    log ‖a‖ ≤ circleAverage (fun z => log ‖z‖) a r := by
  sorry
```
:::

## Talk about it

- A convex function of one real variable has a chord above its graph. What takes the place of the chord for a subharmonic function? Go through the rules of @prop:plsh-calculus. What is the form of each rule for convex functions, and which maps take the place of holomorphic maps?
- A friend says: "Pseudoconvexity is weaker than convexity, so the Levi condition is a weaker condition on the second derivatives of $\rho$." Which second derivatives does the Levi condition use, and at which vectors?
- In @thm:plsh-pseudoconvex the statements (1) to (4) speak about a function, an exhaustion, compact sets and discs. Which one would you use for a proof that a set is not pseudoconvex? Which one for a union, and which one for an intersection?
