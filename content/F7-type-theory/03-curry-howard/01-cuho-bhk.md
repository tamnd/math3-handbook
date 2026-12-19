---
title: Proofs as constructions
---

This section gives the reading of the connectives on which the whole chapter rests: a proof is a construction, and each connective says what a construction of a compound formula is made of. Under this reading the excluded middle has no proof, and the logic that remains is the intuitionistic logic of F2.

## The reading of Brouwer, Heyting and Kolmogorov

In classical logic a formula is true or false, and a proof shows which. Brouwer did not accept this for statements about infinite sets: to assert that a number with a property exists, he asked for a way to find it. Heyting and Kolmogorov wrote down what a proof is on this view, one connective at a time [@kolmogorov1932]. Kolmogorov read a formula as a problem and a proof as a solution of it.

::: definition def:cuho-bhk (BHK interpretation)
The **BHK interpretation** says what a proof of a formula is, by induction on the formula.

1. A proof of $A \wedge B$ is a pair of a proof of $A$ and a proof of $B$.
2. A proof of $A \vee B$ is a proof of $A$ or a proof of $B$, together with the information which of the two it is.
3. A proof of $A \to B$ is a method that turns each proof of $A$ into a proof of $B$.
4. There is no proof of $\bot$.

A proof of an atomic formula is left open; it depends on what the atom says. Since $\neg A$ is $A \to \bot$, a proof of $\neg A$ is a method that turns each proof of $A$ into a proof of $\bot$, and so shows that $A$ has no proof.
:::

The word "method" in clause 3 is not made precise. The clause does not say which methods count, and the definition is not a mathematical definition of the kind that F2 gives for truth. But it is a guide, and the rest of the chapter makes it precise in one way: a method is a typed λ-term, a proof of $A \wedge B$ is a pair $\langle M, N \rangle$, a proof of $A \vee B$ is a term $\operatorname{inl}_B M$ or $\operatorname{inr}_A N$ that carries the information which side holds, and a proof of $A \to B$ is a term $\lambda x{:}A.M$ that turns a proof $N$ of $A$ into the proof $M[x := N]$ of $B$. These terms are defined in @sec:cuho-correspondence.

## Some formulas under the reading

Take $A \to (B \to A)$. A proof is a method that takes a proof $a$ of $A$ and returns a proof of $B \to A$, that is, a method that takes a proof of $B$ and returns a proof of $A$. The method that ignores its input and returns $a$ will do. In the notation of Chapter 2 it is $\lambda a{:}A.\lambda b{:}B.a$, the combinator $K$ with types.

Take $A \to \neg \neg A$, that is, $A \to ((A \to \bot) \to \bot)$. Given a proof $a$ of $A$, we need a method that turns a proof $k$ of $A \to \bot$ into a proof of $\bot$; apply $k$ to $a$. So the method is $\lambda a{:}A.\lambda k{:}\neg A.k\,a$.

Now take $A \vee \neg A$. A proof is a proof of $A$ or a proof of $\neg A$, with the information which. For a general $A$ we know neither. If $A$ says that some number has a property that can be checked for each number, a proof of $A$ is a number with the property, and a proof of $\neg A$ is a method that refutes each candidate. A proof of $A \vee \neg A$ for all such $A$ would decide each such question, and no method is known that does this; F5 proves that for many such questions no algorithm can. So the BHK reading gives no proof of the excluded middle. It gives no proof of $\neg \neg A \to A$ either: a method that turns a refutation of $\neg A$ into a proof of $A$ would have to produce a witness from the knowledge that the lack of a witness leads to a contradiction.

The formula $\neg \neg (A \vee \neg A)$ is different. Given a proof $k$ of $\neg (A \vee \neg A)$, we need a proof of $\bot$. A method that turns a proof $a$ of $A$ into $k(\operatorname{inl} a)$, a proof of $\bot$, is a proof of $\neg A$. Then $\operatorname{inr}$ of this method is a proof of $A \vee \neg A$, and $k$ applied to it is a proof of $\bot$. So the double negation of the excluded middle has a proof, though the excluded middle has none. The term is $\lambda k{:}\neg(A \vee \neg A).k(\operatorname{inr}_A(\lambda a{:}A.k(\operatorname{inl}_{\neg A} a)))$.

## Intuitionistic logic

F2 defines intuitionistic logic by rules: a derivation is intuitionistic if it does not use the rule RAA, and $\Gamma \vdash_{\mathrm{i}} A$ says that an intuitionistic derivation of $A$ has its open assumptions in $\Gamma$ (@def:pnd-intuitionistic). The nine rules that remain are those of @fig:pnd-rule-chart without RAA: ${\wedge}\mathrm{I}$, the two forms of ${\wedge}\mathrm{E}$, ${\to}\mathrm{I}$, ${\to}\mathrm{E}$, the two forms of ${\vee}\mathrm{I}$, ${\vee}\mathrm{E}$ and ${\bot}\mathrm{E}$. Each of them agrees with the BHK reading: ${\wedge}\mathrm{I}$ forms a pair, ${\to}\mathrm{I}$ forms a method from a derivation that has a free assumption, ${\to}\mathrm{E}$ applies a method, and ${\bot}\mathrm{E}$ is allowed because there is no proof of $\bot$ to which it could apply. RAA does not agree with the reading, for the reason given above for $\neg \neg A \to A$.

F2 proved with three truth values that $\nvdash_{\mathrm{i}} p \vee \neg p$, $\nvdash_{\mathrm{i}} \neg\neg p \to p$ and $\nvdash_{\mathrm{i}} ((p \to q) \to p) \to p$ (@prop:psc-peirce-not-intuitionistic). Such a table shows that a formula has no derivation, but it does not explain why, and it does not work for every formula that has no derivation. This chapter gives two methods that work for every formula without a derivation: a search for proof terms in @sec:cuho-inhabitation, for the formulas without $\vee$, and Kripke models in @sec:cuho-kripke, for all formulas.

In this chapter the formulas are those of F2 built from the variables $p$, $q$, $r$, ... and $\bot$ with $\wedge$, $\vee$ and $\to$, and $\neg A$ is $A \to \bot$. We write formulas with the letters $A$, $B$, $C$, as Chapter 2 writes types, because they will be types. $\to$ groups to the right, $\wedge$ binds more tightly than $\vee$, and both bind more tightly than $\to$, so $p \wedge q \to q \wedge p$ is $(p \wedge q) \to (q \wedge p)$. The programs write formulas in the same way.
