---
title: "Bài tập"
source: content/F14-monoidal-categories/11-tannakian-categories/exercises.md
source_hash: "512462d9"
translator: agent
reviewed_by: ""
---

::: exercise exr:tnag-product {level=1}
Viết $\Delta$, $\varepsilon$ và $S$ trên $\mathcal{O}(\mathbb{G}_a \times \mathbb{G}_m) = K[x, y, y^{-1}]$. Sau đó làm như vậy với luật nhóm $(r, t)(r', t') = (r + t r', t t')$ trên cùng các điểm ấy.
:::

::: exercise exr:tnag-gm-gm {level=1}
Chỉ ra rằng mỗi đồng cấu $\mathbb{G}_m \to \mathbb{G}_m$ trên một trường là $t \mapsto t^n$ với đúng một số nguyên $n$. Những đồng cấu nào là phép nhúng đóng?
:::

::: exercise exr:tnag-mu-real {level=1}
Tìm các điểm của $\mu_n$ trên $\mathbb{R}$, và trên $\mathbb{R}[e]$ với $e^2 = 0$.
:::

::: exercise exr:tnag-ga-gm {level=1}
Chỉ ra rằng $1$ là phần tử kiểu nhóm duy nhất của $K[x] = \mathcal{O}(\mathbb{G}_a)$ với một trường $K$. Có những đồng cấu $\mathbb{G}_a \to \mathbb{G}_m$ nào?
:::

::: exercise exr:tnag-mu-reps {level=2}
Cho $K$ là một trường bất kỳ và $\rho$ là một đối tác động của $\mathcal{O}(\mu_n)$ trên $V$. Viết $\rho(v) = \sum_{i \in \mathbb{Z}/n} E_i(v) \otimes x^i$. Từ các luật của một đối tác động, chỉ ra rằng các $E_i$ là các phép chiếu của một phân bậc theo $\mathbb{Z}/n$. Vì sao ở đây không cần căn của đơn vị nào trong $K$?
:::

::: exercise exr:tnag-ga-ga {level=2}
Tìm mọi đồng cấu $\mathbb{G}_a \to \mathbb{G}_a$ trên một trường $K$ có đặc số 0, và trên một trường có đặc số $p$.
:::

::: exercise exr:tnag-alpha-reps {level=2}
Cho $K$ có đặc số $p > 0$. Chỉ ra rằng một biểu diễn của $\alpha_p$ là một không gian với một ánh xạ tuyến tính $N$ sao cho $N^p = 0$. Bạn được gì đối với $\mathbb{G}_a$ trong đặc số 0?
:::

::: exercise exr:tnag-filtered {level=2}
Một vật là một không gian hữu hạn chiều $V$ với một không gian con $F \subseteq V$. Một cấu xạ là một ánh xạ tuyến tính $f$ với $f(F) \subseteq F'$. Chỉ ra rằng phạm trù này không phải là phạm trù abel. Vì sao điều đó không mâu thuẫn với @thm:tnag-deligne-milne?
:::

::: exercise exr:tnag-finite-order {level=2}
Cho $K$ là một trường đóng đại số có đặc số 0. Tìm nhóm của phạm trù các cặp $(V, f)$, trong đó $V$ hữu hạn chiều và $f$ là một ánh xạ tuyến tính khả nghịch có cấp hữu hạn. Lược đồ nhóm này có phải là nhóm đại số không?
:::

::: exercise exr:tnag-gm-generators {level=2}
Cho $V$ là một biểu diễn của $\mathbb{G}_m$ với các bậc $n_1, \dots, n_r$. Khi nào $V$ là một vật sinh tensor?
:::

::: exercise exr:tnag-lean {level=2 lean=true}
Chỉ ra rằng các đồng cấu $K[x, x^{-1}] \to R$ là các phần tử khả nghịch của $R$, xét như các nhóm. Trong Mathlib, `WithConv` đánh dấu tích chập. Hãy dùng `AddMonoidAlgebra.liftMulEquiv`.

```lean
import Mathlib.RingTheory.Bialgebra.MonoidAlgebra
import Mathlib.Algebra.Polynomial.Laurent

open LaurentPolynomial

noncomputable example {K R : Type*} [Field K] [CommRing R] [Algebra K R] :
    WithConv (K[T;T⁻¹] →ₐ[K] R) ≃* Rˣ :=
  sorry
```
:::

::: exercise exr:tnag-dimension-two {level=3}
Cho $K$ là một trường có đặc số 2. Chỉ ra rằng sai khác một đẳng cấu, có đúng ba đại số Hopf giao hoán có số chiều 2 trên $K$. Đó là những nhóm nào?
:::

::: exercise exr:tnag-integers-real {level=3}
Gọi $G$ là nhóm của phạm trù các biểu diễn hữu hạn chiều của $\mathbb{Z}$ trên $\mathbb{R}$. Chỉ ra rằng $G(\mathbb{R})$ là nhóm các cặp $(r, \chi)$ gồm một số thực $r$ và một đồng cấu $\chi \colon \mathbb{C}^\times \to \mathbb{C}^\times$ với $\chi(\bar{\lambda}) = \overline{\chi(\lambda)}$.
:::

::: exercise exr:tnag-base-change {level=3}
Gọi $\mathcal{T}_{\mathbb{C}}$ là phạm trù các vật $V$ của $\mathcal{T}$ (@sec:tnag-tannakian) cùng với một tự đồng cấu $\iota$ trong $\mathcal{T}$ sao cho $\iota^2 = -1$. Chỉ ra rằng phạm trù này tương đương với phạm trù các không gian phức hữu hạn chiều phân bậc theo $\mathbb{Z}$. Bạn được vật nào từ $X \oplus X$ với $\iota(x, y) = (-y, x)$, và các tự đồng cấu của vật ấy là gì?
:::

::: exercise exr:tnag-unipotent {level=4 source=milne2017}
Cho $G$ là một lược đồ nhóm afin trên một trường và $A = \mathcal{O}(G)$. Chỉ ra rằng hai điều kiện sau tương đương với nhau.

1. Mỗi biểu diễn hữu hạn chiều $V \neq 0$ có một vectơ $v \neq 0$ với $\rho(v) = v \otimes 1$.
2. Đại số $A$ là hợp của các không gian con $K = C_0 \subseteq C_1 \subseteq \dots$ với $\Delta(C_r) \subseteq \sum_{i = 0}^r C_i \otimes C_{r - i}$.

Một $G$ như thế được gọi là *lũy đơn*. Tìm các $C_r$ đối với $\mathbb{G}_a$ trong đặc số 0.
:::

## Cùng trao đổi

- Hãy dạy lại: dùng $\mu_3$ để giải thích vì sao một lược đồ nhóm không chỉ là các điểm của nó trên các trường.
- Dự án: dùng gói `groupschemes` để đếm các điểm của $\mu_n$ trên $\mathbb{F}_p$ với nhiều $n$ và $p$. Đoán một công thức rồi chứng minh công thức ấy.
