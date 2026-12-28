---
title: Exercises
---

::: exercise exr:impd-three-five {level=1}
Let $I$ be the least set of natural numbers that has 0 and, with each member $n$, also $n + 3$ and $n + 5$. Write down its operator. Which numbers are not in $I$? What is the stage of 15?
:::

::: exercise exr:impd-positive {level=1}
Bring the formulas into negation normal form. Which ones are positive? Which ones give a monotone operator?

1. $\neg \exists y \, ( y < x \wedge \neg P(y) )$
2. $P(x) \rightarrow x = 0$
3. $x = 1 \vee ( P(x) \wedge \neg P(x) )$
:::

::: exercise exr:impd-small-values {level=1}
Find $\psi(\varepsilon_0)$, $\psi(\Omega \cdot 3)$, $\psi(\Omega^2 + 1)$ and $\psi(\Omega^2 + \Omega)$.
:::

::: exercise exr:impd-first-theory {level=1}
Sort these ordinals: $\psi(\Omega^{\omega})$, $\psi(\varepsilon_{\Omega + 1})$, $\omega^{\omega^2}$, $\psi(\Omega^{\Omega} \cdot 2)$, $\varphi_2(0)$. For each one find the first row in the table of @sec:impd-table with a larger ordinal.
:::

::: exercise exr:impd-intersection {level=2}
Let $\Phi$ be an inductive definition on $S$, and let $I$ be the intersection of all closed sets. Show without ordinals that $I$ is closed and that $\Phi(I) = I$.
:::

::: exercise exr:impd-no-fixed-point {level=2}
Give an operator on the sets of natural numbers that is not monotone and has no fixed point, and a formula for it. What are the sets $I^{\alpha}$ and $I^{< \alpha}$ of @eq:impd-stages for it?
:::

::: exercise exr:impd-countable {level=2}
Let $\Phi$ be an inductive definition on the natural numbers. Show that $I^{\alpha} = I^{< \alpha}$ for a countable ordinal $\alpha$.
:::

::: exercise exr:impd-accessible {level=2}
Let $\sqsubset$ be a relation on $S$.

1. Show that $x$ is in the accessible part exactly if there is no infinite sequence $x = x_0, x_1, x_2, \dots$ with $x_{n + 1} \sqsubset x_n$ for all $n$.
2. Now let $\sqsubset$ be a linear order. Show that the accessible part is well-ordered and has with $x$ all $y \sqsubset x$. What is the stage of $x$?
:::

::: exercise exr:impd-epsilon-values {level=2}
Show that each epsilon number $\eta \le \psi(\alpha)$ is a value $\psi(\beta)$ with $\beta \le \alpha$. Which ordinals are the values of $\psi$?
:::

::: exercise exr:impd-psi-omega-plus {level=2}
Let $\kappa = \varphi_2(0)$. Show that $\psi(\Omega + \alpha) = \varepsilon_{\kappa + \alpha}$ for all $\alpha \le \varphi_2(1)$.
:::

::: exercise exr:impd-without-condition {level=2}
In rule 3 of @def:impd-psi drop the condition that $\xi$ is in the set. So $\psi'(\xi)$ is in $C'(\alpha)$ for all $\xi < \alpha$. Show that $\psi'(\Omega) > \Omega$. Which argument of @sec:impd-collapsing fails?
:::

::: exercise exr:impd-psi-multiples {level=3}
Show that $\psi(\Omega \cdot (1 + \alpha)) = \varphi_2(\alpha)$ for all $\alpha \le \varphi_3(0)$. What happens for larger $\alpha < \Omega$?
:::

::: exercise exr:impd-sums-alone {level=3}
Change @def:impd-psi: put $0$, $1$ and $\Omega$ into the set, and take only sums, no powers of $\omega$. Call the new function $\chi$. Show that $\chi(\alpha) = \omega^{1 + \alpha}$ for $\alpha < \varepsilon_0$, and that $\chi(\Omega) = \varepsilon_0$. What is $\chi(\Omega + 1)$?
:::

::: exercise exr:impd-open-game {level=3}
Anna and Ben move in turns, and each position has at least one move. Anna wins as soon as a position of a given set $G$ is reached. If this never happens, Ben wins. Define the set of the positions from which Anna can force a win by an operator. Show that one of the two players has a winning strategy from each position.
:::

::: exercise exr:impd-consistency {level=3}
Show that $\mathsf{ID}_1$ proves $\mathrm{Con}_{\mathsf{PA}}$. Use @thm:impd-lower, @lem:onot-ti-descent and @thm:gent-consistency. What has to be formalized in $\mathsf{ID}_1$?
:::

::: exercise exr:impd-gammas {level=4 source=rathjensieg2024}
Let $\Gamma_{\alpha}$ be the ordinal number $\alpha$ in the list of all $\eta$ with $\varphi_{\eta}(0) = \eta$, and let $\kappa$ be the least ordinal with $\Gamma_{\kappa} = \kappa$.

1. Why is $\alpha \mapsto \Gamma_{\alpha}$ a normal function? Show that $\alpha < \Gamma_{\alpha}$ for $\alpha < \kappa$.
2. Let $1 \le \beta < \Omega$. Show that $\Omega^{\Omega} \cdot \beta$ is in $D_{\zeta}$ exactly if $\beta < \zeta$.
3. Show that $\psi(\Omega^{\Omega} \cdot (1 + \alpha)) = \Gamma_{\alpha}$ for all $\alpha \le \kappa$. *Hint.* Use @lem:impd-step with $\gamma = \Omega$.
4. Let $\nu < \Omega^{\Omega + 1}$ be in $D_{\kappa}$. Show that $\psi(\nu) < \kappa$. Conclude that $\psi(\Omega^{\Omega + 1}) = \kappa$.
5. What is $\psi(\Omega^{\Omega + 1} \cdot 2)$?
:::

::: exercise exr:impd-list {level=2 compute=true}
List by hand all notations of size 3 that are larger than $\Omega$, in their order. Check the list with the function `All` of the package `collapse`. Then let the program find, for each size up to 7, the largest notation and the largest one below $\Omega$. What do you see, and why? Which size has $\Gamma_0$?
:::

::: exercise exr:impd-lean-least {level=2 lean=true}
Show in Lean that the intersection of all closed sets of a monotone operator is a fixed point, and that it has the induction principle @eq:impd-id-least.

```lean
example (Φ : Set ℕ → Set ℕ) (hΦ : Monotone Φ) :
    let I : Set ℕ := {n | ∀ X, Φ X ⊆ X → n ∈ X}
    Φ I = I ∧ ∀ F : Set ℕ, Φ F ⊆ F → I ⊆ F := by
  sorry
```
:::
