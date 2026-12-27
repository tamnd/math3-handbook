---
title: Notes
---

## History

In 1920 Fritz Noether studied singular integral equations with continuous coefficients [@noether1920f]. He found that both numbers are finite, the number of free constants and the number of conditions, and he computed their difference. In German and Russian texts Fredholm operators are therefore also called Noether operators [@bottchersilbermann2006]. The survey [@arici2020] says that the theorem on $\operatorname{ind} T(a)$ is due to Noether, and that Gohberg and Krein found it again independently.

For a long time only integral equations had an index. John Calkin studied the quotient of $B(H)$ by the compact operators in 1941 [@calkin1941]. Frederick Atkinson brought the index into the theory of general operators. His paper reached the journal in 1948 and was printed in 1951 [@atkinson1951]. It has the inverse up to operators of finite rank, the index of a product, and the theorem that a small or a compact change does not change the index. It cites Noether, and it ends with the quotient of the bounded operators by the compact ones.

Israel Gohberg and Mark Krein wrote a long survey of the index of linear operators [@gohbergkrein1960] and a paper on systems of Wiener-Hopf equations [@gohbergkrein1960a]. Both were published in English in 1960. The paper of Krein on one equation was translated in 1962 [@krein1962]. It is the source of Chapter 9.

Lewis Coburn published his lemma in 1966 [@coburn1966]. It was a step in a study of the *Weyl spectrum* of Toeplitz operators [@camara2018]. This is the set of the points that no compact change removes from the spectrum. With the lemma we see that for a Toeplitz operator it is the whole spectrum. If $T(a) - \lambda + K$ is invertible for a compact $K$, then $T(a) - \lambda$ is a Fredholm operator with the index 0, and by the lemma it is invertible (or $a = \lambda$, and then the operator $K$ would be invertible, which is not possible). For continuous symbols this is @exr:gkrn-essential.

The theorem of Atiyah and Singer of 1963 [@atiyahsinger1963] is about elliptic operators on manifolds (@sec:gkrn-link-elliptic). The survey [@arici2020] calls the index theorem for the circle an ancestor of it.

## Where it goes

Chapter 12 solves integral equations with a computer. A numerical method for the equation $Au = g$ replaces $A$ by matrices, and for matrices with as many rows as columns the index is always 0. So a method for a singular equation needs the index first, and then the right number of extra unknowns or extra conditions.

The planned volume Index Theory proves the theorem for elliptic operators. The trace formula of @sec:gkrn-trace has its place there too, with traces from the heat equation. The volume N12 studies the essential spectrum of self-adjoint operators.

## Other books

[@bottchersilbermann2006] has the results of this chapter for many more classes of symbols, among them symbols with jumps on the spaces $H^p$ and $\ell^p$, and a chapter on the finite section method. [@douglas1998] is a textbook that goes from Banach algebras to Toeplitz operators. Its Chapter 5 is on Fredholm operators and the index, and its Chapter 7 is on Toeplitz operators. [@kress2014] treats singular integral equations in spaces of Hölder functions, and it stays close to applications.

In Mathlib [@mathlib2026] a bounded operator with an index is `ContinuousLinearMap.IsFredholm`. The theorem `ContinuousLinearMap.isFredholm_iff_exists_isQuasiInverse` is the equivalence of parts 1 and 2 in @thm:gkrn-atkinson. The index is `LinearMap.index`, and `ContinuousLinearMap.IsFredholm.index_comp` is the index of a product. Mathlib has compact operators as `IsCompactOperator`, but not part 3 of the theorem and not the invariance of the index under compact changes. It has no Hardy space on the circle and no Toeplitz operators.
