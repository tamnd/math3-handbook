---
title: Prefix-free complexity
---

A program $p$ of $U$ and its extension $p0$ may both halt, so the programs of $U$ cannot be read as outcomes of coin flips. Prefix-free machines repair this.

## Prefix-free machines and Kraft's inequality

A set $S$ of strings is *prefix-free* if no member of $S$ is a proper prefix of another member. The codes $\hat{s}$ of @sec:kolm-descriptions form a prefix-free set.

::: definition def:kolm-prefix-free (Prefix-free machine)
A **prefix-free machine** is a machine whose domain is prefix-free. For such a machine $M$ let $K_M(x) = \min \{ |p| : M(p) = x \}$.
:::

::: lean def:kolm-prefix-free
:::

A prefix-free set other than $\{ \varepsilon \}$ is a prefix code in the sense of D12, and the Kraft inequality there (@prop:grd-kraft) bounds its finite parts. It passes to infinite sets.

::: proposition prop:kolm-kraft (Kraft's inequality) {lean="none: the proof is long and is left to a later pass"}
If $S$ is a prefix-free set of strings, then $\sum_{p \in S} 2^{-|p|} \le 1$.
:::

::: proof
Let $F \subseteq S$ be finite and $\ell = \max_{p \in F} |p|$. Each $p \in F$ is a prefix of exactly $2^{\ell - |p|}$ strings of length $\ell$, and these sets are disjoint for different $p$, since $F$ is prefix-free. There are $2^\ell$ strings of length $\ell$, so $\sum_{p \in F} 2^{\ell - |p|} \le 2^\ell$. The sum over $S$ is the least upper bound of the sums over its finite subsets.
:::

@fig:kolm-kraft draws the codes $\hat{e}$ for $e = 0, \dots, 6$ as leaves of the binary tree. A leaf of depth $\ell$ owns the interval of measure $2^{-\ell}$ below it, and leaves of a prefix-free set own disjoint intervals. All the codes $\hat{e}$ together have measure $\sum_{k \ge 0} 2^k \cdot 2^{-(2k + 1)} = 1$.

::: figure fig:kolm-kraft {fig=f5-kolm-kraft width=0.9}
The codes $\hat{e}$ of $e = 0, \dots, 6$ as leaves of the binary tree: $0$, $100$, $101$, $11000$, $11001$, $11010$, $11011$. Below each leaf, its interval of $[0, 1)$, of measure $2^{-|\hat{e}|}$. The seven measures add up to $7/8$, and the codes of $e \ge 7$ fill the interval of $111$.
:::

## The prefix-free complexity

A universal prefix-free machine needs one more step, because a program $e$ can have a domain that is not prefix-free. For each $e$ let $M'_e$ be the machine that on $p$ runs $M_e$ on all strings at once by dovetailing (@alg:halt-dovetail) until $p$ is seen to halt. If no string seen to halt before $p$ is a prefix of $p$ or has $p$ as a prefix, $M'_e$ prints $M_e(p)$; otherwise it runs forever. The domain of $M'_e$ is prefix-free, and $M'_e = M_e$ when $M_e$ is prefix-free. Let $V(\hat{e} \, p) = M'_e(p)$. Then $V$ is a prefix-free machine, since $\hat{e} \, p$ can be a prefix of $\hat{e'} \, p'$ only if $e = e'$ and $p$ is a prefix of $p'$.

The **prefix-free complexity** of $x$ is $K(x) = K_V(x)$. The letter $K$ also names the halting set, but the argument $x$ tells the two apart. The proof of @thm:kolm-invariance gives $K(x) \le K_M(x) + |\hat{e}|$ for every prefix-free machine $M = M_e$. Since $V$ is a machine, $C(x) \le K(x) + c$. By Kraft's inequality $\sum_x 2^{-K(x)} \le 1$, while $\sum_x 2^{-C(x)}$ diverges, since $C(\mathrm{str}(n)) \le \log_2(n + 1) + c$ by @prop:kolm-upper.

## The halting probability

::: definition def:kolm-omega (Halting probability)
For a prefix-free machine $M$, let $\Omega_M = \sum_{p \in \mathrm{dom}\, M} 2^{-|p|}$. **Chaitin's $\Omega$** is $\Omega = \Omega_V$.
:::

::: lean def:kolm-omega
:::

Feed $M$ a program bit by bit from fair coin flips, and let it ask for a new bit only when it needs one. Since the domain is prefix-free, the runs that halt are disjoint events, and $\Omega_M$ is the probability that $M$ halts. So $\Omega_M$ is the *halting probability* of $M$, and $0 \le \Omega_M \le 1$ by @prop:kolm-kraft.

Let $\Omega_{M, s}$ be the sum of $2^{-|p|}$ over the $p$ with $|p| < s$ on which $M$ halts within $s$ steps. These rational numbers are computable from $s$, they do not decrease, and their limit is $\Omega_M$. So $\Omega_M$ is approximated from below, like $C$ from above in @prop:kolm-from-above. For $H$ the algorithm below orders the stages in another way, with the same properties. A real number $\alpha$ is *computable* if a program computes from $n$ a rational $q_n$ with $|\alpha - q_n| \le 2^{-n}$. For $\Omega$ the approximations from below never come with such a bound.

::: theorem thm:kolm-omega-halting ($\Omega$ decides halting) {lean="none: the statement uses a universal prefix-free machine, which this library has not stated yet"}
Let $M$ be a prefix-free machine with an undecidable domain.

1. If a rational $r$ satisfies $\Omega_M - 2^{-n} \le r < \Omega_M$, then a program that knows $r$ decides for every $p$ with $|p| \le n$ whether $M$ halts on $p$.
2. $\Omega_M$ is not computable. In particular it is irrational.
3. From the first $n$ bits of the binary expansion of $\Omega_M$ a program decides for every $p$ with $|p| \le n$ whether $M$ halts on $p$.
:::

::: proof
1. Compute $\Omega_{M, s}$ for $s = 0, 1, \dots$ until $\Omega_{M, s} > r$, which happens since the limit is above $r$. Let $|p| \le n$. Then $M$ halts on $p$ exactly when $p$ is counted in $\Omega_{M, s}$. If $M$ halted on a $p$ that is not counted, then $\Omega_M \ge \Omega_{M, s} + 2^{-|p|} > r + 2^{-n} \ge \Omega_M$.
2. Suppose that $q_n$ are as in the definition of a computable real. Then $r = q_{n + 2} - 2^{-n - 1}$ lies between $\Omega_M - 2^{-n}$ and $\Omega_M - 2^{-n - 2}$, and part 1 with $n = |p|$ decides whether $M$ halts on $p$. So the domain of $M$ would be decidable. Every rational is computable, so $\Omega_M$ is irrational.
3. Let $a$ be the binary fraction $0.\omega_1 \dots \omega_n$ of the first $n$ bits. Then $a \le \Omega_M \le a + 2^{-n}$, and both inequalities are strict, since $\Omega_M$ is irrational. Apply part 1 with $r = a$.
:::

By the s-m-n theorem (@thm:halt-smn) there is a total computable $g$ such that $M_{g(e)}$ runs $\varphi_e(e)$ on the empty string and has no output on other strings. Then $M'_{g(e)} = M_{g(e)}$, so $V$ halts on $\widehat{g(e)}$ exactly when $e \in K$ (@def:halt-halting-set). So the domain of $V$ is undecidable (@thm:halt-halting), and @thm:kolm-omega-halting applies to $\Omega$. Chaitin proved that $K(\omega_1 \dots \omega_n) \ge n - c$ for a constant $c$ and all $n$ [@chaitin1975]. Martin-Löf defined random sequences by effective tests [@martinlof1966], and Schnorr and Levin showed that these are exactly the sequences with this property [@li2019]. We state these results without proof. Levin found prefix-free complexity independently [@levin1974].

## Watching $\Omega$ grow

$\Omega$ itself is out of reach, but a small prefix-free machine shows the approximations. Let $H$ be the machine with $H(\hat{e}) = \mathrm{str}(\varphi_e(0))$, which halts on no other program. Its domain is the prefix-free set of the codes $\hat{e}$ with $\varphi_e(0) \downarrow$, which is undecidable by @thm:rice-rice. Each code $\hat{e}$ has weight $2^{-(2 |\mathrm{str}(e)| + 1)}$. In Go, `RunH` is $H$ and `OmegaStages` computes the sums below.

::: algorithm alg:kolm-omega (Lower approximations of $\Omega_H$)
Input: the last stage $S$.

1. For each $e < S$, run $P_e$ on input $0$ for $S$ steps. If it halts after $t$ steps, $\hat{e}$ enters at stage $\max(e + 1, t)$.
2. For $s = 0, \dots, S$, let $\Omega_{H, s}$ be the exact sum of $2^{-(2 |\mathrm{str}(e)| + 1)}$ over the $e$ that have entered by stage $s$.
:::

The empty program $P_0$ halts at once, so $\Omega_{H, 1} = 1/2$. Then $\Omega_{H, 4} = 25/32$, $\Omega_{H, 64} = 8017/8192$ and $\Omega_{H, 1024} = 2078365/2097152 \approx 0.991042$. At stage $1024$, $153$ of the programs $e < 1024$ have not halted within $1024$ steps. @fig:kolm-omega shows the stages. Each $\Omega_{H, s}$ is a lower bound, but no stage tells how far the sum still has to climb.

::: figure fig:kolm-omega {fig=f5-kolm-omega width=1.0}
The lower approximations $\Omega_{H, s}$ from `OmegaStages`, for $s = 1, \dots, 1024$ on a logarithmic scale. They rise in jumps of $2^{-(2 |\mathrm{str}(e)| + 1)}$ as the programs $P_e$ halt, and $\Omega_{H, 1024} \approx 0.991042$.
:::

::: check chk:kolm-prefix
1. Is $\{ 0, 10, 110, 111 \}$ prefix-free? Compute its sum in Kraft's inequality.
2. Why is the domain of $U$ not prefix-free?
3. In part 3 of @thm:kolm-omega-halting, where is it used that $\Omega_M$ is irrational?
:::
