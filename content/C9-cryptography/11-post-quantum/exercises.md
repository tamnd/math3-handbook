---
title: Exercises
---

::: exercise exr:pqcs-multiply {level=1}
Let $n = 4$ and $q = 17$, and let $a = 3 + X + 2X^3$ and $b = 1 + 4X^2 + X^3$ in $R_q$.

1. Compute $ab$ by the rule of @eq:pqcs-negacyclic.
2. Write the matrix $M_a$ of @sec:pqcs-module-lwe and compute $M_a b$.
3. Show that $X$ is a unit of $R_q$, and find its inverse.
:::

::: exercise exr:pqcs-transform {level=1}
Take $n = 4$, $q = 17$ and $\psi = 2$, as in @ex:pqcs-ntt-small. Compute $\mathrm{NTT}(1 + X)$ and $\mathrm{NTT}(X)$. Use @thm:pqcs-ntt to find $\mathrm{NTT}(X + X^2)$ without evaluating $X + X^2$, and get the coefficients back by @eq:pqcs-intt.
:::

::: exercise exr:pqcs-no-512 {level=2}
1. Show that no element of $\mathbb{Z}_{3329}^\times$ has order 512.
2. Show that $X^2 - 17$ has no root modulo 3329.
3. Find the smallest prime $q$ with $q \equiv 1 \pmod{512}$. How does $X^{256} + 1$ factor modulo this prime?
:::

::: exercise exr:pqcs-kyber-split {level=2}
Prove @prop:pqcs-kyber-split. Put $\zeta = 17$ and $Y = X^2$, and first factor $Y^{128} + 1$.
:::

::: exercise exr:pqcs-slh-sizes {level=2}
Prove @prop:pqcs-slh-sizes: name the parts of a signature, count the bytes of each, and add. Then check the sizes of the sets 128f and 256f in the table of @sec:pqcs-slh-dsa.
:::

::: exercise exr:pqcs-ntt-crt {level=3}
This exercise proves @thm:pqcs-ntt by the Chinese remainder theorem (@thm:rcrt-crt). Put $x_i = \psi^{2i+1}$ for $0 \le i < n$.

1. Show that the ideals $(X - x_i)$ of $\mathbb{Z}_q[X]$ are pairwise coprime, and that their product is $(X^n + 1)$.
2. Show that $a \mapsto a(x)$ induces an isomorphism from $\mathbb{Z}_q[X]/(X - x)$ onto $\mathbb{Z}_q$.
3. Conclude that $\mathrm{NTT}$ is an isomorphism of rings.
4. The proof of @thm:rcrt-crt uses elements $e_i$ with $e_i \equiv 1$ modulo $X - x_i$ and $e_i \equiv 0$ modulo $X - x_j$ for $j \ne i$. Find the $e_i$ of degree less than $n$, and show that $\sum_i \hat a_i e_i$ gives @eq:pqcs-intt.
:::

::: exercise exr:pqcs-reaction-attack {level=3}
Prove @prop:pqcs-reaction-attack.

1. Let $c^* = \mathrm{Enc}(pk, m^*; r)$. Show that $c' \ne c^*$, and that $c'$ is the ciphertext of $m^*$ with the coins $r + 1$.
2. Compute the advantage of the adversary of the proposition.
3. In @ex:pqcs-reaction-toy, which coins does $c'$ have? Why does the check of $\mathrm{FO}[\mathrm{PKE}]$ refuse $c'$?
4. Is the same attack possible with $(u, vg)$ in place of $c'$?
:::

::: exercise exr:pqcs-fo-tight {level=3}
Let $\mathrm{PKE}$ be deterministic, so that $\mathrm{Enc}(pk, m)$ uses no coins, and let it never fail. Then $\mathcal{R}$ has one element, and $G$ does nothing.

1. Show that $\mathrm{PKE}$ is not secure under chosen plaintexts when $\lvert \mathcal{M} \rvert \ge 2$. So the theorem does not apply to it.
2. Go through the proof of @thm:pqcs-fujisaki-okamoto from Step 3 on. Show that there is a one-way adversary $\mathcal{B}_1$, with the running time of $\mathcal{A}$ plus $Q_H$ encryptions, such that
$$ \mathrm{Adv}^{\mathrm{cca}}(\mathcal{A}) \le \mathrm{Adv}^{\mathrm{ow}}(\mathcal{B}_1) + \frac{Q_{H'}}{\lvert \mathcal{S} \rvert} . $$
3. Why can $\mathcal{B}_1$ not use the same idea for a scheme with coins?
:::

::: exercise exr:pqcs-fors-count {level=3}
A FORS key with the parameters $k$ and $a$, and $t = 2^a$, has signed $r$ messages whose numbers $b_i$ are independent and uniform. A forger gets one new uniform message. It wins if all $k$ secret values of that message have been shown in the $r$ signatures.

1. Show that it wins with the probability $p_r = \big(1 - (1 - 1/t)^r\big)^k$.
2. Show that $p_r \le (r/t)^k$, the bound of @sec:pqcs-slh-dsa.
3. Let $k = 14$ and $a = 12$, as in the set 128s. Find the smallest $r$ with $p_r \ge 2^{-64}$, and the smallest $r$ with $p_r \ge \frac12$.
4. Let the forger try $2^{64}$ uniform messages in place of one, for $r = 8$. Bound its chance to win.
:::

::: exercise exr:pqcs-gauss-reject {level=4 source=lyubashevsky2012}
Lyubashevsky [@lyubashevsky2012] replaced the boxes of @thm:pqcs-aborts by normal laws. This exercise shows the idea in one dimension, with densities on $\mathbb{R}$. Let $\varphi_\sigma(z) = e^{-z^2/(2\sigma^2)} / (\sigma \sqrt{2\pi})$, let $T > 0$ and $\lvert v \rvert \le T$, and let $y$ have the density $\varphi_\sigma$. Then $z = y + v$ has the density $g_v(z) = \varphi_\sigma(z - v)$. Run the sampler of @def:rejection-sampler with the target $f = \varphi_\sigma$, the proposal $g_v$ and a constant $M$. Let $X$ be a standard normal variable.

1. Show that $f/g_v$ has no upper bound when $v \ne 0$, so that no $M$ satisfies @eq:sim-envelope.
2. Let $k > 0$ and $M = \exp(kT/\sigma + T^2/(2\sigma^2))$. Let $B$ be the set where $f > M g_v$. Show that $\int_B f \le \eta = \Pr[X > k]$.
3. Show that each round accepts with a probability between $(1 - \eta)/M$ and $1/M$. Show that for each event $A$ the output is in $A$ with a probability that differs from $\int_A f$ by at most $\eta/(1 - \eta)$.
4. Show that $\eta \le \varphi_1(k)/k$. Compute $M$ and this bound for $k = 12$ and $\sigma = 12T$.
:::

::: exercise exr:pqcs-quantum-queries {level=4 source=hhk2017}
A quantum adversary may send a superposition of inputs to a random oracle, and it gets the superposition of the answers. Hofheinz, Hövelmanns and Kiltz give bounds for such adversaries too [@hhk2017]. Before you read their proofs, write a short report on the proof of @thm:pqcs-fujisaki-okamoto.

1. List the steps of the proof that use the points at which $\mathcal{A}$ queries an oracle, and say what each step does with them.
2. Explain why these steps fail for a quantum adversary.
3. Which steps hold for a quantum adversary without change, and why?
:::

::: exercise exr:pqcs-lean {level=2 lean=true}
@sec:pqcs-ntt shows by repeated squares that 17 has order 256 modulo 3329. Prove it in Lean. Mathlib has `orderOf_eq_prime_pow`: if $x^{p^n} \ne 1$ and $x^{p^{n+1}} = 1$ for a prime $p$, then $x$ has order $p^{n+1}$. The two conditions are finite computations, and `decide` checks them.

```lean
example : orderOf (17 : ZMod 3329) = 256 := by
  sorry
```
:::
