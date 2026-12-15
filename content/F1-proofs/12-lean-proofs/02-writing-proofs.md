---
title: How to write a proof
---

A proof is written for a reader. In this book the reader is a classmate who knows the earlier chapters, who is willing to work, and who does not see into your head. The proof must let this reader check each step without asking you. This section gives the rules that make this possible: the order of a proof, the words that carry its logic, the use of notation, and the level of detail.

## Draft first, then write

Few proofs are found in their final order. You try examples, you draw pictures, you work backwards from the goal, and you write down equations in any order. This is the draft, and it belongs on scrap paper. Once you see why the claim is true, you write the proof again, forwards, for the reader. @fig:draft-and-final shows a draft and the final text of the proof that a composite of surjections is surjective (@prop:comp-surjective).

::: figure fig:draft-and-final {fig=f1-draft-and-final width=1.0}
A draft and the final proof that $g \circ f$ is surjective when $f \colon A \to B$ and $g \colon B \to C$ are. The draft on the left works backwards from $z$, with arrows and no sentences. The final text on the right starts with "Let", names each object when it first appears, gives a reason for each step, and ends with the claim.
:::

The draft works backwards: to reach $z$ we need some $y$ with $g(y) = z$, and to reach $y$ we need some $x$ with $f(x) = y$. The final proof runs forwards:

*Proof.* Let $z \in C$. Since $g$ is surjective, there is $y \in B$ with $g(y) = z$. Since $f$ is surjective, there is $x \in A$ with $f(x) = y$. Then $(g \circ f)(x) = g(f(x)) = g(y) = z$. So each element of $C$ is a value of $g \circ f$, and $g \circ f$ is surjective.

Each sentence of the final text does one thing, and its first words say which thing.

## The order of a proof

A proof follows the shape of its statement, as Chapter 3 explained.

1. Introduce the objects. For a statement "for all $x \in A$, ...", start with "Let $x \in A$." For an implication, start with "Assume that ...". The reader then knows what is fixed and what is assumed.
2. Announce the plan when it is not a direct proof: "We use induction on $n$", "Suppose, for a contradiction, that ...", "We prove the contrapositive".
3. Give the steps, each with its reason.
4. End with the statement that was to be proved, in the words of the claim. For an existence claim, the end shows the object and checks its properties.

A proof with several parts, such as an "if and only if" or a proof by cases, says where each part starts: "First, assume that ...", "Conversely, ...", "Case 1: $n$ is even."

## The words of a proof

A small set of words carries the logic of a proof. Use each one for its job.

| Words | Job | Example |
| --- | --- | --- |
| let, take, fix | introduce an arbitrary object | Let $x \in A$. |
| assume, suppose | introduce a hypothesis | Suppose that $n$ is odd. |
| then, so, hence, therefore | state a consequence of what came before | Hence $p \mid 1$. |
| since, because, by | give the reason for a step | By @thm:strong-induction, ... |
| there is, choose | use an existence statement | Choose $k$ with $n = 2k + 1$. |
| it suffices to show | replace the goal by a stronger one | It suffices to show that $f$ is injective. |
| this contradicts | close a proof by contradiction | This contradicts the choice of $b$. |

Avoid the words that tell the reader that a step is easy. If a step is easy, the reader sees it without such a word. If it is hard, the word does not help, and a reader who finds the step hard feels lost. Avoid "we have" as the start of each sentence: it hides whether the fact is assumed, proved, or about to be proved.

Write in sentences. A chain of symbols such as "$x \in A \Rightarrow f(x) \in B \Rightarrow \ldots$" is hard to read, since the arrow can mean "implies", "so", or "and then". Formulas are parts of sentences, and a sentence ends with a full stop even when it ends with a formula.

## Notation

- Name each object when it first appears, and say what kind of object it is: "let $k$ be an integer", and not only "let $k$".
- Do not use one letter for two objects. If two odd numbers appear, they need two letters, $m = 2k + 1$ and $n = 2l + 1$.
- Keep the notation of the statement. If the statement says $f \colon A \to B$, do not switch to $\varphi$ in the proof.
- Introduce a new symbol only if you use it more than once.

## The right level of detail

Each step should be checkable by your classmate in a few seconds. A step that uses only a definition and one line of algebra needs no more words. A step that uses an earlier result names it. A step that needs its own argument becomes a lemma, or a claim inside the proof with its own short proof.

Too little detail hides the work, as "$m$ has a prime divisor" did in @ex:lp-euclid. Too much detail hides the idea. A proof that checks $2 + 3 = 5$ from the Peano axioms in the middle of a proof about primes is correct, but the reader loses the plan. Write at the level of the chapter you are in. In this chapter, the rules of arithmetic of Chapter 11 are known, and you may use them without a word.

::: check chk:lp-write
1. Rewrite as sentences: "$n$ odd $\Rightarrow$ $n = 2k + 1$ $\Rightarrow$ $n^2 = 4k^2 + 4k + 1$ $\Rightarrow$ odd."
2. Which words of the table above announce a proof by contradiction?
3. In the final proof of @fig:draft-and-final, which sentence uses that $f$ is surjective?
:::
