---
title: What has a machine checked?
---

In the project of Han and van Doorn [@han2020] a computer accepted the last line of a long file. In plain words the line says: "There is no proof of CH from the axioms of ZFC, and no proof of the negation of CH." How can a computer check a sentence about all proofs, when there are infinitely many of them?

It does not look at all proofs. It checks *one* proof of the sentence, and this proof is a finite text in the language of the program.

## Terms and types

A proof assistant like Lean knows only two things: *types* and *terms*. The number $2$ is a term of the type $\mathbb{N}$. A statement is a type too, and a proof of the statement is a term of this type. To check a proof, the program computes the type of a term and compares it with the statement. The part of the program that does this is small, and it is called the *kernel*. Everything else, for example a search for a proof, only produces terms, and the kernel looks at each of them.

So the program does not know what a set is, or a model, or a forcing poset. For Cohen's theorem somebody must tell it.

## Three things to write down

"CH is independent of ZFC" is a sentence about finite texts. Before the first lemma, three things must be there.

1. *The axioms.* ZFC is a set of sentences, and it is infinite: there is one axiom of separation for each formula. So formulas must be objects of the program. We need a type of formulas, and in it a set with the name ZFC and a sentence with the name CH.
2. *The notion of proof.* We need a relation "$\varphi$ can be derived from $T$", with the exact rules of a calculus.
3. *The place where the models live.* To show that there is no derivation we need something in which the axioms hold and CH does not. The program has no class $\mathbf{V}$. Its own types must do the work.

The first two things belong to Section 12.3, and the third one to Sections 12.2 and 12.4. After that the theorem can be stated, and the proof can begin.

A reader who wants to trust the result must read the first two things. If the file has a wrong axiom of replacement, then the checker proves a theorem about another theory. But the reader need not read the proof. For the project in Lean 3 this is a small part of more than 21,000 lines.

## Which theory proves the theorem?

Look again at the last line of the file. It has no hypothesis "if ZFC is consistent". An inconsistent theory proves everything, so the line implies that ZFC is consistent. By Gödel's second theorem (@thm:inc-second), ZFC does not prove that, if ZFC is consistent. So the program uses principles that ZFC does not have.

For Lean the strength is known. Carneiro [@carneiro2019] gave a model of the type theory of Lean in set theory. The theory that he needs is ZFC with infinitely many more axioms: for each natural number $n$ the axiom "there are at least $n$ inaccessible cardinals" (@def:cum-inaccessible). In the other direction, Lean with its axiom of choice can build models of each finite part of this theory. So "Lean has proved it" is a claim relative to these cardinals.

@thm:cnch-independence says less: *if* ZF is consistent, then ZFC proves neither CH nor $\neg$CH. A weak theory of finite objects can prove this, since the proof turns one derivation into another. The line in Lean and the theorem of Section 6.4 are two different theorems about the same fact. For most readers the difference is small, since almost everybody who does set theory believes that ZFC is consistent. But it is there, and a machine makes us say it.

::: pitfall
"Checked by a computer" does not say "true without assumptions". The kernel checks that the last line follows from the rules of the type theory. The assumption that these rules are consistent stays, and so does the question whether the last line says what we mean.
:::

::: check chk:fpax-opening
1. A file defines a type of formulas, a set `ZFC` and a sentence `CH_f`, and proves that there is no derivation of `CH_f` from `ZFC`. By mistake `ZFC` is the empty set. Does the kernel complain? What has the file proved?
2. Why is it not enough to list the axioms of ZFC one after another in the file?
3. Suppose that Lean proves "ZFC is consistent". Does this contradict Gödel's second theorem?
:::
