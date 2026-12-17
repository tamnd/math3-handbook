---
title: Uniqueness of measures
---

How much must we know about a measure to know it on all sets? This section answers: its values on a π-system that generates the σ-algebra, together with one condition of finiteness. On the line, the values on the intervals $(a, b]$ are enough.

## Finite measures

::: theorem thm:salg-uniqueness (Uniqueness of finite measures)
Let $\mathcal{P}$ be a π-system on $X$, and let $\mu$ and $\nu$ be finite measures on $\sigma(\mathcal{P})$ with $\mu(X) = \nu(X)$ and $\mu(A) = \nu(A)$ for all $A \in \mathcal{P}$. Then $\mu = \nu$ on $\sigma(\mathcal{P})$.
:::

::: proof
Let $\mathcal{D}$ be the family of the sets $E \in \sigma(\mathcal{P})$ with $\mu(E) = \nu(E)$. It contains $\mathcal{P}$. It is a Dynkin system. First, $X \in \mathcal{D}$. Next, if $E \in \mathcal{D}$, then by part 1 of @prop:salg-subadditive, with finite values, $\mu(E^c) = \mu(X) - \mu(E) = \nu(X) - \nu(E) = \nu(E^c)$. Last, if the $E_n \in \mathcal{D}$ are disjoint, then $\mu\left(\bigcup_n E_n\right) = \sum_n \mu(E_n) = \sum_n \nu(E_n) = \nu\left(\bigcup_n E_n\right)$. By @thm:salg-pi-lambda, $\sigma(\mathcal{P}) \subseteq \mathcal{D}$.
:::

If $X \in \mathcal{P}$, the condition $\mu(X) = \nu(X)$ is part of the agreement on $\mathcal{P}$. The two hypotheses are both needed.

- The family must be a π-system. In the worked case of @sec:salg-pi-lambda, $\mu = \delta_1 + \delta_3$ and $\nu = \delta_2 + \delta_4$ agree on $\{1, 2\}$, $\{2, 3\}$ and $X$, and these sets generate the power set of $\{1, 2, 3, 4\}$, but $\mu \ne \nu$.
- The total masses must agree when $X \notin \mathcal{P}$. On $X = \{1, 2\}$ with $\mathcal{P} = \{\{1\}\}$, the measures $\delta_1$ and $\delta_1 + \delta_2$ agree on $\mathcal{P}$ and differ on $\{2\}$.

## σ-finite measures

::: proposition prop:salg-sigma-finite-uniqueness (Uniqueness of σ-finite measures)
Let $\mathcal{P}$ be a π-system on $X$, and let $\mu$ and $\nu$ be measures on $\sigma(\mathcal{P})$ that agree on $\mathcal{P}$. Suppose there are sets $X_1 \subseteq X_2 \subseteq \dots$ in $\mathcal{P}$ with $\bigcup_n X_n = X$ and $\mu(X_n) < \infty$ for all $n$. Then $\mu = \nu$ on $\sigma(\mathcal{P})$.
:::

::: proof
Fix $n$ and put $\mu_n(E) = \mu(E \cap X_n)$ and $\nu_n(E) = \nu(E \cap X_n)$ for $E \in \sigma(\mathcal{P})$. These are finite measures on $\sigma(\mathcal{P})$: if the $E_k$ are disjoint, so are the $E_k \cap X_n$. For $A \in \mathcal{P}$ the set $A \cap X_n$ lies in $\mathcal{P}$, so $\mu_n(A) = \nu_n(A)$, and $\mu_n(X) = \mu(X_n) = \nu(X_n) = \nu_n(X)$. By @thm:salg-uniqueness, $\mu_n = \nu_n$. For $E \in \sigma(\mathcal{P})$ the sets $E \cap X_n$ increase to $E$, so by @thm:salg-continuity
$$ \mu(E) = \lim_n \mu(E \cap X_n) = \lim_n \nu(E \cap X_n) = \nu(E) . $$
:::

## Measures on the line

@fig:salg-uniqueness shows the case that matters most. The left panel shows half-lines $(-\infty, x]$. For a finite measure $\mu$ on $\mathcal{B}(\mathbb{R})$ let $F(x) = \mu((-\infty, x])$. The right panel shows such an $F$: it increases, and a point mass makes it jump. The measure of $(a, b]$ is the rise $F(b) - F(a)$ of the graph.

::: figure fig:salg-uniqueness {fig=n6-salg-uniqueness width=0.95}
Left: three half-lines $(-\infty, x_1]$, $(-\infty, x_2]$, $(-\infty, x_3]$. They form a π-system that generates the Borel sets. Right: the function $F(x) = \mu((-\infty, x])$ of a measure with a smooth part and a point mass, where $F$ jumps. The measure of $(a, b]$ is the rise $F(b) - F(a)$.
:::

::: corollary cor:salg-line (Measures on the line)
Let $\mu$ and $\nu$ be measures on $\mathcal{B}(\mathbb{R})$ with $\mu((a, b]) = \nu((a, b]) < \infty$ for all $a < b$. Then $\mu = \nu$. If $\mu$ and $\nu$ are finite and $\mu((-\infty, x]) = \nu((-\infty, x])$ for all $x$, then $\mu = \nu$.
:::

::: proof
The intervals $(a, b]$ with $a < b$, together with $\emptyset$, form a π-system that generates $\mathcal{B}(\mathbb{R})$ (@prop:salg-borel-generators), and $X_n = (-n, n]$ increase to $\mathbb{R}$. Apply @prop:salg-sigma-finite-uniqueness. For the second claim, the half-lines form a π-system that generates $\mathcal{B}(\mathbb{R})$, and $\mu(\mathbb{R}) = \lim_n \mu((-\infty, n]) = \nu(\mathbb{R})$ by @thm:salg-continuity. Apply @thm:salg-uniqueness.
:::

So there is at most one measure on $\mathcal{B}(\mathbb{R})$ with $\mu((a, b]) = b - a$ for all $a < b$. Chapter 3 shows that there is one, Lebesgue measure, and more generally one measure with $\mu((a, b]) = F(b) - F(a)$ for each increasing right-continuous $F$.

The finiteness in @cor:salg-line is needed. Let $\mu$ be the counting measure on $\mathcal{B}(\mathbb{R})$ and $\nu = 2 \mu$. Each interval $(a, b]$ with $a < b$ is infinite, so $\mu((a, b]) = \nu((a, b]) = \infty$. But $\mu(\{0\}) = 1$ and $\nu(\{0\}) = 2$.

In the plane and in $\mathbb{R}^n$ the boxes $(a_1, b_1] \times \dots \times (a_n, b_n]$ play the role of the intervals. The intersection of two such boxes is a box or empty, so they form a π-system, and they generate $\mathcal{B}(\mathbb{R}^n)$ by @prop:salg-dyadic. So a measure on $\mathcal{B}(\mathbb{R}^n)$ that is finite on bounded boxes is fixed by its values on the boxes. In particular there is at most one measure that gives each box its volume.

::: check chk:salg-uniqueness
1. Let $\mu$ and $\nu$ be probability measures on $\mathcal{B}(\mathbb{R})$ with $\mu([x, \infty)) = \nu([x, \infty))$ for all $x$. Show that $\mu = \nu$.
2. Find two different measures on $\mathcal{B}(\mathbb{R})$ that agree on all open intervals.
3. Let $F(x) = \mu((-\infty, x])$ for a finite measure $\mu$. Express $\mu(\{a\})$ through $F$.
:::
