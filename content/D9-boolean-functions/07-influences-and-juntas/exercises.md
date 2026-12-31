---
title: Exercises
---

::: exercise exr:kkln-thousand {level=1}
Let $f$ be a balanced Boolean function on $n = 1000$ bits. Which lower bound on $\operatorname{MaxInf}[f]$ does the inequality of Poincaré (@thm:infl-poincare) give, and which does @thm:kkln-kkl give? Compare both with $\frac{1}{2} \ln n / n$, the asymptotic bound that @sec:kkln-kkl quotes from O'Donnell's book.
:::

::: exercise exr:kkln-transitive-check {level=1}
Let $N \ge 3$. On the $\binom{N}{2}$ bits of the graphs on $[N]$, let $f = -1$ when the vertex $1$ is isolated. Find the influences of $f$, and show that $f$ is not transitive. Then show that $\mathrm{Maj}_n$ and $\mathrm{Tribes}_{w, s}$ are transitive, and that the function of the worked example of @sec:kkln-juntas is not.
:::

::: exercise exr:kkln-edge-dictator {level=1}
Let $f$ be Boolean with $\mathbf{I}[f] = \operatorname{Var}(f) > 0$. Use @prop:kkln-edge to show that $f = x_i$ or $f = -x_i$ for some $i$. What lower bound does the proposition give when $\mathbf{I}[f] = 2 \operatorname{Var}(f)$?
:::

::: exercise exr:kkln-maj3-junta {level=1}
Let $f = \mathrm{Maj}_3$. For $J = \{1\}$ and for $J = \{1, 2\}$, find $h = \mathbb{E}_{\bar{J}} f$, the best function $g$ of $J$, the distance $\operatorname{dist}(f, g)$ and the three bounds of @eq:kkln-best-junta. Which inequalities are equalities?
:::

::: exercise exr:kkln-junta-influence {level=1}
Let $f$ be a Boolean $k$-junta. Show that $\mathbf{I}[f] \le k$, with equality if and only if $f = \pm \chi_J$ for a set $J$ with $|J| = k$.
:::

::: exercise exr:kkln-friedgut-numbers {level=1}
Let $\mathbf{I}[f] = 3$ and $\varepsilon = \frac{1}{2}$. Find $k$, $\tau$ and the bound on $|J|$ in part 2 of @thm:kkln-friedgut, and compare the bound with $27^{\mathbf{I}[f]/\varepsilon}$.
:::

::: exercise exr:kkln-bounded {level=2}
Let $f = (x_1 + \dots + x_n)/n$, with values in $[-1, 1]$. Find $\operatorname{Var}(f)$ and $\operatorname{Inf}_i[f]$, and show that the bound of @eq:kkln-kkl fails for $f$ when $n \ge 82$. Which step of the proof of @thm:kkln-kkl needs Boolean values? What does @thm:kkln-talagrand give for this $f$?
:::

::: exercise exr:kkln-graph-property {level=2}
Let $N \ge 3$, and let $f$ be a property of graphs on $[N]$ that is closed under isomorphism and has $\Pr[f = -1] = \frac{1}{2}$. Show that $\mathbf{I}[f] \ge \ln \binom{N}{2} / \ln 81 \ge \ln N / \ln 81$. Show that "the number of edges is even" is such a property, and compare its total influence with the bound.
:::

::: exercise exr:kkln-no-isolated {level=2 compute=true}
Write a program for the property "no vertex is isolated" on $N = 5$ vertices, as @sec:kkln-kkl does for $N = 6$. Find the number of graphs with the property, the influence of an edge, $\operatorname{Var}(f)$ and $\mathbf{I}[f]$. Compare the influence of an edge with the bound of @cor:kkln-transitive, for $N = 5$ and for $N = 6$.
:::

::: exercise exr:kkln-talagrand-four {level=2 compute=true}
List the $168$ increasing Boolean functions on $4$ bits. For each one that is not constant, compute the ratio of $\operatorname{Var}(f)$ to the right side of @eq:kkln-talagrand-boolean. What is the largest ratio, and which function of two bits reaches it?
:::

::: exercise exr:kkln-tribes-noise {level=2}
Let $f_w = \mathrm{Tribes}_{w, s_w}$ on $m = w s_w$ bits, and let $q = 1 - 2^{-w}$. Show that $\sum_i \operatorname{Inf}_i[f_w]^2 < w \ln 2 \cdot 2^{-w} / q^4$, so that the sum tends to $0$. Show that it is at most $m^{-1/2}$ for $w \ge 7$, and deduce from @prop:kkln-noise that the sequence $(f_w)_{w \ge 7}$ is noise sensitive.
:::

::: exercise exr:kkln-parity {level=2}
Let $n \ge 1$ and $j \in [n]$. Show that each Boolean $g$ that does not depend on the bit $j$ has $\operatorname{dist}(\chi_{[n]}, g) = \frac{1}{2}$. Prove it twice: by a pairing of points, and by @prop:kkln-best-junta.
:::

::: exercise exr:kkln-sensitivity-junta {level=2}
Let $f$ be Boolean and not constant, with sensitivity $s(f) \le s$ in the sense of @def:dsen-sensitivity. Use @thm:dsen-sensitivity and @thm:dsen-nisan-szegedy to show that $f$ is a junta of at most $s^2 \, 2^{s^2 - 1}$ bits. What does @thm:kkln-friedgut give under the same hypothesis? Compare the two results.
:::

::: exercise exr:kkln-lean-junta {level=2 lean=true}
Prove in Lean one direction of the second test of @sec:kkln-juntas: if $f$ depends only on $J$ and $S \not\subseteq J$, then $\hat{f}(S) = 0$. Here a point is a map `Fin n → Bool`, the value `true` stands for $-1$, and the statement omits the factor $2^{-n}$.

```lean
import Mathlib.Tactic

open Finset

def chi {n : ℕ} (S : Finset (Fin n)) (x : Fin n → Bool) : ℝ :=
  ∏ i ∈ S, if x i then -1 else 1

theorem coeff_outside {n : ℕ} (J S : Finset (Fin n)) (f : (Fin n → Bool) → ℝ)
    (hf : ∀ x y : Fin n → Bool, (∀ i ∈ J, x i = y i) → f x = f y)
    (hS : ¬ S ⊆ J) :
    ∑ x : Fin n → Bool, f x * chi S x = 0 := by
  sorry
```
:::

::: exercise exr:kkln-from-talagrand {level=3}
Prove in full that @eq:kkln-talagrand-boolean gives $\operatorname{MaxInf}[f] \ge \frac{1}{8} \operatorname{Var}(f) \ln n / n$ for each Boolean $f$ on $n$ bits, as @sec:kkln-talagrand sketches. Treat the cases $\operatorname{Var}(f) = 0$, $n = 1$, $M \le 1/\sqrt{n}$ and $M > 1/\sqrt{n}$, where $M = \operatorname{MaxInf}[f]$, and prove that $\ln n \le \sqrt{n}$ for all $n \ge 1$.
:::

::: exercise exr:kkln-talagrand-junta {level=3}
Prove a form of Friedgut's theorem from Talagrand's inequality in place of @lem:kkln-derivative. Let $f$ be Boolean, $0 < \varepsilon < I = \mathbf{I}[f]$, $k = \lceil I/\varepsilon \rceil - 1$, $\tau = e^{2 - 4 k I/\varepsilon}$ and $J = \{i : \operatorname{Inf}_i[f] \ge \tau\}$. Use the second claim of @thm:kkln-talagrand to show that the weight outside $J$ is at most $2 \varepsilon$. Deduce that $f$ is $\varepsilon$-close to a junta of fewer than $I e^{4 I^2/\varepsilon^2 - 2}$ bits, and compare with $27^{I/\varepsilon}$.
:::

::: exercise exr:kkln-increasing-junta {level=3}
Let $f$ be Boolean and increasing, let $0 < \varepsilon \le 1$ with $\varepsilon < \mathbf{I}[f]$, and let $\tau$ and $J$ be as in part 2 of @thm:kkln-friedgut. Suppose that you have numbers $a_i$ with $|a_i - \hat{f}(\{i\})| \le \tau/4$ for each $i$, and put $J' = \{i : a_i \ge \tau/2\}$. Show that $J \subseteq J'$, that $|J'| \le 4 \mathbf{I}[f]/\tau$, and that $\operatorname{sgn} \mathbb{E}_{\bar{J'}} f$ is $\varepsilon$-close to $f$. Use @thm:hoeffding to find how many random samples $(x, f(x))$ give such $a_i$ with probability at least $1 - \delta$.
:::

::: exercise exr:kkln-coalition {level=4}
Let $f$ be Boolean, increasing and balanced on $n \ge 2$ bits. Put $f_0 = f$. If $\mathbb{E}[f_t] > -0.98$, take a coordinate $i$ with the largest influence in $f_t$, and let $f_{t + 1}$ be $f_t$ with $x_i$ fixed to $-1$. Show that $\mathbb{E}[f_{t + 1}] = \mathbb{E}[f_t] - \operatorname{MaxInf}[f_t]$, and that the process stops after at most $108.76 \, n / \ln n + 1$ steps. Deduce that some set of at most this many voters, all bribed to vote $-1$, makes $\Pr[f = -1] \ge 0.99$.
:::

## Talk about it

- The theorem of Kahn, Kalai and Linial is weaker than the inequality of Poincaré for $n < 81$. Is a theorem that is weak for all small cases still useful? Use the tribes functions and @fig:kkln-influences to answer.
- Friedgut's bound $27^{\mathbf{I}[f]/\varepsilon}$ does not depend on $n$, but for $\mathbf{I}[f] = 3$ and $\varepsilon = 0.1$ it is larger than $10^{42}$. Which of the two facts matters for Chapter 8, and which for a program that learns juntas?
- *Teach it.* Explain at a blackboard in ten minutes why a derivative $D_i f$ that is $0$ on most points has most of its weight at high degrees. Use @lem:kkln-derivative for one coordinate of tribes, and then sum over the coordinates as in @prop:kkln-edge.
