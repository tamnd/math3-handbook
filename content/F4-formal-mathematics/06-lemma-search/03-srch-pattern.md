---
title: Search by pattern
---

The tactic `exact?` needs a goal, and it finds only lemmas that close it. Often you want something else: all lemmas about `Real.log` and subtraction, or a lemma of a form that you can write but whose hypotheses you do not know. For this, search by the form of the statement.

::: definition def:srch-type-search (Search by pattern) {lean="none: a service and a command, not a declaration"}
A **search by pattern** takes a term with holes and returns the declarations whose type contains an instance of it. A hole `_` matches any term. A named hole `?a` matches any term too, but all copies of `?a` in the pattern must match the same term.
:::

## Loogle

Loogle is a web service by Joachim Breitner that searches Mathlib by pattern [@breitner2026loogle]. A query is a list of filters separated by commas, and a declaration must pass all of them. There are four kinds of filter.

| Filter | Example | It keeps the declarations |
| ------------------- | ------------------------------- | -------------------------------------------- |
| a constant | `Real.log` | whose statement uses `Real.log` |
| a part of a name | `"sub_one"` | whose name contains `sub_one` |
| a pattern | `Real.log ?x ≤ ?x - 1` | whose statement contains the pattern |
| a conclusion | `⊢ Real.log _ < _ - 1` | whose conclusion matches the pattern |

In the last kind, the sign `⊢` can be typed as `|-`. Here are the answers of the service on the date of writing, with the counts that it prints.

| Query | Answers |
| --------------------------------- | ----------------------------------------------------- |
| `Real.log` | 710 declarations |
| `Real.log, "sub_one"` | 7, from `Real.log_le_sub_one_of_pos` on |
| `Real.log ?x ≤ ?x - 1` | 1 of 34: `Real.log_le_sub_one_of_pos` |
| `⊢ Real.log _ < _ - 1` | 1 of 32: `Real.log_lt_sub_one_of_pos` |
| `Nat.Prime ?p → 2 ≤ ?p` | 1 of 94: `Nat.Prime.two_le` |
| `_ ∣ _ → _ ≤ _` | 58 of 354, from `Nat.le_of_dvd` on |

The form "1 of 34" shows how the search works. In the first step, it finds the declarations that use all the constants of the pattern: for `Real.log ?x ≤ ?x - 1` these are `Real.log`, `≤`, subtraction and `1` on `ℝ`, and 34 declarations use all of them. This step is fast, since Loogle keeps for each constant the list of declarations that use it. In the second step, it tests each of the 34 against the pattern by unification, as `exact?` does. @fig:srch-loogle-pattern shows the two steps.

::: figure fig:srch-loogle-pattern {fig=f4-srch-loogle-pattern width=1.0}
The two steps of a Loogle search for the pattern `Real.log ?x ≤ ?x - 1`, with the holes coloured. Of the 710 declarations that use `Real.log`, 34 use all the constants of the pattern. Of these, only `Real.log_le_sub_one_of_pos` contains the pattern. `Real.one_sub_inv_le_log_of_pos` uses the same constants, but in another form, so it does not match.
:::

## Writing a good query

A good query has enough constants to make the first step small, and a pattern loose enough to catch the form in which Mathlib states the fact.

- **Use `?a` to tie places together.** The pattern `Real.log ?x ≤ ?x - 1` asks for the same term on both sides. With `_` in place of `?x`, it would also match $\ln x \le y - 1$.
- **Put the conclusion after `⊢`.** A pattern without `⊢` can match any part of the statement. The query `_ ∣ _ → _ ≤ _` found 58 declarations. The query `⊢ _ ∣ _ → _ ≤ _` asks for a hypothesis `_ ∣ _` and the conclusion `_ ≤ _`, and found 53.
- **Write the form of Mathlib.** Mathlib writes `a < b`, not `b > a`, and it states facts for the most general type. A pattern with `>` or with `ℝ` in place of a variable type can miss the lemma.
- **Give a constant.** A pattern with only general symbols has too many candidates. The query `?a * ?b = ?b * ?a` uses only multiplication and equality, and the service stopped it at its limit of time, with no answer.

A pattern that finds nothing tells you something too: the fact is not in Mathlib in this form. Section 6.5 starts from such a query.

## Searching inside Lean

Mathlib has the library `LeanSearchClient` [@gadgil2024leansearchclient], which sends a query to Loogle from the file and shows the answers in the infoview. Its command `#loogle` takes the same queries. Here are the first three of its answers, each with a button that puts the line `#check` in the file:

```text
#loogle Real.log, "sub_one"
```

```text
Loogle Search Results
  [apply] #check Real.log_le_sub_one_of_pos --  {x : ℝ} (hx : 0 < x) : Real.log x ≤ x - 1
  [apply] #check Real.log_lt_sub_one_of_pos --  {x : ℝ} (hx1 : 0 < x) (hx2 : x ≠ 1) : Real.log x < x - 1
  [apply] #check Real.self_sub_one_le_mul_log --  {x : ℝ} (h0 : 0 ≤ x) : x - 1 ≤ x * Real.log x
```

The command sends the query to the same web service and shows its first 6 answers; the web page showed 7. So `#loogle` also searches the version of Mathlib that the service runs, which is newer than the pin of this book. This is a general caution: a web service shows its own version of Mathlib. A name that it gives can be missing at your pin, or renamed. For example, the service lists `Real.log_one_add_le_self`, $\ln(1 + x) \le x$ for $x > -1$, but at the pin `#check` reports `Unknown constant`. Check each name in your own project before you use it.

The command `#find` of Mathlib searches by pattern inside Lean, among the declarations of your imports, so it always shows your version. Its cost grows with the imports. With two small imports, it answered at once:

```text
import Mathlib.Tactic.Find
import Mathlib.Data.Nat.Prime.Defs

#find Nat.Prime _ → 2 ≤ _
```

```text
Nat.Prime.two_le: ∀ {p : ℕ}, Nat.Prime p → 2 ≤ p
```

With `import Mathlib`, the same command ran on the server for 25 minutes without an answer, until a limit of time stopped it. So use `#find` in a small file with the imports that the fact needs, and Loogle for a search of all of Mathlib.

::: check chk:srch-pattern
1. Write a Loogle query for the lemmas that say that the square root of a square is the absolute value.
2. Can the pattern `Real.log _ ≤ _ - 1` match more declarations than `Real.log ?x ≤ ?x - 1`? Why?
3. Loogle gives a name, and `#check` in your project reports `Unknown constant`. Give two reasons.
:::
