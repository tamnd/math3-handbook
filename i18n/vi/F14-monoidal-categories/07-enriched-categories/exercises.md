---
title: Bài tập
source: content/F14-monoidal-categories/07-enriched-categories/exercises.md
source_hash: "bdb79816"
translator: agent
reviewed_by: ""
---

::: exercise exr:enrc-truth {level=1}
Cho $P$ và $Q$ là các tiền thứ tự, được xem là các phạm trù làm giàu trên các giá trị chân lý. Các hàm tử làm giàu $P \to Q$ là gì, và khi nào có một phép biến đổi tự nhiên làm giàu giữa hai hàm tử như thế?
:::

::: exercise exr:enrc-graph-distance {level=1}
Cho $X$ là một tập và $w \colon X \times X \to [0, \infty]$ là một hàm thỏa $w(x, x) = 0$. Gọi $t(x, y)$ là cận dưới đúng của các tổng $w(x_0, x_1) + \dots + w(x_{n - 1}, x_n)$ trên mọi dãy điểm từ $x_0 = x$ đến $x_n = y$. Chứng minh rằng $t$ là một mêtric Lawvere thỏa $t \le w$, và nó là mêtric lớn nhất như thế.
:::

::: exercise exr:enrc-table {level=1}
Bảng này có phải là một không gian mêtric Lawvere không, với điểm xuất phát ở hàng? Nếu không, hãy tìm mêtric Lawvere lớn nhất không vượt quá nó.
$$ \begin{pmatrix} 0 & 3 & 8 \\ 2 & 0 & 4 \\ 1 & 5 & 0 \end{pmatrix} $$
:::

::: exercise exr:enrc-underlying-metric {level=1}
Mô tả phạm trù nền của một không gian mêtric Lawvere. Nó là gì với một không gian mêtric, và là gì với đường thẳng một chiều?
:::

::: exercise exr:enrc-line-functors {level=2}
Cho $[0, \infty]$ có khoảng cách $d(u, v) = (v - u)^+$.

1. Tìm mọi hàm tử làm giàu từ không gian có một điểm đến $[0, \infty]$.
2. Chứng minh rằng $h \colon [0, \infty] \to [0, \infty]$ là một hàm tử làm giàu khi và chỉ khi nó không giảm và $h(v) \le h(u) + (v - u)$ khi $u \le v < \infty$.
:::

::: exercise exr:enrc-graded {level=2}
Cho $G$ là một nhóm abel. Một phạm trù làm giàu trên $\mathsf{Vect}_K(G)$ và chỉ có một vật là gì? Các hàm tử làm giàu giữa hai phạm trù như thế là gì, và các phép biến đổi tự nhiên làm giàu là gì?
:::

::: exercise exr:enrc-free-linear {level=2}
Hàm tử không gian vectơ tự do $S \mapsto K[S]$ là monoidal mạnh từ $(\mathsf{Set}, \times)$ đến $\mathsf{Vect}_K$. Mô tả phép đổi phạm trù làm giàu $K[\mathcal{C}]$ của một phạm trù nhỏ địa phương $\mathcal{C}$. Chứng minh rằng các hàm tử $K$-tuyến tính $K[\mathcal{C}] \to \mathcal{D}$ là các hàm tử $\mathcal{C} \to \mathcal{D}_0$, với mỗi phạm trù $K$-tuyến tính $\mathcal{D}$.
:::

::: exercise exr:enrc-isometry {level=2}
Một $\mathcal{V}$-hàm tử $F$ là *đầy đủ và trung thành* nếu mỗi $F_{a, b}$ là một đẳng cấu. Đó là những ánh xạ nào giữa các không gian mêtric Lawvere? Chúng có nhất thiết đơn ánh không? Với các không gian mêtric thì có khác không?
:::

::: exercise exr:enrc-zero-distance {level=2}
Cho $h, k \colon X \to Y$ là các ánh xạ không giãn. Chứng minh rằng có một phép biến đổi tự nhiên làm giàu $h \Rightarrow k$ khi và chỉ khi $\sup_x d(h(x), k(x)) = 0$. Tìm $h \neq k$ trên đường thẳng một chiều có tính chất này. Điều này có thể xảy ra trong một không gian mêtric $Y$ không?
:::

::: exercise exr:enrc-free-module {level=2}
Cho $A$ là một đại số trên $K$, và cho $\mathcal{B}$ là phạm trù $K$-tuyến tính các $A$-môđun trái. Chứng minh rằng $\mathcal{B}$ có tensor, và rằng $X \otimes A$ là tensor của $A$ với không gian $X$. Đối tensor là gì?
:::

::: exercise exr:enrc-lean {level=2 lean=true}
Trong Lean, cho thứ tự đối của $[0, \infty]$ là một phạm trù monoidal với phép cộng. Chứng minh hai quy tắc của @def:enrc-lawvere cho một phạm trù làm giàu trên nó.

```lean
import Mathlib.CategoryTheory.Enriched.Basic
import Mathlib.Basic.ENNReal.Basic
open CategoryTheory MonoidalCategory ENNReal OrderDual

example [MonoidalCategory ℝ≥0∞ᵒᵈ]
    (hI : 𝟙_ ℝ≥0∞ᵒᵈ = toDual 0)
    (hT : ∀ u v : ℝ≥0∞ᵒᵈ, u ⊗ v = toDual (ofDual u + ofDual v))
    {X : Type*} [EnrichedCategory ℝ≥0∞ᵒᵈ X] (d : X → X → ℝ≥0∞)
    (hd : ∀ x y : X, (x ⟶[ℝ≥0∞ᵒᵈ] y) = toDual (d x y)) (x y z : X) :
    d x x = 0 ∧ d x z ≤ d x y + d y z := by
  sorry
```
:::

::: exercise exr:enrc-degrees {level=3}
Cho $G$ là một nhóm abel, $\mathcal{V} = \mathsf{Vect}_K(G)$ với phép đổi chỗ làm phép đối xứng, và $A$ là một đại số $G$-phân bậc. Cho $F$ là hàm tử đồng nhất của $\mathsf{B}A$, tức là của $\mathcal{V}$-phạm trù có một vật. Tìm vật $[\mathsf{B}A, \mathsf{B}A](F, F)$ của $\mathcal{V}$. Phần nào của nó là các phép biến đổi $\mathcal{V}$-tự nhiên? Lấy $A = K[x]$ với $G = \mathbb{Z}$ và $x$ có bậc $1$ làm ví dụ.
:::

::: exercise exr:enrc-completion {level=3}
Cho $(f, g)$ và $(f', g')$ là các cặp liên hợp trên một không gian mêtric $X$, và gọi $p$ và $p'$ là các điểm của chúng trong $\widehat X$. Chứng minh rằng
$$ d(p, p') = \inf_{x \in X} \bigl( g(x) + f'(x) \bigr) = \sup_{x \in X} \bigl( f'(x) - f(x) \bigr)^+ . $$
:::

::: exercise exr:enrc-hausdorff {level=3}
Cho $X$ là một không gian mêtric Lawvere. Với một tập con $A$ khác rỗng, đặt $f_A(x) = \inf_{a \in A} d(x, a)$.

1. Chứng minh rằng $f_A$ là một hàm tử làm giàu $X^{\mathrm{op}} \to [0, \infty]$.
2. Chứng minh rằng khoảng cách $\sup_x (f_B(x) - f_A(x))^+$ từ $f_A$ đến $f_B$ là $\sup_{a \in A} f_B(a)$.
3. Tính cả hai chiều khi $A = \{0\}$ và $B = [0, 1]$ trong $\mathbb{R}$ với $|x - y|$. Làm thế nào để có một khoảng cách đối xứng giữa các tập con?
:::

::: exercise exr:enrc-ultrametric {level=4 source=lawvere1973}
Viết các quy tắc của một cặp liên hợp trên cơ sở $([0, \infty], \max, 0)$. Chứng minh rằng trên một không gian siêu mêtric, các cặp này lại là các điểm của bổ sung đầy đủ.
:::

## Cùng trao đổi

- Hãy dạy lại: dùng một bản đồ các đường một chiều, giải thích cho một người bạn vì sao một khoảng cách giống một tập các cấu xạ.
- Tìm trong một ngày của bạn một khoảng cách không đối xứng. Nó tuân theo những quy tắc nào?
- Dự án: mở rộng gói Go để nó tìm được các giới hạn có trọng trong một không gian mêtric Lawvere hữu hạn.
