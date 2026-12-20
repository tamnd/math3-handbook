---
title: Solutions
---

## Check yourself

::: answer chk:tdeg-m-degrees
1. Yes. Both sets are decidable, and neither is $\emptyset$ or $\mathbb{N}$, so part 3 of @prop:tdeg-m-order gives a reduction each way.
2. No. $\overline{K} \le_m K \oplus \overline{K}$ by $x \mapsto 2x + 1$, so $\overline{K}$ would be c.e. by @prop:cenum-union.
3. The reduction needs a member $b$ and a non-member $c$ of $B$. For $B = \emptyset$ there is no $b$, and for $B = \mathbb{N}$ there is no $c$.
:::

::: answer chk:tdeg-creative
1. Neither. A productive set is not c.e., and both sets are c.e.
2. In the case $p(e) \in \mathrm{Thm}_T$: then $d \in B$, so $T$ proves $\neg \alpha(\bar{d})$ as well as $\alpha(\bar{d})$.
3. Each $W_{g^k(e)}$ lies inside $Y$, so $p(g^k(e))$ lies outside $W_{g^k(e)}$, and this set holds $p(g^j(e))$ for every $j < k$.
:::

::: answer chk:tdeg-myhill
1. $h(2n) = 2n + 1$ and $h(2n + 1) = 2n$.
2. The proof that the chain $x_0, x_1, \dots$ has no repeats uses it. Without it the chain can run in a cycle inside the range of $h$, and the step never ends.
3. No, because a computable isomorphism is a bijection that maps $\{ 0 \}$ onto $\{ 0, 1 \}$, and a set with one member has no bijection onto a set with two.
:::

::: answer chk:tdeg-simple
1. No: its complement is finite.
2. The bar is at $2e = 4$, and $e = 2$ may give up only a number above $4$. The least even number above $4$ is $6$.
3. Yes. $S \cup F$ is c.e., its complement $\overline{S} \setminus F$ is infinite, and every infinite $W_e$ meets $S$, so it meets $S \cup F$.
:::

::: answer chk:tdeg-degrees
1. Yes: an oracle program for $K$ asks the same question to $\overline{K}$ and turns the answer around, and conversely. No: $K$ and $\overline{K}$ are m-incomparable by @sec:tdeg-m-degrees.
2. The value $1 - y$ is a bit only for $y \le 1$. The rule of step 2 gives a bit that differs from $y$ for every $y$.
3. The proof does not show it. Each bit is fixed with an answer of $\emptyset'$, and a c.e. construction cannot ask $\emptyset'$. @sec:tdeg-friedberg-muchnik solves this problem.
:::

::: answer chk:tdeg-friedberg-muchnik
1. Step 3 of @alg:tdeg-friedberg-muchnik does not look at the runs of lower requirements. $R_0$ put $1$ below the restraint $4$ of $R_1$, so the run of $R_1$ could have changed, and the rule initializes $R_1$ in every case.
2. A witness below the restraint $r_j$ of some $R_j$ that reads the own set of $R_i$ could change the run of $R_j$ when it enters. A fresh witness lies above every restraint, and no other requirement holds it.
3. $R_0$. No requirement has higher priority, so nothing initializes it.
:::

::: answer chk:tdeg-structure
1. Yes, by @thm:tdeg-sacks with $\mathbf{0} < \mathbf{a}$.
2. No. If $\mathbf{a} = \mathbf{0}'$, then the c.e. degree $\mathbf{b} \le \mathbf{0}'$ lies below both, and $\mathbf{b} > \mathbf{0}$.
3. Yes, by the splitting theorem with $\mathbf{b} = \mathbf{0}'$. Both parts lie strictly below $\mathbf{0}'$: if one part were $\mathbf{0}'$, the other would lie below it, and they would be comparable.
:::

## Exercises

::: solution exr:tdeg-antisymmetric
No. Let $f(0) = 1$, $f(1) = 0$ and $f(x) = x$ for $x \ge 2$. Then $f$ is one-one, and it reduces $\{ 0 \}$ to $\{ 1 \}$ and $\{ 1 \}$ to $\{ 0 \}$. The sets differ. So $\le_m$ is only a preorder, and the m-degrees are classes.
:::

::: solution exr:tdeg-k-join
$x \mapsto 2x$ reduces $K$ to $K \oplus K$. Part 2 of @prop:tdeg-m-order with $f = g$ the identity gives $h(2x) = h(2x + 1) = x$, a reduction of $K \oplus K$ to $K$. Next, $x \mapsto 2x + 1$ reduces $\overline{K}$ to $K \oplus \overline{K}$, so this set is not c.e., by @prop:cenum-union and @prop:cenum-k-ce. And $x \mapsto 2x$ reduces $\overline{K}$ to the complement of $K \oplus \overline{K}$, so the complement is not c.e. either.
:::

::: solution exr:tdeg-finite-simple
No in both cases. If $S$ is decidable, then $\overline{S}$ is c.e. (@thm:cenum-complement). If $\overline{S}$ is also infinite, it is an infinite c.e. set inside $\overline{S}$. A finite set is decidable.
:::

::: solution exr:tdeg-zero-degree
An oracle program for a decidable set can ignore its oracle, so a decidable set is $\le_T$ every set. The three sets are decidable, so each is $\equiv_T \emptyset$ and lies in $\mathbf{0}$. Their m-degrees are $\{ \emptyset \}$, $\{ \mathbb{N} \}$ and a third one, by part 3 of @prop:tdeg-m-order.
:::

::: solution exr:tdeg-m-not-one
$f(0) = 0$ and $f(x) = 2$ for $x \ne 0$ reduce $\{ 0 \}$ to $\{ 0, 1 \}$. $g(0) = g(1) = 0$ and $g(x) = 1$ for $x \ge 2$ reduce $\{ 0, 1 \}$ to $\{ 0 \}$. A one-one reduction of $\{ 0, 1 \}$ to $\{ 0 \}$ would map $0$ and $1$ to two distinct members of $\{ 0 \}$.
:::

::: solution exr:tdeg-diagonal-creative
Let $D = \{ e : \varphi_e(e) = 0 \}$. It is c.e.: run $P_e$ on $e$ and wait for output $0$. By the s-m-n theorem there is a total computable $g$ such that $P_{g(e)}$, on any input, runs $P_e$ on $e$ and then outputs $0$. Then $\varphi_{g(e)}(g(e)) = 0 \iff e \in K$, so $K \le_m D$. Part 2 of @prop:tdeg-k-creative makes $D$ creative.
:::

::: solution exr:tdeg-productive
$\overline{K}$ is productive by part 1 of @prop:tdeg-k-creative. By the s-m-n theorem take $g$ such that $P_{g(e)}$, on any input, runs $P_e$ on $e$. Then $W_{g(e)} = \mathbb{N}$ if $e \in K$ and $W_{g(e)} = \emptyset$ if not, so $g$ reduces $\overline{K}$ to $E$. Take $h$ such that $P_{h(e)}$ on $x$ runs $P_e$ on $e$ for $x$ steps, loops if the run has halted, and halts if not. If $e \notin K$, then $\varphi_{h(e)}$ is total. If $P_e$ halts on $e$ after $t$ steps, then $\varphi_{h(e)}(x)$ is undefined for $x \ge t$. So $h$ reduces $\overline{K}$ to $\mathrm{Tot}$. Part 2 of @prop:tdeg-k-creative finishes the proof.
:::

::: solution exr:tdeg-join-lub
$A \le_T A \oplus B$: to decide $x \in A$, ask about $2x$. In the same way $B \le_T A \oplus B$ by $2x + 1$. Let $A, B \le_T C$. To decide $z \in A \oplus B$ with the oracle $C$, write $z = 2x$ or $z = 2x + 1$, and run the oracle program for $A$ or for $B$ on $x$. So $A \oplus B \le_T C$. This also shows that $\deg(A) \vee \deg(B)$ does not depend on the choice of $A$ and $B$ in their degrees.
:::

::: solution exr:tdeg-simple-intersection
$S_1 \cap S_2$ is c.e.: list both sets and take each number when it has appeared in both lists. Its complement contains $\overline{S_1}$, so it is infinite. Let $W_e$ be infinite. If $W_e \cap S_1$ were a finite set $F$, then $W_e \setminus F$ would be an infinite c.e. set inside $\overline{S_1}$. So $W_e \cap S_1$ is an infinite c.e. set, and it meets $S_2$. Hence $W_e$ meets $S_1 \cap S_2$.
:::

::: solution exr:tdeg-above-uncountable
Let $\mathbf{a} = \deg(A)$. For each $X \subseteq \mathbb{N}$, $A \le_T A \oplus X$, so $\deg(A \oplus X) \ge \mathbf{a}$. Also $X \le_T A \oplus X$. So by @prop:tdeg-uncountable, each degree $\mathbf{d}$ is $\deg(A \oplus X)$ for only countably many $X$. If only countably many degrees lay above $\mathbf{a}$, then the set of all $X$ would be a countable union of countable sets, against @thm:cantor-power-set and @prop:card-countable-union.
:::

::: solution exr:tdeg-injury-bound
$R_i$ acts at most once with each witness. It gets a new witness only after an initialization, and that happens only when some $R_j$ with $j < i$ acts. We show by induction that for every $i$, $R_i$ acts at most $2^i$ times. Let $i \ge 0$ and suppose this holds for all $j < i$. Then $R_i$ has at most $1 + \sum_{j < i} 2^j = 2^i$ witnesses, so it acts at most $2^i$ times. For $i = 0$ the sum is empty, and $R_0$ acts at most once. In the run of @sec:tdeg-friedberg-muchnik, $R_0, \dots, R_3$ act $1$, $2$, $3$ and $2$ times.
:::

::: solution exr:tdeg-independent
Use the requirements $R_n$: $\chi_{A_i} \ne \varphi^{A_j}_e$, where $n$ codes the triple $(i, j, e)$ with $i \ne j$ by the pairing function (@alg:rgm-pair). Keep a string $\sigma_k$ for each $k$; all start empty, and at each step only finitely many are not empty. At step $n$, let $x = |\sigma_i|$ and ask $\emptyset'$ whether some $\tau'$ that extends $\sigma_j$ has $\varphi^{\tau'}_e(x)$ defined. Then act as in @alg:tdeg-kleene-post, with $\sigma_i$ as the own string and $\sigma_j$ as the other one. Each $i$ is the own index of infinitely many requirements, so $\sigma_i$ grows without end. The proof of @thm:tdeg-kleene-post shows that $R_n$ is met and that each $A_i \le_T \emptyset'$.
:::

::: solution exr:tdeg-relative
Build $A_0$ and $B_0$ as in @alg:tdeg-kleene-post, but let the opponents be $\varphi^{C \oplus \tau}_e$. In such a run a question about $2z$ gets the answer of $C$, and a question about $2z + 1$ gets $\tau(z)$. The question of step 1 now has the form $\exists \tau' \, \exists t \, D$ with $D$ decidable in $C$. So the set of these questions is c.e. in $C$, and $C'$ answers it by part 3 of @thm:ahier-jump. Let $A = C \oplus A_0$ and $B = C \oplus B_0$. Then $C \le_T A \le_T C'$ and $C \le_T B \le_T C'$. If $A \le_T B$, then $\chi_{A_0} = \varphi^{C \oplus B_0}_e$ for some $e$, against the requirement for $e$. The case $B \le_T A$ is the same.
:::

::: solution exr:tdeg-effective-inseparable
By the s-m-n theorem there is a total computable $q$ such that $P_{q(a, b)}$ on $x$ lists $W_a$ and $W_b$ in turns and waits for $x$. If $x$ appears in $W_a$ first, it outputs $1$; if in $W_b$ first, it outputs $0$. Let $d = q(a, b)$. If $d$ appears in $W_a$ first, then $\varphi_d(d) = 1$, so $d \in B \subseteq W_b$, against $W_a \cap W_b = \emptyset$. If $d$ appears in $W_b$ first, then $\varphi_d(d) = 0$, so $d \in A \subseteq W_a$, again a contradiction. So $d \notin W_a \cup W_b$. If a decidable $D$ had $A \subseteq D$ and $B \cap D = \emptyset$, take $W_a = D$ and $W_b = \overline{D}$ (@thm:cenum-complement). Then $q(a, b) \notin D \cup \overline{D} = \mathbb{N}$, which is false.
:::

::: solution exr:tdeg-post1944
Let $S$ be hypersimple. Suppose an infinite c.e. set $W_e$ lies inside $\overline{S}$. Let $D_n$ hold the $n$-th number in the list of $W_e$. These singletons are disjoint, computable from $n$, and all meet $\overline{S}$, which is impossible. So $S$ is simple. Post showed that $K$ is not truth-table reducible to a hypersimple set, so a hypersimple set is not tt-complete. Turing reductions were left open.
:::

::: solution exr:tdeg-friedberg1957
Friedberg also gives each requirement one witness at a time and orders the requirements by their index. When a run with the current oracle gives output $0$, the witness goes into the set. The requirements of lower priority then take new witnesses above the numbers that the run asked about, so the run is kept. This is @alg:tdeg-friedberg-muchnik, which follows the modern form of [@soare1987].
:::

::: solution exr:tdeg-compute
1. There are $74$ actions, and the last one is at stage $100$ by $R_{99}$, with the witness $107$ and use $108$. No requirement is injured. Each action of $R_i$ comes at stage $i + 1$, the first stage at which $R_i$ has a witness, and the Go test checks this. So the actions come in order of priority, and no requirement acts after a lower one has acted.
2. There are $78$ actions. `Wait` gives output $0$ only after its oracle gets a member $y \ge x$, so $R_0$ and $R_1$ act late. $R_1$ is injured once, $R_2$ twice and $R_3$ once, as in @sec:tdeg-friedberg-muchnik.
:::

::: solution exr:tdeg-lean
```lean
open Computability in
example (f g : ℕ →. ℕ) (hf : Partrec f) (hg : Partrec g) : f ≡ᵀ g :=
  ⟨partrec_iff_forall_turingReducible.mp hf g, partrec_iff_forall_turingReducible.mp hg f⟩
```

`partrec_iff_forall_turingReducible` says that $f$ is partial recursive if and only if $f \le_T g$ for every $g$. `TuringEquivalent` is the relation $f \le_T g$ and $g \le_T f$, so the pair of the two reductions proves it. So all partial recursive functions have one `TuringDegree`, the least one, which is $\mathbf{0}$.
:::
