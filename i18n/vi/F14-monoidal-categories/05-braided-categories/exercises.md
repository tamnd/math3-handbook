---
title: Bài tập
source: content/F14-monoidal-categories/05-braided-categories/exercises.md
source_hash: "4bc9bcf4"
translator: agent
reviewed_by: ""
---

::: exercise exr:brcr-four-braids {level=1}
Tìm tổng số mũ và hoán vị trong $S_4$ của $s_1 s_2 s_3$, $s_1 s_2^{-1} s_1 s_2^{-1}$, $s_2^2$ và $s_1 s_3^{-1} s_2$.
:::

::: exercise exr:brcr-unit-strict {level=1}
Cho $\mathcal{C}$ là một phạm trù monoidal bện ngặt. Chứng minh trực tiếp từ @eq:brcr-hexagons rằng $\sigma_{A, I} = 1_A$.
:::

::: exercise exr:brcr-klein-signs {level=1}
Chứng minh rằng $\mathbb{Z}/2 \times \mathbb{Z}/2$ có 16 song đặc trưng với các giá trị $\pm 1$ trong $\mathbb{Q}^\times$. Bao nhiêu song đặc trưng trong số đó cho ta một phép đối xứng?
:::

::: exercise exr:brcr-conjugate {level=1}
Chứng minh rằng $s_1$ và $s_2$ liên hợp với nhau trong $B_3$.
:::

::: exercise exr:brcr-inverse-braiding {level=2}
Cho $\sigma$ là một phép bện của $\mathcal{C}$. Chứng minh rằng $\bar\sigma_{A, B} = \sigma_{B, A}^{-1}$ cũng là một phép bện, và $\bar\sigma = \sigma$ khi và chỉ khi $\sigma$ là một phép đối xứng.
:::

::: exercise exr:brcr-abelianized {level=2}
Cho $n \ge 2$. Chứng minh rằng abel hóa của $B_n$ đẳng cấu với $\mathbb{Z}$.
:::

::: exercise exr:brcr-pure-three {level=2}
Cho $N$ là hạt nhân của $B_3 \to S_3$. Chứng minh rằng $s_1^2$, $s_2^2$ và $s_2 s_1^2 s_2^{-1}$ là ba phần tử khác nhau của $N$, và $N$ có chỉ số 6.
:::

::: exercise exr:brcr-two-three {level=2}
Cho $a = s_1 s_2 s_1$ và $b = s_1 s_2$ trong $B_3$. Chứng minh rằng $a^2 = b^3$ và phần tử này nằm trong tâm. Chứng minh rằng $B_3$ có trình bày $\langle a, b \mid a^2 = b^3 \rangle$.
:::

::: exercise exr:brcr-opposite {level=2}
Cho $(M, \mu, \eta)$ là một vị nhóm trong một phạm trù monoidal bện. Chứng minh rằng $\mu \circ \sigma_{M, M}$ và $\mu \circ \sigma_{M, M}^{-1}$ là các tích kết hợp trên $M$ với đơn vị $\eta$.
:::

::: exercise exr:brcr-super-tensor {level=2}
Giả sử $2 \neq 0$ trong $K$ và cho $A = K[x] / (x^2 - 1)$ với $x$ lẻ. Chứng minh rằng $A \otimes A$, lập trong $\mathsf{sVect}_K$, đẳng cấu với đại số $M_2(K)$. Bạn nhận được gì với phép đổi chỗ?
:::

::: exercise exr:brcr-deterministic {level=2}
Chứng minh rằng các cấu xạ tất định trong @ex:brcr-coin là các ánh xạ giữa các tập hợp.
:::

::: exercise exr:brcr-lean {level=2 lean=true}
Chứng minh phương trình Yang-Baxter trong Lean mà không dùng bổ đề `yang_baxter`. Hãy dùng `braiding_naturality_right` và lục giác `braiding_tensor_right_hom`, cả hai trong không gian tên `BraidedCategory`.

```lean
import Mathlib.CategoryTheory.Monoidal.Braided.Basic
open CategoryTheory MonoidalCategory

example {C : Type*} [Category C] [MonoidalCategory C] [BraidedCategory C] (X Y Z : C) :
    (α_ X Y Z).inv ≫ (β_ X Y).hom ▷ Z ≫ (α_ Y X Z).hom ≫ Y ◁ (β_ X Z).hom ≫
      (α_ Y Z X).inv ≫ (β_ Y Z).hom ▷ X ≫ (α_ Z Y X).hom =
    X ◁ (β_ Y Z).hom ≫ (α_ X Z Y).inv ≫ (β_ X Z).hom ▷ Y ≫ (α_ Z X Y).hom ≫
      Z ◁ (β_ X Y).hom := by
  sorry
```
:::

::: exercise exr:brcr-center-count {level=2 compute=true}
Dùng `FromPerms` và `Center` của gói `braids`. Chứng minh rằng các tâm ứng với $D_4$ và $Q_8$ đều có 22 vật đơn.
:::

::: exercise exr:brcr-weighted-flip {level=3}
Cho $V = K^2$ và cho $c(e_i \otimes e_j) = q_{ij} \, e_j \otimes e_i$ với bốn số $q_{ij} \in K^\times$.

1. Chứng minh rằng $c_1 c_2 c_1 = c_2 c_1 c_2$ trên $V^{\otimes 3}$. Khi nào $c^2 = 1$?
2. Tìm một nhóm $G$ và một phép bện trên $\mathsf{Vect}_K(G)$ sao cho $c = \sigma_{V, V}$ với một phân bậc của $V$.
:::

::: exercise exr:brcr-quadratic {level=3}
Cho $\chi$ và $\chi'$ là các song đặc trưng của $\mathbb{Z}/3$ với giá trị trong $\mathbb{C}^\times$, và cho $F$ là một tương đương bện tuyến tính giữa hai phạm trù bện.

1. Chứng minh rằng có một tự đẳng cấu $\varphi$ của $\mathbb{Z}/3$ thỏa $\chi'(\varphi(a), \varphi(a)) = \chi(a, a)$ với mọi $a$.
2. Chứng minh rằng trong ba phép bện của @ex:brcr-z3, không có hai phép nào tương đương theo nghĩa này.
:::

::: exercise exr:brcr-center-double {level=3}
Cho $\mathcal{C}$ là một phạm trù monoidal bện. Chứng minh rằng $A \mapsto (A, \sigma_{A, -})$ và $A \mapsto (A, \sigma_{-, A}^{-1})$ cho hai hàm tử monoidal đầy đủ và trung thành $\mathcal{C} \to \mathcal{Z}(\mathcal{C})$. Với phép bện nào trên $\mathcal{C}$ thì mỗi hàm tử này là hàm tử bện?
:::

::: exercise exr:brcr-faithful {level=4 compute=true source=kasselturaev2008}
1. Chứng minh rằng tác động Artin của $B_2$ lên $F_2$ là trung thành.
2. Có 127 từ theo $s_1, s_2$ có độ dài nhiều nhất là 6. Chứng minh bằng một chương trình rằng nếu hai từ trong số đó có cùng tác động lên $F_3$ thì chúng bằng nhau trong $B_3$.
:::

## Cùng trao đổi

- Hãy giảng lại: dùng hai sợi dây để cho một người bạn thấy rằng một chỗ giao cắt làm hai lần không phải là tầm thường, và giải thích điều này có nghĩa gì đối với một công thức có $\sigma_{A, B}$.
- Khi nào một hình cần thông tin về việc sợi nào nằm phía trước?
- Dự án: mở rộng gói Go để nó dùng tác động của Artin xác định xem hai bện có bằng nhau hay không. Kiểm thử nó trên các từ ngẫu nhiên.
