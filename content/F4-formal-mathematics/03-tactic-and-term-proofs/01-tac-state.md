---
title: The tactic state
---

A proof in tactic mode starts with `by`, and after `by` comes a list of tactics. Between two tactics, Lean keeps a record of what is left to prove. The infoview shows this record, and it is the thing that a tactic acts on. This section says what the record is, and how a list of tactics turns into a term.

## Goals and hypotheses

Here is a short proof of $p \wedge q$ from $p$ and $q$. The command `trace_state` prints the state at its place, so that you can read the state in the messages as well as in the infoview.

```lean
theorem F4.and_intro' (p q : Prop) (hp : p) (hq : q) : p ∧ q := by
  trace_state
  constructor
  trace_state
  · exact hp
  · exact hq
```

The first `trace_state` prints one goal, and the second prints two:

```text
p q : Prop
hp : p
hq : q
⊢ p ∧ q
case left
p q : Prop
hp : p
hq : q
⊢ p

case right
p q : Prop
hp : p
hq : q
⊢ q
```

Each goal has two parts. Above the sign `⊢` are the hypotheses: the names that the proof can use, each with its type. The variables `p q : Prop` are hypotheses in this sense too, since a hypothesis is a name with a type, and a proof is a term like any other. Below the sign is the target, the type for which a term is wanted. A goal can have a name, such as `case left`, which the tactic that made it chose.

::: definition def:tac-tactic-state (Tactic state) {lean="none: an object of the elaborator, not a declaration"}
A **tactic state** is a list of goals. Each goal has a context, which is a list of hypotheses $x_1 : A_1, \dots, x_n : A_n$, and a target, which is a type $B$. The type $A_i$ can use $x_1, \dots, x_{i-1}$, and $B$ can use all of them. To *close* a goal is to give a term of type $B$ in its context. The first goal of the list is the *main goal*.
:::

A tactic acts on the main goal. It can close it, it can change it into one other goal, or it can change it into several goals. The tactic `constructor` above replaced the goal `p ∧ q` with the two goals `p` and `q`, and each `exact` closed one goal. When the list is empty, the infoview shows "No goals", and the proof is done. @fig:tac-state-machine shows the states of this proof.

::: figure fig:tac-state-machine {fig=f4-tac-state-machine width=1.0}
The states of the proof of `F4.and_intro'`. Each box is a state, and each arrow is a tactic. `constructor` turns one goal into two, with the same hypotheses in each, and each `exact` closes the main goal. The proof ends when the list of goals is empty.
:::

## Goals are holes in a term

A tactic does more than change the goals: it writes a part of a term. At the start of the proof the term is one unknown, written `?m`, of type `p ∧ q`. The tactic `constructor` puts the constructor `And.intro` in its place, with two new unknowns: `And.intro ?left ?right`. The two new goals are the types of these unknowns. Then `exact hp` puts `hp` in the place of `?left`, and `exact hq` puts `hq` in the place of `?right`.

Lean calls these unknowns *metavariables*, and it writes them with a question mark. A goal of the tactic state is a metavariable with its type and its context. So the tactic state is the list of holes that are left in a term that is not finished. When no hole is left, the term is finished, and Lean stores it as the proof. The command `#print` shows it:

```lean
#print F4.and_intro'
```

```text
theorem F4.and_intro' : ∀ (p q : Prop), p → q → p ∧ q :=
fun p q hp hq => ⟨hp, hq⟩
```

The term `⟨hp, hq⟩` is `And.intro hp hq` in the bracket notation of Chapter 2. The arguments `p q hp hq` became the variables of a `fun`, since the statement `∀ (p q : Prop), p → q → p ∧ q` is a function type.

::: definition def:tac-proof-term (Proof term) {lean="none: a term of Lean in a role, not a declaration"}
The **proof term** of a theorem is the term, with no metavariables, that Lean stores as its proof. Its type is the statement of the theorem. However the proof was written, the proof term is the thing that Lean checks.
:::

::: definition def:tac-tactic-proof (Tactic proof) {lean="none: a form of Lean source, not a declaration"}
A **tactic proof** of a statement $B$ is a list of tactics after `by`. Lean runs it on the state with the one goal $B$. Each tactic changes the state and fills some holes of the proof term. The proof is complete when the state has no goals, and then the filled term is the proof term.
:::

A tactic proof is a program, and the proof term is its output. You do not need to see the term to write the proof, in the same way as you do not need to see the machine code of a program. But the term is there, and some questions about a proof are questions about its term: how long it is, which lemmas it uses, which axioms it needs.

## Several goals and the focus dot

When a tactic makes several goals, the next tactic acts on the first of them. In the proof of `F4.and_intro'` the two lines `exact hp` and `exact hq` would work with no dots at all: the first closes `case left`, and then `case right` is the main goal. The dots make the structure visible. A line `· tac` *focuses* on the main goal: the tactics after the dot, at a deeper indentation, see only that goal, and they must close it. If they do not, Lean gives an error at the dot.

A proof that leaves a goal open gets an error at `by`. Here `constructor` makes two goals, and only one is closed:

```text
example (p q : Prop) (hp : p) (hq : q) : p ∧ q := by
  constructor
  exact hp
```

```text
error: unsolved goals
case right
p q : Prop
hp : p
hq : q
⊢ q
```

The error lists the goals that are left, with their names. With the focus dot, each part of a proof says where it ends. This is the same as in a proof on paper with cases, where each case ends with its own conclusion. Section 3.6 returns to the layout of long proofs.

::: check chk:tac-state
1. In the proof of `F4.and_intro'`, which metavariables are there after `constructor`, and what are their types?
2. A state has the goals `case left ⊢ p` and `case right ⊢ q`, and the next line is `exact hq`. What happens?
3. Why is `p q : Prop` listed among the hypotheses of the goal?
:::
