---
title: Superharmonic functions and recurrence
---

In @thm:drift-minimal-solution an inequality was enough. We now give the functions with this inequality a name, and we follow them along a path.

::: definition def:drift-superharmonic (Superharmonic function of a chain)
Let $D \subseteq S$. A function $f : S \to \mathbb{R}$ is superharmonic on $D$ if $\sum_y P(x, y) |f(y)| < \infty$ and $Pf(x) \le f(x)$ for each $x \in D$. If $D = S$, then $f$ is a **superharmonic function of a chain** with the matrix $P$.
:::

::: lean def:drift-superharmonic
:::

For each $A \subseteq S$ the hitting probability $h(x) = \mathbb{P}_x(\tau_A < \infty)$ is superharmonic: it is harmonic off $A$, and on $A$ we have $Ph \le 1 = h$.

::: lemma lem:drift-supermartingale (Superharmonic functions along a path) {lean="none: the proof needs the Markov property of the path law of a chain in a usable form, which Mathlib does not have"}
Let $F \subseteq S$, and let $V : S \to [0, \infty)$ be superharmonic on $S \setminus F$. Under each $\mathbb{P}_x$, the process $V(X_{n \wedge \tau_F})$ is a nonnegative supermartingale. It converges almost surely to a finite limit, and
$$ \mathbb{E}_x\big[ V(X_{\tau_F}) \mathbf{1}_{\{\tau_F < \infty\}} \big] \le V(x) . $$ {#eq:drift-stopped}
:::

::: proof
Let $M_n = V(X_{n \wedge \tau_F})$. On $\{\tau_F \le n\}$ we have $M_{n+1} = M_n$. On $\{\tau_F > n\}$ the state $X_n$ is not in $F$, so the Markov property gives $\mathbb{E}_x[M_{n+1} \mid \mathcal{F}_n] = PV(X_n) \le V(X_n) = M_n$. So $\mathbb{E}_x[M_{n+1}] \le \mathbb{E}_x[M_n] \le V(x)$ by induction. Each $M_n$ is integrable, and $M$ is a supermartingale. By @prop:mconv-supermartingale it converges almost surely to a limit with a mean at most $V(x)$, so the limit is finite. On $\{\tau_F < \infty\}$ the limit is $V(X_{\tau_F})$.
:::

With $F = \emptyset$ the lemma says that $V(X_n)$ converges for each nonnegative superharmonic function $V$ of the chain. The proof in P3 rests on Doob's convergence theorem (@thm:mconv-doob). A recurrent chain visits each state again and again, and this leaves $V$ no choice.

::: theorem thm:drift-recurrence-superharmonic (Recurrence and superharmonic functions) {lean="none: the proof rests on superharmonic functions along a path and on recurrence theory for chains, which are not in Lean yet"}
Let $P$ be irreducible. Then $P$ is recurrent if and only if every nonnegative superharmonic function of $P$ is constant.
:::

::: proof
Let $P$ be recurrent, and let $f \ge 0$ be superharmonic. Fix $x$ and $y$. Under $\mathbb{P}_x$ the sequence $f(X_n)$ converges almost surely, by @lem:drift-supermartingale. The chain visits $x$ and $y$ infinitely often (@prop:cmc-recurrent-closed). So the limit is $f(x)$, and it is $f(y)$. Hence $f(x) = f(y)$.

Conversely, let every nonnegative superharmonic function be constant. Fix a state $a$. The function $f(x) = \mathbb{P}_x(\tau_a < \infty)$ is superharmonic with $f(a) = 1$, so $f = 1$. Then $\mathbb{P}_a(\tau_a^+ < \infty) = Pf(a) = 1$. So $a$ is recurrent, and by @prop:markov-recurrence-class each state is.
:::

For the simple random walk on $\mathbb{Z}$, which is recurrent, this says that a function with $f(x) \ge \frac12 (f(x + 1) + f(x - 1))$ for all $x$ is constant if it is nonnegative. Such a function is concave, and a concave function on $\mathbb{Z}$ that is not constant tends to $-\infty$ on one side.

## Bounded harmonic functions

::: proposition prop:drift-liouville (Bounded harmonic functions of a recurrent chain) {lean="none: the proof rests on the link between recurrence and superharmonic functions, which is not in Lean yet"}
Let $P$ be irreducible and recurrent. Then every bounded harmonic function of $P$ is constant.
:::

::: proof
Let $|f| \le M$ and $Pf = f$. Then $f + M$ is nonnegative and harmonic, so it is constant by @thm:drift-recurrence-superharmonic.
:::

The **Liouville property of a chain** is the statement that each of its bounded harmonic functions is constant. The name comes from Liouville's theorem on bounded entire functions. By the proposition each irreducible recurrent chain has the property. A transient chain may have it or not.

::: example ex:drift-outward (Two transient walks)
1. Let $\frac12 < p < 1$, and take the walk on $\mathbb{Z}$ with the constant probability $p$ of a step up. With $r = (1 - p)/p < 1$ its harmonic functions are $\alpha + \beta r^x$. This is bounded as $x \to -\infty$ only for $\beta = 0$. So the walk is transient and has the Liouville property.
2. The outward walk on $\mathbb{Z}$ steps up with the probability $0.6$ at $x > 0$, with $0.4$ at $x < 0$ and with $\frac12$ at $0$. Let
$$ h(x) = 1 - \tfrac12 \big(\tfrac23\big)^{x} \ (x \ge 0) , \qquad h(x) = \tfrac12 \big(\tfrac23\big)^{|x|} \ (x < 0) . $$ {#eq:drift-outward}
At $x > 0$ the function $(\frac23)^x$ is harmonic, by the first part with $p = 0.6$. The case $x < 0$ follows by symmetry, since $h(-x) = 1 - h(x)$. At $0$ we have $\frac12 (h(1) + h(-1)) = \frac12 (\frac23 + \frac13) = \frac12 = h(0)$. So $h$ is bounded, harmonic and not constant.
:::

The martingale $h(X_n)$ of the outward walk converges to $1$ when the walk goes to $+\infty$, and to $0$ when it goes to $-\infty$ (@fig:drift-supermartingale). Its limit $\mathbf{1}_{\{X_n \to \infty\}}$ is bounded, so $h(x) = \mathbb{P}_x(X_n \to \infty)$ by dominated convergence. A nonconstant bounded harmonic function comes from two different ways to go to infinity.

::: figure fig:drift-supermartingale {fig=p4-drift-supermartingale width=1.0 panels=2}
Nonnegative supermartingales settle. (a) Five paths of $(\frac23)^{X_n}$ for the reflected walk with $p = 0.6$ from $2$. The walk goes to infinity, and the values tend to $0$. (b) Six paths of $h(X_n)$ for the outward walk from $0$, with $h$ from @eq:drift-outward. Each path tends to $0$ or to $1$.
:::

::: check chk:drift-superharmonic
1. Show that the minimum of two superharmonic functions of $P$ is superharmonic.
2. The reflected walk with $p = 0.6$ is transient. Give a nonnegative superharmonic function that is not constant.
3. Where does the proof of @thm:drift-recurrence-superharmonic use $f \ge 0$? Show with $f(x) = x$ on $\mathbb{Z}$ that the condition is needed.
:::
