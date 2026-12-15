---
title: What a proof is
---

In a court, a witness may say "I saw it", and the judge must decide whether to believe the witness. In mathematics nobody has to believe anybody. A proof gives each step together with its reason, and each reader can check each step. When all the steps pass the check, the statement is true, and it stays true. This section says what a step may use.

## Axioms, definitions and theorems

A chain of reasons must start somewhere. If each reason needs an earlier reason, the chain never starts. So mathematics fixes a few first statements that it does not prove. An **axiom** is a statement that we accept without proof, as a starting point.

In this book the axioms are the rules of algebra that you know from school, for the integers and for the real numbers. Here are some of them. For all numbers $a$, $b$ and $c$:

1. $a + b = b + a$ and $ab = ba$ (the commutative laws);
2. $(a + b) + c = a + (b + c)$ and $(ab)c = a(bc)$ (the associative laws);
3. $a(b + c) = ab + ac$ (the distributive law);
4. $a + 0 = a$, $a \cdot 1 = a$ and $a + (-a) = 0$.

N1 starts the real numbers again from a short list of axioms. Here we use the school rules as they are.

A definition gives a name to an idea, and it says exactly when the name applies. For example, @sec:direct-proof defines an even integer. After the definition, "$n$ is even" means exactly what the definition says, and nothing more. In a proof you may replace a word by its definition at any time, and the definition back by the word.

A **theorem** is a statement that has a proof. Once a theorem is proved, later proofs may use it as a reason. Smaller theorems are often called propositions, and a lemma is a theorem that serves as a step towards a larger one. A corollary is a theorem that follows quickly from the theorem before it. The four words say how important a result is, not how true it is.

::: definition def:proof (Proof)
A **proof** of a statement is a finite list of statements that ends with the statement. Each statement of the list is an axiom, a definition, a theorem proved before, a hypothesis of the statement, or it follows from statements earlier in the list by a rule of logic.
:::

::: lean def:proof
:::

The rules of logic are the ones of Chapters 1 and 2: modus ponens, the laws of equivalence and the rules for the quantifiers. A proof in a book does not list each rule by name. It writes the steps in sentences, and it leaves out the steps that a reader can fill in without effort. Each step must still be one that you could fill in.

::: example ex:pf-chain (A chain of reasons)
We prove that $(a + b)^2 = a^2 + 2ab + b^2$ for all real numbers $a$ and $b$. Each step has its reason on the right:

1. $(a + b)^2 = (a + b)(a + b)$, the definition of a square;
2. $= (a + b)a + (a + b)b$, the distributive law;
3. $= a^2 + ba + ab + b^2$, the distributive law and the commutative law, twice;
4. $= a^2 + ab + ab + b^2$, the commutative law $ba = ab$;
5. $= a^2 + 2ab + b^2$, since $ab + ab = 1 \cdot ab + 1 \cdot ab = (1 + 1)ab$ by the distributive law.

Each line uses only the line before it and one rule. You learned this formula at school. Now you know why it holds for all numbers, and not only for those that you have tried.
:::

## The shape of a proof

Most theorems have the form "if $P$, then $Q$", often with a "for all" in front. The statement $P$ is the hypothesis and $Q$ is the conclusion. There are a few standard shapes of proof for such a statement. @fig:pf-proof-shapes draws four of them, and the next sections treat them one by one.

::: figure fig:pf-proof-shapes {fig=f1-proof-shapes width=0.95}
Four shapes of a proof of "if $P$, then $Q$". (a) Direct: start from $P$ and reach $Q$. (b) Contrapositive: start from $\neg Q$ and reach $\neg P$. (c) Contradiction: start from $P$ and $\neg Q$ together and reach a false statement. (d) Cases: split $P$ into cases, and reach $Q$ in each case.
:::

A proof of a statement with "for all" starts with an arbitrary object, as in @sec:for-all-there-exists. "Let $n$ be an integer" means: $n$ is one integer, and the proof uses nothing about it except that it is an integer. So the proof works for each integer in the same way. A proof of a statement with "there exists" gives a witness and checks it.

::: pitfall pit:pf-examples-not-proof (Examples are not a proof)
Checks of examples do not prove a statement about infinitely many objects. They can give you a guess, and they can show you why the statement might hold. But the proof must treat an arbitrary object. Even a billion checks leave infinitely many cases unchecked.
:::

::: remark rem:pf-how-to-read (How to read a proof)
Read a proof with a pencil. After each sentence, ask: what is the reason for this step? Is it a definition, an axiom, an earlier theorem, or a hypothesis? If you cannot name the reason, write the missing steps in the margin until you can. A proof that you have checked in this way is yours.
:::

::: check chk:pf-what
1. In @ex:pf-chain, which line uses the hypothesis "$a$ and $b$ are real numbers"? What would change for integers?
2. Is "the sum of two odd numbers is even, since $1 + 3 = 4$, $3 + 5 = 8$ and $5 + 7 = 12$" a proof? Why or why not?
3. Name the hypothesis and the conclusion of "if a triangle has a right angle, then its two other angles add up to $90°$".
:::
