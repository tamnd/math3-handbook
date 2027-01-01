---
title: Summary
---

- A rod on a cart with a weak motor has the energy $E$ of @eq:lyct-energy (@sec:lyct-opening). While $E < 0$, the law @eq:lyct-swing-law makes $E$ grow toward $0$, the energy of rest at the top.
- A radially unbounded Lyapunov function gives global asymptotic stability, and with $\dot V \le 0$ LaSalle's principle needs only that no solution other than $0$ keeps $\dot V = 0$ (@thm:lyct-global). Without radial unboundedness this fails (@ex:lyct-not-proper). Comparison functions give the bound @eq:lyct-kl (@thm:lyct-kl), and Barbalat's lemma treats systems that depend on the time (@lem:lyct-barbalat).
- Each exponentially stable equilibrium has a Lyapunov function with the quadratic bounds of @eq:lyct-converse (@thm:lyct-converse). Such a function bounds the effect of a small error of the model (@prop:lyct-robust).
- Input-to-state stability bounds the state by the start and the size of the input (@def:lyct-iss). An ISS Lyapunov function implies it (@thm:lyct-iss), and a cascade of an ISS system and a globally asymptotically stable system is globally asymptotically stable (@thm:lyct-cascade).
- A control Lyapunov function with the small control property gives a law that is of class $C^1$ off $0$ and continuous at $0$, by Sontag's formula @eq:lyct-sontag (@thm:lyct-sontag).
- Backstepping adds an integrator to a system with a known law and a known Lyapunov function (@thm:lyct-backstepping). The energy law swings the rod up with $\lvert u \rvert < 1.54 k$, and a linear law then holds it at the top (@thm:lyct-swing-up, @ex:lyct-swing-weak).
- If a locally Lipschitz field makes $0$ asymptotically stable, it maps each small ball onto a neighbourhood of $0$ (@thm:lyct-brockett). So a system without drift and with fewer inputs than states has no stabilizing locally Lipschitz law (@cor:lyct-driftless), and the unicycle is an example.
- A set $h \ge 0$ with $\nabla h \ne 0$ on its edge is invariant exactly when the field does not point out of it (@thm:lyct-nagumo). The barrier condition @eq:lyct-barrier implies invariance (@prop:lyct-barrier), and the safety filter @eq:lyct-filter is the nearest safe control to a wanted law, locally Lipschitz and safe (@thm:lyct-safety-filter).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $E$ | the energy $\frac12 \theta'^2 + \cos \theta - 1$ of the rod, zero at rest at the top | @sec:lyct-opening |
| $\varphi_t$ | the flow of $x' = f(x)$, with $\varphi_t(\xi)$ the value at the time $t$ of the solution from $\xi$ | @sec:lyct-global |
| $\dot V$ | the derivative $\nabla V \cdot f$ of a function $V$ along the solutions of $x' = f(x)$ | @sec:lyct-global |
| $\Omega_c$ | the sublevel set $\{ x : V(x) \le c \}$ of a function $V$ | @sec:lyct-global |
| $\mathcal{K}$ | the class of the continuous strictly increasing functions $\alpha$ on $[0, \infty)$ with $\alpha(0) = 0$ | @sec:lyct-global |
| $\mathcal{K}_\infty$ | the class of the functions of class $\mathcal{K}$ that tend to $\infty$ | @sec:lyct-global |
| $\mathcal{KL}$ | the class of the functions $\beta(r, t)$ of class $\mathcal{K}$ in $r$ that do not increase in $t$ and tend to $0$ as $t \to \infty$ | @sec:lyct-global |
| $\lVert u \rVert_t$ | the essential supremum of the norm of an input $u$ on $[0, t]$ | @sec:lyct-iss |
| $a(x)$ | the drift term $\nabla V(x) \cdot f(x)$ of the derivative of $V$ along $x' = f(x) + G(x) u$ | @sec:lyct-clf |
| $b(x)$ | the row $\nabla V(x)^{\mathsf T} G(x)$ that multiplies the control in the derivative of $V$ | @sec:lyct-clf |
| $\phi$ | the function of two numbers in Sontag's formula | @sec:lyct-clf |
| $h$ | the function whose set $h \ge 0$ is the safe set | @sec:lyct-safety |
| $K(x)$ | the set of the controls at $x$ that satisfy the barrier condition | @sec:lyct-safety |
