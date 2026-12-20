---
title: Solutions
---

## Check yourself

::: answer chk:rice-reductions
1. Yes: $f(x) = 0$ for even $x$ and $f(x) = 1$ for odd $x$. No: $0 \in \{ 0 \}$ would need $f(0) \in \emptyset$.
2. No. The even numbers are infinite and reduce to $\{ 0 \}$.
3. It is injective, since $\pi$ is a bijection from $\mathbb{N}^2$ to $\mathbb{N}$.
:::

::: answer chk:rice-programs
1. $e \mapsto g(e)$ itself: $\varphi_{g(e)}(7) = 0$ exactly when $e \in K$.
2. Yes. Decode $e$ and count the instructions.
3. Yes. $W_{g(e)} = W_0 = \mathbb{N}$ if $e \in K$, and $W_{g(e)} = \emptyset \ne W_0$ if not.
:::

::: answer chk:rice-theorem
1. The first is a nontrivial index set, so it is not decidable. The second is decidable: run $P_e$ on $3$ for $3$ steps.
2. The constant $0$, the function of $P_0$.
3. $W_u = \emptyset$ is finite, so $u \in A$, and the second case applies: $K \le_1 \mathbb{N} \setminus A$.
:::

::: answer chk:rice-pcp
1. $1, 2$ is a match of each: $ab \cdot b = a \cdot bb$ and $a \cdot bb = ab \cdot b$.
2. $\frac{\# A 1}{\# B \sqcup 1}$, then $\frac{1}{1}$, then $\frac{\#}{\#}$.
3. A blank at the right end of a configuration changes nothing in the run: the head reads a blank there anyway.
:::

::: answer chk:rice-word
1. Yes: both reduce to the empty word. The classes form the group $\mathbb{Z}$, with $a$ as $1$ and $b$ as $-1$.
2. The row $B, 1 \mapsto 1, \mathrm{R}, H$, used as the rule $B 1 \to 1 H$.
3. Yes, exactly one: every tile has $b = c = 0$, and every row reads $0000$.
:::

::: answer chk:rice-church
1. Without it, the numerals could all have the same value. In the structure with one element $0$ and $S(0) = 0$, $S$ is injective.
2. $\forall t \, \forall x \, \bigl( \mathsf{Q}_A(t, x) \wedge \mathsf{C}_{\sqcup}(t, x) \to \mathsf{Q}_B(S(t), S(x)) \wedge \mathsf{C}_1(S(t), x) \wedge F(t, x) \bigr)$.
3. Not always. For the busy beaver on the blank tape, take $\mathbb{N}$ with $\mathsf{Q}_A$ true only at $(0, 0)$, $\mathsf{Q}_B$ only at $(1, 1)$, every other $\mathsf{Q}_q$ empty, and the $\mathsf{C}_a$ true only where $\iota$ and $\mathsf{C}_1(1, 0)$ require. Then $\alpha$, $\iota$ and $\rho$ without $F$ hold, and $\eta$ fails. Yes: the intended structure of a run that does not halt still satisfies the rest and not $\eta$.
:::

::: answer chk:rice-mathematics
1. No: $\det A = -1$, so $A^k \ne 0$. No: since $B^4 = -B$, the powers of $B$ are $\pm B$, $\pm B^2$ and $\pm B^3$, none $0$.
2. A decider for $K$ must be one program for all $e$. Knowing that one of two programs is right for each $e$ gives no single program.
3. Yes. A single question is decidable: $x = 1, y = 0$ is a solution, so the program "answer yes" decides it.
:::

## Exercises

::: solution exr:rice-index-sets
The first and the third are index sets, since they depend only on $\varphi_e$. Both are nontrivial, so neither is decidable by @thm:rice-rice. The second is not an index set, by the padding lemma, and it is decidable.
:::

::: solution exr:rice-pcp-small
The match is $2, 1, 1, 3$: both words are $101111110$. For the second instance, a match starting with $\frac{ab}{aba}$ leaves the bottom ahead by $a$. The next domino then compares $ab$ with $aaba$, or $ba$ with $ab$, and both fail. A match starting with $\frac{ba}{b}$ leaves the top ahead by $a$. The next domino then compares $aab$ with $aba$, or $aba$ with $b$, and both fail.
:::

::: solution exr:rice-decidable-reduces
Take $b_1 \in B$ and $b_0 \notin B$. Let $f(x) = b_1$ if $x \in A$ and $f(x) = b_0$ if not. It is total and computable since $A$ is decidable. $K$ is neither $\emptyset$ nor $\mathbb{N}$: $0 \in K$ and $22 \notin K$.
:::

::: solution exr:rice-one-matrix
If $A^k = 0$, every eigenvalue $\lambda$ of $A$ over $\mathbb{C}$ has $\lambda^k = 0$, so the characteristic polynomial is $t^3$. By the theorem of Cayley and Hamilton, $A^3 = 0$. So computing $A^3$ decides the question.
:::

::: solution exr:rice-constant
With $g$: $\varphi_{g(e)}$ is the constant $0$ if $e \in K$ and is defined nowhere if not, so $g$ reduces $K$ to the set. With Rice: the set is an index set, it contains $0$ and not $22$, so it is not decidable.
:::

::: solution exr:rice-pcp-bound
Given $b$, a program would decide the problem: try all sequences of at most $b(n)$ dominoes, finitely many, and answer yes if one is a match. This contradicts @thm:rice-pcp.
:::

::: solution exr:rice-semi-thue
Use $T_{M_K}$ from the proof of @thm:rice-word-semigroups. Since $T_{M_K}$ is deterministic on the words with one state, the forward derivation from $[q_0 1^e]$ follows the run, so $[q_0 1^e] \Rightarrow^* [h]$ exactly when $e \in K$.
:::

::: solution exr:rice-satisfiable
$\sigma$ has a model exactly when $\neg \sigma$ is not valid. A decider for models would decide validity, against @thm:rice-church. If a program listed the sentences with a model, it would list the sentences $\sigma$ that are not valid, as those with $\neg \sigma$ on the list. Run it beside the program of @prop:henk-listable: each $\sigma$ appears on one list, and this decides validity.
:::

::: solution exr:rice-k-complete
Let $P_c$, on $(x, y)$, run $\Phi(a, x)$ and output $0$. Let $f(x) = s^1_1(c, x)$. Then $P_{f(x)}$ on any input halts exactly when $x \in W_a$, so $f(x) \in K \iff x \in A$. $f$ is injective by @exr:halt-smn-length.
:::

::: solution exr:rice-rice1953
$\{ e : W_e \in \mathcal{C} \}$ depends only on $\varphi_e$, since $W_e$ is its domain, so it is an index set. For $\mathcal{C} = \{ \emptyset \}$, the index $u = 22$ of the empty function is in the set $E$, and the proof gives $K \le_1 \mathbb{N} \setminus E$.
:::

::: solution exr:rice-post1946
Let $\kappa$ replace each $c_i$ by $0 1^i$. Every coded word splits in one way into blocks $0 1^i$, at its letters $0$. So $\kappa(x) = \kappa(y)$ implies $x = y$. A sequence is a match of the coded instance exactly when $\kappa$ of its top word equals $\kappa$ of its bottom word, so exactly when it is a match of the old instance. The coding is computable, so it reduces the problem to the problem over two letters.
:::

::: solution exr:rice-compute
1. The match $1, 2, 3, 1, 4$ with the word $abcaaabc$; no match with at most $30$ dominoes on the first three.
2. The blocks are $A \sqcup$, $1 B \sqcup$, $A 1 1$, $B \sqcup 1 1$, $A \sqcup 1 1 1$, $1 B 1 1 1$, $1 1 H 1 1$, then $1 1 H 1$, $1 1 H$, $1 H$ and $H$. The first seven are the run of $6$ steps, with blanks added.
3. $36$ dominoes and $102$ letters: the $50$ letters with a star each, and $\star \$$. The search visits $14\,133$ states.
4. $12$ steps, through the $13$ words of @fig:rice-thue.
:::

::: solution exr:rice-lean
```lean
open Nat.Partrec in
theorem out_zero_not_computable :
    ¬ComputablePred fun c : Code => (0 : ℕ) ∈ c.eval 0 := by
  have h := ComputablePred.rice₂ {c : Code | (0 : ℕ) ∈ c.eval 0}
    (fun cf cg e => by simp [e])
  intro hc
  rcases h.1 hc with h0 | h1
  · have : Code.zero ∈ {c : Code | (0 : ℕ) ∈ c.eval 0} := Part.mem_some 0
    rw [h0] at this
    simp at this
  · have : Code.succ ∈ {c : Code | (0 : ℕ) ∈ c.eval 0} := by
      rw [h1]; trivial
    simp [Code.eval] at this
```

The set of codes is an index set, so `rice₂` says it is empty or everything. `Code.zero` returns $0$ and is in it, and `Code.succ` returns $1$ and is not.
:::
