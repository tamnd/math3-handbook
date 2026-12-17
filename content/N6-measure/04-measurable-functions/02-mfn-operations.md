---
title: Operations and limits
---

The Riemann integral of Chapter 1 lost its way under pointwise limits. The functions $x^n$ on $[0, 1]$ are continuous, but their limit is $0$ on $[0, 1)$ and $1$ at the point $1$, and is not continuous. Measurable functions do not have this problem. This section shows that every usual operation, and every pointwise limit, keeps a function measurable.

## The extended real line

A supremum of real numbers can be $\infty$. For example $\sup_n n x$ is $\infty$ at each $x > 0$. So we allow the values $\pm\infty$.

::: definition def:mfn-extended-reals (Extended real line)
The **extended real line** is $\overline{\mathbb{R}} = [-\infty, \infty] = \mathbb{R} \cup \{-\infty, \infty\}$, ordered by $-\infty < x < \infty$ for each real $x$. A set $B \subseteq \overline{\mathbb{R}}$ is a Borel set when $B \cap \mathbb{R}$ is a Borel set of $\mathbb{R}$. A function $f : X \to \overline{\mathbb{R}}$ on a measurable space is measurable when $f^{-1}(B)$ is measurable for every such $B$.
:::

Every subset of $\overline{\mathbb{R}}$ has a supremum and an infimum in $\overline{\mathbb{R}}$, which is why we use it. For the arithmetic we put $x + \infty = \infty$ for $x > -\infty$, and $x \cdot \infty = \infty$ for $x > 0$. We also put $0 \cdot \infty = 0$. This last rule is the right one for integrals: a function that is $\infty$ on a null set, or $0$ on a set of infinite measure, contributes $0$. The sum $\infty + (-\infty)$ has no value.

The test of @prop:mfn-test-sets holds for $f : X \to \overline{\mathbb{R}}$: $f$ is measurable if and only if $\{f > t\}$ is measurable for each real $t$. Indeed the points $\pm\infty$ come from the sets $\{f = \infty\} = \bigcap_n \{f > n\}$ and $\{f = -\infty\} = \bigcap_n \{f > -n\}^c$.

## Sums, products, maxima

First a worked case of the main trick. Let $f(x) = x$ and $g(x) = 1 - x$ on $\mathbb{R}$, so that $f + g = 1$. Take the height $t = 0.5$. A point $x$ has $f(x) + g(x) > 0.5$. Pick a rational $q$ between $0.5 - g(x)$ and $f(x)$, which is possible since $f(x) > 0.5 - g(x)$. Then $x$ lies in $\{f > q\} \cap \{g > 0.5 - q\}$. So the set $\{f + g > t\}$ is a countable union of intersections of sets that we already know to be measurable.

::: theorem thm:mfn-operations (Operations on measurable functions)
Let $f, g : X \to \mathbb{R}$ be measurable and $c \in \mathbb{R}$. Then $f + g$, $c f$, $f g$, $\max(f, g)$, $\min(f, g)$ and $|f|$ are measurable, and so is $f / g$ when $g$ has no zero.
:::

::: proof
For the sum, the argument of the worked case gives, for each real $t$,
$$ \{f + g > t\} = \bigcup_{q \in \mathbb{Q}} \big(\{f > q\} \cap \{g > t - q\}\big) . $$
If $x$ lies in the right side, then $f(x) + g(x) > q + t - q = t$. Conversely, if $f(x) + g(x) > t$, a rational $q$ with $t - g(x) < q < f(x)$ puts $x$ in the right side. The right side is a countable union of measurable sets.

The functions $c f$, $|f|$ and $f^2$ are $g \circ f$ for continuous $g$, so they are measurable by @prop:mfn-composition. Then $f g = \frac14 \big((f + g)^2 - (f - g)^2\big)$ is measurable. For the maximum, $\{\max(f, g) > t\} = \{f > t\} \cup \{g > t\}$, and $\min(f, g) = -\max(-f, -g)$. Last, $1/g$ is the composition of $g$ with the continuous map $y \mapsto 1/y$ on $\mathbb{R} \setminus \{0\}$, so $f/g = f \cdot (1/g)$ is measurable.
:::

In particular the positive part $f^+ = \max(f, 0)$ and the negative part $f^- = \max(-f, 0)$ are measurable, and $f = f^+ - f^-$, $|f| = f^+ + f^-$. Chapter 5 defines the integral of $f$ through these two parts.

## Limits

Now take a sequence $f_1, f_2, \dots$ of functions $X \to \overline{\mathbb{R}}$. Their supremum, infimum, lim sup and lim inf are taken at each point. For example $(\limsup_n f_n)(x) = \limsup_n f_n(x)$, as in @def:limsup.

::: theorem thm:mfn-limits (Limits of measurable functions)
Let $f_1, f_2, \dots : X \to \overline{\mathbb{R}}$ be measurable. Then $\sup_n f_n$, $\inf_n f_n$, $\limsup_n f_n$ and $\liminf_n f_n$ are measurable. If $f_n(x) \to f(x)$ for each $x$, then $f$ is measurable.
:::

::: proof
The supremum is above $t$ at $x$ exactly when some $f_n(x)$ is above $t$, so
$$ \Big\{\sup_n f_n > t\Big\} = \bigcup_n \{f_n > t\} , $$
a countable union of measurable sets. Then $\inf_n f_n = -\sup_n (-f_n)$ is measurable. Next $\limsup_n f_n = \inf_n g_n$ with $g_n = \sup_{k \ge n} f_k$, and each $g_n$ is measurable by the first step. In the same way $\liminf_n f_n = \sup_n \inf_{k \ge n} f_k$ is measurable. If $f_n \to f$ at each point, then $f = \limsup_n f_n$.
:::

@fig:mfn-envelopes shows the two functions $\limsup f_n$ and $\liminf f_n$ for a sequence that does not converge.

::: figure fig:mfn-envelopes {fig=n6-mfn-envelopes width=0.8}
The functions $f_n(x) = (-1)^n (1 + 1/n) \sin(\pi x)$ on $[0, 1]$ for $n = 1, \dots, 6$, in thin lines. The even terms decrease to $\sin(\pi x)$, the lim sup, and the odd terms increase to $-\sin(\pi x)$, the lim inf. The sequence converges only at $0$ and $1$.
:::

So the class of measurable functions is closed under pointwise limits. The limit of $x^n$ on $[0, 1]$ is the indicator of $\{1\}$, a Borel measurable function. The limit of continuous functions can be much wilder, and it is still measurable. The set where a sequence converges is measurable too (@exr:mfn-convergence-set).

The theorem uses the countability of the sequence. A supremum over uncountably many measurable functions need not be measurable: for a set $E \subseteq \mathbb{R}$ that is not Borel, $\mathbf{1}_E = \sup_{a \in E} \mathbf{1}_{\{a\}}$.

::: check chk:mfn-operations
1. Let $f_n(x) = n x$ on $\mathbb{R}$. Find $\sup_n f_n$ and $\inf_n f_n$ as functions into $\overline{\mathbb{R}}$.
2. Show that $f^+ = \frac12 (|f| + f)$, and give a second proof that $f^+$ is measurable.
3. Let $f$ be measurable. Is the function $x \mapsto \lfloor f(x) \rfloor$ measurable?
:::
