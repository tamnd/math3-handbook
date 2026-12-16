---
title: Số chiều
source: content/F4-formal-mathematics/09-formalizing-linear-maps/05-fla-dimension.md
source_hash: "eaf6b34e"
translator: agent
reviewed_by: ""
---

Định lý hạng và số khuyết đếm số chiều. A1 xây dựng số chiều trong Chương 5: các danh sách độc lập, cơ sở, bổ đề trao đổi, và định lý nói rằng mọi cơ sở của một không gian có cùng độ dài. Mục này giải thích vì sao chương này lấy tất cả những điều đó từ Mathlib, trình bày các tên mà nó dùng, và định nghĩa hạng và số khuyết của một ánh xạ.

## Vì sao ta lấy nó

Một hình thức hóa của A1, Chương 5 là cả một dự án riêng. Chứng minh trung tâm của nó, rằng hai cơ sở có cùng độ dài, cần bổ đề trao đổi, các danh sách hữu hạn vectơ cùng các tổ hợp của chúng, và quy nạp theo độ dài. Mỗi thứ trong số đó chiếm vài trang Lean. Một hình thức hóa của Chương 6 sẽ phải chờ tất cả những thứ đó, và không thứ nào trong số đó nói về ánh xạ tuyến tính. Mathlib có toàn bộ lý thuyết, cho các không gian vectơ với số chiều bất kỳ, và cả trên các vành không phải là trường. Vậy ta dùng nó và tập trung vào Chương 6. Đây lại là quy tắc của Mục 9.1: ta lấy cái ta dùng.

Cái giá phải trả là ta phải học các tên. Bốn tên trong số đó gánh cả chương.

- `Module.Basis ι K V` là kiểu của các cơ sở của `V` được đánh chỉ số bởi kiểu `ι`. Một cơ sở `b` là một hàm từ `ι` tới `V`, nên `b i` là một vectơ. Trường `repr` của nó cho các tọa độ của một vectơ trong cơ sở đó.
- `FiniteDimensional K V` là một lớp, nói rằng `V` có một tập sinh hữu hạn.
- `Module.finrank K V : ℕ` là số chiều của `V` khi `V` có số chiều hữu hạn, và bằng `0` trong trường hợp còn lại. @pit:fla-missing-hypothesis đã cho thấy mối nguy của giá trị rác này.
- `Submodule K V` là kiểu của các không gian con, như trong Mục 9.3. Một không gian con `S` trở thành một kiểu `↥S`, như Mục 8.5 đã giải thích, và `Module.finrank K S` là số chiều của nó.

Đây là hai tên trong số đó khi làm việc. `Pi.basisFun K (Fin n)` là cơ sở chính tắc của `Kⁿ`, và `Module.finrank_fin_fun` nói rằng `Kⁿ` có số chiều `n`.

```lean
open Module

example : finrank ℝ (Fin 3 → ℝ) = 3 := Module.finrank_fin_fun ℝ

example : Pi.basisFun ℝ (Fin 3) 1 = ![0, 1, 0] := by
  ext i
  fin_cases i <;> simp
```

Số chiều của một không gian có một cơ sở là số vectơ của cơ sở đó. Trong Mathlib, đây là bổ đề `Module.finrank_eq_card_basis`, hình thức hóa @def:dimension của A1 cùng với định lý làm cho định nghĩa đó có nghĩa.

## Hạng và số khuyết

Với `finrank`, hai số của A1, @def:rank-of-map và @def:nullity, mỗi số chỉ chiếm một dòng. Cả hai đều là `noncomputable`, vì Mathlib định nghĩa `finrank` qua các bản số, vốn không tính toán được.

```lean
open Module

variable {K V W : Type*} [Field K] [AddCommGroup V] [Module K V]
  [AddCommGroup W] [Module K W]

namespace F4

noncomputable def rankOf (T : V →ₗ[K] W) : ℕ := finrank K (LinearMap.range T)

noncomputable def nullity (T : V →ₗ[K] W) : ℕ := finrank K (LinearMap.ker T)

end F4
```

Với ánh xạ `T3` của Mục 9.3, số khuyết là $2$ và hạng là $1$.

## Mở rộng một cơ sở

Chứng minh của định lý hạng và số khuyết trong A1 bắt đầu với một cơ sở $\mathbf{k}_1, \dots, \mathbf{k}_q$ của hạt nhân, và mở rộng nó theo @thm:basis-exists thành một cơ sở $\mathbf{k}_1, \dots, \mathbf{k}_q, \mathbf{v}_1, \dots, \mathbf{v}_r$ của $V$. Mathlib có phép mở rộng này dưới dạng `Module.Basis.extend`, và dưới dạng `Module.Basis.sumExtend` cho một danh sách được cho như một hàm. @fig:fla-basis-extension cho thấy nó với `T3`: hạt nhân là một mặt phẳng với cơ sở $\mathbf{k}_1 = (1, -1, 0)$ và $\mathbf{k}_2 = (0, 0, 1)$, và một vectơ mới $\mathbf{v}_1 = (1, 0, 0)$ bổ sung thành một cơ sở của $\mathbb{R}^3$.

::: figure fig:fla-basis-extension {fig=f4-fla-basis-extension width=0.8}
Mở rộng một cơ sở cho ánh xạ `T3` của Mục 9.3. Hạt nhân là mặt phẳng $x + y = 0$, với cơ sở $\mathbf{k}_1 = (1, -1, 0)$ và $\mathbf{k}_2 = (0, 0, 1)$. Vectơ mới $\mathbf{v}_1 = (1, 0, 0)$ nằm ngoài mặt phẳng, và ba vectơ tạo thành một cơ sở của $\mathbb{R}^3$. Đường thẳng $C$ sinh bởi $\mathbf{v}_1$ chỉ cắt mặt phẳng tại $\mathbf{0}$, và mặt phẳng cùng đường thẳng sinh ra $\mathbb{R}^3$.
:::

Các vectơ mới sinh ra một không gian con $C$, đường thẳng trong hình. Nó có hai tính chất: $C$ chỉ giao với hạt nhân tại $\mathbf{0}$, và hạt nhân cùng $C$ sinh ra $V$. Một không gian con như vậy là một phần bù của hạt nhân. Trong Lean, làm việc với không gian con $C$ thường dễ hơn làm việc với các vectơ $\mathbf{v}_j$, vì một không gian con không mang chỉ số nào. Mathlib phát biểu sự tồn tại của một phần bù như sau.

```lean
#check @Submodule.exists_isCompl
```

```text
@Submodule.exists_isCompl : ∀ {K : Type u_4} {V : Type u_5} [inst : DivisionRing K] [inst_1 : AddCommGroup V]
  [inst_2 : Module K V] (p : Submodule K V), ∃ q, IsCompl p q
```

Mệnh đề `IsCompl p q` đến từ lý thuyết dàn. Nó nói rằng `p ⊓ q = ⊥` và `p ⊔ q = ⊤`: phần giao của hai không gian con là không gian con không, và phần hợp của chúng là toàn bộ không gian. Đó là hai tính chất của $C$. Mathlib chứng minh `Submodule.exists_isCompl` bằng một nghịch đảo trái của phép nhúng `p` vào `V`, và dựng nghịch đảo trái đó bằng phép mở rộng một cơ sở. Vậy chứng minh của A1 và chứng minh của mục sau dựa trên cùng một sự kiện. Số chiều của một không gian con và của một phần bù cộng lại:

```lean
#check @Submodule.finrank_add_eq_of_isCompl
```

```text
@Submodule.finrank_add_eq_of_isCompl : ∀ {K : Type u_4} {V : Type u_5} [inst : DivisionRing K] [inst_1 : AddCommGroup V]
  [inst_2 : Module K V] [FiniteDimensional K V] {U W : Submodule K V},
  IsCompl U W → finrank K ↥U + finrank K ↥W = finrank K V
```

Đây là phép đếm $\dim V = q + r$ trong chứng minh của A1: cơ sở của $V$ có $q$ vectơ của hạt nhân và $r$ vectơ của $C$.

Cả hai bổ đề đều đòi một `DivisionRing`, không phải một `Field`. Một vành chia là một trường không có luật $ab = ba$. Mathlib phát biểu mỗi bổ đề với các giả thiết yếu nhất mà chứng minh của nó cần, và một trường là một vành chia, nên các bổ đề áp dụng được cho `K` của ta. Chương 4 đã giải thích cách tìm kiếm thể hiện tìm ra vành chia từ trường.

::: check chk:fla-dimension
1. `Module.finrank ℝ (ℕ → ℝ)` bằng bao nhiêu, và vì sao?
2. Hãy cho một phần bù của hạt nhân của `T3` khác với đường thẳng đi qua $(1, 0, 0)$.
3. Vì sao một bổ đề về một `DivisionRing` có thể dùng được cho một `Field`?
:::
