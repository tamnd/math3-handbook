---
title: Asymptotic completeness
---

By @thm:scat-intertwining the states $\Omega_\pm \varphi$ lie in $\mathcal{H}_{ac}(H)$. The question of @sec:scat-opening is whether every such state is of this kind.

::: definition def:scat-complete (Asymptotic completeness)
Let $H_0$ have purely absolutely continuous spectrum and let $\Omega_\pm$ exist. They are complete if $\operatorname{ran} \Omega_+ = \operatorname{ran} \Omega_- = \mathcal{H}_{ac}(H)$. This property is **asymptotic completeness**.
:::

Existence is a statement about the free motion, and Cook's method needs only estimates of $e^{-itH_0}$. Completeness is a statement about every state of $H$, and it is much harder. Three theorems give it, which we state without proof.

::: theorem thm:scat-kato-rosenblum (Kato and Rosenblum)
Let $H_0$ have purely absolutely continuous spectrum, and let $H - H_0$ be bounded and of trace class (@def:cst-trace-class). Then $\Omega_\pm(H, H_0)$ exist and are complete.
:::

The proof compares $H$ and $H_0$ through their resolvents and uses that the trace class is small enough to keep $\mathcal{H}_{ac}$. In its general form the theorem says that $\operatorname*{s-lim}_{t \to \pm \infty} e^{itA} e^{-itB} P_{ac}(B)$ exists whenever $A - B$ is of trace class [@kato1957; @rosenblum1957]. The hypothesis is symmetric, so this holds for the pair $(H_0, H)$ too, and the chain rule of @exr:scat-chain-rule turns it into completeness. The theorem does not apply to $-\Delta + V$, since a multiplication operator is never compact unless it is $0$.

::: theorem thm:scat-agmon-kato-kuroda (Agmon, Kato and Kuroda)
Let $V$ be real and $|V(x)| \le C (1 + |x|)^{-\beta}$ on $\mathbb{R}^n$ with $\beta > 1$. Then $\Omega_\pm(-\Delta + V, -\Delta)$ exist and are complete, and $-\Delta + V$ has no singular continuous spectrum.
:::

The proof studies the resolvent $R_H(\lambda \pm i0)$ on weighted spaces near the positive axis [@agmon1975; @reedsimon1979]. Enss gave a proof of completeness in time instead [@enss1978]. He splits a state of $\mathcal{H}_c(H)$ in phase space into an outgoing and an incoming part. On the outgoing part $V$ is small and the free motion is close to the true one, and the incoming part has a free past. The RAGE theorem (@thm:ston-rage) supplies the times at which the state is far out.

With RAGE, completeness has a plain meaning. Suppose that $\Omega_\pm$ are complete and $\mathcal{H}_{sc}(H) = 0$. By @thm:spbd-spectral-subspaces,
$$ \mathcal{H} = \mathcal{H}_{pp}(H) \oplus \operatorname{ran} \Omega_+ = \mathcal{H}_{pp}(H) \oplus \operatorname{ran} \Omega_- . $$
So every state is $\psi = \psi_b + \Omega_+ \varphi_+$, where $\psi_b$ is a sum of bound states, whose motion stays in bounded regions up to small errors, and
$$ \lVert e^{-itH} \psi - e^{-itH} \psi_b - e^{-itH_0} \varphi_+ \rVert \to 0 \qquad (t \to \infty) . $$
Every state is a bound state plus a scattering state, and nothing else can happen. For the well $-2 \operatorname{sech}^2 x$ of @ex:ston-sech-well this is the fact that was taken from this chapter. By @thm:scat-agmon-kato-kuroda, $\mathcal{H}_c = \mathcal{H}_{ac} = \operatorname{ran} \Omega_\pm$, and $\mathcal{H}_{pp}$ is spanned by $\operatorname{sech} x$, since $-1$ is the only eigenvalue and it is simple (@prop:scat-sech-bound-state).

::: check chk:scat-completeness
1. Let $\Omega_\pm$ be complete and let $H$ have no eigenvalues and no singular continuous spectrum. Are $\Omega_\pm$ unitary?
2. Why does the Kato-Rosenblum theorem fail to apply to $-\Delta + V$?
:::
