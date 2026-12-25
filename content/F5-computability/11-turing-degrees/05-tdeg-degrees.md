---
title: Turing degrees
---

Turing reducibility is a preorder (@prop:ahier-preorder), so it groups sets into degrees as $\le_m$ did.

::: definition def:tdeg-turing-degree (Turing degree)
The **Turing degree** of a set $A$ is $\deg(A) = \{ B : B \equiv_T A \}$. We write $\deg(A) \le \deg(B)$ if $A \le_T B$, and $\deg(A) < \deg(B)$ if $A <_T B$. Let $\mathbf{0} = \deg(\emptyset)$ and $\mathbf{0}' = \deg(\emptyset')$. A degree is *c.e.* if it holds a c.e. set.
:::

::: lean def:tdeg-turing-degree
:::

Bold letters $\mathbf{a}, \mathbf{b}, \dots$ stand for degrees. The order is well defined and is a partial order, as for m-degrees. $\mathbf{0}$ is the set of decidable sets, and it is the least degree, since a decidable set is $\le_T$ every set. $\mathbf{0}' = \deg(K)$ by @prop:ahier-empty-jump. The join $\deg(A) \vee \deg(B) = \deg(A \oplus B)$ is the least upper bound (@exr:tdeg-join-lub). The jump $\deg(A)' = \deg(A')$ is well defined by @prop:ahier-jump-monotone, and $\mathbf{a} < \mathbf{a}'$ by @thm:ahier-jump. Every c.e. set is $\le_1 \emptyset'$ by the same theorem, so every c.e. degree lies in the interval from $\mathbf{0}$ to $\mathbf{0}'$. @fig:tdeg-degrees draws these facts.

::: figure fig:tdeg-degrees {fig=f5-tdeg-degrees width=0.9}
The Turing degrees, with $\mathbf{0}$ at the bottom. The jump moves each degree up: $\mathbf{0} < \mathbf{0}' < \mathbf{0}''$. The shaded diamond holds the degrees at or below $\mathbf{0}'$, among them every c.e. degree, and the dashed diamond holds the degrees between $\mathbf{0}'$ and $\mathbf{0}''$. The degrees $\mathbf{a}$ and $\mathbf{b}$ of @thm:tdeg-kleene-post are incomparable, below $\mathbf{0}'$, and their join $\mathbf{a} \vee \mathbf{b}$ lies above both.
:::

::: proposition prop:tdeg-uncountable (Countable degrees, uncountably many) {lean="none: this library has no numbering of the functions computable in an oracle yet"}
Each degree is a countable set, and only countably many degrees lie below a given degree. There are uncountably many degrees.
:::

::: proof
Fix $A$. Each $B \le_T A$ has $\chi_B = \varphi^A_e$ for some $e$, and each $e$ gives at most one set $B$. So only countably many sets are $\le_T A$, which proves the first two claims. If there were only countably many degrees, the set of all subsets of $\mathbb{N}$ would be a countable union of countable sets, hence countable (@prop:card-countable-union). This contradicts @thm:cantor-power-set.
:::

## Two incomparable degrees

Are any two degrees comparable? Kleene and Post showed that they are not, even below $\mathbf{0}'$ [@kleenepost1954]. We build $A$ and $B$ by finite strings of $0$s and $1$s, as in @prop:ahier-use. A string $\tau'$ *extends* $\tau$ if $\tau$ is an initial part of $\tau'$. We write $\varphi^\tau_e(x) = y$ if the run of oracle program $e$ on $x$ halts with output $y$ and asks only about numbers $z$ below the length $|\tau|$ of $\tau$, with the answer yes exactly when $\tau(z) = 1$.

::: theorem thm:tdeg-kleene-post (Kleene and Post) {lean="none: the proof is a finite extension construction, and it is long"}
There are sets $A, B \le_T \emptyset'$ with $A \not\le_T B$ and $B \not\le_T A$. So $\deg(A)$ and $\deg(B)$ are incomparable degrees below $\mathbf{0}'$.
:::

We meet the requirements $R_{2e}$: $\chi_A \ne \varphi^B_e$, and $R_{2e + 1}$: $\chi_B \ne \varphi^A_e$, for all $e$. Together they say $A \not\le_T B$ and $B \not\le_T A$.

::: algorithm alg:tdeg-kleene-post (Finite extensions)
Input: the oracle $\emptyset'$. At the start $\sigma$ and $\tau$ are empty strings.

1. At step $2e$, let $x = |\sigma|$. Ask $\emptyset'$ whether some $\tau'$ that extends $\tau$ has $\varphi^{\tau'}_e(x)$ defined.
2. If yes, search the pairs $(\tau', t)$ in increasing order of their codes. Take the first pair such that $\tau'$ extends $\tau$ and $\varphi^{\tau'}_e(x)$ halts within $t$ steps, and let $y$ be its output. Replace $\tau$ by $\tau'$, and append to $\sigma$ the bit $1$ if $y = 0$ and the bit $0$ if $y \ne 0$. If no, append $0$ to $\sigma$.
3. At step $2e + 1$, do the same with $\sigma$ and $\tau$ exchanged.
4. $A$ is the set of $z$ with $\sigma(z) = 1$ for some step, and $B$ the same for $\tau$.
:::

::: proof (Proof of @thm:tdeg-kleene-post)
The question in step 1 has the form $\exists \tau' \, \exists t \, D(\tau', t, e, x, \tau)$, where $D$ says that $\tau'$ extends $\tau$ and that the run of $e$ on $x$ with the answers of $\tau'$ halts within $t$ steps. $D$ is decidable by @prop:ahier-use. A binary string $\tau$ is coded by the number whose binary digits are $1\tau$, and the triple $(e, x, \tau)$ by the pairing function (@alg:rgm-pair). So the set of these questions is c.e., and it is $\le_1 \emptyset'$ by @thm:ahier-jump. If the answer is yes, the search of step 2 through the codes of the pairs $(\tau', t)$ ends. Each step appends one bit to its own string, so both strings grow without end, and $A$ and $B$ are defined. To decide $z \in A$ with the oracle $\emptyset'$, run the steps until $|\sigma| > z$. So $A \le_T \emptyset'$, and $B \le_T \emptyset'$ in the same way.

Consider step $2e$. If the answer is yes, then $\tau'$ is an initial part of $\chi_B$, since later steps only extend $\tau'$. So $\varphi^B_e(x) = y$ by @prop:ahier-use, and $\chi_A(x) \ne y$ by the choice of the bit. If the answer is no, suppose that $\varphi^B_e(x)$ is defined. Its run asks finitely many questions, so the initial part of $B$ of some length beyond them and beyond $|\tau|$ is a string $\tau'$ that extends $\tau$ with $\varphi^{\tau'}_e(x)$ defined. This contradicts the answer. So $\varphi^B_e(x)$ is undefined, and again $\chi_A \ne \varphi^B_e$. Step $2e + 1$ is the same.
:::

The Go function `KleenePost` replaces the question to $\emptyset'$ by a search for runs of at most $200$ steps. It tries the answer no first at each new question, and it finds a shortest run.

```go file=examples/F5/priority/priority.go region=extend
out, ext, ok := Extend(opp[i/2], str[other], x, limit)
bit := 0 // no run halts: φ(x) is undefined on every extension
if ok {
    str[other] = ext // keep the run of φ(x) on every later extension
    if out == 0 {
        bit = 1 // so that χ(x) = 1 ≠ 0 = φ(x)
    }
}
str[own] = append(str[own], bit)
```

For the run we let four oracle programs of `Opponents` stand for $\varphi_0, \dots, \varphi_3$. `Wait` asks about $x, x + 1, \dots$ until the oracle says yes, and then halts with output $0$. `Zero` halts at once with output $0$. `NextIn` of Chapter 10 outputs the least $y \ge x$ in the oracle, and `Loop` never halts. @fig:tdeg-finite-extension shows the eight steps. At step $0$, `Wait` on $0$ halts once $\tau = 1$, with output $0$, so $\sigma = 1$. At step $4$, `NextIn` on $3$ halts with output $3$ once $\tau = 1111$, so $\sigma$ gets the bit $0$. `Loop` has no halting run. The final strings are $\sigma = 111010$ and $\tau = 111100$.

::: figure fig:tdeg-finite-extension {fig=f5-tdeg-finite-extension width=1.0}
The strings $\sigma$ (for $A$) and $\tau$ (for $B$) after each step of `KleenePost` against `Opponents`. The new bit of the own string is boxed, and the bits that the run of $\varphi(x)$ fixes in the other string are shaded. The last column gives the output of the run, or a dash when no run halts.
:::

::: check chk:tdeg-degrees
1. Is $\deg(K) = \deg(\overline{K})$? Is $\deg_m(K) = \deg_m(\overline{K})$?
2. In step 2 of @alg:tdeg-kleene-post, why not always append $1 - y$?
3. Are the sets $A$ and $B$ of @thm:tdeg-kleene-post c.e.?
:::
