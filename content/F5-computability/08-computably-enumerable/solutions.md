---
title: Solutions
---

## Check yourself

::: answer chk:cenum-sets
1. Yes. It is decidable: decode $e$ and look for an entry $0$.
2. $f(z) = \pi_1(z)$ if $P_{\pi_1(z)}$ halts on $\pi_1(z)$ within $\pi_2(z)$ steps, and $f(z) = 0$ otherwise. The empty program $P_0$ halts at once, so $0 \in K$.
3. $f$ must be total, so on a $z$ that is not a pair with a witness it still needs a value in $A$.
:::

::: answer chk:cenum-complement
1. Yes. It is decidable, and decidable sets are c.e.
2. If the run on $x$ that halts takes $t$ steps, the algorithm returns at the stage $t$, after $t + 1$ stages.
3. No. It is $\overline{K}$ (@prop:cenum-k-ce).
:::

::: answer chk:cenum-theories
1. Not for the language of @thm:rice-church. The sentences form a decidable set, so @thm:cenum-complement would make validity decidable.
2. The list only adds words. Rules 3 and 4 shorten words, so a longer derivation might still reach $\mathrm{MU}$, and no finite stage rules it out.
3. For $\sigma$ and for $\neg \sigma$.
:::

::: answer chk:cenum-rice-shapiro
1. The finite functions whose domain contains $5$, such as $\{ (5, 0) \}$.
2. The constant $0$ is total, and no finite function below it is the constant $0$.
3. No. Its complement $\{ e : W_e \text{ is infinite} \}$ contains the identity, whose finite parts have finite domains.
:::

::: answer chk:cenum-recursion
1. Every $e$, since $\varphi_{\operatorname{pad}(e)} = \varphi_e$.
2. It outputs its own number $e$ on every input.
3. The theorem compares functions, not numbers; $f(e) = e + 1$ has no fixed number.
:::

::: answer chk:cenum-quines
1. The command contains the text, so the text would be longer than itself.
2. It ignores its input and outputs $z$.
3. The template $s$ plays $P_v$, and `Sprintf(s, s)`, which feeds $s$ its own quotation, plays $d$.
:::

::: answer chk:cenum-inseparable
1. Yes to both: $\varphi_e(e)$ has one value, and the set is c.e. as $A$ is.
2. The even numbers.
3. With $g$ of @sec:rice-programs, $\varphi_{g(e)}$ is the constant $0$ if $e \in K$ and empty otherwise. So $g(e) \in A \cup B \iff e \in K$.
:::

## Exercises

::: solution exr:cenum-evens
1. The domain of HaltsIfEven. 2 and 3. The range of $x \mapsto 2x$, which is total. 4. $\{ x : \exists y \, x = 2y \}$.
:::

::: solution exr:cenum-squares
$x \mapsto x^2$ is total and computable, so form 3 applies. If $f$ is strictly increasing, then $f(n) \ge n$ by induction. So $x$ is in the range exactly when $x$ is one of $f(0), \dots, f(x)$, which a program computes. A list of $K$ in increasing order would be such an $f$, since $K$ is infinite, and $K$ would be decidable.
:::

::: solution exr:cenum-injective
Let $A$ be the range of a total computable $f$. Let $h(n) = f(m)$ for the least $m$ such that $f(m)$ is not among $h(0), \dots, h(n - 1)$. Such an $m$ exists since $A$ is infinite, so $h$ is total, injective and onto $A$. The finite c.e. sets are not of this form, since an injective function on $\mathbb{N}$ has an infinite range.
:::

::: solution exr:cenum-dlo
$\mathrm{DLO}$ has six axioms in the finite language $\{ < \}$, and it is complete by @prop:dfn-dlo-complete. @prop:cenum-complete-decidable applies.
:::

::: solution exr:cenum-uniform
Let $P_c$ on $(a, b, x)$ run $P_a$ and $P_b$ on $x$ in turns, a step each, and halt when one of them halts. Let $u(a, b) = s^2_1(c, a, b)$. For $i$, let the program run $P_a$ on $x$ and then $P_b$ on $x$.
:::

::: solution exr:cenum-decidable-subset
Let $A$ be the range of a total computable $f$. Let $g(0) = f(0)$, and $g(n + 1) = f(m)$ for the least $m$ with $f(m) > g(n)$. Since $A$ is infinite, $m$ exists, and $g$ is total, computable and strictly increasing. Its range is an infinite subset of $A$, decidable by @exr:cenum-squares.
:::

::: solution exr:cenum-tot-diagonal
$\mathrm{Tot} \ne \emptyset$, so if it is c.e. it is the range of a total computable $h$. Each $\varphi_{h(x)}$ is total, so $g(x) = \Phi(h(x), x) + 1$ is total and computable. An index of $g$ is in $\mathrm{Tot}$, so it equals $h(x_0)$ for some $x_0$. Then $g(x_0) = \varphi_{h(x_0)}(x_0) + 1 = g(x_0) + 1$.
:::

::: solution exr:cenum-graph
If $f = \varphi_e$, its graph is $\{ (x, y) : \exists s \, [T(e, x, s) \wedge U(s) = y] \}$ by @exr:murec-graph, which is form 4. Conversely, let the graph be $\{ (x, y) : \exists s \, Q(x, y, s) \}$ with $Q$ decidable. On $x$, search $z = 0, 1, \dots$ for $Q(x, \pi_1(z), \pi_2(z))$, and output $\pi_1(z)$. The search ends exactly when $f(x)$ is defined, and then with $f(x)$, since the graph has one $y$ for each $x$.
:::

::: solution exr:cenum-cofinite
The identity is in the class, and no finite function is, since a finite domain has an infinite complement. By @thm:cenum-rice-shapiro the index set is not c.e. The class of its complement contains the empty function but not the identity, so it is not c.e. either.
:::

::: solution exr:cenum-self-domain
Let $P_b$ on $(z, x)$ halt if $x = z$ and loop otherwise, and $f(z) = s^1_1(b, z)$. Then $W_{f(z)} = \{ z \}$, and a fixed point $e$ of $f$ has $W_e = \{ e \}$. A fixed point of $f(x) = x + 1$ gives the second $e$.
:::

::: solution exr:cenum-finite-codes
Let $P_b$ on $(u, x)$ decode $u$, output $\theta_u(x)$ if $x$ is in its domain, and loop otherwise, and let $t(u) = s^1_1(b, u)$. The set asked for is $\{ u : u \text{ codes a finite function} \} \cap t^{-1}(A)$, with $A$ the index set of $\mathcal{C}$. The first set is decidable, and the second is c.e. by @prop:cenum-union.
:::

::: solution exr:cenum-converse
If $\psi(x)$ is defined for some $x \in \overline{K}$, the restriction of $\psi$ to $\{ x \}$ is a finite part in $\mathcal{C}$. Conversely, a function above a member of $\mathcal{C}$ is in $\mathcal{C}$. Now let $t(x)$ be an index of the function defined only at $x$, by the s-m-n theorem. Then $x \in \overline{K} \iff t(x) \in \{ e : \varphi_e \in \mathcal{C} \}$, so this set is not c.e.
:::

::: solution exr:cenum-index-inseparable
Let $C$ be decidable and separate them, and let $z_0$ and $z_1$ be indices of the constants $0$ and $1$. Let $f(x) = z_1$ for $x \in C$ and $f(x) = z_0$ otherwise, with a fixed point $e$. If $e \in C$, then $\varphi_e(0) = 1$, so $e$ is in the second set, which avoids $C$. If $e \notin C$, then $\varphi_e(0) = 0$, so $e$ is in the first set, which lies inside $C$.
:::

::: solution exr:cenum-simple
$S$ is c.e., since the program lists it. Each $e$ adds at most one number, larger than $2e$. So at most $n$ members of $S$ are below $2n + 1$, and $\overline{S}$ has at least $n + 1$ of these numbers. If $W_e$ is infinite, it has a member above $2e$, so $S$ meets $W_e$ and $W_e \not\subseteq \overline{S}$. If $S$ were decidable, $\overline{S}$ would be an infinite c.e. set inside $\overline{S}$.
:::

::: solution exr:cenum-kleene1938
Given $\psi$, let $P_b$ on $(z, x)$ compute $\psi(z, x)$ and $f(z) = s^1_1(b, z)$. A fixed point $e$ of $f$ has $\varphi_e(x) \simeq \varphi_{f(e)}(x) \simeq \psi(e, x)$. Conversely, given $f$, apply Kleene's form to $\psi(z, x) \simeq \Phi(f(z), x)$.
:::

::: solution exr:cenum-thompson1984
Let $\psi(z, x)$ be $L'$ if $x = L$, $z$ if $x = s$, and $h(x)$ otherwise. It is computable, so @exr:cenum-kleene1938 gives $e$ with $\varphi_e(x) = \psi(e, x)$. Compiled by $e$, the clean source $s$ becomes $e$ itself, which again turns $L$ into $L'$. No source of the back door is ever needed again.
:::

::: solution exr:cenum-compute
1. $56$ members. The missing numbers are $22$, $30$, $39$, $49$ and $60$, whose programs begin with the loop $\mathrm{dec}(0, 1)$.
2. It returns $6765$, as the test `TestComputeExercise` checks. With $1000$ units of fuel it fails, since the fixed point recomputes the smaller values many times.
3. One answer keeps the template at the top level, so that no line needs a tab:

```text
package main

import "fmt"

var s = "package main\n\nimport \"fmt\"\n\nvar s = %q\n\nfunc main() { fmt.Printf(s, s) }\n"

func main() { fmt.Printf(s, s) }
```

The output of `go run main.go` is the file, byte for byte, and `gofmt` leaves it as it is. A test can run the program and compare its output with `os.ReadFile("main.go")`.
:::

::: solution exr:cenum-lean
```lean
theorem ce_and_co_ce {p : ℕ → Prop} [DecidablePred p] (h1 : REPred p)
    (h2 : REPred fun n => ¬p n) : ComputablePred p :=
  ComputablePred.computable_iff_re_compl_re.2 ⟨h1, h2⟩
```

This is one direction of @thm:cenum-complement.
:::
