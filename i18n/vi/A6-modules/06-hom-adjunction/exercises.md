---
title: Bài tập
source: content/A6-modules/06-hom-adjunction/exercises.md
source_hash: "b96bf963"
translator: agent
reviewed_by: ""
---

::: exercise exr:hadj-z6-z4 {level=1}
1. Tìm $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Z}/6, \mathbb{Z}/4)$ và liệt kê các ánh xạ của nó.
2. Tìm cấp của $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Z}/12, \mathbb{Z}/18)$ và một ánh xạ sinh ra nó.
3. Cho một phần tử sinh của $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Z}/6, \mathbb{Q}/\mathbb{Z})$.
:::

::: exercise exr:hadj-q-q {level=1}
1. Chứng minh rằng mỗi ánh xạ cộng tính $f: \mathbb{Q} \to \mathbb{Q}$ là $x \mapsto qx$ với $q = f(1)$, nên $\operatorname{End}_{\mathbb{Z}}(\mathbb{Q}) \cong \mathbb{Q}$ như các vành.
2. Chứng minh rằng $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Z}/n, \mathbb{Q}) = 0$ với $n \geq 1$, nhưng $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Q}, \mathbb{Q}/\mathbb{Z}) \neq 0$.
:::

::: exercise exr:hadj-dual-z3 {level=1}
Cho $A = \mathbb{Z}^2 \oplus \mathbb{Z}/3$.

1. Cho một cơ sở của $A^*$, và tìm $\operatorname{Hom}_{\mathbb{Z}}(A, \mathbb{Q}/\mathbb{Z})$. Nhóm nào trong hai nhóm này nhìn thấy hạng tử trực tiếp $\mathbb{Z}/3$?
2. Tìm cấp của $\operatorname{Hom}_{\mathbb{Z}}(A, \mathbb{Z}/3)$ và của $\operatorname{Hom}_{\mathbb{Z}}(A, \mathbb{Z}/2)$.
:::

::: exercise exr:hadj-end-zn {level=2}
1. Chứng minh rằng $\operatorname{End}_{\mathbb{Z}}(\mathbb{Z}/n \oplus \mathbb{Z}/n) \cong M_2(\mathbb{Z}/n)$ như các vành.
2. Tìm số tự đẳng cấu của $\mathbb{Z}/2 \oplus \mathbb{Z}/2$ và của $\mathbb{Z}/4 \oplus \mathbb{Z}/4$.
:::

::: exercise exr:hadj-diag-112 {level=2}
Cho $A = \operatorname{diag}(1, 1, 2)$ trên một trường $k$.

1. Tìm các nhân tử bất biến của $A$, và số chiều của không gian các ma trận giao hoán với $A$, theo @eq:hadj-commutant.
2. Mô tả trực tiếp các ma trận này, và kiểm tra số chiều.
3. Những ma trận nào trong số đó là đa thức theo $A$?
:::

::: exercise exr:hadj-nilpotent {level=2}
Cho $A$ lũy linh với các khối Jordan có cỡ $p_1 \geq \dots \geq p_s$.

1. Chứng minh rằng các ma trận giao hoán với $A$ tạo thành một không gian có số chiều $\sum_{i, j} \min(p_i, p_j)$.
2. Gọi $q_l$ là số các $i$ với $p_i \geq l$. Chứng minh rằng số chiều này bằng $\sum_l q_l^2$.
3. Tìm số chiều cho các khối $(3, 2, 1)$ theo cả hai cách.
:::

::: exercise exr:hadj-compute {level=2 compute=true}
Dùng `EliminationDim` và `GcdDim` của `examples/A6/hom`, hoặc một chương trình của riêng bạn làm theo @alg:hadj-commutant-dimension.

1. Chứng minh rằng tâm hóa tử của một ma trận $6 \times 6$ có đa thức đặc trưng với $6$ nghiệm phân biệt có số chiều $6$. Kiểm tra điều này trên các ma trận nguyên ngẫu nhiên.
2. Cho $J = J_2(1) \oplus J_1(1) \oplus J_2(2) \oplus J_1(2)$, và cho $A = PJP^{-1}$ với một ma trận nguyên $P$ có định thức $1$ do bạn chọn. Tìm số chiều của tâm hóa tử của $A$ theo cả hai cách.
3. Với $A$ như trong phần 2 và $B = \operatorname{diag}(1, 1, 1, 2, 2, 2)$, tìm $\dim \{X : XA = BX\}$ theo cả hai cách.
:::

::: exercise exr:hadj-lean {level=2 lean=true}
Trong Mathlib, `TensorProduct.lift.equiv σ M N P` là đẳng cấu giữa các ánh xạ song tuyến tính `M →ₗ[R] N →ₗ[R] P` và các ánh xạ tuyến tính `M ⊗[R] N →ₗ[R] P`, với một đồng cấu vành `σ`. Giá trị của nó tại `m ⊗ₜ n` được cho bởi `TensorProduct.lift.equiv_apply`. Chứng minh rằng các ánh xạ tuyến tính đi ra từ $M \otimes_R N$ chính là các ánh xạ song tuyến tính, và rằng ánh xạ mà $f$ cho gửi $m \otimes n$ đến $f(m)(n)$.

```lean
open scoped TensorProduct

example (R M N P : Type*) [CommRing R] [AddCommGroup M] [AddCommGroup N] [AddCommGroup P]
    [Module R M] [Module R N] [Module R P] :
    (M →ₗ[R] N →ₗ[R] P) ≃ₗ[R] (M ⊗[R] N →ₗ[R] P) :=
  sorry

example (R M N P : Type*) [CommRing R] [AddCommGroup M] [AddCommGroup N] [AddCommGroup P]
    [Module R M] [Module R N] [Module R P] (f : M →ₗ[R] N →ₗ[R] P) (m : M) (n : N) :
    TensorProduct.lift.equiv (RingHom.id R) M N P f (m ⊗ₜ n) = f m n :=
  sorry
```
:::

::: exercise exr:hadj-finite-rank {level=3}
Cho $V$ và $W$ là các không gian vectơ trên một trường $k$, có số chiều bất kỳ.

1. Chứng minh rằng $\theta: V^* \otimes W \to \operatorname{Hom}(V, W)$ của @thm:hadj-dual-tensor là đơn ánh, và rằng ảnh của nó là tập các ánh xạ có hạng hữu hạn.
2. Chứng minh rằng $\theta$ là toàn ánh khi và chỉ khi $V$ hoặc $W$ có số chiều hữu hạn.
:::

::: exercise exr:hadj-right-adjunction {level=3}
Cho $M$ là một $R$-môđun phải, $N$ là một $(R, S)$-song môđun và $P$ là một $S$-môđun phải (@def:lmod-right-module).

1. Chứng minh rằng $\operatorname{Hom}_S(N, P)$ là một $R$-môđun phải với $(gr)(n) = g(rn)$.
2. Chứng minh rằng $f \mapsto \bigl(m \mapsto (n \mapsto f(m \otimes n))\bigr)$ là một đẳng cấu $\operatorname{Hom}_S(M \otimes_R N, P) \cong \operatorname{Hom}_R(M, \operatorname{Hom}_S(N, P))$.
3. Suy ra rằng $- \otimes_R N$ biến các dãy khớp $M' \to M \to M'' \to 0$ các $R$-môđun phải thành các dãy khớp, và bảo toàn tổng trực tiếp.
:::

::: exercise exr:hadj-pontryagin {level=3}
Với một nhóm abel hữu hạn $A$, đặt $\widehat{A} = \operatorname{Hom}_{\mathbb{Z}}(A, \mathbb{Q}/\mathbb{Z})$.

1. Chứng minh rằng $\widehat{A} \cong A$.
2. Chứng minh rằng với mỗi $a \neq 0$ trong $A$ có $\chi \in \widehat{A}$ với $\chi(a) \neq 0$.
3. Chứng minh rằng $\mathrm{ev}: A \to \widehat{\widehat{A}}$, $\mathrm{ev}(a)(\chi) = \chi(a)$, là một đẳng cấu. Với một đồng cấu $f: A \to B$, cho $\widehat{f}: \widehat{B} \to \widehat{A}$ là $\chi \mapsto \chi f$. Chứng minh rằng $\mathrm{ev}_B(f(a)) = \mathrm{ev}_A(a)\, \widehat{f}$, như trong phần 1 của @prop:hadj-double-dual.
:::

::: exercise exr:hadj-frobenius1910 {level=4 source=frobenius1910}
Frobenius đã đếm các ma trận giao hoán với một ma trận cho trước [@frobenius1910]. Cho $A$ là một ma trận $n \times n$ trên một trường $k$, với các nhân tử bất biến $d_1 \mid \dots \mid d_s$.

1. Chứng minh rằng tâm hóa tử của $A$ có số chiều $n$ khi và chỉ khi $s = 1$.
2. Cho $k$ đóng đại số, và với mỗi trị riêng $\lambda$ cho $A$ có các khối Jordan cỡ $p_1(\lambda), p_2(\lambda), \dots$. Chứng minh rằng tâm hóa tử có số chiều $\sum_{\lambda} \sum_{i, j} \min\bigl(p_i(\lambda), p_j(\lambda)\bigr)$.
3. Cho $Y$ giao hoán với mọi ma trận giao hoán với $A$. Chứng minh rằng $Y$ là một đa thức theo $A$.
:::

::: exercise exr:hadj-kan1958 {level=4 source=kan1958}
Kan đã chứng minh rằng một liên hợp trái là duy nhất sai khác một đẳng cấu [@kan1958]. Bài tập này chứng minh điều đó cho phép liên hợp của @thm:hadj-adjunction.

1. Cho $X$ và $Y$ là các $S$-môđun trái, và cho $\beta_P: \operatorname{Hom}_S(X, P) \to \operatorname{Hom}_S(Y, P)$ là các song ánh, mỗi song ánh ứng với một $S$-môđun trái $P$, với $\beta_{P'}(vf) = v\,\beta_P(f)$ với mỗi $v: P \to P'$. Chứng minh rằng $\beta_P = u^*$ với $u = \beta_X(1_X)$, và rằng $u: Y \to X$ là một đẳng cấu.
2. Cho $M$ là một $(S, R)$-song môđun và $N$ là một $R$-môđun trái. Cho $T$ là một $S$-môđun trái với các song ánh $\alpha_P: \operatorname{Hom}_S(T, P) \to \operatorname{Hom}_R(N, \operatorname{Hom}_S(M, P))$ sao cho $\alpha_{P'}(vf) = v_*\, \alpha_P(f)$. Chứng minh rằng $T \cong M \otimes_R N$.
:::
