---
title: Splitting a chain
---

The proofs for countable chains in P4 cut the path at the returns to a fixed state $x$. After each return the chain starts again from $x$, so the pieces between returns are i.i.d. (@prop:cmc-excursions-iid). A small set gives the same kind of restart, but only with the probability $\varepsilon$ at each visit. In this section we add a coin that tells when the restart happens. The idea is due to Nummelin [@nummelin1978] and to Athreya and Ney [@athreyaney1978].

In Sections 6.4 to 6.7 we fix a set $C \in \mathcal{E}$, a number $\varepsilon \in (0, 1)$ and a probability $\nu$ with
$$ P(x, B) \ge \varepsilon \, \nu(B) \quad \text{for all } x \in C \text{ and } B \in \mathcal{E} . $$ {#eq:gssc-one-step}
This is the one-step condition of @def:gssc-minorization. If it holds with $\varepsilon = 1$, it holds with $\varepsilon = 1/2$ too.

## The coin and the two branches

Off $C$ there is nothing to split. On $C$, write $P(x, \cdot)$ as a mixture of $\nu$ and the rest. The *residual kernel* is
$$ R(x, B) = \frac{P(x, B) - \varepsilon \nu(B)}{1 - \varepsilon} \quad \text{for } x \in C , \qquad R(x, B) = P(x, B) \quad \text{for } x \notin C . $$
It is a Markov kernel (@exr:gssc-residual-kernel), and $P(x, \cdot) = \varepsilon \nu + (1 - \varepsilon) R(x, \cdot)$ for $x \in C$. So one step from $x \in C$ can be made in two stages. First toss a coin $Y$ with $\mathbb{P}(Y = 1) = \varepsilon$. On $Y = 1$ draw the next state from $\nu$, and on $Y = 0$ draw it from $R(x, \cdot)$. @fig:gssc-splitting shows the two branches.

::: figure fig:gssc-splitting {fig=c13-gssc-splitting width=0.9}
One step of the split chain. In $C$ the coin $Y_n$ chooses between $\nu$, which does not depend on $X_n$, and the residual kernel $R(X_n, \cdot)$. Off $C$ the coin is $0$ and the step uses $P$. After the step a new coin $Y_{n+1}$ is tossed if $X_{n+1} \in C$.
:::

To write this as a chain, let $\check{E} = E \times \{0, 1\}$ with the σ-algebra $\mathcal{E} \otimes 2^{\{0, 1\}}$. The *coin function* is
$$ \beta(x, 1) = \varepsilon \mathbf{1}_C(x) , \qquad \beta(x, 0) = 1 - \varepsilon \mathbf{1}_C(x) . $$
For $h$ on $\check{E}$ we write $\beta h(x) = \beta(x, 0) h(x, 0) + \beta(x, 1) h(x, 1)$, the mean of $h(x, Y)$ over the coin. Let $Q$ be the kernel from $\check{E}$ to $E$ with $Q((x, 1), \cdot) = \nu$ for $x \in C$ and $Q((x, y), \cdot) = R(x, \cdot)$ in all other cases. The coin averages $Q$ back to $P$:
$$ \beta(x, 0) \, Q((x, 0), \cdot) + \beta(x, 1) \, Q((x, 1), \cdot) = P(x, \cdot) \quad \text{for all } x \in E . $$ {#eq:gssc-mixture}
For $x \in C$ the left side is $(1 - \varepsilon) R(x, \cdot) + \varepsilon \nu$. For $x \notin C$ it is $R(x, \cdot) = P(x, \cdot)$.

::: definition def:gssc-split-chain (Split chain) {lean="none: a definition of this chapter with no counterpart in Mathlib"}
The *split kernel* $\check{P}$ on $\check{E}$ draws the next state from $Q$ and then a new coin:
$$ \check{P}\bigl((x, y), \, B \times \{y'\}\bigr) = \int_B \beta(x', y') \, Q((x, y), dx') . $$
For a law $\mu$ on $E$, let $\check{\mu}(B \times \{y\}) = \int_B \beta(x, y) \, \mu(dx)$. The **split chain** from $\mu$ is the canonical chain $\check{X}_n = (X_n, Y_n)$ on $\check{E}^{\mathbb{N}}$ with the kernel $\check{P}$ and the initial law $\check{\mu}$. Its law is $\check{\mathbb{P}}_{\check{\mu}}$, and $\check{\mathcal{F}}_n = \sigma(\check{X}_0, \ldots, \check{X}_n)$.
:::

Each measurability fact comes from $P$. The map $x \mapsto R(x, B)$ is measurable because $x \mapsto P(x, B)$ and $\mathbf{1}_C$ are. So $Q((x, y), B)$ is measurable in $(x, y)$. A set of $\check{E}$ has the form $A_0 \times \{0\} \cup A_1 \times \{1\}$, and $\check{P}$ of it is $Q$ applied to the bounded measurable function $\beta(\cdot, 0)\mathbf{1}_{A_0} + \beta(\cdot, 1)\mathbf{1}_{A_1}$. This is measurable by @prop:mkv-kernel-compose. So $\check{P}$ is a Markov kernel, and @thm:mkv-ionescu-tulcea gives $\check{\mathbb{P}}_{\check{\mu}}$. No regular conditional law is needed, since $R$ is an explicit formula.

::: definition def:gssc-atom (Atom) {lean="none: a definition of this chapter with no counterpart in Mathlib"}
Let $K$ be a Markov kernel on a measurable space $F$. A measurable set $\alpha \subseteq F$ is an **atom** of $K$ if $K(z, \cdot) = K(z', \cdot)$ for all $z, z' \in \alpha$.
:::

Every state of a countable chain is an atom. The AR(1) chain with $\rho \ne 0$ has no atom with two points, since $P(x, \cdot) \ne P(x', \cdot)$ for $x \ne x'$. The split chain has the atom $\alpha = C \times \{1\}$: for every $\check{x} \in \alpha$, $\check{P}(\check{x}, \cdot) = \check{\nu}$, the law $\nu$ followed by a coin.

::: theorem thm:gssc-nummelin-split (Nummelin's splitting) {lean="none: the split kernel is not in Mathlib"}
Assume @eq:gssc-one-step, let $\mu$ be a law on $E$, and let $\alpha = C \times \{1\}$. Under $\check{\mathbb{P}}_{\check{\mu}}$:

1. the process $(X_n)$ is a chain with the kernel $P$ and the initial law $\mu$, so its law is $\mathbb{P}_\mu$;
2. for $n \ge 0$, a bounded $\check{\mathcal{F}}_{n-1}$-measurable $G$ (a constant if $n = 0$) and a bounded measurable $h$ on $\check{E}$, we have $\check{\mathbb{E}}[G \, h(\check{X}_n)] = \check{\mathbb{E}}[G \, \beta h(X_n)]$;
3. for $n \ge 0$, $A \in \check{\mathcal{F}}_n$ and a bounded measurable $F$ on the path space, $\check{\mathbb{E}}[F \circ \theta_{n+1} ; A \cap \{\check{X}_n \in \alpha\}] = \check{\mathbb{P}}(A \cap \{\check{X}_n \in \alpha\}) \, \check{\mathbb{E}}_{\check{\nu}}[F]$.
:::

Part 2 says that, given the past and $X_n$, the coin $Y_n$ is $1$ with the probability $\varepsilon \mathbf{1}_C(X_n)$. Part 3 says that after a time $n$ with $X_n \in C$ and $Y_n = 1$, the chain starts again from $\check{\nu}$, independent of the past.

::: proof
*Plan.* (i) The coin averages $Q$ back to $P$ by @eq:gssc-mixture. (ii) Part 2 follows from the form of $\check{P}$, which tosses the new coin after the move. (iii) Part 1 follows by induction on $n$ from Part 2 and (i). (iv) Part 3 follows from the Markov property, since $\check{P}(\check{x}, \cdot) = \check{\nu}$ on $\alpha$.

*Part 2.* For a bounded measurable $k$ on $E$, write $k$ also for the function $(x, y) \mapsto k(x)$ on $\check{E}$. The definition of $\check{P}$ gives $\check{P}h(\check{x}) = Q(\beta h)(\check{x}) = \check{P}(\beta h)(\check{x})$, since $\beta(x', 0) + \beta(x', 1) = 1$. For $n = 0$ the claim is $\int \beta h \, d\mu$ on both sides, by the form of $\check{\mu}$. For $n \ge 1$, apply the Markov property of the split chain (@prop:mkv-kernel-compose, part 3) twice:
$$ \check{\mathbb{E}}[G \, h(\check{X}_n)] = \check{\mathbb{E}}[G \, \check{P}h(\check{X}_{n-1})] = \check{\mathbb{E}}[G \, \check{P}(\beta h)(\check{X}_{n-1})] = \check{\mathbb{E}}[G \, \beta h(X_n)] . $$

*Part 1.* We show by induction on $n$ that $\check{\mathbb{E}}[f_0(X_0) \cdots f_n(X_n)] = \mathbb{E}_\mu[f_0(X_0) \cdots f_n(X_n)]$ for all bounded measurable $f_0, \ldots, f_n$ on $E$. For $n = 0$ both sides are $\int f_0 \, d\mu$. Let the claim hold for $n$, and let $G = f_0(X_0) \cdots f_{n-1}(X_{n-1})$. By the Markov property, $\check{\mathbb{E}}[G f_n(X_n) f_{n+1}(X_{n+1})] = \check{\mathbb{E}}[G \, h(\check{X}_n)]$ with $h(x, y) = f_n(x) \, Q f_{n+1}(x, y)$. By @eq:gssc-mixture, $\beta h = f_n \cdot P f_{n+1}$. Part 2 and the claim for $n$ give
$$ \check{\mathbb{E}}[G \, h(\check{X}_n)] = \check{\mathbb{E}}[G \, f_n(X_n) P f_{n+1}(X_n)] = \mathbb{E}_\mu[G \, f_n(X_n) P f_{n+1}(X_n)] = \mathbb{E}_\mu[G \, f_n(X_n) f_{n+1}(X_{n+1})] , $$
where the last step is the Markov property of the $P$-chain. With indicator functions $f_k = \mathbf{1}_{B_k}$ this gives the laws @eq:mkv-fdd, and these determine the law on $E^{\mathbb{N}}$ by @thm:mkv-ionescu-tulcea.

*Part 3.* The map $u(\check{x}) = \check{\mathbb{E}}_{\check{x}}[F]$ is measurable (@def:mkv-canonical). By the simple Markov property @eq:mkv-simple-markov at the time $n + 1$ and then the Markov property at the time $n$,
$$ \check{\mathbb{E}}[F \circ \theta_{n+1} ; A \cap \{\check{X}_n \in \alpha\}] = \check{\mathbb{E}}[\check{P}u(\check{X}_n) ; A \cap \{\check{X}_n \in \alpha\}] . $$
On $\alpha$, $\check{P}u = \int u \, d\check{\nu} = \check{\mathbb{E}}_{\check{\nu}}[F]$.
:::

The process $(X_n)$ is a $P$-chain for its own filtration, but not for $(\check{\mathcal{F}}_n)$: the coin $Y_n$ tells something about $X_{n+1}$. We also need the chain from a fixed point $\check{x} \in \check{E}$. Since $\check{P}(\check{x}, \cdot)$ is the law $Q(\check{x}, \cdot)$ followed by a coin, the Markov property at the time $1$ and Part 1 give:
$$ \text{under } \check{\mathbb{P}}_{\check{x}}, \ (X_{1+n})_{n \ge 0} \text{ has the law } \mathbb{P}_{Q(\check{x}, \cdot)} . $$ {#eq:gssc-restart}

For the AR(1) chain with $C = [-1, 1]$, the program draws from $\nu$ by rejection: it draws a standard normal $Z$ until $|Z| > |\rho|/s$, and returns $\operatorname{sign}(Z)(s|Z| - |\rho|)$. It draws from $R(x, \cdot)$ by drawing $y$ from $P(x, \cdot)$ and keeping it with the probability $1 - g(y)/p(x, y)$, where $p(x, \cdot)$ is the density of $P(x, \cdot)$. The test `TestSplitMixtureIsP` checks @eq:gssc-mixture at $x = 0.7$ by the mean and the variance of the mixture.

::: check chk:gssc-splitting

1. For $x \in C$, compute $\check{P}((x, 0), B \times \{0, 1\})$ and $\check{P}((x, 1), B \times \{0, 1\})$.
2. Why does the definition of $Q$ allow $Q((x, 1), \cdot) = R(x, \cdot)$ for $x \notin C$, when the coin there is never $1$?
3. Under $\check{\mathbb{P}}_{\check{\mu}}$, what is $\check{\mathbb{P}}(Y_0 = 1)$?
:::
