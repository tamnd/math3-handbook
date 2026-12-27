---
title: Arcs and jumps of the coefficient
---

An aircraft wing, a crack in a plate and a flat antenna lead to equations on an arc, not on a closed curve. The method of the last sections works for an arc too. The ends bring something new: we must say how $\Phi$ may behave there. Each choice gives a class of solutions, and each class has its own index.

In this section $\Gamma$ is an arc of class $C^2$ from $a$ to $b$ as in @sec:plem-arcs. The left side is again the $+$ side. The complement of $\Gamma$ is connected, so $\Phi$ is one holomorphic function, with the limits $\Phi^+$ from the left and $\Phi^-$ from the right at each point of $\Gamma$ other than $a$ and $b$.

## Classes of solutions

::: definition def:rhpr-class (Classes at the ends) {lean="none: Mathlib has no boundary values on an arc"}
Let $B$ be a subset of $\{a, b\}$. A function $\Phi$ is in the *class $B$* if it has the following properties.

1. $\Phi$ is holomorphic on $\mathbb{C} \setminus \Gamma$ and has finite degree at $\infty$. At the points of $\Gamma \setminus \{a, b\}$ it has continuous limits $\Phi^+$ and $\Phi^-$ from both sides.
2. If $c$ is an end in $B$, then $\Phi$ is *almost bounded* at $c$: $|z - c|^\varepsilon \, \Phi(z) \to 0$ for $z \to c$ and each $\varepsilon > 0$.
3. If $c$ is an end that is not in $B$, there are numbers $M$ and $\delta < 1$ with $|\Phi(z)| \le M |z - c|^{-\delta}$ near $c$.
:::

A logarithm is almost bounded, and @prop:plem-ends shows that a Cauchy integral can have one at an end. The bound with $\delta < 1$ makes $\Phi$ integrable over $\Gamma$. If we allowed $\delta = 1$, then $\frac{1}{z - c}$ would be a solution for $G = 1$ and $g = 0$. The set $B = \varnothing$ gives the largest class.

Let $0 < \alpha < 1$ and let $G \in C^\alpha(\Gamma)$ have no zeros. An arc has no closed path around it, so @lem:rhpr-logarithm gives a logarithm $h$ of $G$ on all of $\Gamma$, and $h \in C^\alpha(\Gamma)$. We put
$$ \gamma_a = n_a - \frac{h(a)}{2\pi i} , \qquad \gamma_b = n_b + \frac{h(b)}{2\pi i} , $$ {#eq:rhpr-exponents}
where the integers $n_a$ and $n_b$ are chosen for the class $B$ in this way:

- If $c \in B$, then $0 \le \operatorname{Re} \gamma_c < 1$.
- If $c \notin B$, then $-1 < \operatorname{Re} \gamma_c \le 0$.

This fixes both integers. The *index of the class* and its canonical solution are
$$ \kappa = -(n_a + n_b) , \qquad X(z) = (z - a)^{n_a} (z - b)^{n_b} \, e^{(Ch)(z)} . $$ {#eq:rhpr-arc-canonical}
The two exponents have different signs in front of $h$, because $\Gamma$ starts at $a$ and ends at $b$. If we take $h + 2\pi i k$ in place of $h$, then $n_a$ becomes $n_a + k$ and $n_b$ becomes $n_b - k$. The index and $X$ stay the same, because the Cauchy integral of the constant $2\pi i k$ is $k \log \frac{z - b}{z - a}$.

If we take an end $c$ out of $B$, then $n_c$ becomes smaller by 1 and $\kappa$ becomes larger by 1. Only for $\operatorname{Re} \gamma_c = 0$ does nothing change.

## The theorem

We need the smoothness of a Cauchy integral up to an end where the density is 0.

::: lemma lem:rhpr-ends (Smooth up to the ends) {lean="none: rests on thm:plem-privalov, which is not in Mathlib"}
Let $0 < \alpha < 1$ and $\varphi \in C^\alpha(\Gamma)$. Each point of $\Gamma \setminus \{a, b\}$ has a neighborhood in $\Gamma$ on which $(C\varphi)^+$ and $(C\varphi)^-$ are Hölder continuous with the exponent $\alpha$. If $c$ is an end and $\varphi(c) = 0$, this is also true near $c$, where both limits at $c$ are the limit of $(C\varphi)(z)$ for $z \to c$.
:::

::: proof
First let $c$ be an inner point. After a translation and a rotation $c = 0$, and $\Gamma$ is near 0 the graph of a function $y = f(x)$ of class $C^2$ with $f(0) = f'(0) = 0$. We keep this graph for $|x| \le r$ and multiply $f$ by a smooth function that is 1 for $|x| \le r$ and 0 for $|x| \ge 2r$. For a small $r$ the new graph lies near the $x$-axis, and it is equal to this axis for $|x| \ge 2r$. We join its points $-3r$ and $3r$ by a large curve on the left side. So we get a closed curve $\Gamma_1$ of class $C^2$ that contains the piece $|x| \le r$ of $\Gamma$ and has the same left side there.

Let $\eta$ be a smooth function that is 1 near 0 and 0 outside the piece $|x| < r$. Then $\varphi = \eta\varphi + (1 - \eta)\varphi$. The Cauchy integral of the second part is holomorphic near 0, since its density is 0 there. The first part is a density in $C^\alpha(\Gamma_1)$. By @thm:plem-privalov its Cauchy integral has limits in $C^\alpha(\Gamma_1)$.

Now let $c$ be an end with $\varphi(c) = 0$. We make the arc longer beyond $c$ and put $\varphi = 0$ on the new piece, as in the proof of @prop:plem-ends. This changes no value of $C\varphi$, the new density is Hölder continuous with the same exponent, and $c$ is an inner point. The jump $\varphi(c)$ is 0, so both limits at $c$ agree.
:::

::: theorem thm:rhpr-arcs (Riemann-Hilbert problems on an arc) {lean="none: rests on thm:plem-privalov and prop:plem-ends, which are not in Mathlib"}
Let $0 < \alpha < 1$, let $G \in C^\alpha(\Gamma)$ have no zeros, let $B \subseteq \{a, b\}$, and let $\kappa$ and $X$ be as in @eq:rhpr-arc-canonical.

1. $X$ is in the class $B$, it has no zero off $\Gamma$, $X^+ = GX^-$ on $\Gamma \setminus \{a, b\}$, and $z^\kappa X(z) \to 1$ for $z \to \infty$. Near an end $c$ the quotient $\frac{|X(z)|}{|z - c|^{\operatorname{Re} \gamma_c}}$ lies between two positive numbers.
2. The solutions of $\Phi^+ = G\Phi^-$ in the class $B$ are the functions $XP$ with a polynomial $P$.
3. Let $g \in C^\alpha(\Gamma)$. The solutions of $\Phi^+ = G\Phi^- + g$ in the class $B$ are the functions $\Phi = X(\Psi + P)$ with $\Psi = C \big( \frac{g}{X^+} \big)$ and a polynomial $P$.
4. All counts of @thm:rhpr-homogeneous and @thm:rhpr-nonhomogeneous for solutions that are bounded at $\infty$ and for solutions with $\Phi(\infty) = 0$ hold in the class $B$ with this $\kappa$ and with the moments $\mu_m = \int_\Gamma \frac{g(\tau) \tau^m}{X^+(\tau)} \, d\tau$. The conditions are independent.
:::

The plan of the proof has four steps:

1. The behavior of $Ch$ at the ends gives part 1.
2. For a solution $\Phi$ with $g = 0$ the quotient $\frac{\Phi}{X}$ has removable singularities at the ends. This gives part 2.
3. We write $\frac{g}{X^+}$ near an end as a power times a Hölder continuous function. Then @prop:plem-ends says that $X\Psi$ is in the class $B$.
4. The counts use only the behavior at $\infty$, and this is the same as for a closed curve.

::: proof
*Step 1.* The function $e^{Ch}$ has the jump $e^h = G$ at the inner points by @prop:plem-ends, and the other two factors have no jump. So $X^+ = GX^-$. At $\infty$ we have $e^{Ch} \to 1$, so $X$ behaves like $z^{n_a + n_b} = z^{-\kappa}$. No factor has a zero. Near $a$ part 2 of @prop:plem-ends says that $Ch + \frac{h(a)}{2\pi i} \log(z - a)$ has a limit. So
$$ X(z) = (z - a)^{\gamma_a} E(z) , \qquad (z - a)^{\gamma_a} = e^{\gamma_a \log(z - a)} , $$ {#eq:rhpr-end-factor}
where $E$ has a limit different from 0 for $z \to a$. The modulus of the power is $|z - a|^{\operatorname{Re} \gamma_a} e^{-\operatorname{Im} \gamma_a \arg(z - a)}$. The argument is bounded near $a$ off $\Gamma$, because $\Gamma$ has a tangent at $a$. This gives the bounds of part 1 at $a$. At $b$ the sign in front of $\frac{h(b)}{2\pi i}$ is the other one, and the same argument holds. The choice of $n_a$ and $n_b$ then says that $X$ is in the class $B$: for $c \in B$ it is bounded at $c$, and for $c \notin B$ we take $\delta = -\operatorname{Re} \gamma_c < 1$.

*Step 2.* Let $\Phi$ be a solution in the class $B$ with $g = 0$, and $q = \frac{\Phi}{X}$. As for a closed curve $q^+ = q^-$ at the inner points, and by @lem:plem-glue $q$ is holomorphic on $\mathbb{C} \setminus \{a, b\}$. Let $c$ be an end and $\sigma = \operatorname{Re} \gamma_c$.

- If $c \in B$, then $0 \le \sigma < 1$. So $|z - c| \, |q(z)| \le M |z - c|^{1 - \sigma} \, |\Phi(z)| \to 0$, because $\Phi$ is almost bounded.
- If $c \notin B$, then $\sigma \le 0$. So $|z - c| \, |q(z)| \le M |z - c|^{1 - \sigma - \delta} \to 0$, because $\delta < 1$.

In both cases $c$ is a removable singularity (@thm:laur-riemann-removable). So $q$ is entire, and as in the proof of @thm:rhpr-homogeneous it is a polynomial. Conversely, $XP$ is in the class $B$ together with $X$. This is part 2.

*Step 3.* Let $\rho = \frac{g}{X^+}$. Near an inner point $X^+$ is Hölder continuous by @lem:rhpr-ends and has no zero, so $\rho$ is Hölder continuous there. Let $c$ be an end, $\sigma = \operatorname{Re} \gamma_c$, and choose $s \in (0, 1)$ with $s > \sigma$. We claim that near $c$
$$ \rho(t) = \psi(t) \, (t - c)^{-s} , \qquad \psi(t) = \frac{g(t) \, (t - c)^{s - \gamma_c}}{E^+(t)} , $$ {#eq:rhpr-end-density}
with a function $\psi$ that is Hölder continuous with some exponent $\beta < s$. For $c = a$ let $h_0 = h - h(a)$. The Cauchy integral of the constant $h(a)$ is $\frac{h(a)}{2\pi i} \log \frac{z - b}{z - a}$. So $E = (z - b)^{n_b} \exp \big( \frac{h(a)}{2\pi i} \log(z - b) + Ch_0 \big)$. By @lem:rhpr-ends $E^+$ is Hölder continuous near $a$, and it has no zero. The power $(t - c)^{s - \gamma_c}$ has an exponent $\zeta$ with $\operatorname{Re} \zeta = s - \sigma > 0$. It is Hölder continuous with each exponent $\beta \le 1$ that is smaller than $s - \sigma$. To see this, let $|t - c| \ge |t' - c|$. If $|t - t'| \ge \frac12 |t - c|$, both values are at most $M|t - c|^{s - \sigma} \le M'|t - t'|^{s - \sigma}$. Otherwise the derivative on $\Gamma$ between $t'$ and $t$ is at most $M |t - c|^{s - \sigma - 1}$, and the difference is at most $M|t - c|^{s - \sigma - 1} |t - t'| \le M'' |t - t'|^\beta$. So $\psi$ is a product of Hölder continuous functions. We make $\beta$ smaller than $s$. The end $b$ is the same.

Now we take a smooth function $\eta$ that is 1 near $c$ and 0 near the other end. The density $(1 - \eta)\rho$ is 0 near $c$, and its Cauchy integral is holomorphic at $c$. For $\eta\rho = \eta\psi \, (t - c)^{-s}$ we use part 3 of @prop:plem-ends, for $b$ with the arc in the other direction. So
$$ |\Psi(z)| \le M |z - c|^{-s} \qquad \text{near } c , $$ {#eq:rhpr-end-growth}
for each $s \in (0, 1)$ with $s > \sigma$. By part 1 $|X\Psi| \le M |z - c|^{\sigma - s}$. If $c \in B$, then $\sigma \ge 0$ and $s$ can be as close to $\sigma$ as we like, so $X\Psi$ is almost bounded. If $c \notin B$, then $\sigma > -1$ and $s$ can be as close to 0 as we like, so $\delta = s - \sigma < 1$ is possible. At the inner points $\Psi^+ - \Psi^- = \rho$ by part 1 of @prop:plem-ends, used for $\rho$ times a function that is 0 near the ends. So $(X\Psi)^+ = G(X\Psi)^- + g$, and $X\Psi$ is a solution in the class $B$. The difference of two solutions is described by part 2. This is part 3.

*Step 4.* The function $\rho$ is integrable, because $s < 1$. So @eq:rhpr-moment-series holds for $\Psi$. The rest of the counts follows from $z^\kappa X(z) \to 1$, word for word as in the proof of @thm:rhpr-nonhomogeneous. For the independence let $\sum_m c_m \mu_m = 0$ for all $g \in C^\alpha(\Gamma)$. This says $\int_\Gamma g \, \frac{p}{X^+} \, d\tau = 0$ with $p(\tau) = \sum_m c_m \tau^m$. With functions $g$ that are 0 outside a short piece of $\Gamma$ it follows that $p = 0$ on $\Gamma$. So all $c_m$ are 0.
:::

The proof gives more if $c \in B$ and $\gamma_c$ is a real number in $(0, 1)$. Then $s = \gamma_c$ is possible in @eq:rhpr-end-density, since $\frac{g}{E^+}$ is Hölder continuous. So $|\Psi(z)| \le M|z - c|^{-\gamma_c}$, and each solution is bounded at $c$.

## A constant coefficient

Let $\Gamma = [-1, 1]$, $a = -1$, $b = 1$, and $G = e^{2\pi i\gamma}$ with $0 < \gamma < 1$. With $h = 2\pi i\gamma$ we get $\gamma_a = n_a - \gamma$ and $\gamma_b = n_b + \gamma$, and
$$ e^{Ch} = \Big( \frac{z - 1}{z + 1} \Big)^\gamma , $$ {#eq:rhpr-constant}
the branch off $[-1, 1]$ that tends to 1 at $\infty$. Above the segment the argument of $\frac{z - 1}{z + 1}$ is $\pi$, and below it is $-\pi$. So the quotient of the limits is $e^{2\pi i\gamma}$, as it must be. The function is 0 at 1 and unbounded at $-1$. It is the canonical solution for $B = \{1\}$ (@fig:rhpr-arc). The table lists all four classes. The products of powers there mean @eq:rhpr-constant times integer powers of $z + 1$ and $z - 1$.

| $B$ | $n_a$, $n_b$ | $X$ | $\kappa$ |
| --- | --- | --- | --- |
| $\varnothing$ | $0$, $-1$ | $(z + 1)^{-\gamma} (z - 1)^{\gamma - 1}$ | 1 |
| $\{-1\}$ | $1$, $-1$ | $(z + 1)^{1 - \gamma} (z - 1)^{\gamma - 1}$ | 0 |
| $\{1\}$ | $0$, $0$ | $(z + 1)^{-\gamma} (z - 1)^\gamma$ | 0 |
| $\{-1, 1\}$ | $1$, $0$ | $(z + 1)^{1 - \gamma} (z - 1)^\gamma$ | $-1$ |

::: figure fig:rhpr-arc {fig=n24-rhpr-arc width=0.72}
The modulus of $\big( \frac{z - 1}{z + 1} \big)^\gamma$ on the real line for $\gamma = \frac14$, $\frac12$ and $-\frac12$. On the segment $[-1, 1]$ both limits have the same modulus. A positive $\gamma$ gives the value 0 at 1 and an unbounded function at $-1$. The sign of $\gamma$ exchanges the ends.
:::

::: example ex:rhpr-root (The coefficient -1 and the square root)
For $G = -1$ we have $\gamma = \frac12$, and the four canonical solutions are
$$ \frac{1}{\sqrt{z^2 - 1}} , \qquad \sqrt{\frac{z + 1}{z - 1}} , \qquad \sqrt{\frac{z - 1}{z + 1}} , \qquad \sqrt{z^2 - 1} , $$ {#eq:rhpr-roots}
with the branches off $[-1, 1]$ that behave at $\infty$ like $\frac1z$, 1, 1 and $z$. Each of them changes its sign from one side of the segment to the other. The solutions of $\Phi^+ = -\Phi^-$ that tend to 0 at $\infty$ are $\frac{c}{\sqrt{z^2 - 1}}$ in the class $\varnothing$, and only 0 in the other three classes.
:::

## The airfoil equation again

@thm:siec-finite-hilbert solves the equation of a thin wing with Chebyshev polynomials,
$$ \frac1\pi \operatorname{PV} \int_{-1}^1 \frac{\varphi(t)}{t - x} \, dt = f(x) \qquad (-1 < x < 1) . $$ {#eq:rhpr-airfoil}
Let $f \in C^\alpha([-1, 1])$ with $0 < \alpha < 1$. The left side is $iS\varphi$, so $S\varphi = -if$. We look for $\varphi$ among the functions $\Phi^+ - \Phi^-$, where $\Phi$ is in a class $B$ and $\Phi(\infty) = 0$. For such a function
$$ \Phi = C\varphi , \qquad S\varphi = \Phi^+ + \Phi^- . $$ {#eq:rhpr-arc-density}
To prove the first formula, let $z$ be off $\Gamma$, and integrate $\frac{\Phi(\tau)}{\tau - z}$ over a closed curve around $\Gamma$ that does not go around $z$. The curve consists of two lines parallel to the segment and two small circular arcs of the radius $r$ around the ends. By Cauchy's formula for the outside and $\Phi(\infty) = 0$ the integral is $-2\pi i \, \Phi(z)$. When the lines move to the segment, we get $\int (\Phi^- - \Phi^+) \frac{d\tau}{\tau - z}$ over $[-1 + r, 1 - r]$, plus the arcs. These have the length $O(r)$, and $|\Phi| = O(r^{-\delta})$ on them with $\delta < 1$. So their part tends to 0 for $r \to 0$. The second formula follows from the first one and part 1 of @prop:plem-ends, because $\varphi$ is Hölder continuous on each closed part of $(-1, 1)$.

So @eq:rhpr-airfoil is the problem $\Phi^+ = -\Phi^- - if$ with $\Phi(\infty) = 0$. By @thm:rhpr-arcs $\Phi = X(\Psi + P)$. Since $X^- = -X^+$,
$$ \varphi = \Phi^+ - \Phi^- = X^+ \Big( S \Big( \frac{-if}{X^+} \Big) + 2P \Big) . $$
Let $q$ be a positive function that is $X^+$ times a constant. The constant cancels in the first term, and
$$ \varphi(x) = -\frac{q(x)}{\pi} \operatorname{PV} \int_{-1}^1 \frac{f(t)}{q(t) \, (t - x)} \, dt + c \, q(x) . $$ {#eq:rhpr-airfoil-solution}
The number $\kappa$ of the class says what happens to $c$:

| $\varphi$ almost bounded at | $q(x)$ | $\kappa$ | solutions |
| --- | --- | --- | --- |
| no end | $\frac{1}{\sqrt{1 - x^2}}$ | 1 | one free constant $c$ |
| $-1$ | $\sqrt{\frac{1 + x}{1 - x}}$ | 0 | exactly one, $c = 0$ |
| $1$ | $\sqrt{\frac{1 - x}{1 + x}}$ | 0 | exactly one, $c = 0$ |
| $-1$ and $1$ | $\sqrt{1 - x^2}$ | $-1$ | $c = 0$, only if $\int_{-1}^1 \frac{f(t)}{\sqrt{1 - t^2}} \, dt = 0$ |

For a wing, $\varphi$ is the density of the circulation. The end where the air leaves the wing is sharp, and the speed must stay bounded there. This picks one of the two lines with $\kappa = 0$. The four lines agree with parts 2 to 4 of @thm:siec-finite-hilbert. There the solutions are sought in an $L^2$ space with a weight, and here the class of the canonical solution says what is allowed at the ends.

::: algorithm alg:rhpr-airfoil (The airfoil equation in four classes)
Input: `f`, the class as two truth values `left` (bounded at $-1$) and `right` (bounded at 1), the point `x`, and the number `n` of nodes. Output: $\varphi(x)$ with $c = 0$. The program writes $f(t) = f(x) + (f(t) - f(x))$. The integral with the constant $f(x)$ is known in closed form. The rest has a smooth function times $\frac{1}{\sqrt{1 - t^2}}$, and the Gauss rule with the nodes $\cos \frac{\pi (j + 1/2)}{n}$ computes it. The point $x$ must not be a node, because the quotient $\frac{f(t) - f(x)}{t - x}$ then has no value. For $x = 0$ this happens with each odd $n$.

```go file=examples/N24/rhp/rhp.go region=airfoil
q := math.Sqrt(1 - x*x)
weight := func(t float64) float64 { return 1 } // r(t) sqrt(1 - t^2), r = 1/q
own := 0.0                                     // PV int r(t)/(t - x) dt
switch {
case left && !right:
    q = math.Sqrt((1 + x) / (1 - x))
    weight, own = func(t float64) float64 { return 1 - t }, -math.Pi
case right && !left:
    q = math.Sqrt((1 - x) / (1 + x))
    weight, own = func(t float64) float64 { return 1 + t }, math.Pi
case !left && !right:
    q = 1 / math.Sqrt(1-x*x)
    weight, own = func(t float64) float64 { return 1 - t*t }, -math.Pi*x
}
sum := f(x) * own
for j := 0; j < n; j++ {
    t := math.Cos(math.Pi * (float64(j) + 0.5) / float64(n))
    sum += math.Pi / float64(n) * weight(t) * (f(t) - f(x)) / (t - x)
}
return -q * sum / math.Pi
```
:::

For $f(x) = e^x$ and $n = 64$ the program gives these values.

| $x$ | $-0.9$ | $-0.5$ | $0.1$ | $0.5$ | $0.9$ |
| --- | --- | --- | --- | --- | --- |
| bounded at $-1$ | $-0.02759$ | $-0.01707$ | $0.26500$ | $0.98409$ | $4.76389$ |
| bounded at $1$ | $-5.83670$ | $-2.94093$ | $-2.27989$ | $-1.93976$ | $-1.04522$ |
| no end, $c = 0$ | $-1.63558$ | $-0.82641$ | $-0.43944$ | $0.17475$ | $3.15590$ |

The differences of two rows are multiples of $\frac{1}{\sqrt{1 - x^2}}$. Put into the left side of @eq:rhpr-airfoil at $x = 0.31$, all three give $e^{0.31} = 1.36343$ with an error below $10^{-10}$. The fourth class has no solution, because $\int_{-1}^1 \frac{e^t}{\sqrt{1 - t^2}} \, dt > 0$. The formula still gives numbers, but the left side of the equation is then 0.09736 in place of 1.36343. A program must test the condition before it uses the formula.

## Jumps on a closed curve

A coefficient on a closed curve $\Gamma$ that is Hölder continuous up to one jump at a point $c$ is of the same kind. We cut $\Gamma$ at $c$. The curve is then an arc whose two ends are the same point, and $h = \log G$ has two limits $h(c+)$ and $h(c-)$ there. Here $h(c+)$ is the limit from the points after $c$ in the direction of $\Gamma$, and $h(c-)$ is the limit from the points before $c$. The start of the arc gives the term $-\frac{h(c+)}{2\pi i} \log(z - c)$ of $Ch$, and its end gives $\frac{h(c-)}{2\pi i} \log(z - c)$. We state the result without a proof: $X$ behaves near $c$ like the power
$$ (z - c)^{\gamma_c} , \qquad \gamma_c = n + \frac{h(c-) - h(c+)}{2\pi i} , \qquad n \in \mathbb{Z} , $$ {#eq:rhpr-jump-exponent}
times a function that is bounded and bounded away from 0. The integer $n$ again belongs to the class of solutions. With $X = (z - c)^n e^{Ch}$ the index of the class is $-n$. @exr:rhpr-jump treats an example with all formulas. For more jumps there is one factor for each of them. An arc $\Gamma_0$ is the special case in which $\Gamma_0$ is a part of $\Gamma$ and $G = 1$ on the rest. Then the coefficient has two jumps, and @eq:rhpr-jump-exponent gives @eq:rhpr-exponents.

::: check chk:rhpr-arcs
1. Let $\Gamma = [-1, 1]$ and $G = i$. Find $\gamma$ and the behavior of the canonical solution at both ends in the class $\{-1, 1\}$.
2. Let $G$ be real and positive on an arc. Which real parts do the exponents have? How many almost bounded solutions of $\Phi^+ = G\Phi^-$ are bounded at $\infty$?
3. Does @eq:rhpr-airfoil for $f(x) = x$ have a solution that is bounded at both ends?
:::
