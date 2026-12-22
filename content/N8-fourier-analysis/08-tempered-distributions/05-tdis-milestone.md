---
title: The milestone
---

In Chapter 5 the transform maps $L^1(\mathbb{R}^n)$ into the continuous functions, and its inverse needs an extra hypothesis. In Chapter 6 it is a unitary operator, but only on $L^2(\mathbb{R}^n)$. On $\mathcal{S}'(\mathbb{R}^n)$ there is no such limit. The next theorem is the milestone of this volume. For $T \in \mathcal{S}'(\mathbb{R}^n)$ let $\check T$ be the functional $\check T(\varphi) = T(\check \varphi)$. Since $\check \varphi(x) = \hat \varphi(-x)$, it is tempered by @eq:tdis-hat-bound. For a function in $L^1(\mathbb{R}^n)$ it is the inverse transform of @def:ftr-inverse, by the multiplication formula.

::: theorem thm:tdis-isomorphism (The Fourier transform on $\mathcal{S}'$)
1. The map $T \mapsto \hat T$ is a linear bijection of $\mathcal{S}'(\mathbb{R}^n)$ onto itself, with the inverse $T \mapsto \check T$.
2. Both maps are continuous for the weak-star topology of $\mathcal{S}'(\mathbb{R}^n)$. So the Fourier transform is a homeomorphism of $\mathcal{S}'(\mathbb{R}^n)$ for this topology.
3. If $T$ is a function in $L^1(\mathbb{R}^n)$, then $\hat T$ is the function $\hat T(\xi) = \int T(x) e^{-2\pi i x \cdot \xi} \, dx$.
:::

::: theorem thm:tdis-l2-restriction (The restriction to $L^2$)
Let $T \in \mathcal{S}'(\mathbb{R}^n)$. Then $T \in L^2(\mathbb{R}^n)$ if and only if $\hat T \in L^2(\mathbb{R}^n)$. The restriction of $T \mapsto \hat T$ to $L^2(\mathbb{R}^n)$ is the unitary operator $\mathcal{F}$ of @thm:plch-plancherel, and $\langle \hat T, \hat S \rangle = \langle T, S \rangle$ for $T, S \in L^2(\mathbb{R}^n)$.
:::

The proof of both theorems has five steps. Each step names the earlier result that it uses.

::: proof
**Step 1: the transform stays in the space.** The bound @eq:tdis-hat-bound is the continuity of $\varphi \mapsto \hat \varphi$ on $\mathcal{S}(\mathbb{R}^n)$, from @thm:ftr-schwartz-invariant. So $\hat T$ and $\check T$ are tempered for each $T \in \mathcal{S}'(\mathbb{R}^n)$. Both maps are linear in $T$ by their formulas.

**Step 2: the new transform extends the old one.** For $f \in L^1(\mathbb{R}^n)$ this is the multiplication formula, @thm:ftr-multiplication, as in part 1 of @prop:tdis-agreement. This proves part 3.

**Step 3: the inverse.** By Fourier inversion on $\mathcal{S}(\mathbb{R}^n)$, @thm:ftr-inversion, the transform of $\check \varphi$ and the inverse transform of $\hat \varphi$ are both $\varphi$. Write $U = \hat T$ and $W = \check T$. Then
$$ \check U(\varphi) = U(\check \varphi) = T(\hat{\check \varphi}) = T(\varphi) , \qquad \hat W(\varphi) = W(\hat \varphi) = T(\check{\hat \varphi}) = T(\varphi) . $$
So each map undoes the other, and both are bijections. This proves part 1.

**Step 4: weak-star continuity.** Here the topology is that of @eq:tdis-weak-star, the definition of N7. For $\varphi_1, \dots, \varphi_r \in \mathcal{S}(\mathbb{R}^n)$ and $\varepsilon > 0$, the condition $|\hat S(\varphi_i) - \hat T(\varphi_i)| < \varepsilon$ is the condition $|S(\hat \varphi_i) - T(\hat \varphi_i)| < \varepsilon$. So $S \mapsto \hat S$ maps $V(T; \hat \varphi_1, \dots, \hat \varphi_r; \varepsilon)$ into $V(\hat T; \varphi_1, \dots, \varphi_r; \varepsilon)$, and it is continuous at each $T$. The same argument with $\check \varphi_i$ gives the continuity of the inverse. This proves part 2.

**Step 5: the restriction to $L^2$.** By part 2 of @prop:tdis-agreement, $\hat T = \mathcal{F} T$ for $T \in L^2(\mathbb{R}^n)$. By Plancherel's theorem, @thm:plch-plancherel, $\mathcal{F}$ is a unitary operator of $L^2(\mathbb{R}^n)$ onto itself. So $\hat T \in L^2$ and the inner products agree. Conversely, let $\hat T \in L^2(\mathbb{R}^n)$. Since $\mathcal{F}$ is onto, $\hat T = \mathcal{F} f = \hat f$ for some $f \in L^2(\mathbb{R}^n)$. By part 1 the transform is one to one on $\mathcal{S}'(\mathbb{R}^n)$, so $T = f$.
:::

@fig:tdis-milestone shows the four spaces. The Schwartz space and its dual are kept by the transform, and so is $L^2(\mathbb{R}^n)$ between them. The space $L^1(\mathbb{R}^n)$ is not: its image consists of continuous functions that tend to $0$ at infinity.

::: figure fig:tdis-milestone {fig=n8-tdis-milestone width=0.9}
The transform on the four spaces. The rows are the inclusions $\mathcal{S} \subset L^1$, $L^2 \subset \mathcal{S}'$ and $C_0 \subset \mathcal{S}'$, where $C_0$ is the space of continuous functions with limit $0$ at infinity. The arrow at $L^1$ is one to one but not onto $C_0$. The other three arrows are bijections.
:::

## Reading the theorem

The proof is short because the work was done on $\mathcal{S}(\mathbb{R}^n)$. Every statement on $\mathcal{S}'(\mathbb{R}^n)$ is a statement on test functions, read through $T(\hat \varphi)$.

Continuity in step 4 is a statement on open sets, so it holds for nets and not only for sequences. For sequences it says that $T_k \to T$ in $\mathcal{S}'(\mathbb{R}^n)$ if and only if $\hat T_k \to \hat T$. We used this in the proof of @prop:tdis-principal-value. It gives the opening figure again: $e^{-\pi \delta |x|^2} \to 1$, so the transforms tend to $\hat 1 = \delta$.

The inverse has the opposite sign in the exponent, so $\hat{\hat T}$ is the reflection of $T$, the functional $\varphi \mapsto T(\tilde \varphi)$. The transform applied four times is the identity, as on $L^2$. An even $T$ with $\hat T = U$ has $\hat U = T$. From $\hat \delta = 1$ we get $\hat 1 = \delta$ at once.

Uniqueness is as useful as existence. If two tempered distributions have the same transform, they are equal. So an equation for $T$ may be solved for $\hat T$ and then transformed back, and Sections 8.6 and 8.8 do this. The hypothesis that $T$ is tempered cannot be dropped there. On $\mathbb{R}$, the function $e^x$ solves $T' = T$, while a tempered solution has $(2\pi i \xi - 1) \hat T = 0$, hence $\hat T = 0$ and $T = 0$.

::: check chk:tdis-milestone
1. Let $T \in \mathcal{S}'(\mathbb{R}^n)$ be odd, that is $T(\tilde \varphi) = -T(\varphi)$. Show that $\hat{\hat T} = -T$.
2. Which step of the proof fails if $\mathcal{S}(\mathbb{R}^n)$ is replaced by $C_c^\infty(\mathbb{R}^n)$?
3. Find a $T \in \mathcal{S}'(\mathbb{R})$ for which neither $T$ nor $\hat T$ is a function.
:::
