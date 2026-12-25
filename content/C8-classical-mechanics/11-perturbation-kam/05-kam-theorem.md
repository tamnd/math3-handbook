---
title: The KAM theorem
---

Kolmogorov announced in 1954 that most invariant tori survive a small perturbation [@kolmogorov1954]. Arnold gave a proof for analytic Hamiltonian functions [@arnold1963], and Moser proved a theorem for smooth maps of an annulus [@moser1962]. We state the theorem, explain its hypotheses, and show the idea of the proof.

## The statement

The theorem holds on to the frequencies, not to the actions. We fix a good frequency vector and look for the torus that has it. For this the frequency must change with the action.

::: definition def:kam-nondegenerate (Kolmogorov nondegeneracy condition)
The integrable Hamiltonian function $H_0(I)$ satisfies the **Kolmogorov nondegeneracy condition** on $D$ if
$$ \det\frac{\partial^2H_0}{\partial I^2}(I) \ne 0 \qquad \text{for all } I \in D . $$ {#eq:kam-nondegenerate}
:::

::: lean def:kam-nondegenerate
:::

The matrix is the derivative of the frequency map $\nu = \partial H_0/\partial I$. So by @thm:inverse-function the map is a local diffeomorphism, and near each frequency vector there are Diophantine ones that belong to some torus.

::: theorem thm:kam-kam (KAM theorem) {lean="none: the book quotes the theorem without a proof, and Mathlib does not have it"}
Let $D \subseteq \mathbb{R}^n$ be open, let $H_0$ be real analytic on $D$ and $H_1$ real analytic on $T^n \times D$, and let $H_0$ satisfy the condition @eq:kam-nondegenerate. Let $D_0 \subset D$ be compact, $\tau > n - 1$ and $\gamma > 0$. Then there is an $\varepsilon_0 > 0$ such that for $0 < \varepsilon < \varepsilon_0$ the following holds for $H = H_0 + \varepsilon H_1$.

1. Let $I_* \in D_0$ have a frequency vector $\nu_* = \nu(I_*)$ that satisfies @eq:kam-diophantine with $\gamma$ and $\tau$. Then $H$ has an invariant torus that is an analytic image of $T^n$. In suitable angles $\theta$ on it, the motion is $\theta' = \nu_*$. As $\varepsilon \to 0$ this torus tends to $T^n \times \{I_*\}$.
2. Now allow every $\gamma > 0$ in claim 1. The measure of the set of all points of $T^n \times D_0$ that lie on none of these invariant tori tends to $0$ as $\varepsilon \to 0$.
:::

This is the **KAM theorem**, named after Kolmogorov, Arnold and Moser. We do not prove it here. Proofs are in [@arnold1963] and, for maps of an annulus, in [@moser1962]. A survey with many extensions is in [@arnold1989, Appendix 8].

Read the statement slowly. It speaks about all time, from $-\infty$ to $\infty$. On a surviving torus the actions stay near $I_*$ for ever, and the motion is quasi-periodic. For most initial points the answer to our second question is therefore that nothing dramatic happens. The theorem says nothing about the other points. They form a set of small measure. But for a fixed $\gamma$ the tori of claim 1 fill a closed set without interior points, so the rest is open and dense.

@prop:kam-diophantine-measure explains why claim 2 follows from claim 1 in spirit. For small $\gamma$ most frequency vectors are Diophantine with $\gamma$ and $\tau$, and by the nondegeneracy condition so are the frequency vectors of most actions.

## Which systems are nondegenerate?

::: example ex:kam-degenerate (Four integrable systems)
- For free rotors, $H_0 = \frac12\sum I_j^2$, the matrix is the identity. The condition holds.
- For harmonic oscillators, $H_0 = \sum\nu_jI_j$, the matrix is $0$. All tori have the same frequencies, and the theorem says nothing.
- For the Kepler problem in space, $H_0$ depends on one action only, by @prop:hjac-delaunay. The matrix has rank $1$. So the theorem does not apply to the planets directly. Arnold extended the theorem for this purpose [@arnold1963b].
- For a periodic force, $\hat H_0 = H_0(I) + P$ in @eq:kam-extended, and the matrix has a zero row. Here a variant of the theorem needs only $\det(\partial^2H_0/\partial I^2) \ne 0$, because the second frequency is $1$ and never changes. For $n = 1$ this is @thm:kam-twist.
:::

## Why the proof works

This part is an outline, not a proof. Kolmogorov does not transform the whole function $H$. He looks at one torus, and he wants the form
$$ H(\varphi, I) = E + \langle\nu_*, I\rangle + O(\lvert I\rvert^2) $$ {#eq:kam-normal-form}
where the last term can depend on $\varphi$. If $H$ has this form, then the torus $I = 0$ is invariant and has the frequency vector $\nu_*$. At the start $H$ differs from the form by terms of the size $\varepsilon$, namely by a function of $\varphi$ and by a part linear in $I$.

One step is a symplectic change of variables that removes these terms at the order $\varepsilon$. It uses three things.

1. The homological equation, solved twice for the fixed vector $\nu_*$. It loses a factor from the small divisors and some smoothness, but @eq:kam-diophantine controls the loss.
2. A small shift of the actions. It keeps the frequency at $\nu_*$, and here the nondegeneracy condition enters.
3. A symplectic map instead of a formal substitution. So the new system is Hamiltonian again, and the step can be repeated.

You carry out one step in @exr:kam-kolmogorov. The new error has the size $\varepsilon^2$ and not $\varepsilon$. So the method behaves like Newton's method.

::: example ex:kam-newton (Newton beats the small divisors)
In step $j$ the small divisors cost a factor that grows like $b^j$, since the domain shrinks in each step. So the errors satisfy $\varepsilon_{j + 1} \le Cb^j\varepsilon_j^2$ with $C \ge 1$ and $b > 1$. Put $e_j = Cb^{j + 1}\varepsilon_j$. Then
$$ e_{j + 1} = Cb^{j + 2}\varepsilon_{j + 1} \le C^2b^{2j + 2}\varepsilon_j^2 = e_j^2 . $$ {#eq:kam-newton}
If $e_0 = Cb\,\varepsilon_0 < 1$, then $e_j \le e_0^{2^j}$, and the errors go to $0$ faster than each power $b^{-kj}$. With a linear method, $\varepsilon_{j + 1} \le Cb^j\varepsilon_{j}\,\varepsilon_0$, the factor $b^j$ would win in the end.
:::

::: pitfall pit:kam-theorem (What the theorem does not say)
The number $\varepsilon_0$ of a general proof is far below the values in nature. The theorem does not prove that the solar system is stable. Also, the surviving tori do not fill an open set. A start with exact numbers from an experiment cannot tell you whether it is on a torus or in a gap.
:::

::: check chk:kam-theorem
1. Does $H_0 = \frac12I_1^2 + I_2$ satisfy the condition @eq:kam-nondegenerate? And $H_0 = \frac12I_1^2 - \frac12I_2^2$?
2. For $H_1 = 0$ all tori survive. Which ones does claim 1 of @thm:kam-kam give?
3. Let $n = 1$. Show without the theorem that all orbits with $\nu \ne 0$ survive.
:::
