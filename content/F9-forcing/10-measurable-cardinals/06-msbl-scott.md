---
title: Scott's theorem
---

Gödel's class $\mathbf{L}$ satisfies ZFC and GCH, and it is the smallest inner model. In Section 3.5 we asked if we should take $\mathbf{V} = \mathbf{L}$ as an axiom. In 1961 Dana Scott found a strong argument against it [@scott1961]. All the work is done already, so the proof is short.

::: theorem thm:msbl-scott (Scott)
If there is a measurable cardinal, then $\mathbf{V} \ne \mathbf{L}$.
:::

::: proof
Suppose that there is a measurable cardinal and that $\mathbf{V} = \mathbf{L}$. Let $\kappa$ be the *least* measurable cardinal. Take a nonprincipal $\kappa$-complete ultrafilter on $\kappa$, and let $j : \mathbf{V} \to M$ be the embedding of @thm:msbl-embedding.

The class $M$ is an inner model. By @thm:cstr-minimal we have $\mathbf{L} \subseteq M$. So $\mathbf{V} = \mathbf{L} \subseteq M \subseteq \mathbf{V}$, and $M = \mathbf{V}$.

The sentence "$\kappa$ is the least measurable cardinal" is true in $\mathbf{V}$. By elementarity "$j(\kappa)$ is the least measurable cardinal" is true in $M$. But $M = \mathbf{V}$. So $j(\kappa)$ is the least measurable cardinal, and $j(\kappa) = \kappa$. This contradicts $j(\kappa) > \kappa$.
:::

@fig:msbl-scott shows the two ways to look at $M$, and why they do not fit together. A different end of the proof is also possible: $M = \mathbf{V}$ contradicts $U \notin M$ in @prop:msbl-closure. This version does not need the least cardinal, but it needs the longer proof of that proposition.

::: figure fig:msbl-scott {fig=f9-msbl-scott width=0.8}
The contradiction. Under $\mathbf{V} = \mathbf{L}$ there is no room for an inner model other than $\mathbf{V}$, so $M = \mathbf{V}$. Then $\kappa$ and $j(\kappa)$ are both the least measurable cardinal, and $\kappa < j(\kappa)$.
:::

The proof uses finitely many instances of elementarity: that $M$ satisfies the finitely many axioms of ZF that the proof of $\mathbf{L} \subseteq M$ needs, and the one statement about measurable cardinals.

## What the theorem says about L

The theorem is about $\mathbf{V}$, but it has a consequence for $\mathbf{L}$ without any hypothesis.

::: corollary cor:msbl-l (No measurable cardinals in L)
ZF proves that "there is no measurable cardinal" is true in $\mathbf{L}$. So if ZFC is consistent, then ZFC with the axiom "there is no measurable cardinal" is consistent.
:::

::: proof
The axioms of ZFC and the sentence $\mathbf{V} = \mathbf{L}$ are true in $\mathbf{L}$. So everything that ZFC proves from $\mathbf{V} = \mathbf{L}$ is true in $\mathbf{L}$, and @thm:msbl-scott is such a result. The second claim follows from @thm:absm-relative-consistency.
:::

Suppose now that $\kappa$ is measurable in $\mathbf{V}$, with the normal ultrafilter $U$. Then $\kappa$ is an ordinal of $\mathbf{L}$, and by @prop:gchl-inaccessible it is inaccessible in $\mathbf{L}$. Being inaccessible goes down to $\mathbf{L}$, and being measurable does not. What is lost? The set $U \cap \mathbf{L}$ has the properties of a nonprincipal ultrafilter for the subsets of $\kappa$ in $\mathbf{L}$. But it is not an element of $\mathbf{L}$. If we want an inner model with a measurable cardinal, then we have to put $U$ into it: $\kappa$ is measurable in $\mathbf{L}[U]$ (@exr:msbl-l-of-u).

::: example ex:msbl-l-of-real (Small sets do not help)
Let $\kappa$ be measurable, and let $a$ be a real, or any other set in $V_\kappa$. Then $\mathbf{V} \ne \mathbf{L}[a]$. To see this, let $j : \mathbf{V} \to M$ be the embedding for an ultrafilter on $\kappa$. By part 3 of @lem:msbl-critical we have $a = j(a) \in M$. By @thm:cstr-l-of-a each inner model that contains $a$ contains $\mathbf{L}[a]$. So if $\mathbf{V} = \mathbf{L}[a]$, then $M = \mathbf{V}$, against part 3 of @prop:msbl-closure.
:::

So a measurable cardinal is far away from $\mathbf{L}$. We cannot reach $\mathbf{V}$ from $\mathbf{L}$ by adding one real, or one set in $V_\kappa$. The next section shows that the distance can be seen much lower, in the set of the real numbers.

Scott's theorem does not say that $\mathbf{V} = \mathbf{L}$ is false. It says that two statements exclude each other, and that we can accept only one of them. If you accept measurable cardinals, then you reject $\mathbf{V} = \mathbf{L}$. If you accept $\mathbf{V} = \mathbf{L}$, then Ulam's question has the answer no.

::: check chk:msbl-scott
1. The proof takes the least measurable cardinal. Suppose that you take any measurable $\kappa$. At which place does the proof fail?
2. Let $N$ be an inner model. Is it possible that there is a measurable cardinal in $\mathbf{V}$ and none in $N$? And the other way round?
3. Assume $\mathbf{V} = \mathbf{L}$. Which of the ultrapowers $\operatorname{Ult}(\mathbf{V}, U)$ are well founded?
:::
