---
title: After ε₀
---

In Chapter 4, Peano arithmetic reaches each ordinal below $\varepsilon_0$, and it does not reach $\varepsilon_0$ (@thm:gent-lower, @thm:gent-ordinal). But the ordinals go on. What comes after $\varepsilon_0$, and how do we write it?

## The next stop

With the one new word $\varepsilon_0$ the old operations work again. After $\varepsilon_0$ come $\varepsilon_0 + 1$, $\varepsilon_0 + \omega$, $\varepsilon_0 \cdot 2$, then $\varepsilon_0 \cdot \omega = \omega^{\varepsilon_0 + 1}$, then $\varepsilon_0^2 = \omega^{\varepsilon_0 \cdot 2}$, and so on. Where does this end?

::: example ex:pdic-epsilon-one (The towers over $\varepsilon_0 + 1$)
Start with $\alpha_0 = \varepsilon_0 + 1$ and take powers: $\alpha_{n + 1} = \omega^{\alpha_n}$. Since $\omega^{\varepsilon_0} = \varepsilon_0$, the laws of powers (@prop:oar-exp-laws) give

$$ \alpha_1 = \omega^{\varepsilon_0} \cdot \omega = \varepsilon_0 \cdot \omega , \qquad \alpha_2 = \omega^{\varepsilon_0 \cdot \omega} = \varepsilon_0^{\omega} , \qquad \alpha_3 = \omega^{\varepsilon_0^{\omega}} = \varepsilon_0^{\varepsilon_0^{\omega}} . $$

For the last step, $\varepsilon_0^{\omega} = \varepsilon_0^{1 + \omega} = \varepsilon_0 \cdot \varepsilon_0^{\omega}$, so $\omega^{\varepsilon_0^{\omega}} = (\omega^{\varepsilon_0})^{\varepsilon_0^{\omega}}$. The sequence rises, since $\alpha_0 < \alpha_1$ and larger exponents give larger powers. By @thm:tfr-fixed-point its limit is the least $\alpha \ge \varepsilon_0 + 1$ with $\omega^{\alpha} = \alpha$. So the limit is the second ordinal that the power of $\omega$ does not move. We call it $\varepsilon_1$.
:::

In the same way $\varepsilon_{\alpha + 1}$ is the limit of the towers over $\varepsilon_{\alpha} + 1$. At a limit $\lambda$ we take $\varepsilon_{\lambda} = \sup_{\alpha < \lambda} \varepsilon_{\alpha}$. So the ordinals with $\omega^{\alpha} = \alpha$ are listed, in their order, as $\varepsilon_0, \varepsilon_1, \dots, \varepsilon_{\omega}, \dots, \varepsilon_{\varepsilon_0}, \dots$

## The list gets stuck too

The function $\alpha \mapsto \varepsilon_{\alpha}$ grows fast. Still there are ordinals that it does not move. Take $0$, $\varepsilon_0$, $\varepsilon_{\varepsilon_0}$, and so on. The limit $\kappa$ of this sequence has $\varepsilon_{\kappa} = \kappa$. If you name ordinals below $\kappa$ and use only sums, powers of $\omega$ and the function $\varepsilon$, then you stay below $\kappa$.

So we need another function, which lists the ordinals $\alpha$ with $\varepsilon_{\alpha} = \alpha$. It gets stuck as well. This table counts the functions from 0 on, as we shall do in the whole chapter.

| Function | It lists | It gets stuck first at |
| --- | --- | --- |
| $\varphi_0(\alpha) = \omega^{\alpha}$ | the powers of $\omega$ | $\varphi_1(0) = \varepsilon_0$ |
| $\varphi_1(\alpha) = \varepsilon_{\alpha}$ | the $\alpha$ with $\varphi_0(\alpha) = \alpha$ | $\varphi_2(0) = \kappa$ |
| $\varphi_2(\alpha)$ | the $\alpha$ with $\varphi_1(\alpha) = \alpha$ | $\varphi_3(0)$ |
| $\varphi_3(\alpha)$ | the $\alpha$ with $\varphi_2(\alpha) = \alpha$ | $\varphi_4(0)$ |

When the words end, we take the next number. But we can do more: after all $\varphi_n$ with a finite $n$ there are ordinals that *none* of these functions moves, and $\varphi_{\omega}$ lists them. Then $\varphi_{\omega + 1}$ follows. The functions are counted by ordinals, and we have names for many ordinals: $\varphi_{\varepsilon_0}(0)$ is a good name, and so is $\varphi_{\varphi_2(0)}(0)$.

In this way we do not get stuck when a function ends. We get stuck only when the *counting* does. This happens at an ordinal $\alpha$ with $\varphi_{\alpha}(0) = \alpha$. To write down such an ordinal with a function $\varphi_{\alpha}$ we would need $\alpha$ as the number of the function, so we would need the name that we are looking for. The first ordinal of this kind is $\Gamma_0$.

We could give $\Gamma_0$ a new name and go on, and Chapter 12 needs such names. But the end at $\Gamma_0$ is of another kind than the end at $\varepsilon_0$ or at $\varepsilon_1$. It is the end of a rule that says how to pass *all* earlier ends.

## Where the ordinal comes back

If $\Gamma_0$ were only the end of a game with names, it would not need a chapter. We shall meet it in three other places.

1. *Sets in levels.* Somebody accepts a definition of a set only if it speaks about sets of lower levels, and accepts a level only when it is proved that the levels before it are well-ordered. In @sec:pdic-gamma these steps lead to ordinals below $\Gamma_0$ and to no other ones.
2. *A theory of Chapter 10.* The proof-theoretic ordinal of $\mathsf{ATR}_0$, in the sense of @def:gent-proof-theoretic-ordinal, is $\Gamma_0$ (@thm:pdic-atr).
3. *Finite trees.* J. B. Kruskal proved in 1960 that among infinitely many finite trees there is always one that embeds in a later one [@kruskal1960]. In @sec:pdic-kruskal each ordinal below $\Gamma_0$ becomes such a tree.

In all three places a derivation, or an embedding, is turned into an ordinal by the functions $\varphi_{\alpha}$. So we begin with them.

::: check chk:pdic-opening

1. Write $\omega^{\varepsilon_0 \cdot 2 + 1}$ as a product of $\varepsilon_0$ and $\omega$.
2. Why does the sequence $\varepsilon_0, \omega^{\varepsilon_0}, \omega^{\omega^{\varepsilon_0}}, \dots$ not lead to $\varepsilon_1$?
3. Show that $\varepsilon_0 \cdot 2$ is not one of the ordinals $\varepsilon_{\alpha}$.
:::
