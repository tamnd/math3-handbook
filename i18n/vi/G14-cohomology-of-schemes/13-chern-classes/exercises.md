---
title: "Bài tập"
source: content/G14-cohomology-of-schemes/13-chern-classes/exercises.md
source_hash: "3ac6fa06"
translator: agent
reviewed_by: ""
---

Các quy ước của Mục 13.1 vẫn có hiệu lực.

::: exercise exr:chrn-quadric {level=1}
Tính $c(\mathcal{T}_X)$ với $X = \mathbb{P}^1 \times \mathbb{P}^1$ và tính bậc của $c_2(\mathcal{T}_X)$.
:::

::: exercise exr:chrn-segre-line {level=1}
Tìm các lớp Segre của $\mathcal{O}(a) \oplus \mathcal{O}(b)$ trên $\mathbb{P}^1$.
:::

::: exercise exr:chrn-twist {level=1}
Cho $\mathcal{E}$ có hạng $2$ và cho $\mathcal{L}$ khả nghịch. Biểu diễn $c_1$ và $c_2$ của $\mathcal{E} \otimes \mathcal{L}$. Chỉ ra rằng $c_1^2 - 4c_2$ không thay đổi.
:::

::: exercise exr:chrn-product-of-spaces {level=2}
Chỉ ra rằng các lớp $[L_i \times L_j]$ của các tích của các không gian con tuyến tính là một cơ sở của $A_\ast(\mathbb{P}^n \times \mathbb{P}^m)$. Tìm vành này.
:::

::: exercise exr:chrn-diagonal-class {level=2}
Chỉ ra rằng $[\Delta] = \sum_{i=0}^{n}[L_i \times L_{n-i}]$ với đường chéo $\Delta \subset \mathbb{P}^n \times \mathbb{P}^n$.
:::

::: exercise exr:chrn-euler-hypersurface {level=2}
Cho $X \subset \mathbb{P}^{n+1}$ là một siêu mặt trơn có bậc $d$. Chỉ ra rằng $\int_Xc_n(\mathcal{T}_X) = \frac{1}{d}\bigl((1 - d)^{n+2} - 1\bigr) + n + 2$. Bạn được những con số nào với $d = 2$?
:::

::: exercise exr:chrn-quintic {level=3 compute=true}
Cho $\mathcal{S}$ là phân thớ con phổ dụng trên $G = \operatorname{Gr}(2, 5)$. Tính bậc của $c_6(\operatorname{Sym}^5\mathcal{S}^\vee)$, bằng tay hoặc bằng gói `examples/G14/chern`. Nó nói gì về các đường thẳng trên một siêu mặt có bậc $5$ trong $\mathbb{P}^4$?
:::

::: exercise exr:chrn-conics {level=3}
Cho $K$ đóng đại số với $\operatorname{char}K \neq 2$. Các đường conic trong $\mathbb{P}^2$ là các điểm của một $\mathbb{P}^5$.

1. Chỉ ra rằng có đúng một đường conic trơn tiếp xúc với năm đường thẳng cho trước nếu không có ba đường nào trong số đó có một điểm chung.
2. Các đường conic tiếp xúc với một đường thẳng tạo thành một siêu mặt có bậc $2$ trong $\mathbb{P}^5$, và các đường conic tiếp xúc với một đường conic trơn tạo thành một siêu mặt có bậc $6$. Vì sao $2^5$ và $6^5$ không phải là câu trả lời cho năm đường thẳng và cho năm đường conic?
:::

::: exercise exr:chrn-double-points {level=3}
Cho $K$ đóng đại số, $C$ là một đường cong xạ ảnh trơn có giống $g$ và $f : C \to \mathbb{P}^2$ là một cấu xạ với $\deg f^\ast\mathcal{O}(1) = d$. Giả sử $\mathcal{T}_C \to f^\ast\mathcal{T}_{\mathbb{P}^2}$ là đơn ánh trong mỗi thớ. Giả sử $f$ là đơn ánh ngoại trừ $r$ cặp điểm, và tại mỗi cặp, ảnh có hai tiếp tuyến khác nhau. Chỉ ra rằng $r = \frac{1}{2}(d - 1)(d - 2) - g$.
:::

::: exercise exr:chrn-grassmannian {level=3}
Chỉ ra rằng $A_k(\operatorname{Gr}(2, 4))$ tự do có hạng $1, 1, 2, 1, 1$ với $k = 0, \dots, 4$. Hãy dùng các cặp gồm một điểm và một đường thẳng đi qua điểm đó.
:::

::: exercise exr:chrn-tor {level=3}
Tính $\operatorname{Tor}_i$ của các vành của $V$ và $W$ trong @ex:chrn-planes với mọi $i$, và kiểm tra @thm:chrn-serre.
:::

::: exercise exr:chrn-associative {level=4 source=stacksproject2026}
Với một hàm $\lambda$ trên một lược đồ $T$, gọi $T_\lambda$ là lược đồ con $\lambda = 0$. Gọi $t_\lambda^!$ là đồng cấu Gysin của $\{0\} \to \mathbb{A}^1$ ứng với $\lambda : T \to \mathbb{A}^1$.

1. Tính $t_\lambda^![W]$ với một đa tạp con $W$. Chỉ ra rằng $t_\lambda^!t_\mu^! = t_\mu^!t_\lambda^!$ với hai hàm $\lambda, \mu$ trên $T$.
2. Cho $j$ là một phép nhúng chính quy sao cho $j^!$ giao hoán với mọi $t_\lambda^!$. Chỉ ra rằng $j^!$ giao hoán với $i^!$ cho mỗi phép nhúng chính quy $i$. Hãy so sánh hai lớp trên một không gian biến dạng, biết rằng hai lớp này trùng nhau khi $\lambda \neq 0$.
3. Kết luận rằng hai đồng cấu Gysin bất kỳ giao hoán với nhau.
4. Viết $(\alpha \cdot \beta) \cdot \gamma$ và $\alpha \cdot (\beta \cdot \gamma)$ bằng $\alpha \times \beta \times \gamma$ và hai đồng cấu Gysin. Chứng minh @thm:chrn-associative.
:::

::: exercise exr:chrn-lean {level=2 lean=true}
Cho $h$ là lớp của $X$ trong $\mathbb{Z}[X]/(X^{n+1})$. Chỉ ra bằng Lean rằng $1 + h$ là một phần tử khả nghịch.

```lean
import Mathlib.Algebra.Polynomial.Basic
import Mathlib.RingTheory.Ideal.Quotient.Operations
import Mathlib.RingTheory.Nilpotent.Basic

open Polynomial

theorem isUnit_one_add_class (n : ℕ) :
    IsUnit (1 + Ideal.Quotient.mk (Ideal.span {(X : ℤ[X]) ^ (n + 1)}) X) := by
  sorry
```
:::

## Cùng trao đổi

1. Vì sao ta cần một lớp nằm trên $V \cap W$, chứ không chỉ nằm trên $X$?
2. Chứng minh của công thức tổng dùng tính đơn ánh của $f^\ast$ ở đâu?
3. Độ dài thì dễ tính, còn bội đúng thì không. Khi nào độ dài là đủ?

Dự án: gói Go cho những con số nào về các đường thẳng trên các siêu mặt có bậc $2n - 3$ trong $\mathbb{P}^n$? Hãy tìm các quy luật.
