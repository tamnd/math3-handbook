---
title: Solutions
---

## Check yourself

::: answer chk:impd-opening

1. Yes. $85 = 3 \cdot 28 + 1$, and 28 has the stage 4. Since 85 is odd, it has no other caller. So its stage is 5.
2. It contains 1. If $n$ is not a multiple of 3, then neither is $2n$, and $3n + 1$ never is one.
3. The position 5 has the stage 5, and *start* has the stage $\omega + 1$. So *new* has the stage $\omega + 2$.
:::

::: answer chk:impd-inductive

1. $I^{< 3} = I^2 = \{ 1, 2, 4, 7, 8, 13 \}$. The new members of $I^3$ are 14, 16, 22, 25, 26 and 40.
2. All positive whole numbers are in it, since a sequence of proper divisors ends. The stage of $x$ is the number of its prime factors, where a repeated factor counts each time. So 12 has the stage 3.
3. The axiom @eq:impd-id-least is false. Take $x \ne 3 \wedge x \ne 5 \wedge x \ne 10$ for $F(x)$. The premise is true, but 3 is in the set and $F(3)$ is false. The axiom @eq:impd-id-closed stays true.
:::

::: answer chk:impd-collapsing

1. It is not in $C(\Omega) = D_{\psi(\Omega)}$, since $\psi(\Omega) = \varphi_2(0)$. It is in $C(\Omega + 1)$, since $\Omega < \Omega + 1$ is built, and so $\psi(\Omega)$ is.
2. $\alpha = \Omega + 2$, by part 3 of @lem:impd-closed.
3. It is $\varphi_3(1)$. Take $\sigma = \Omega^2$ and $\gamma = 2$.
:::

::: answer chk:impd-notation

1. The first and the third one. $\omega^{\psi(0)}$ is excluded by rule 2. In $\psi(\psi(\Omega) + 1)$ the inner argument $\Omega$ is not smaller than $\psi(\Omega) + 1$.
2. The first one. Compare $\psi(\omega^{\Omega + 1})$ with the exponent $\psi(\Omega \cdot 2) + 1$. The first terms are two values of $\psi$, so compare $\omega^{\Omega + 1}$ with $\Omega \cdot 2$. Its first term is larger, since $\Omega + 1 > \Omega$.
3. In step 3. For each $\xi < \varepsilon_{\Omega + 1}$ there has to be a member of $C(\xi)$ that is at least $\xi$. Without it $\xi'$ need not exist.
:::

::: answer chk:impd-upper

1. Rule 3 is allowed only at heights of at least $\Omega$. The new height $\vartheta(\eta)$ is countable.
2. The number 28 has the stage 4. The left side needs $A(I^{< 4}, 28)$, so the new cut formula is $I^{< 5}(28)$. On the right five premises are kept, those for $\gamma = 0, 1, 2, 3, 4$.
3. Such a formula comes from rule 2, with one premise for each $\gamma < \Omega$. After the collapse the height of the premise number $\gamma$ may still depend on $\gamma$. In general no countable ordinal is above all these heights.
:::

::: answer chk:impd-lower

1. $n = 2$. We have $\varphi_3(0) = \psi(\Omega^2)$, and $\Omega_1 = \Omega \cdot \omega < \Omega^2 < \Omega^{\omega} = \Omega_2$. All three are in their own $C$, so $\psi$ keeps their order.
2. Where it takes a member $\psi(d)$ of $K(b)$. Then $d < b$ gives $\psi(d) < \psi(b)$, so the hypothesis on the size can be used.
3. $K(\Omega)$ is empty, so $\Omega \in M$. The set $W$ has only notations below $\Omega$.
:::

::: answer chk:impd-pi11

1. From $I \subseteq Z$ and $A(I, x)$ we went to $A(Z, x)$. This is where the operator has to be monotone.
2. Yes in both cases. In the first one send root to root. The tree with one node 1 goes into the path 1, 0, 1, root to root again. For the path 0, 0, 1 use case 2 first, with $0 \le 0$. Then the path 0, 1 goes into itself.
3. The proofs for the single $N$ are different proofs, and they get longer. We see from outside that there is one for each $N$. The theory would need one finite proof for all $N$. The same happens with $\mathrm{TI}$ up to the ordinals below $\varepsilon_0$ in $\mathsf{PA}$.
:::

::: answer chk:impd-table

1. Those with the ordinals $\psi(\varepsilon_{\Omega + 1})$, $\psi_0(\Omega_\omega)$ and $\psi_0(\varepsilon_{\Omega_\omega + 1})$.
2. Only the row with $\varepsilon_0$.
3. The sentence is true and has no $X$. So it has an infinite derivation of a finite height (@thm:gent-omega-complete), and one more cut with it does not change the bound $\varepsilon_0$ for the heights.
:::

::: answer chk:impd-computing

1. $1 = \omega^0$, $\psi(0)$ and $\Omega$.
2. One term is a value of $\psi$ and the other one a power. So compare $\psi(\Omega)$ with the exponent $\psi(1) + 1$. The first terms are $\psi(\Omega)$ and $\psi(1)$, and $\Omega > 1$. So $\psi(\Omega)$ is larger than the exponent, and larger than the power.
3. The answer "equal" needs the same number of terms and the answer "equal" for each pair of terms. For two terms of the same kind it needs equal arguments. For $\omega^a$ and $e$ it would need $a = e$, and then $\omega^a$ is no term. By induction on the size the two expressions are the same.
:::

## Exercises

::: solution exr:impd-three-five
$\Phi(X) = \{ 0 \} \cup \{ n + 3 : n \in X \} \cup \{ n + 5 : n \in X \}$. The numbers 8, 9 and 10 are in $I$, so all larger ones are too. Not in $I$ are 1, 2, 4 and 7. The stage of a number is the least number of summands 3 and 5 that give it. For $15 = 5 + 5 + 5$ it is 3.
:::

::: solution exr:impd-positive

1. $\forall y \, ( \neg \, y < x \vee P(y) )$ is positive, so its operator is monotone.
2. $\neg P(x) \vee x = 0$ is not positive. The empty set goes to the set of all numbers, and $\{ 1 \}$ goes to a set without 1. So the operator is not monotone.
3. The formula is in negation normal form, and it is not positive. The part in brackets is always false, so each set goes to $\{ 1 \}$. This operator is monotone.
:::

::: solution exr:impd-small-values
$\psi(\varepsilon_0) = \varepsilon_{\varepsilon_0}$ by the first row of @thm:impd-psi-values. $\psi(\Omega \cdot 3) = \varphi_2(2)$, with $\sigma = \Omega \cdot 2$ and $\gamma = 1$ in @lem:impd-step. $\psi(\Omega^2) = \varphi_3(0)$, and this is $\varepsilon_{\varphi_3(0)}$ and also $\varphi_2(\varphi_3(0))$. The next epsilon number is $\psi(\Omega^2 + 1) = \varepsilon_{\varphi_3(0) + 1}$. The next value of $\varphi_2$ is $\psi(\Omega^2 + \Omega) = \varphi_2(\varphi_3(0) + 1)$.
:::

::: solution exr:impd-first-theory
The order is $\omega^{\omega^2}$, $\varphi_2(0)$, $\psi(\Omega^{\omega}) = \varphi_{\omega}(0)$, $\psi(\Omega^{\Omega} \cdot 2) = \Gamma_1$, $\psi(\varepsilon_{\Omega + 1})$. The rows are those of $\varepsilon_0$, of $\Gamma_0$ for the next two, of $\psi(\varepsilon_{\Omega + 1})$ for $\Gamma_1$, and of $\psi_0(\Omega_{\omega})$ for the last one.
:::

::: solution exr:impd-intersection
$S$ is closed, so there is a closed set. Let $X$ be closed. From $I \subseteq X$ we get $\Phi(I) \subseteq \Phi(X) \subseteq X$. This holds for each closed $X$, so $\Phi(I) \subseteq I$. Then $\Phi(\Phi(I)) \subseteq \Phi(I)$, so $\Phi(I)$ is closed, and $I \subseteq \Phi(I)$.
:::

::: solution exr:impd-no-fixed-point
Let $\Phi(X)$ be the set of all numbers that are not in $X$, with the formula $\neg P(x)$. No set is equal to its complement. $I^{< 0}$ is empty, and $I^0$ is the set of all numbers. So $I^{< \alpha}$ is the set of all numbers for each $\alpha \ge 1$, and $I^{\alpha}$ is empty for these $\alpha$. The union does not grow any more, but it is only closed and no fixed point.
:::

::: solution exr:impd-countable
Let $\alpha$ be the least ordinal with $I^{\alpha} = I^{< \alpha}$. For each $\beta < \alpha$ the set $I^{\beta} \setminus I^{< \beta}$ is not empty. Let $n_{\beta}$ be its least number. The number $n_{\beta}$ has the stage $\beta$, so different $\beta$ have different $n_{\beta}$. So $\alpha$ can be mapped one to one into the natural numbers.
:::

::: solution exr:impd-accessible
Let $I$ be the accessible part. Since $\Phi(I) = I$, $x \in I$ holds exactly if all $y \sqsubset x$ are in $I$.

1. If $x \notin I$, then some $x_1 \sqsubset x$ is not in $I$, some $x_2 \sqsubset x_1$ is not in $I$, and so on. The sequence uses the axiom of choice, in its weak form for sequences. For the other direction let $X$ be the set of all $x$ without such a sequence. If all $y \sqsubset x$ are in $X$, then $x$ is in $X$, since a sequence from $x$ gives one from $x_1$. So $X$ is closed, and $I \subseteq X$.
2. If $x \in I$ and $y \sqsubset x$, then $y \in I$. A nonempty subset of $I$ without a least element would give an infinite falling sequence, against part 1. So $I$ is well-ordered. The stage of $x$ is the least ordinal above the stages of all $y \sqsubset x$. By induction it is the order type of the set of all $y \sqsubset x$.
:::

::: solution exr:impd-epsilon-values
Let $\beta$ be the least ordinal with $\psi(\beta) \ge \eta$. Then $\beta \le \alpha$. If $\beta = 0$, then $\psi(\beta) = \varepsilon_0 \le \eta$. If $\beta$ is a limit, then $\psi(\beta)$ is the supremum of values below $\eta$. If $\beta = \beta_0 + 1$, then $\psi(\beta_0) < \eta$, and $\psi(\beta)$ is the next epsilon number after $\psi(\beta_0)$. In all cases $\psi(\beta) \le \eta$. So the values of $\psi$ are the epsilon numbers up to the Bachmann-Howard ordinal, which is the largest value.
:::

::: solution exr:impd-psi-omega-plus
By part 1 of @lem:impd-closed $\Omega + \alpha$ is in $C(\Omega + \alpha)$ exactly if $\alpha < \psi(\Omega + \alpha)$. We use induction on $\alpha$. For $\alpha = 0$ both sides are $\kappa$. At limits both sides are continuous.

Let the claim hold for $\alpha < \varphi_2(1)$. By part 3 of the lemma we have to show $\alpha < \varepsilon_{\kappa + \alpha}$. If not, then $\alpha \le \kappa + \alpha \le \varepsilon_{\kappa + \alpha} \le \alpha$. So $\alpha = \kappa + \alpha = \varepsilon_{\alpha}$, and $\alpha$ is a value of $\varphi_2$. It is not $\kappa$, since $\kappa + \kappa > \kappa$. So $\alpha \ge \varphi_2(1)$, a contradiction.
:::

::: solution exr:impd-without-condition
If $\xi < \alpha$, then $C'(\xi) \subseteq C'(\alpha)$ and $\psi'(\xi) \in C'(\alpha)$. So $\psi'(\xi) \le \psi'(\alpha)$, and the two are not equal. Hence $\psi'$ is strictly increasing, and $\alpha \le \psi'(\alpha)$ for all $\alpha$, as in @ex:tfr-increasing. So $\psi'(\Omega) \ge \Omega$. Since $\Omega \in C'(\Omega)$, it is larger than $\Omega$.

The argument that fails is "$C(\alpha)$ is countable". A recipe may now use $\psi'(\xi)$ for each $\xi < \Omega$, also if $\xi$ has no recipe. So there are uncountably many recipes.
:::

::: solution exr:impd-psi-multiples
By @eq:impd-base-omega with $\delta = 1$, $\sigma = \Omega \cdot (1 + \alpha)$ is in $C(\sigma)$ exactly if $1 + \alpha < \psi(\sigma)$. We use induction on $\alpha$. For $\alpha = 0$ the claim is $\psi(\Omega) = \varphi_2(0)$, and at limits both sides are continuous. Let it hold for $\alpha < \varphi_3(0)$. The ordinals with $\varphi_2(\alpha) = \alpha$ are the values of $\varphi_3$, so $\alpha < \varphi_2(\alpha)$, and also $1 + \alpha < \varphi_2(\alpha) = \psi(\sigma)$. By @lem:impd-step with $\gamma = 1$, $\psi(\sigma + \Omega)$ is the next value of $\varphi_2$, which is $\varphi_2(\alpha + 1)$.

At $\alpha = \varphi_3(0)$ the value is $\varphi_3(0)$, and this is also $\psi(\Omega^2)$. So $\psi(\Omega \cdot (1 + \alpha)) = \varphi_3(0)$ for all larger $\alpha < \Omega$.
:::

::: solution exr:impd-sums-alone
Let $\zeta = \omega^c$ with $c \ge 1$ and $\zeta \le \Omega$. The smallest set that contains $\Omega$ and all ordinals below $\zeta$ and is closed under sums is now
$$ D_{\zeta} = \{ \Omega \cdot n + x : n < \omega, \; x < \zeta \} . $$
As in @lem:impd-closed we see that $\chi(\alpha)$ is the least such $\zeta$ with $\chi(\nu) < \zeta$ for all $\nu < \alpha$ in $D_{\zeta}$. The proof is the same, with "power of $\omega$" in the place of "epsilon number". If $\alpha < \chi(\alpha)$ or $\alpha = \Omega$, then $\chi(\alpha + 1)$ is the next power of $\omega$. At limits $\chi$ is continuous.

So $\chi(0) = \omega$. For $\alpha < \varepsilon_0$ we have $\alpha < \omega^{1 + \alpha}$, and the induction gives $\chi(\alpha) = \omega^{1 + \alpha}$ and $\chi(\varepsilon_0) = \varepsilon_0$. For $\varepsilon_0 \le \alpha \le \Omega$ all $\nu < \alpha$ in $D_{\varepsilon_0}$ are below $\varepsilon_0$, so $\chi(\alpha) = \varepsilon_0$. The next power of $\omega$ is $\chi(\Omega + 1) = \omega^{\varepsilon_0 + 1} = \varepsilon_0 \cdot \omega$.
:::

::: solution exr:impd-open-game
A position also tells who moves. Let $\Phi(X)$ have the positions of $G$, the positions where Anna has a move into $X$, and the positions where Ben moves and all his moves lead into $X$. This operator is monotone. Let $I$ be the set that it defines.

*From $p \in I$ Anna wins.* If $p \notin G$ has the stage $\alpha$, then Anna can move to a position with a smaller stage, or all moves of Ben lead to one. She always moves in this way. The stages fall, so the play reaches $G$.

*From $p \notin I$ Ben wins.* Since $p \notin \Phi(I)$, the position is not in $G$, no move of Anna leads into $I$, and Ben has a move that does not lead into $I$. He takes it. So the play stays outside of $I$, and it never reaches $G$.
:::

::: solution exr:impd-consistency
The codes of @def:onot-code are the notations without $\Omega$ and $\psi$, and they have the same order. In the order of the notations they are the ones below $\psi(0)$. So @thm:impd-lower with $t = \psi(0)$ gives $\mathrm{TI}(\varepsilon_0, F)$ in $\mathsf{ID}_1$ for each formula $F$ of its language.

$\mathsf{ID}_1$ contains $\mathsf{PA}$, so it can define the function signs of $\mathsf{PRA}$ and prove their equations. By @lem:onot-ti-descent it proves the descent principle for the function $d$ of @thm:gent-consistency, and by this theorem $\mathrm{Con}_{\mathsf{PA}}$.

What has to be formalized is the proof in $\mathsf{PRA}$ that $d$ falls as long as there is a proof of $0 = 1$. This was done in Chapter 4 with the names of infinite derivations, which are finite expressions. The translation of the codes into notations is primitive recursive too. No infinite derivation and no uncountable ordinal is needed.
:::

::: solution exr:impd-gammas

1. By @exr:pdic-gamma-normal $\eta \mapsto \varphi_{\eta}(0)$ is normal. Its fixed points have no bound, and a limit of fixed points is one. So their list is a normal function too. Hence $\alpha \le \Gamma_{\alpha}$ for all $\alpha$, and the two are different for $\alpha < \kappa$.
2. Let $\beta = \omega^{b_1} + \dots + \omega^{b_k}$ in normal form. Since $\Omega^{\Omega} = \omega^{\Omega^2}$ and $\Omega^2 = \omega^{\Omega \cdot 2}$, we get
$$ \Omega^{\Omega} \cdot \beta = \omega^{\Omega^2 + b_1} + \dots + \omega^{\Omega^2 + b_k} . $$
The set $D_{\zeta}$ contains $\Omega^2$. By part 1 of @lem:impd-closed the sum is in $D_{\zeta}$ exactly if all $b_i$ are below $\zeta$, that is, if $\beta < \zeta$.
3. We use induction on $\alpha$. For $\alpha = 0$ this is @thm:impd-psi-values, and at limits both sides are continuous. Let the claim hold for $\alpha < \kappa$, and let $\sigma = \Omega^{\Omega} \cdot (1 + \alpha)$. By part 1 $1 + \alpha < \Gamma_{\alpha} = \psi(\sigma)$, so $\sigma \in C(\sigma)$ by part 2. The lemma says that $\psi(\sigma + \Omega^{\Omega})$ is the next member of $E_{\Omega}$ after $\Gamma_{\alpha}$. This is $\Gamma_{\alpha + 1}$. For $\alpha = \kappa$ we get $\psi(\Omega^{\Omega} \cdot \kappa) = \kappa$.
4. Write $\nu = \Omega^{\Omega} \cdot \beta + \rho$ with $\beta < \Omega$ and $\rho < \Omega^{\Omega}$. If $\beta = 0$, then $\psi(\nu) \le \Gamma_0 < \kappa$. If not, then the first part of the sum is in $D_{\kappa}$, so $\beta < \kappa$. Hence $\psi(\nu) \le \psi(\Omega^{\Omega} \cdot (1 + \beta + 1)) = \Gamma_{\beta + 1} < \kappa$. So $\kappa$ has @eq:impd-psi-least for $\Omega^{\Omega + 1}$, and $\psi(\Omega^{\Omega + 1}) \le \kappa$. By part 3 it is at least $\kappa$.
5. It is the next fixed point $\kappa'$ of $\alpha \mapsto \Gamma_{\alpha}$. Let $\sigma = \Omega^{\Omega + 1}$. As in part 3, $\psi(\sigma + \Omega^{\Omega} \cdot \alpha) = \Gamma_{\kappa + \alpha}$ for all $\alpha \le \kappa'$. In the step we need $\alpha < \Gamma_{\kappa + \alpha}$ for $\alpha < \kappa'$. If this fails, then $\alpha = \kappa + \alpha = \Gamma_{\alpha}$. So $\alpha$ is a fixed point, and it is not $\kappa$, since $\kappa + \kappa > \kappa$. For $\alpha = \kappa'$ the value is $\Gamma_{\kappa'} = \kappa'$. The upper bound is as in part 4, with $\nu = \sigma + \Omega^{\Omega} \cdot \beta + \rho$.
:::

::: solution exr:impd-list
There are 13 of them:
$$ \begin{gathered} \Omega + 2, \; \Omega + \omega, \; \Omega + \psi(0) + 1, \; \Omega + \psi(0) \cdot 2, \; \Omega + \psi(1), \; \Omega + \psi(\psi(0)), \; \Omega + \psi(\Omega), \\ \Omega \cdot 2 + 1, \; \Omega \cdot 2 + \psi(0), \; \Omega \cdot 3, \; \omega^{\Omega + 1}, \; \omega^{\Omega + \psi(0)}, \; \omega^{\Omega \cdot 2} . \end{gathered} $$
Let $M_n$ be the largest notation of size $n$. The program finds $M_1 = \Omega$, $M_2 = \Omega \cdot 2$ and then $M_{n + 1} = \omega^{M_n}$. The largest one below $\Omega$ is $\psi(0)$ for the size 1 and $\psi(M_n)$ for the size $n + 1$.

The reason is this. Let $n \ge 2$. A term of size $n + 1$ has an argument of size $n$, so it is at most $\omega^{M_n}$. A sum of several terms has only terms of smaller sizes. They are at most $M_n < \omega^{M_n}$, so the sum is below this power of $\omega$. Below $\Omega$ the argument is the same: $\psi(M_n)$ is an epsilon number, and it is larger than $\psi(M_{n - 1})$. It is a notation, since $K(M_n) = \emptyset$.

$\Gamma_0 = \psi(\Omega^{\Omega})$, and $\Omega^{\Omega} = \omega^{\Omega^2} = \omega^{\omega^{\Omega \cdot 2}} = M_4$. So $\Gamma_0$ has the size 5, and it is the largest countable notation of this size.
:::

::: solution exr:impd-lean-least
The set $I$ lies in each closed set. The rest is @exr:impd-intersection.

```lean
import Mathlib

example (Φ : Set ℕ → Set ℕ) (hΦ : Monotone Φ) :
    let I : Set ℕ := {n | ∀ X, Φ X ⊆ X → n ∈ X}
    Φ I = I ∧ ∀ F : Set ℕ, Φ F ⊆ F → I ⊆ F := by
  intro I
  have least : ∀ F : Set ℕ, Φ F ⊆ F → I ⊆ F :=
    fun F hF n hn => hn F hF
  have closed : Φ I ⊆ I :=
    fun n hn X hX => hX (hΦ (least X hX) hn)
  exact ⟨closed.antisymm (least _ (hΦ closed)), least⟩
```
:::
