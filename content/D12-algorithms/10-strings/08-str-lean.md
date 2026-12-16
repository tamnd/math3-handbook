---
title: Words in Lean
---

## Prefixes, suffixes and borders {#sec:str-lean-link link=F4}

This section links the chapter to F4, and the rest of the book does not depend on it. Mathlib treats words as lists. It writes `u <+: w` for `List.IsPrefix u w`, `u <:+ w` for `List.IsSuffix u w`, and `u <:+: w` for `List.IsInfix u w`, the relation of a factor. The lemmas `List.prefix_append`, `List.suffix_append` and `List.infix_append` give the three relations for the parts of a concatenation. The Boolean test `List.isPrefixOf` is what a program runs, and `List.isPrefixOf_iff_prefix` says that it decides the relation. The listing defines borders as in @def:str-border and checks two cases by `decide`.

```lean
-- prefixes, suffixes and factors of a word
example : [1, 2] <+: [1, 2, 3] := List.prefix_append [1, 2] [3]
example : [2, 3] <:+ [1, 2, 3] := List.suffix_append [1] [2, 3]
example : [2] <:+: [1, 2, 3] := List.infix_append [1] [2] [3]

-- the test isPrefixOf decides the relation of being a prefix
example (u w : List Char) : u.isPrefixOf w = true ↔ u <+: w := List.isPrefixOf_iff_prefix

-- a border of w is a proper prefix that is also a suffix
def IsBorder (u w : List Char) : Prop := u <+: w ∧ u <:+ w ∧ u.length < w.length

instance (u w : List Char) : Decidable (IsBorder u w) := by
  unfold IsBorder; infer_instance

example : IsBorder ['a', 'b', 'a'] ['a', 'b', 'a', 'c', 'a', 'b', 'a'] := by decide
example : ¬ IsBorder ['a', 'b'] ['a', 'b', 'a', 'c', 'a', 'b', 'a'] := by decide

-- two prefixes of the same word: the shorter one is a prefix of the longer one
example (u v w : List Char) (hu : u <+: w) (hv : v <+: w) (h : u.length ≤ v.length) :
    u <+: v :=
  List.prefix_of_prefix_length_le hu hv h
```

The last example is the fact behind @prop:str-border-chain: two prefixes of one word are comparable, and the shorter is a prefix of the longer. The lemma `List.prefix_of_prefix_length_le` states it for lists of any type.

## Periods and the theorem of Fine and Wilf

Mathlib defines `List.HasPeriod w p` as `w <+: take p w ++ w`. The word $w$ is a prefix of $w$ shifted right by $p$ places, with the first $p$ letters put in front. This is the overlap of $w$ with itself, as in @prop:str-period-border. The lemma `List.hasPeriod_iff_getElem?` gives the form of @def:str-period. Unlike the chapter, Mathlib allows $p = 0$, which is a period of every list. The theorem `List.HasPeriod.gcd` is @thm:str-fine-wilf, with the bound written as `p + q - p.gcd q ≤ w.length`. Its proof in Mathlib follows the Euclidean algorithm too.

```lean
-- periods: w has period p when w is a prefix of (take p w) ++ w
example : List.HasPeriod ['a', 'b', 'a', 'a', 'b', 'a'] 3 := by
  unfold List.HasPeriod; decide
example : List.HasPeriod ['a', 'b', 'a', 'a', 'b', 'a'] 5 := by
  unfold List.HasPeriod; decide
example : ¬ List.HasPeriod ['a', 'b', 'a', 'a', 'b', 'a'] 1 := by
  unfold List.HasPeriod; decide

-- the theorem of Fine and Wilf, as stated in Mathlib
example {α : Type} (w : List α) (p q : ℕ) (hp : w.HasPeriod p) (hq : w.HasPeriod q)
    (len : p + q - p.gcd q ≤ w.length) : w.HasPeriod (p.gcd q) :=
  List.HasPeriod.gcd hp hq len

-- periods 5 and 3 on 7 letters force period 1
example {α : Type} (w : List α) (h5 : w.HasPeriod 5) (h3 : w.HasPeriod 3)
    (len : 7 ≤ w.length) : w.HasPeriod 1 := by
  have := List.HasPeriod.gcd h5 h3 (by norm_num; omega)
  simpa using this
```

The three checks by `decide` are the word abaaba of @fig:str-fine-wilf. The last example applies the theorem to the periods 5 and 3. The side condition $5 + 3 - \gcd(5, 3) \le n$ reduces to $7 \le n$ by `norm_num`, and `simpa` rewrites `Nat.gcd 5 3` to 1.

## The prefix function and the suffix array by definition

The algorithms of the chapter are not in Mathlib, but their specifications are short. The function `prefixFn` computes $\pi(q)$ by @def:str-prefix-function: it tries every length $k < q$ and keeps the largest $k$ for which the first $k$ letters equal the last $k$. The function `suffixArray` sorts the positions by their suffixes in the lexicographic order of lists, which is `List.Lex` for the order of the letters. Both take time far above the bounds of the chapter, and they serve as checks.

```lean
-- the prefix function by its definition: the longest proper border of the first q letters
def prefixFn (p : List Char) (q : ℕ) : ℕ :=
  let w := p.take q
  ((List.range q).filter (fun k => w.take k == w.drop (q - k))).foldl max 0

#eval (List.range' 1 7).map (prefixFn "ababaca".toList)
-- [0, 0, 1, 2, 3, 0, 1]

-- the suffix array of banana: the start positions of the suffixes in sorted order
def suffixArray (s : List Char) : List ℕ :=
  (List.range s.length).mergeSort (fun i j => decide (s.drop i ≤ s.drop j))

#eval suffixArray "banana".toList
-- [5, 3, 1, 0, 4, 2]
```

The outputs agree with @fig:str-automaton and @fig:str-suffix-array. The bounds of @thm:str-kmp and @thm:str-kasai, and the correctness of the fast algorithms, are not in Mathlib. A proof of @thm:str-kmp in Lean would state the invariant $q = \sigma(t[0:i])$ of the proof and carry it through the loop.
