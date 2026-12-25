---
title: Bài tập
source: content/F14-monoidal-categories/08-coends-day-convolution/exercises.md
source_hash: "aed74071"
translator: agent
reviewed_by: ""
---

::: exercise exr:cody-constant {level=1}
Cho $\mathcal{C}$ là một phạm trù nhỏ, và cho $D \colon \mathcal{C} \to \mathcal{E}$ là một hàm tử tới một phạm trù có các giới hạn và đối giới hạn. Đặt $T(c', c) = D(c)$, một hàm tử không phụ thuộc vào biến thứ nhất của nó. Chứng minh rằng $\int^c T(c, c) = \operatorname{colim} D$ và $\int_c T(c, c) = \lim D$.
:::

::: exercise exr:cody-end-hom {level=1}
Lấy phạm trù có một mũi tên $f \colon 0 \to 1$ và hàm tử $F$ của @sec:cody-co-yoneda. Cho $G(0) = \{1, 2, 3\}$ và $G(1) = \{m, n\}$ với $f 1 = f 2 = m$ và $f 3 = n$. Mô tả mút $\int_c \mathsf{Set}(F(c), G(c))$ và đếm số phần tử của nó.
:::

::: exercise exr:cody-cauchy-product {level=1}
1. Hai dãy tập hữu hạn có các kích thước $(1, 2, 1)$ và $(1, 1, 0, 3)$, với các tập rỗng ở sau đó. Tính các kích thước của tích @eq:cody-cauchy-product của chúng.
2. Những cặp $(i, j)$ nào cho các phần tử bậc $3$?
:::

::: exercise exr:cody-idempotents {level=1}
Cho $M$ là vị nhóm gồm mọi ánh xạ từ tập $\{1, 2\}$ tới chính nó. Tìm các lũy đẳng của nó. Mô tả bao Karoubi của phạm trù có một vật và có vị nhóm các tự đồng cấu là $M$, sai khác một tương đương.
:::

::: exercise exr:cody-ring-tensor {level=2}
Cho $R$ là một vành, xem như một phạm trù có một vật $\ast$. Cho $M$ là một môđun phải và $N$ là một môđun trái. Đặt $T(\ast, \ast) = M \otimes_{\mathbb{Z}} N$, trong đó $r \in R$ tác động theo biến thứ nhất bằng $m \otimes n \mapsto m r \otimes n$ và theo biến thứ hai bằng $m \otimes n \mapsto m \otimes r n$. Chứng minh rằng đối mút của $T$ trong phạm trù các nhóm abel là $M \otimes_R N$.
:::

::: exercise exr:cody-loops-group {level=2}
Cho $G$ là một nhóm, $\mathcal{C} = \mathsf{B}G$, và $F$ là hàm tử ứng với một $G$-tập trái $X$.

1. Chứng minh rằng $\int^x F(x) \times \mathcal{C}(x, x)$ là tập các quỹ đạo của $G$ trên $X \times G$ đối với tác động $f \cdot (s, k) = (f s, f k f^{-1})$.
2. Nó là gì nếu $X$ có một điểm? Đếm số phần tử của nó với $G = S_3$.
3. Đếm số phần tử của nó với nhóm có hai phần tử, tác động bằng cách đổi chỗ $1$ và $2$ trong $X = \{1, 2, 3\}$.
:::

::: exercise exr:cody-matrices {level=2}
Cho $A$ và $B$ là các tập hợp, xem như các phạm trù chỉ có các cấu xạ đồng nhất. Mô tả các profunctor từ $A$ tới $B$ và phép hợp thành của chúng như các ma trận tập hợp. Những profunctor nào trong số đó có liên hợp phải?
:::

::: exercise exr:cody-projective {level=2}
Cho $R$ là một vành, và cho $\mathcal{C}$ là phạm trù các môđun phải $R^n$, $n \ge 0$. Chứng minh rằng $(R^n, e) \mapsto e(R^n)$ là một tương đương từ $\operatorname{Kar}(\mathcal{C})$ tới phạm trù các môđun phải xạ ảnh hữu hạn sinh.
:::

::: exercise exr:cody-double-dual {level=2}
Với các $K$-không gian, viết $V^* = \operatorname{Hom}_K(V, K)$. Dùng song ánh $\operatorname{Hom}_K(V, \operatorname{Hom}_K(U, K)) \cong \operatorname{Hom}_K(U, \operatorname{Hom}_K(V, K))$ và phép tính của chương này để chứng minh rằng các phép biến đổi tự nhiên $V \to V^{**}$ tạo thành một tập có một song ánh với $K$. Phép nào ứng với $1 \in K$?
:::

::: exercise exr:cody-unit {level=2}
Chứng minh $J * F \cong F$ bằng các quy tắc của @sec:cody-co-yoneda, và nêu tên quy tắc cho mỗi bước. Theo dõi phần tử $1_I * x$ qua dãy đẳng cấu của bạn.
:::

::: exercise exr:cody-compute {level=2 compute=true}
Viết một chương trình tính $W \otimes_{\mathcal{C}} F$ cho một phạm trù hữu hạn $\mathcal{C}$ và các tập hữu hạn: bắt đầu với mọi cặp và nhập các lớp của $(w f, x)$ và $(w, f x)$ lại với nhau. Thử nó trên các ví dụ của @sec:cody-opening và @sec:cody-co-yoneda. Sau đó cho $S_4$ tác động trên tập $X$ gồm các tập con có hai phần tử của $\{1, 2, 3, 4\}$, và cho $x g = g^{-1} x$ là tác động phải. $X \times_{S_4} X$ có bao nhiêu phần tử, và chúng có ý nghĩa gì?
:::

::: exercise exr:cody-lean {level=2 lean=true}
Chứng minh phần 1 của @thm:cody-co-yoneda trong Lean, ở dạng dùng các đối nêm.

```lean
import Mathlib.CategoryTheory.Types.Basic
open CategoryTheory

example {C : Type*} [Category C] (F : C ⥤ Type*) (a : C) {Z : Type*}
    (v : ∀ x, (x ⟶ a) → F.obj x → Z)
    (hv : ∀ x y (g : x ⟶ y) (h : y ⟶ a) (s : F.obj x),
      v x (g ≫ h) s = v y h (F.map g s)) :
    ∃! u : F.obj a → Z, ∀ x (h : x ⟶ a) (s : F.obj x),
      u (F.map h s) = v x h s := by
  sorry
```
:::

::: exercise exr:cody-rooted-trees {level=3}
Một *cây có gốc* trên một tập hữu hạn $U$ là một cây có tập đỉnh $U$, cùng với một đỉnh được chọn, gọi là gốc. Cho $T(U)$ là tập các cây có gốc trên $U$, và cho $E(T)(U)$ là tập các *rừng*: các phân hoạch của $U$ với một cây có gốc trên mỗi khối. Cho $X(U)$ có một phần tử nếu $|U| = 1$, và không có phần tử nào trong trường hợp ngược lại.

1. Chứng minh $T \cong X * E(T)$.
2. Cho $t_n$ và $f_n$ là số cây có gốc và số rừng trên $n$ điểm. Tìm một công thức cho $f_n$ theo $t_1, \ldots, t_n$ và $f_0, \ldots, f_{n - 1}$. Tính $t_1, \ldots, t_4$.
:::

::: exercise exr:cody-morita {level=3}
Cho $R$ và $S$ là các vành, và cho $\Phi$ là một tương đương từ các $R$-môđun phải tới các $S$-môđun phải, với tương đương nghịch đảo $\Psi$. Cả hai đều cộng tính. Chứng minh rằng có các song môđun $P$ và $Q$ với $\Phi \cong - \otimes_R P$, $\Psi \cong - \otimes_S Q$, $P \otimes_S Q \cong R$ và $Q \otimes_R P \cong S$. (Hãy so sánh với @thm:mrt-morita.)
:::

::: exercise exr:cody-graded-hom {level=3}
Cho $G$ là một nhóm. Với các không gian $G$-phân bậc, cho $(V * W)_c = \bigoplus_{a b = c} V_a \otimes W_b$.

1. Tìm một không gian phân bậc $[W, Z]$ với $\operatorname{Hom}(V * W, Z) \cong \operatorname{Hom}(V, [W, Z])$, tự nhiên theo $V$. Tìm cả hom trong ở phía kia.
2. Cho $G$ là một nhóm hữu hạn và cho mọi $W_b$ có số chiều hữu hạn. Chứng minh $[W, Z] \cong Z * W^{\vee}$ với $(W^{\vee})_a = (W_{a^{-1}})^*$.
:::

::: exercise exr:cody-monoidal-adjunction {level=4 source=imkelly1986}
Trong tình huống của phần 1 của @thm:cody-day-universal, đặt $N(Z) = \mathcal{E}(F(-), Z)$, một tiền bó trên $\mathcal{A}$. Chứng minh rằng $N$ là một hàm tử monoidal lỏng, rằng $\widehat{F}$ là liên hợp trái của $N$, và rằng đơn vị và đối đơn vị là các phép biến đổi monoidal. Viết các ánh xạ cấu trúc của $N$ bằng một công thức.
:::

## Cùng trao đổi

- *Dạy lại.* Giải thích cho một người bạn vì sao $M \otimes_R N$, đối giới hạn của một hàm tử và hợp thành của hai quan hệ là các trường hợp của cùng một phép dựng.
- Sự so sánh $\int^c$ với một tổng còn đúng đến đâu?
- Dự án: thêm loài các chu trình vào gói `species`, và kiểm tra $\operatorname{Per} \cong E(\operatorname{Cyc})$, tức là sự phân tích một hoán vị thành các chu trình của nó, trên các tập có nhiều nhất sáu điểm.
