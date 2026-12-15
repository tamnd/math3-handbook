---
title: From paper to Lean
---

Chapters 1, 2, 3, 5, 7, 10 and 11 each did one proof in Lean. This section puts the pieces together. It lists the tactics that a short proof needs, and it shows how each step of a proof on paper becomes a tactic.

::: definition def:tactic (Tactic) {lean="none: a tactic is not a declaration"}
A **tactic** is a command in a Lean proof that changes the goal. It closes the goal, or it replaces the goal with one or more new goals that are simpler to prove. A proof in tactic mode is the word `by` followed by a list of tactics, and the proof is complete when no goal is left.
:::

A tactic is not a theorem, and Lean does not keep it after the proof. It only builds a proof term, which Lean then checks. So two different lists of tactics can build the same proof.

## The infoview

When you write a proof in an editor with Lean, a panel beside the code shows the context and the goal at the position of the cursor. This panel is the infoview. @fig:lean-infoview shows it at three points of one proof. Move the cursor one line at a time and read the infoview each time. This is the best way to read a Lean proof, and the best way to write one.

::: figure fig:lean-infoview {fig=f1-lean-infoview width=1.0}
The infoview at three points of the proof that $a \mid b$ and $b \mid c$ give $a \mid c$. (a) At the start: three numbers, two hypotheses and the goal. (b) After `rcases` on both hypotheses: the witnesses $k$ and $l$ and two equations. (c) After `use k * l`: the goal is an equation, which `rw` and `ring` prove.
:::

## The main tactics

Each tactic in the table below does one step of a proof on paper. The middle column gives the words of that step.

| Tactic | On paper | What it does to the goal |
| --- | --- | --- |
| `intro x h` | "Let $x$ be ...; assume ..." | moves a $\forall$ or the hypothesis of a $\Rightarrow$ into the context |
| `apply t` | "By theorem $t$, it suffices to prove ..." | replaces the goal with the hypotheses of $t$ |
| `exact e` | "This is $e$." | closes the goal with the proof $e$ |
| `rw [h]` | "Put the right side of $h$ in place of the left side." | rewrites the goal with the equation $h$ |
| `simp` | "By simplifying, ..." | uses many known equations to simplify the goal |
| `induction n with` | "By induction on $n$." | splits the goal into the base case and the step |
| `rcases h with ...` | "Let $k$ be such that ...", "In the first case ..." | takes apart an $\exists$, an $\wedge$ or an $\vee$ in a hypothesis |
| `use a` | "Take $a$." | gives the witness for an $\exists$ in the goal |
| `constructor` | "We prove both parts." | splits an $\wedge$ or a $\Leftrightarrow$ in the goal |
| `left`, `right` | "We prove the first (second) part of the or." | chooses one side of an $\vee$ in the goal |
| `omega` | "By arithmetic." | proves linear equations and inequalities over $\mathbb{N}$ and $\mathbb{Z}$ |
| `decide` | "By checking all cases." | computes the truth of a statement with finitely many cases |

The tactics `ring`, `norm_num` and `by_contra` from earlier chapters also stay in use. The tactic `ring` proves equations by the rules of algebra, `norm_num` proves facts about given numbers, and `by_contra h` starts a proof by contradiction.

@fig:tactic-goals shows how three of these tactics change the goal. The tactic `intro` moves a part of the goal into the context. The tactic `apply` works backwards, from the goal to new goals. The tactic `rcases` works forwards, from a hypothesis to new hypotheses.

::: figure fig:tactic-goals {fig=f1-tactic-goals width=1.0}
How three tactics change the context (above the line) and the goal (below the line). (a) `intro` moves the hypothesis of an implication into the context. (b) `apply` replaces the goal with the hypotheses of a theorem. (c) `rcases` replaces a hypothesis with "or" by two cases, each with its own goal.
:::

## Four translations

Each example below starts from a proof on paper and gives the Lean proof with the same steps.

::: example ex:lp-set-distributive (Sets)
*Claim.* $A \cap (B \cup C) \subseteq (A \cap B) \cup (A \cap C)$.

*Proof.* Let $x \in A \cap (B \cup C)$. Then $x \in A$, and $x \in B$ or $x \in C$. If $x \in B$, then $x \in A \cap B$. If $x \in C$, then $x \in A \cap C$. In both cases $x$ is in the union.

```lean
example {α : Type} (A B C : Set α) :
    A ∩ (B ∪ C) ⊆ (A ∩ B) ∪ (A ∩ C) := by
  intro x hx
  rcases hx with ⟨hA, hB | hC⟩
  · left
    exact ⟨hA, hB⟩
  · right
    exact ⟨hA, hC⟩
```

The first line is "Let $x \in A \cap (B \cup C)$". The pattern `⟨hA, hB | hC⟩` takes apart the "and" and then the "or" in one step, so the second line is "Then $x \in A$, and $x \in B$ or $x \in C$". The two dots are the two cases. In each case `left` or `right` chooses the side of the union, and `exact` gives the two facts of the intersection.
:::

::: example ex:lp-dvd-trans (Divisibility)
*Claim.* If $a \mid b$ and $b \mid c$, then $a \mid c$. This is part 2 of @prop:divides-rules.

*Proof.* Let $b = ak$ and $c = bl$. Then $c = (ak)l = a(kl)$, so $a \mid c$ with the witness $kl$.

```lean
theorem dvd_trans' (a b c : ℕ) (h1 : a ∣ b) (h2 : b ∣ c) : a ∣ c := by
  rcases h1 with ⟨k, hk⟩
  rcases h2 with ⟨l, hl⟩
  use k * l
  rw [hl, hk]
  ring
```

In Lean, `a ∣ b` means that there is a `k` with `b = a * k`. So `rcases` gives `hk : b = a * k` and `hl : c = b * l`. After `use k * l` the goal is `c = a * (k * l)`. The rewrites put `b * l` in place of `c` and then `a * k` in place of `b`, and `ring` proves `a * k * l = a * (k * l)`. The sign `∣` is typed as `\mid`, and it is not the bar `|` of the keyboard. The name ends with a prime, since Mathlib already has `dvd_trans`.
:::

::: example ex:lp-two-pow (Induction)
*Claim.* $n + 1 \leq 2^n$ for each natural number $n$.

*Proof.* By induction on $n$. For $n = 0$: $1 \leq 1$. Step: assume $k + 1 \leq 2^k$. Then $2^{k+1} = 2^k \cdot 2 \geq 2(k + 1) \geq k + 2$.

```lean
theorem two_pow_ge (n : ℕ) : n + 1 ≤ 2 ^ n := by
  induction n with
  | zero => norm_num
  | succ k ih =>
    rw [pow_succ]
    omega
```

The rewrite `pow_succ` turns $2^{k+1}$ into $2^k \cdot 2$. Then `omega` does the rest of the step. It treats $2^k$ as an unknown number $t$, and it proves $k + 2 \leq t \cdot 2$ from $k + 1 \leq t$. The proof on paper uses the same fact.
:::

::: example ex:lp-decide (Finite checks)
Some claims are about finitely many cases, and Lean can check each case by computing.

```lean
example : 2 ∣ 10 ∧ 3 ∣ 12 := by
  constructor
  · decide
  · decide

example : ∀ n < 20, n * n % 4 = 0 ∨ n * n % 4 = 1 := by
  decide

example (n : ℕ) (h : n % 4 = 3) : n % 2 = 1 := by
  omega
```

The first example splits the "and" with `constructor`, and `decide` checks each part. The second checks 20 cases. It does not prove the claim for all $n$; that needs the division algorithm and four cases, as in @thm:division-algorithm. The third is about all $n$, and `omega` proves it, since it is a fact of linear arithmetic with remainders.
:::

## Writing a Lean proof

To write a Lean proof, write the proof on paper first. Then go step by step:

1. Write the statement, and end it with `:= by sorry`. The word `sorry` stands for a missing proof. Lean accepts the file with a warning, so you know that the statement is correct Lean.
2. Put the first tactic before `sorry`, and read the new goal in the infoview.
3. Repeat until the goal is closed, and then delete `sorry`.

When a tactic fails, Lean underlines it in red and gives a message. The most common message is "type mismatch", where `exact` was given a proof of a different statement. Another is "did not find instance of the pattern", where `rw` found nothing to rewrite. In both cases, read the goal again: it is often not the goal that you had in mind.

::: check chk:lp-lean
1. In @ex:lp-set-distributive, what is the goal after the line `left`?
2. In @ex:lp-dvd-trans, the order `rw [hk, hl]` fails. Why?
3. Which tactic of the table of this section does the step "Take $x = 3$" of a proof on paper?
:::
