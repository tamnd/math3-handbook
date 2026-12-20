---
title: Exercises
---

::: exercise exr:cmul-forms-twenty {level=1}
List the reduced forms of discriminant $-20$ from @def:cmul-reduced, and find $h(-20)$. Draw the roots $\tau_f$ in the fundamental domain $F$.
:::

::: exercise exr:cmul-sqrt-minus-three {level=1}
Let $\mathcal{O} = \mathbb{Z}[\sqrt{-3}]$. (a) Find its discriminant and its conductor in $\mathbb{Z}[\omega]$. (b) Find its units, and compare with the six units of $\mathbb{Z}[\omega]$. (c) Find the reduced form $f$ with $\tau_f = \sqrt{-3}$, and show that $h(-12) = 1$.
:::

::: exercise exr:cmul-j-i {level=1}
At $\tau = i$ we have $q = e^{-2\pi} \approx 0.0018674427$. The next coefficients of @eq:cmul-q-expansion are $c_4 = 20245856256$ and $c_5 = 333202640600$. Add the seven terms $1/q, 744, c_1q, \dots, c_5q^5$ one at a time, and compare the partial sums with $j(i) = 1728$.
:::

::: exercise exr:cmul-primary {level=1}
For $p = 5$ and $p = 17$, list all pairs $(A, B)$ with $p = A^2 + B^2$. Pick those with $B$ even and $A + B \equiv 1 \pmod 4$. Check $a_p = 2A$ of @thm:cmul-gaussian-count against a count of the points of $y^2 = x^3 - x$ over $\mathbb{F}_p$ by Legendre symbols.
:::

::: exercise exr:cmul-lean-i-four {level=1 lean=true}
The automorphism $[i]$ of $y^2 = x^3 - x$ acts on the torus as $z \mapsto iz$. Prove in Lean that `Complex.I ^ 4 = 1` and `Complex.I ^ 2 ≠ 1`, using `Complex.I_sq` and `norm_num`. Deduce that $[i]$ has order 4 in the group of automorphisms of $E$.
:::

::: exercise exr:cmul-h-twenty-three {level=2}
(a) Show that the reduced forms of discriminant $-23$ are $[1, 1, 6]$, $[2, 1, 3]$ and $[2, -1, 3]$, so $h(-23) = 3$. (b) Show that $j$ of the roots of $[2, 1, 3]$ and $[2, -1, 3]$ are complex conjugates, and that $j$ of the root of $[1, 1, 6]$ is real. (c) The roots of $H_{-23}$ are about $-3493225.69997$ and $737.84998 \pm 1764.0189i$. Check that their sum is close to the coefficient $-3491750$ of $x^2$ with the sign changed.
:::

::: exercise exr:cmul-omega {level=2}
Let $E$ be $y^2 = x^3 + 1$ over $\mathbb{C}$, with $\operatorname{End}(E) = \mathbb{Z}[[\omega]]$. (a) Show that the dual of $[\omega]$ is $[\omega]^2 = -1 - [\omega]$. (b) Use (a) to give a second proof of @eq:cmul-omega-degree. (c) Find the six endomorphisms of degree 3, and show that they all have the kernel $\{O, (0, 1), (0, -1)\}$.
:::

::: exercise exr:cmul-a-thirteen {level=2}
Use $13 = 3^2 + 2^2$ to predict $a_{13}$ and $\#E(\mathbb{F}_{13})$ for $E : y^2 = x^3 - x$. Count the points by Legendre symbols, and list them. Check that every point $P$ has $2P \in \{O, (0, 0)\}$.
:::

::: exercise exr:cmul-lattice-x3-plus-1 {level=2}
Let $\Lambda$ be the lattice of $y^2 = x^3 + 1$ from @thm:ctor-j-agree. (a) Show that $g_2(\Lambda) = 0$ and $g_3(\Lambda) = -4$. (b) Show that $\omega\Lambda$ has the same $g_2$ and $g_3$, and deduce $\omega\Lambda = \Lambda$. (c) Let $c \in \Lambda$ be a nonzero element of least absolute value. Show that $\Lambda = c(\mathbb{Z} + \mathbb{Z}\omega)$, using that each complex number lies within $1/\sqrt{3}$ of a point of $\mathbb{Z}[\omega]$.
:::

::: exercise exr:cmul-seven-isogeny {level=2}
Let $x_0 = (-7 + \sqrt{-7})/2$, $A = 3x_0$ and $B = 3x_0^2 - 35$, as in the proof of @prop:cmul-j-values. (a) Show that $x_0^2 + 7x_0 + 14 = 0$, and find $A$ and $B$ in the form $u + v\sqrt{-7}$. (b) Find $A' = -2A$ and $B' = A^2 - 4B$ of the image curve of @prop:isog-two-isogeny. (c) Show that the image curve has $j = -3375$.
:::

::: exercise exr:cmul-compute {level=2 compute=true}
(a) Run `J` with 200 bits on the form $[1, 1, 41]$, and compare the result with $-640320^3$. How large is the imaginary part? (b) Run `Hilbert` with 200 bits for every discriminant $-100 \le D \le -3$. Which $D$ has the largest degree, and which the largest coefficient? (c) Find the least precision of the form $32k$ bits at which `Hilbert` succeeds for that $D$.
:::

::: exercise exr:cmul-reduced-unique-proof {level=3}
Prove the uniqueness in @thm:cmul-reduced-unique without the second claim of @prop:ell-fundamental-domain. (a) For a reduced form $f = [a, b, c]$, show that $f(x, y) \ge (a - |b| + c)\min(x^2, y^2)$. (b) Deduce that $a$ is the least value of $f$ at a pair of coprime integers. (c) Let $f' = f \circ g$ be reduced, with $g \in \mathrm{SL}_2(\mathbb{Z})$. Show that $f' = f$, first when $a < c$, and then when $a = c$.
:::

::: exercise exr:cmul-orders-proof {level=3}
Prove part 1 of @thm:cmul-orders. Write $\alpha = x + y\sqrt{-d}$ with $x, y \in \mathbb{Q}$, and show that integer trace and norm force $2x$ and $2y$ to be integers. Then sort the cases by $-d \bmod 4$.
:::

::: exercise exr:cmul-gaussian-factor {level=3}
Give a second proof that $\varphi \equiv 1$ modulo $2 + 2[i]$ in @thm:cmul-gaussian-count. (a) Show that $\ker(1 + [i]) = \{O, (0, 0)\}$. (b) Show that $\ker(2 + 2[i])$ is the subgroup $H$ of 8 points of the proof, and that $2 + 2[i]$ is separable. (c) Apply @lem:isog-factor to $1 - \varphi$, and deduce the congruences on $A$ and $B$.
:::

::: exercise exr:cmul-real-boundary {level=3}
(a) Show that $g_k(\bar{\Lambda}) = \overline{g_k(\Lambda)}$ for $k = 2, 3$, and deduce $j(-\bar\tau) = \overline{j(\tau)}$. (b) Show that $j$ is real on the imaginary axis and on the whole boundary of $F$. On the arc, use $-\bar\tau = -1/\tau$. (c) Conversely, let $\tau \in F$ with $j(\tau)$ real. Use @thm:ell-uniformization and the second claim of @prop:ell-fundamental-domain to show that $\tau$ lies on the boundary of $F$ or on the imaginary axis.
:::

::: exercise exr:cmul-eisenstein-proof {level=3}
Give a second proof of the congruences in @prop:cmul-eisenstein-count. (a) Show that the 12 points found in the proof form $\ker 2(1 - [\omega])$, and that $2(1 - [\omega])$ is separable. (b) Apply @lem:isog-factor to $1 - \varphi$, and deduce $\varphi \equiv 1$ modulo $2(1 - [\omega])$. (c) Translate this into $a$ odd, $b$ even and $a + b \equiv 1 \pmod 3$.
:::

::: exercise exr:cmul-gauss1801 {level=4 source=gauss1801}
Gauss wrote forms as $ax^2 + 2bxy + cy^2$, with determinant $b^2 - ac$, and studied them in Section V of [@gauss1801]. (a) Show that his forms of determinant $-n$ with $\gcd(a, 2b, c) = 1$ are our primitive forms of discriminant $-4n$ with even middle coefficient. (b) Show that every form of discriminant $-4n$ has even middle coefficient, so Gauss's class number for determinant $-n$ is $h(-4n)$. (c) Gauss conjectured that each class number occurs for only finitely many determinants. Find the $n \le 100$ with $h(-4n) = 1$ from @eq:cmul-class-one-list.
:::

::: exercise exr:cmul-heegner1952 {level=4 source=heegner1952}
Let $p \equiv 3 \pmod 4$ be a prime with $p \ge 7$, and $k = (p + 1)/4$. (a) Suppose $h(-p) = 1$. Show that $x^2 + x + k$ is prime for $0 \le x \le k - 2$. If $\ell$ is a prime factor of a composite value, consider the form $[\ell, 2x + 1, (x^2 + x + k)/\ell]$. (b) Conversely, show that if $h(-p) > 1$, then some value with $0 \le x \le k - 2$ is composite. (c) Heegner proved @thm:cmul-class-one in 1952, and Stark found an independent proof in 1967 [@stark1967]. Use the theorem to find all such $p$, and check that $x^2 + x + 41$ is prime for $0 \le x \le 39$.
:::

## Talk about it

1. Why does a lattice with a multiplier $\alpha \notin \mathbb{Z}$ have a $\tau$ that solves a quadratic equation? Explain it with @fig:cmul-opening.
2. The values $j(\tau_f)$ are found by an analytic series, yet they are algebraic integers. Which steps of Section 10.5 use analysis, and which use algebra?
3. Teach it: explain with @fig:cmul-gaussian why $a_p$ of $y^2 = x^3 - x$ is twice an odd number for every $p \equiv 1 \pmod 4$.
4. Project: with `Hilbert`, compute $H_D$ for all $D$ with $h(D) = 2$ and $|D| \le 100$. Factor each modulo a few primes $p$, and relate the roots modulo $p$ to the curves of Atkin and Morain.
