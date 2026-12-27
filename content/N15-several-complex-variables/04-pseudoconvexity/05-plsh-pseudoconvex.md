---
title: Pseudoconvex domains
---

We now have two families of functions: the functions $\log \lvert f \rvert$ with $f$ holomorphic, and the larger family of all plurisubharmonic functions. The larger family is easier to build, since we can take maxima and glue. This section repeats the ideas of Chapter 3 with the larger family.

For an open set $\Omega \ne \mathbb{C}^n$ let
$$ d_\Omega(z) = \min \{ \lvert z - p \rvert : p \in \mathbb{C}^n \setminus \Omega \} , \qquad z \in \Omega , $$ {#eq:plsh-distance}
be the Euclidean distance to the complement. We have $\lvert d_\Omega(z) - d_\Omega(z') \rvert \le \lvert z - z' \rvert$, so $-\log d_\Omega$ is continuous. It tends to $\infty$ at each boundary point. A continuous function $p \colon \Omega \to \mathbb{R}$ is an *exhaustion function* if $\{ z \in \Omega : p(z) \le c \}$ is compact for each $c \in \mathbb{R}$.

::: definition def:plsh-pseudoconvex (Pseudoconvex domain) {lean="none: not in Mathlib"}
An open set $\Omega \subseteq \mathbb{C}^n$ is a **pseudoconvex domain** if there is a continuous plurisubharmonic exhaustion function on $\Omega$. As in @def:dhol-domain, $\Omega$ need not be connected.
:::

The set $\mathbb{C}^n$ is pseudoconvex with $p(z) = \lvert z \rvert^2$, and the empty set with the empty function. By @eq:plsh-ball the ball $B_n$ is pseudoconvex with $p(z) = -\log(1 - \lvert z \rvert^2)$.

::: definition def:plsh-hull (Plurisubharmonic hull) {lean="none: not in Mathlib"}
Let $K$ be a compact subset of an open set $\Omega \subseteq \mathbb{C}^n$. The **plurisubharmonic hull** of $K$ in $\Omega$ is
$$ \hat K_\Omega^{\mathrm{psh}} = \Bigl\{ z \in \Omega : v(z) \le \max_K v \text{ for all } v \in \operatorname{PSH}(\Omega) \Bigr\} , $$ {#eq:plsh-hull}
and $\hat K_\Omega^{\mathrm{psh}} = \emptyset$ for $K = \emptyset$.
:::

The maximum exists, since $v$ is upper semicontinuous and $K$ is compact. The functions $\log \lvert f \rvert$ with $f \in \mathcal{O}(\Omega)$ are among the $v$, and they give the conditions of @def:dhol-hull. So
$$ K \subseteq \hat K_\Omega^{\mathrm{psh}} \subseteq \hat K_\Omega . $$ {#eq:plsh-two-hulls}

A *holomorphic disc* is a continuous map $\varphi \colon \overline\Delta \to \mathbb{C}^n$ that is holomorphic in $\Delta$. A *continuous family of discs* is a continuous map $(t, \zeta) \mapsto \varphi_t(\zeta)$ from $[0, 1] \times \overline\Delta$ to $\mathbb{C}^n$ such that each $\varphi_t$ is a holomorphic disc.

::: theorem thm:plsh-pseudoconvex (Four forms of pseudoconvexity) {lean="none: not in Mathlib"}
For an open set $\Omega \subsetneq \mathbb{C}^n$ these statements are equivalent.

1. The function $-\log d_\Omega$ is plurisubharmonic on $\Omega$.
2. $\Omega$ is pseudoconvex.
3. For each compact $K \subset \Omega$ the hull $\hat K_\Omega^{\mathrm{psh}}$ lies in a compact subset of $\Omega$.
4. Let $(\varphi_t)$ be a continuous family of discs with $\varphi_0(\overline\Delta) \subset \Omega$ and $\varphi_t(\partial\Delta) \subset \Omega$ for all $t \in [0, 1]$. Then $\varphi_t(\overline\Delta) \subset \Omega$ for all $t \in [0, 1]$.

For $\Omega = \mathbb{C}^n$ statements (2), (3) and (4) are true.
:::

Statement (4) is the **continuity principle for discs**. In words: a disc that moves with its boundary inside $\Omega$ cannot leave $\Omega$. The plan of the proof is a circle of four steps:

- (1) implies (2): add $\lvert z \rvert^2$ to $-\log d_\Omega$, and the sublevel sets become bounded.
- (2) implies (3): the hull stays in a sublevel set of the exhaustion function.
- (3) implies (4): by the maximum principle the discs stay in the hull of the set of all boundary points.
- (4) implies (1): put a disc around a point $a$, and add at each of its points a vector that is shorter than the distance to the complement. The center then tells us how large $d_\Omega(a)$ is.

::: proof
**(1) implies (2).** Let $p(z) = \lvert z \rvert^2 - \log d_\Omega(z)$. This function is continuous and plurisubharmonic. Fix a point $q \notin \Omega$. Then $d_\Omega(z) \le \lvert z \rvert + \lvert q \rvert$, so
$$ p(z) \ge \lvert z \rvert^2 - \log(\lvert z \rvert + \lvert q \rvert) . $$ {#eq:plsh-exhaustion-bound}
Let $c \in \mathbb{R}$. By this bound the set $\{ p \le c \}$ is bounded. On it $-\log d_\Omega \le c$, so $d_\Omega \ge e^{-c}$. A limit point of the set has distance at least $e^{-c}$ to the complement of $\Omega$, so it lies in $\Omega$. Since $p$ is continuous, the set is closed in $\mathbb{C}^n$, and so it is compact.

**(2) implies (3).** Let $p$ be an exhaustion function as in @def:plsh-pseudoconvex. For $K \ne \emptyset$ let $c = \max_K p$. The definition of the hull with $v = p$ gives $\hat K_\Omega^{\mathrm{psh}} \subseteq \{ p \le c \}$.

**(3) implies (4).** The set $K = \{ \varphi_t(\zeta) : t \in [0, 1], \lvert \zeta \rvert = 1 \}$ is a compact subset of $\Omega$. Let $L \subset \Omega$ be a compact set that contains its hull, and let $T$ be the set of all $t$ with $\varphi_t(\overline\Delta) \subset \Omega$. We have $0 \in T$.

*$T$ is open.* The set of all $(t, \zeta)$ with $\varphi_t(\zeta) \in \Omega$ is open in $[0, 1] \times \overline\Delta$. If it contains $\{ t \} \times \overline\Delta$, then it contains $\{ t' \} \times \overline\Delta$ for all $t'$ near $t$, since $\overline\Delta$ is compact.

*$T$ is closed.* Let $t \in T$ and $v \in \operatorname{PSH}(\Omega)$. Then $v \circ \varphi_t$ is upper semicontinuous on $\overline\Delta$ and subharmonic in $\Delta$. On $\partial\Delta$ it is at most $\max_K v$. By the maximum principle $v(\varphi_t(\zeta)) \le \max_K v$ for all $\zeta \in \overline\Delta$. This is true for all $v$, so $\varphi_t(\overline\Delta) \subseteq \hat K_\Omega^{\mathrm{psh}} \subseteq L$. If now $t_k \in T$ and $t_k \to t$, then $\varphi_t(\zeta) = \lim \varphi_{t_k}(\zeta) \in L$ for each $\zeta$, and so $t \in T$.

The interval $[0, 1]$ is connected, so $T = [0, 1]$.

**(4) implies (1).** Let $a \in \Omega$ and $w \in \mathbb{C}^n$ be such that $a + \zeta w \in \Omega$ for $\lvert \zeta \rvert \le 1$. We show @eq:plsh-psh-mean for $v = -\log d_\Omega$. Let $\varepsilon > 0$. By @cor:sw-trigonometric there is a real trigonometric polynomial $g$ with
$$ -\log d_\Omega(a + e^{i\theta} w) < g(\theta) < -\log d_\Omega(a + e^{i\theta} w) + \varepsilon \qquad \text{for all } \theta . $$ {#eq:plsh-trig}
Write $g(\theta) = c_0 + \sum_{k=1}^m (\alpha_k \cos k\theta + \beta_k \sin k\theta)$. Then $g(\theta) = \operatorname{Re} f(e^{i\theta})$ for the polynomial $f(\zeta) = c_0 + \sum_{k=1}^m (\alpha_k - i \beta_k) \zeta^k$. Let $b \in \mathbb{C}^n$ with $\lvert b \rvert \le 1$, and let
$$ \varphi_t(\zeta) = a + \zeta w + t \, e^{-f(\zeta)} \, b , \qquad 0 \le t \le 1 , \ \lvert \zeta \rvert \le 1 . $$ {#eq:plsh-moving}
This is a continuous family of discs, and $\varphi_0(\overline\Delta) \subset \Omega$. For $\zeta = e^{i\theta}$ the added vector has the length at most $e^{-g(\theta)} < d_\Omega(a + \zeta w)$. So $\varphi_t(\partial\Delta) \subset \Omega$ for all $t$. By (4) the point $\varphi_1(0) = a + e^{-c_0} b$ lies in $\Omega$. Since $b$ was any vector with $\lvert b \rvert \le 1$, we have $d_\Omega(a) \ge e^{-c_0}$. Hence
$$ -\log d_\Omega(a) \le c_0 = \frac{1}{2\pi} \int_0^{2\pi} g(\theta) \, d\theta \le \frac{1}{2\pi} \int_0^{2\pi} -\log d_\Omega(a + e^{i\theta} w) \, d\theta + \varepsilon . $$
Now let $\varepsilon \to 0$.

**The case $\Omega = \mathbb{C}^n$.** Statement (2) is true with $\lvert z \rvert^2$, the proof of (3) from (2) did not use $\Omega \ne \mathbb{C}^n$, and (4) is trivial.
:::

::: example ex:plsh-discs (A disc that leaves a Hartogs figure)
Let $H$ be the Hartogs figure @eq:dhol-figure: the points of $\Delta^2$ with $\lvert z \rvert < a$ or $\lvert w \rvert > b$. Take $z_0$ with $a \le \lvert z_0 \rvert < 1$ and $c$ with $b < c < 1$, and the discs
$$ \varphi_t(\zeta) = (t z_0, c \zeta) , \qquad 0 \le t \le 1 . $$
The disc $\varphi_0$ lies in $H$, and all boundary circles lie in $H$ since $c > b$. But $\varphi_1(0) = (z_0, 0)$ is not in $H$. So (4) is false, and $H$ is not pseudoconvex. The discs $(x, \frac12 \zeta)$ of Section 4.1 do the same for the shell $S$. @fig:plsh-discs shows both families.
:::

::: figure fig:plsh-discs {fig=n15-plsh-discs width=0.95 panels=2}
Families of discs in the plane of $\lvert z \rvert$ and $\lvert w \rvert$. A disc with a fixed $z$ is a vertical segment, and its boundary circle is the upper end. Left: a Hartogs figure with $a = 0.4$ and $b = 0.6$. The segments move to the right and leave the domain. Right: a part of the shell $S$. The segments move to the left, and the last one touches the inner sphere at $(\frac12, 0)$.
:::

## A local property

Statement (1) speaks of the distance to the whole complement. Near a boundary point only the near part of the complement counts.

::: corollary cor:plsh-local (Pseudoconvexity is a property of the boundary) {lean="none: not in Mathlib"}
Let $\Omega \subsetneq \mathbb{C}^n$ be open.

1. If there is an open set $W \supseteq \partial\Omega$ such that $-\log d_\Omega$ is plurisubharmonic on $\Omega \cap W$, then $\Omega$ is pseudoconvex.
2. If each $p \in \partial\Omega$ has an open neighborhood $U$ such that $\Omega \cap U$ is pseudoconvex, then $\Omega$ is pseudoconvex.
:::

::: proof
*Part 1.* The set $A = \Omega \setminus W = \overline\Omega \setminus W$ is closed in $\mathbb{C}^n$. For $k = 0, 1, 2, \ldots$ the function $-\log d_\Omega$ has a maximum on the compact set of all $z \in A$ with $\lvert z \rvert^2 \le k + 1$. So there are numbers $1 \le M_0 \le M_1 \le \cdots$ with
$$ -\log d_\Omega(z) < M_k \qquad \text{for } z \in A , \ \lvert z \rvert^2 \le k + 1 . $$
The function
$$ \chi(s) = M_0 + \sum_{j=0}^\infty M_{j+2} \max(0, s - j) , \qquad s \in \mathbb{R} , $$ {#eq:plsh-convex-bound}
has only finitely many terms that are not 0 on a bounded interval. So it is continuous, convex and increasing. For $k \le s \le k + 1$ we have $\chi(s) \ge M_k$: for $k = 0$ by the first term, and for $k \ge 1$ by the term with $j = k - 1$, which is at least $M_{k+1}$. Hence $\chi(\lvert z \rvert^2) > -\log d_\Omega(z)$ for all $z \in A$.

Let $p_0(z) = \max \bigl( -\log d_\Omega(z), \chi(\lvert z \rvert^2) \bigr)$. On $\Omega \cap W$ it is plurisubharmonic as a maximum. Near each point of $A$ it is equal to $\chi(\lvert z \rvert^2)$, because both functions are continuous. So $p_0 \in \operatorname{PSH}(\Omega)$. Let $p(z) = \lvert z \rvert^2 + p_0(z)$. Then $p(z) \ge \lvert z \rvert^2 - \log d_\Omega(z)$, and the sets $\{ p \le c \}$ are compact as in the proof that (1) implies (2).

*Part 2.* Let $p \in \partial\Omega$, let $U$ be as in the claim, and let $r > 0$ with $B(p, 2r) \subseteq U$. For $z \in \Omega \cap B(p, r)$ we have $d_\Omega(z) \le \lvert z - p \rvert < r$, and each point outside $U$ has at least the distance $r$ from $z$. So
$$ d_{\Omega \cap U}(z) = d_\Omega(z) \qquad \text{for } z \in \Omega \cap B(p, r) . $$ {#eq:plsh-same-distance}
By @thm:plsh-pseudoconvex $-\log d_{\Omega \cap U}$ is plurisubharmonic. So $-\log d_\Omega$ is plurisubharmonic on $\Omega \cap B(p, r)$. Let $W$ be the union of these balls for all $p \in \partial\Omega$, and use part 1.
:::

For domains of holomorphy no such corollary is in sight: the definition uses functions on all of $\Omega$, and we cannot glue holomorphic functions with maxima.

::: proposition prop:plsh-operations (Operations with pseudoconvex domains) {lean="none: not in Mathlib"}
1. *Components.* An open set in $\mathbb{C}^n$ is pseudoconvex if and only if each of its components is.
2. *Intersections.* If $\Omega_\alpha \subseteq \mathbb{C}^n$ are pseudoconvex for all $\alpha$ in a nonempty index set, then the interior of $\bigcap_\alpha \Omega_\alpha$ is pseudoconvex.
3. *Increasing unions.* If $\Omega_1 \subseteq \Omega_2 \subseteq \cdots$ are pseudoconvex, then $\bigcup_k \Omega_k$ is pseudoconvex.
4. *Preimages.* Let $\Omega \subseteq \mathbb{C}^n$ and $D \subseteq \mathbb{C}^m$ be pseudoconvex and $F \colon \Omega \to \mathbb{C}^m$ holomorphic. Then $F^{-1}(D)$ is pseudoconvex. An open set that is biholomorphic to a pseudoconvex domain is pseudoconvex.
5. *Sublevel sets.* Let $\Omega \subseteq \mathbb{C}^n$ be pseudoconvex, $v \in \operatorname{PSH}(\Omega)$ and $c \in \mathbb{R}$. Then $\{ z \in \Omega : v(z) < c \}$ is pseudoconvex.
:::

::: proof
In parts 1 to 3 let $\Omega$ be the set in the claim (the open set, the interior or the union). We may assume $\Omega \ne \mathbb{C}^n$ and show that $-\log d_\Omega$ is plurisubharmonic.

*Part 1.* A ball in $\Omega$ is connected, so it lies in one component. Hence $d_\Omega = d_C$ on each component $C$ of $\Omega$.

*Part 2.* We leave out the sets $\Omega_\alpha = \mathbb{C}^n$. A ball lies in $\Omega$ exactly if it lies in all $\Omega_\alpha$. So $d_\Omega = \inf_\alpha d_{\Omega_\alpha}$ on $\Omega$, and $-\log d_\Omega = \sup_\alpha (-\log d_{\Omega_\alpha})$. The left side is continuous, so part 2 of @prop:plsh-calculus applies.

*Part 3.* Let $z \in \Omega_m$ and $0 < \rho < d_\Omega(z)$. The closed ball of radius $\rho$ around $z$ is compact, so it lies in $\Omega_k$ for all large $k$. Hence the functions $-\log d_{\Omega_k}$ with $k \ge m$ decrease to $-\log d_\Omega$ on $\Omega_m$.

*Part 4.* Let $p$ and $q$ be continuous plurisubharmonic exhaustion functions of $\Omega$ and $D$. They have lower bounds, so let $p \ge -M$ and $q \ge -M$. The function $p + q \circ F$ is continuous and plurisubharmonic on $F^{-1}(D)$. Its sublevel set for $c$ lies in the compact set of all $z$ with $p(z) \le c + M$ and $q(F(z)) \le c + M$, and it is closed there. If $G \colon \Omega' \to \Omega$ is biholomorphic, then $p \circ G$ is an exhaustion function of $\Omega'$.

*Part 5.* Replace $v$ by $v - c$, so that $c = 0$. By part 1 we may assume that $\Omega$ is connected. For $v = -\infty$ the set is $\Omega$. In the other case let $p$ be a continuous plurisubharmonic exhaustion function of $\Omega$. Choose $\varepsilon_1 > \varepsilon_2 > \cdots \to 0$ such that $\{ p \le j \} \subset \Omega_{\varepsilon_j}$, and let $v_{\varepsilon_j}$ be the mollified functions of @eq:plsh-psh-mollified. The sets
$$ \Omega_j = \{ z \in \Omega : p(z) < j , \ v_{\varepsilon_j}(z) < 0 \} $$
increase to $\{ v < 0 \}$, since the values $v_{\varepsilon_j}(z)$ decrease to $v(z)$. On $\Omega_j$ the function
$$ p_j = \frac{1}{j - p} + \frac{1}{-v_{\varepsilon_j}} $$
is plurisubharmonic by part 3 of @prop:plsh-calculus. Both terms are positive. So $p_j \le c$ with $c > 0$ gives $p \le j - \frac1c$ and $v_{\varepsilon_j} \le -\frac1c$, and $\{ p_j \le c \}$ is compact. Now use part 3.
:::

For $n = 1$ each open set $\Omega \ne \mathbb{C}$ is pseudoconvex, because $-\log d_\Omega(z)$ is the supremum of the harmonic functions $-\log \lvert z - p \rvert$ with $p \notin \Omega$.

## Domains of holomorphy

::: theorem thm:plsh-holomorphy (Domains of holomorphy are pseudoconvex) {lean="none: not in Mathlib"}
Each domain of holomorphy in $\mathbb{C}^n$ is pseudoconvex.
:::

::: proof
Let $\Omega \ne \mathbb{C}^n$ be a domain of holomorphy and $K \subset \Omega$ compact. By @thm:dhol-cartan-thullen the hull $\hat K_\Omega$ is compact. By @eq:plsh-two-hulls it contains $\hat K_\Omega^{\mathrm{psh}}$. So statement (3) of @thm:plsh-pseudoconvex is true.
:::

So $-\log d_\Omega$ is plurisubharmonic for each domain of holomorphy $\Omega \ne \mathbb{C}^n$. The converse question is the *Levi problem*: is each pseudoconvex domain a domain of holomorphy? On $\mathbb{R}^n$ the analog is easy, since the functions that test convexity are linear and we can write them down. Here we have a plurisubharmonic function, and we need holomorphic ones. Chapter 6 builds them with the equation $\bar\partial u = f$. For this it needs a better exhaustion function, and the next section gives it.

::: check chk:plsh-pseudoconvex
1. Why does @thm:plsh-pseudoconvex exclude $\mathbb{C}^n$ in statement (1)?
2. In statement (4) leave out the condition $\varphi_0(\overline\Delta) \subset \Omega$. Give an open set in $\mathbb{C}$ and one disc that show that the new statement is false for pseudoconvex domains.
3. Let $f_1, \ldots, f_m \in \mathcal{O}(\mathbb{C}^n)$. Why is the set of all $z$ with $\lvert f_1(z) \rvert^2 + \cdots + \lvert f_m(z) \rvert^2 < 1$ pseudoconvex?
:::
