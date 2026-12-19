---
title: Ghi chú
source: content/A6-modules/08-tensor-algebras/notes.md
source_hash: "1024fc1f"
translator: agent
reviewed_by: ""
---

## Lịch sử

Lý thuyết mở rộng năm 1844 của Grassmann xây dựng các tích của vectơ phản giao hoán với nhau, và cùng với chúng là đại số ngoài của một không gian [@grassmann1844]. Hamilton tìm ra các quaternion năm 1843 và công bố chúng năm 1844, với $i^2 = j^2 = k^2 = ijk = -1$ [@hamilton1844]. Năm 1878, Clifford kết hợp hai ý tưởng này [@clifford1878]. Các đại số $\operatorname{Cl}(\mathbb{R}^n, -x_1^2 - \dots - x_n^2)$ của ông được dựng từ $\mathbb{R}$, $\mathbb{C}$ và $\mathbb{H}$, như trong @exr:talg-clifford1878.

Năm 1936, Fitting đưa vào các iđêan các định thức con, cho các vành mà trên đó dạng Smith không còn dùng được [@fitting1936]. Bourbaki đưa các đại số tensor, đối xứng và ngoài của một môđun trên một vành giao hoán về dạng như trong chương này, với các tính chất phổ dụng thay cho cơ sở [@bourbaki1989].

## Đi tiếp từ đây

A9 dựng đại số bao phổ dụng của một đại số Lie $\mathfrak{g}$ như một thương của $T(\mathfrak{g})$, giống như @def:talg-symmetric-algebra nhưng với móc Lie thay cho $0$. A10 dùng các lũy thừa ngoài trong phức Koszul, mà Chương 3 đã gặp cho $k[x, y]$. A18 nghiên cứu các đại số tự do của @def:talg-free-algebra và các thương của chúng, tức là các đại số cho bởi phần tử sinh và quan hệ. Các iđêan Fitting trở lại trong A7, nơi $\operatorname{Fitt}_j$ kiểm tra xem một môđun có được sinh bởi $j$ phần tử trong một lân cận của một iđêan nguyên tố hay không.

Trong Mathlib [@mathlib2026], `TensorAlgebra` là @def:talg-tensor-algebra, và `TensorAlgebra.lift` là @thm:talg-universal. `FreeAlgebra` là @def:talg-free-algebra, cùng với `TensorAlgebra.equivFreeAlgebra`. `SymmetricAlgebra` là @def:talg-symmetric-algebra, và `SymmetricAlgebra.equivMvPolynomial` là phần 2 của @thm:talg-polynomials. `ExteriorAlgebra` là @def:talg-exterior-algebra, cùng với `ExteriorAlgebra.ι_sq_zero` cho $x \wedge x = 0$ và `ExteriorAlgebra.ι_add_mul_swap` cho @eq:talg-anticommute, và `Module.Basis.exteriorPower` là cơ sở của @thm:talg-exterior-basis. `Matrix.mul_adjugate` và `Matrix.adjugate_mul` là @prop:talg-adjugate, `Matrix.isUnit_iff_isUnit_det` là @prop:talg-det-unit, và `Matrix.aeval_self_charpoly` là @thm:talg-cayley-hamilton. `OrzechProperty.injective_of_surjective_endomorphism` cho @prop:talg-surjective-injective với các vành giao hoán. `CliffordAlgebra` là @def:talg-clifford-algebra, cùng với `CliffordAlgebra.ι_sq_scalar` cho $v^2 = q(v)$. `CliffordAlgebraComplex.equiv` là $\operatorname{Cl}(\mathbb{R}, -x^2) \cong \mathbb{C}$, và `CliffordAlgebraQuaternion.equiv`, với $c_1 = c_2 = -1$, là @prop:talg-clifford-quaternions. Chúng tôi không tìm thấy iđêan Fitting trong phiên bản Mathlib này, nên @def:talg-fitting-ideal là mới ở đó.

## Sách khác

[@bourbaki1989, Chapter III] trình bày ba đại số này và định thức trên một vành. [@eisenbud1995, Chapter 20] trình bày các iđêan Fitting. [@lang2002, Chapters XVI and XIX] và [@dummitfoote2004, Section 11.5] trình bày ba đại số này với nhiều ví dụ.
