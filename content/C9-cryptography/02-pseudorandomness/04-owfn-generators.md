---
title: Generators from permutations
---

## Generators from permutations {#sec:owfn-generators}

A one-way permutation $f$ and a hard-core bit $b$ give one more bit than we put in. Send the seed $s$ to the word $f(s)$ followed by the bit $b(s)$. The first $\lambda$ bits are perfectly uniform, because $f$ is a bijection. The last bit is determined by the others, but an efficient adversary cannot compute it. So the whole word should look random.

::: theorem thm:owfn-prg-permutation (One more bit)
Let $f$ be a one-way permutation of $\{0, 1\}^\lambda$ for each $\lambda$, and let $b$ be a hard-core bit of $f$. Then
$$ G(s) = f(s) \,\|\, b(s) $$
is a secure pseudorandom generator with the stretch $\lambda + 1$.

In exact form: for each distinguisher $\mathcal{D}$ against $G$ there is an adversary $\mathcal{B}$ in the game of @def:owfn-hard-core with $\mathrm{Adv}(\mathcal{B}) = \mathrm{Adv}(\mathcal{D})$. It runs $\mathcal{D}$ one time and tosses one more coin.
:::

::: proof
$\mathcal{B}$ gets $y = f(s)$. It draws $u \leftarrow \{0, 1\}$ and runs $\mathcal{D}$ on $y \,\|\, u$. If $\mathcal{D}$ returns 1, it returns $u$, and otherwise $u \oplus 1$. The idea is that $\mathcal{D}$ says 1 more often when the bit is right.

Let $p = \Pr[\mathcal{D}(f(s) \,\|\, b(s)) = 1]$ and $\bar p = \Pr[\mathcal{D}(f(s) \,\|\, (b(s) \oplus 1)) = 1]$. The bit $u$ is right with probability $\frac12$, independent of $s$. If it is right, $\mathcal{B}$ wins when $\mathcal{D}$ returns 1. If it is wrong, $\mathcal{B}$ wins when $\mathcal{D}$ returns 0. So
$$ \Pr[\mathcal{B} \text{ wins}] = \tfrac12 p + \tfrac12 (1 - \bar p) = \tfrac12 + \tfrac12(p - \bar p) . $$
The word $f(s) \,\|\, u$ is uniform on $\{0, 1\}^{\lambda+1}$, since $f$ is a bijection. So $\mathcal{D}$ returns 1 on a uniform word with probability $\frac12(p + \bar p)$, and
$$ \Pr[\mathcal{D}(G(s)) = 1] - \Pr[\mathcal{D}(u') = 1] = p - \tfrac12(p + \bar p) = \tfrac12(p - \bar p) $$ {#eq:owfn-one-bit}
for uniform $u'$. The two differences are equal. If $\mathcal{D}$ is efficient, so is $\mathcal{B}$, and its advantage is negligible.
:::

By @thm:owfn-goldreich-levin each one-way permutation gives such a pair: use $g(x, r) = (f(x), r)$ and the bit $\langle x, r \rangle$.

One bit of stretch is enough. Keep the first $\lambda$ bits of $G(s)$ as a new secret state, output the last bit, and repeat, as in @fig:owfn-stretch.

::: figure fig:owfn-stretch {fig=c9-owfn-stretch width=0.92}
Four steps of the chain. The box $G$ sends a state of $\lambda$ bits to the next state and one output bit. The states between the boxes stay secret.
:::

::: proposition prop:owfn-stretch (From one bit to many)
Let $G$ be a secure pseudorandom generator with the stretch $\lambda + 1$, and let $\ell$ be a polynomial with $\ell(\lambda) \ge 1$. For $s \in \{0, 1\}^\lambda$ put $s_0 = s$ and write $G(s_{i-1}) = s_i \,\|\, z_i$ with $s_i \in \{0, 1\}^\lambda$ and $z_i \in \{0, 1\}$, for $i = 1, \ldots, \ell(\lambda)$. Then
$$ G^\ell(s) = z_1 z_2 \cdots z_\ell \,\|\, s_\ell $$ {#eq:owfn-stretch}
is a secure pseudorandom generator with the stretch $\ell(\lambda) + \lambda$.

In exact form: for each distinguisher $\mathcal{D}$ against $G^\ell$ there is a distinguisher $\mathcal{B}$ against $G$ with $\mathrm{Adv}(\mathcal{B}) = \mathrm{Adv}(\mathcal{D})/\ell$. It runs $\mathcal{D}$ one time and $G$ at most $\ell - 1$ times.
:::

@exr:owfn-stretch asks for the proof. The hybrid $H_i$ starts with $i$ fair bits and a uniform state $s_i$, and then runs the chain from this state. So $H_0$ is the output of $G^\ell$ and $H_\ell$ is uniform, and one step from $H_{i-1}$ to $H_i$ replaces one output of $G$ by a uniform word. We may also drop the last state $s_\ell$ when $\ell > \lambda$. By rule 2 of @prop:secd-indist-equivalence the word $z_1 \cdots z_\ell$ is still indistinguishable from uniform.

::: example ex:owfn-stretch-numbers (The price of a long output)
From 128 KiB of output, which are $2^{20}$ bits, the loss is $2^{20}$. If every distinguisher of a given time has advantage at most $2^{-80}$ against $G$, then every distinguisher of slightly less time has advantage at most $2^{-60}$ against $G^\ell$. The bound falls linearly in the length and not exponentially. For each polynomial $\ell$ the advantage stays negligible.
:::

::: pitfall pit:owfn-state (A state that is shown ends the security)
The state $s_i$ determines all later bits. If an adversary reads the memory of the machine at step $i$, all later output is lost. If $f$ is a permutation with $G(s) = f(s) \,\|\, b(s)$ and a program prints a state $s_i$ together with later bits, the adversary computes these bits. The last state in @eq:owfn-stretch may be shown only because nothing is computed from it.
:::

::: check chk:owfn-generators
1. Where does the proof of @thm:owfn-prg-permutation use that $f$ is a bijection?
2. $G$ has the stretch $\lambda + 1$, and you need $3\lambda$ bits from a seed of $\lambda$ bits, with the last state included. How many steps does the chain have, and what is the loss?
3. Let $G$ be a secure pseudorandom generator. Is the function $s \mapsto G(s) \oplus 1^{\ell(\lambda)}$, which flips every bit, one too?
:::
