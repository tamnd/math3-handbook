---
title: Exercises
---

::: exercise exr:lext-root-minus-three {level=1}
Compute $\lvert 1 + \sqrt{-3} \rvert$ in $\mathbb{Q}_2(\sqrt{-3})$ and in $\mathbb{Q}_3(\sqrt{-3})$. Then compute $\lvert \sqrt{-3} \rvert$ in both fields.
:::

::: exercise exr:lext-quartic-polygon {level=1}
Draw the Newton polygon of $x^4 + 3x^2 + 27$ over $\mathbb{Q}_3$. Find the valuations of the four roots, and $e$ and $f$ for each irreducible factor.
:::

::: exercise exr:lext-two-quadratic {level=1}
Find $e$, $f$, a uniformizer and a basis of the valuation ring over $\mathbb{Z}_5$ for $\mathbb{Q}_5(\sqrt2)$ and for $\mathbb{Q}_5(\sqrt5)$.
:::

::: exercise exr:lext-quintic-valuations {level=1}
Find the valuations of the roots of $x^5 + 10x^2 + 25$ over $\mathbb{Q}_5$ and over $\mathbb{Q}_2$. Which degrees have the irreducible factors over $\mathbb{Q}_5$?
:::

::: exercise exr:lext-dumas {level=2 source=dumas1906}
Let $K$ be a field with a discrete valuation, complete or not. Let $g(x) = a_nx^n + \dots + a_0 \in K[x]$ have a Newton polygon with one side only, and let $v(a_0) - v(a_n)$ be prime to $n$.

1. Show that $g(x)$ is irreducible over $K$.
2. Deduce Eisenstein's criterion.
3. Show that $x^3 + 4x + 4$ is irreducible over $\mathbb{Q}$. Does Eisenstein's criterion with $p = 2$ apply to it?
:::

::: exercise exr:lext-exponential {level=2}
Let $g_n(x) = 1 + x + \frac{x^2}{2!} + \dots + \frac{x^n}{n!}$.

1. Draw the Newton polygon of $g_6(x)$ over $\mathbb{Q}_2$, and find the valuations of the roots.
2. Let $p$ be a prime that divides $n$. Show that every root of $g_n(x)$ in $\bar{\mathbb{Q}}_p$ has a valuation $m$ with $0 < m < \frac1{p - 1}$. Use that $v_p(k!) < \frac k{p - 1}$ for $k \geq 1$.
3. Conclude that $g_n(x)$ has no rational root for $n \geq 2$.
:::

::: exercise exr:lext-not-equivalent {level=2}
The polynomial $x^2 - 2$ has a root $c \in \mathbb{Z}_7$ with $c \equiv 3 \pmod 7$. Let $\lvert y \rvert_1$ and $\lvert y \rvert_2$ be the absolute values on $\mathbb{Q}(\sqrt2)$ that come from the $7$-adic one by $\sqrt2 \mapsto c$ and $\sqrt2 \mapsto -c$. Show that they are norms on the $\mathbb{Q}$-vector space $\mathbb{Q}(\sqrt2)$ which are not equivalent. Use powers of one element.
:::

::: exercise exr:lext-gaussian-tensor {level=2}
Describe $\mathbb{Q}(i) \otimes_{\mathbb{Q}} \mathbb{Q}_p$ for $p = 2, 3, 5$ as a product of fields, with $e$ and $f$. For $p = 5$ find the element of the tensor product that corresponds to $(1, 0) \in \mathbb{Q}_5 \times \mathbb{Q}_5$.
:::

::: exercise exr:lext-krasner-root-two {level=2}
1. For which real numbers $r$ does Krasner's lemma say that each $b \in \bar{\mathbb{Q}}_2$ with $\lvert b - \sqrt2 \rvert < r$ has $\sqrt2 \in \mathbb{Q}_2(b)$?
2. Compute $\lvert \sqrt{10} - \sqrt2 \rvert$ in $\bar{\mathbb{Q}}_2$, and show that the largest $r$ in part 1 cannot be replaced by a larger one.
:::

::: exercise exr:lext-trace-onto {level=2}
Let $K$ be complete with a discrete valuation, and let $L/K$ be a finite extension with $e = 1$ and a separable residue extension $\ell/k$. Show that the trace maps $\mathcal{O}_L$ onto $\mathcal{O}_K$. Show with $\mathbb{Q}_2(\sqrt2)$ that this fails in general.
:::

::: exercise exr:lext-one-side {level=3}
Let $K$ be complete with a discrete valuation $v = v_K$, and let $g \in K[x]$ be monic of degree $n$, such that its polygon has one side, from $(0, h)$ to $(n, 0)$, with $\gcd(h, n) = 1$. Let $\alpha$ be a root of $g(x)$.

1. Show that $K(\alpha)/K$ has $e = n$ and $f = 1$, and that $\alpha^s\pi^t$ is a uniformizer if $sh + tn = 1$.
2. Conversely, let $L/K$ be an extension of degree $n$ with $e = n$, and let $\alpha \in L$ with $v_L(\alpha)$ prime to $n$. Show that $L = K(\alpha)$, and that the minimal polynomial of $\alpha$ has a polygon as above.
3. Find a uniformizer of $\mathbb{Q}_3(\sqrt[5]{27})$ and its minimal polynomial.
:::

::: exercise exr:lext-finitely-between {level=3}
1. Show that a finite extension of $\mathbb{Q}_p$ has only finitely many subfields that contain $\mathbb{Q}_p$.
2. Let $K = \mathbb{F}_p(s)((t))$ and $L = K(\sigma, \tau)$ with $\sigma^p = s$ and $\tau^p = t$. Find $e$, $f$ and the degree of $L/K$.
3. Show that the fields $K(\sigma + c\tau)$ with $c \in K$ are all different. So $K$ is complete with a discrete valuation, and $L/K$ has infinitely many fields between.
:::

::: exercise exr:lext-fourth-root {level=3}
Let $L = \mathbb{Q}(\alpha)$ with $\alpha^4 = 2$.

1. Find the completions of $L$ at the places over $2$, $5$ and $7$, with $e$ and $f$.
2. Compute $\lvert 2 - \alpha \rvert_w$ for all places $w$ over $2$ and over $7$, and test part 2 of @cor:lext-local-norm.
:::

::: exercise exr:lext-cp-invariants {level=3}
1. Show that $\mathbb{C}_p$ has the value group $p^{\mathbb{Q}}$ and the residue field $\bar{\mathbb{F}}_p$.
2. Show that the elements of $\mathbb{C}_p$ that are algebraic over $\mathbb{Q}$ are dense in $\mathbb{C}_p$. So $\mathbb{C}_p$ has a countable dense subset.
3. Show that no ball $\{x : \lvert x \rvert \leq r\}$ with $r > 0$ in $\mathbb{C}_p$ is compact.
:::

::: exercise exr:lext-henselian-unique {level=3}
Let $K$ be a field with a nonarchimedean absolute value and the valuation ring $\mathcal{O}$. Show that $\mathcal{O}$ is henselian (@def:lhen-henselian) if and only if the absolute value of $K$ has only one extension to each finite extension of $K$.

1. Suppose that extensions are unique. Show that for a monic irreducible $g \in \mathcal{O}[x]$ the reduction $\bar g(x)$ is a power of one irreducible polynomial.
2. Let $v$ be the place of $K$. Suppose that there are at least two places over $v$ of a finite Galois extension $N/K$ with the group $G$. Let $w$ be one of these places and $Z$ the field fixed by $D_w$. Find $b \in Z$ with $\lvert b - 1 \rvert_w < 1$ and $\lvert b \rvert_{w'} < 1$ for all other places $w'$ over $v$. What is the reduction of the minimal polynomial of $b$ over $K$?
:::

::: exercise exr:lext-not-spherical {level=4 source=robert2000}
A nonarchimedean field is *spherically complete* if every sequence $D_1 \supseteq D_2 \supseteq \dots$ of closed disks $D_n = \{x : \lvert x - a_n \rvert \leq r_n\}$ with $r_n > 0$ has a common point.

1. Show that a complete field with a discrete valuation is spherically complete.
2. Show that $\mathbb{C}_p$ is not spherically complete. Use a countable dense subset $\{c_1, c_2, \dots\}$, and choose $D_n$ such that $c_n \notin D_n$.
:::

::: exercise exr:lext-compute-degrees {level=2 compute=true}
Take the polynomials $g(x) = x^4 + ax + b$ with $1 \leq a, b \leq 10$. Leave out $x^4 + 4x + 3 = (x + 1)^2(x^2 - 2x + 3)$, which has a double root, so $99$ remain. For $p = 2$ and $p = 3$ find the pairs $(e, f)$ of the irreducible factors over $\mathbb{Q}_p$ with @alg:lext-places. How often does each type occur? For which polynomials does the algorithm not decide, and how can you decide these?
:::

::: exercise exr:lext-lean-spectral {level=2 lean=true}
In Lean with Mathlib, let `K` be a nonarchimedean normed field and `L` an algebraic extension. If `K` is complete, the function `spectralNorm K L` is the absolute value of @thm:lext-extension. Prove that it has the given values on `K`, and that an element `a : L` with `a ^ 2 = algebraMap K L c` has the size `‖c‖ ^ (1 / 2 : ℝ)`.
:::

::: lean exr:lext-lean-spectral
:::

## Talk about it

- Explain to a friend why $3 + \sqrt2$ has one size for the prime $2$ and two sizes for the prime $7$. What happens for the prime $3$?
- Krasner's lemma compares the distance to $a$ with the distance to its conjugates. Draw the picture for $\mathbb{C}$ over $\mathbb{R}$. Which factor must you add for the usual triangle inequality?
- For $\mathbb{R}$ one square root of $-1$ is enough to get an algebraically closed field. What goes wrong for $\mathbb{Q}_p$, and why do we need two infinite steps?
- Project: choose a polynomial of degree $4$ with integer coefficients, and find its factors over $\mathbb{Q}_p$ for all $p < 50$. Collect the types. Which Galois group do you expect?
