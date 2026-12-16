---
title: Định lý hạng và số khuyết
source: content/F4-formal-mathematics/09-formalizing-linear-maps/06-fla-rank-nullity.md
source_hash: "0e954b0e"
translator: agent
reviewed_by: ""
---

Mục này chứng minh định lý trung tâm của A1, Chương 6 hai lần. Chứng minh thứ nhất theo chứng minh của A1 từng bước một. Chứng minh thứ hai dùng không gian thương của A2, Chương 2, và có năm dòng. Cuối cùng ta so sánh cả hai với định lý của Mathlib.

::: theorem thm:fla-rank-nullity (Định lý hạng và số khuyết, dạng hình thức) {lean="none: the theorem rank_nullity of this chapter, below"}
Với một không gian vectơ `V` có số chiều hữu hạn và mỗi `T : V →ₗ[K] W`, ta có `finrank K V = finrank K (LinearMap.ker T) + finrank K (LinearMap.range T)`. Nó hình thức hóa @thm:rank-nullity-maps.
:::

## Chứng minh của A1, từng bước một

Chứng minh của A1 có ba phần. Nó mở rộng một cơ sở $\mathbf{k}_1, \dots, \mathbf{k}_q$ của hạt nhân thành một cơ sở của $V$ bằng các vectơ mới $\mathbf{v}_1, \dots, \mathbf{v}_r$. Nó chứng tỏ $T\mathbf{v}_1, \dots, T\mathbf{v}_r$ sinh ra ảnh. Nó chứng tỏ chúng độc lập. Khi đó chúng là một cơ sở của ảnh, nên $\dim \operatorname{im} T = r$ và $\dim V = q + r$.

Mục 9.5 đã thay các vectơ mới bằng không gian con $C$ mà chúng sinh ra. Ba phần của A1 khi đó trở thành các phát biểu về $C$, không có chỉ số nào.

- Phép mở rộng: $C$ là một phần bù của hạt nhân, và $\dim \ker T + \dim C = \dim V$.
- Các ảnh sinh ra ảnh: $T$ ánh xạ $C$ lên ảnh của $T$.
- Các ảnh độc lập: $T$ là đơn ánh trên $C$.

Hai phần cuối nói rằng $T$, thu hẹp trên $C$, là một song ánh từ $C$ lên ảnh. Vậy $C$ và ảnh có cùng số chiều, và định lý được suy ra. @fig:fla-images-basis cho thấy điều này với ánh xạ `T3` của Mục 9.3. Đây là chứng minh trong Lean, với một `have` cho mỗi bước.

::: figure fig:fla-images-basis {fig=f4-fla-images-basis width=1.0}
Ánh xạ `T3` thu hẹp trên phần bù $C$. Bên trái: $\mathbb{R}^3$ với hạt nhân, một mặt phẳng, và đường thẳng $C$ đi qua $\mathbf{v}_1 = (1, 0, 0)$. Bên phải: $\mathbb{R}^2$ với ảnh, đường thẳng đi qua $T\mathbf{v}_1 = (1, 2)$. Mặt phẳng đi tới $\mathbf{0}$. Đường thẳng $C$ đi lên ảnh, và không có hai điểm nào của $C$ đi tới cùng một điểm. Vậy $\dim C = \dim \operatorname{im} T = 1$, và $3 = 2 + 1$.
:::

```lean
open Module

variable {K V W : Type*} [Field K] [AddCommGroup V] [Module K V]
  [AddCommGroup W] [Module K W]

namespace F4

theorem rank_nullity [FiniteDimensional K V] (T : V →ₗ[K] W) :
    finrank K V = finrank K (LinearMap.ker T) + finrank K (LinearMap.range T) := by
  -- extend a basis of the kernel: the new vectors span a complement `C`
  obtain ⟨C, hC⟩ := Submodule.exists_isCompl (LinearMap.ker T)
  have hdim : finrank K (LinearMap.ker T) + finrank K C = finrank K V :=
    Submodule.finrank_add_eq_of_isCompl hC
  -- the images of the new vectors span the image
  have hspan : C.map T = LinearMap.range T := by
    apply le_antisymm
    · exact LinearMap.map_le_range
    · rintro w ⟨v, rfl⟩
      have hv : v ∈ LinearMap.ker T ⊔ C := by
        rw [hC.sup_eq_top]
        exact Submodule.mem_top
      obtain ⟨k, hk, c, hc, rfl⟩ := Submodule.mem_sup.mp hv
      refine ⟨c, hc, ?_⟩
      rw [map_add, LinearMap.mem_ker.mp hk, zero_add]
  -- the images of the new vectors are independent
  have hinj : Function.Injective (T.domRestrict C) := by
    rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
    intro c hc
    have h2 : (c : V) ∈ LinearMap.ker T ⊓ C := ⟨hc, c.2⟩
    rw [hC.inf_eq_bot] at h2
    exact Subtype.ext ((Submodule.mem_bot K).mp h2)
  -- so `C` and the image have the same dimension
  have hCdim : finrank K C = finrank K (LinearMap.range T) := by
    rw [← hspan, ← LinearMap.range_domRestrict]
    exact (LinearMap.finrank_range_of_inj hinj).symm
  omega
```

Ta đọc các bước đối chiếu với A1.

*Phép mở rộng.* `Submodule.exists_isCompl` cho `C` và chứng minh `hC : IsCompl (LinearMap.ker T) C`. Bổ đề của Mục 9.5 biến `hC` thành phép đếm `hdim`.

*Các ảnh sinh ra ảnh.* Mục tiêu `C.map T = LinearMap.range T` nói rằng ảnh của `C` qua `T` là ảnh của `T`. Một chiều bao hàm là bổ đề `LinearMap.map_le_range`. Với chiều kia, ta lấy một giá trị `T v`. Vì hạt nhân và `C` cùng sinh ra `V`, bổ đề `Submodule.mem_sup` viết `v` thành `k + c` với `k` thuộc hạt nhân và `c` thuộc `C`. Khi đó `T v = T k + T c = T c`. Đây là phép tính của A1, trong đó $T\mathbf{v} = \sum a_i T\mathbf{k}_i + \sum b_j T\mathbf{v}_j = \sum b_j T\mathbf{v}_j$.

*Các ảnh độc lập.* Ánh xạ `T.domRestrict C` là `T` với miền xác định thu hẹp về `C`. Mục 9.3 đã cho thấy một ánh xạ là đơn ánh khi hạt nhân của nó bằng không, và `LinearMap.ker_eq_bot'` phát biểu điều kiện về hạt nhân bằng các phần tử. Vậy lấy `c` thuộc `C` với `T c = 0`. Khi đó `c` nằm trong hạt nhân và trong `C`, và phần giao của chúng là `⊥` theo `hC`, nên `c = 0`. Đây là lập luận của A1: một tổ hợp $\sum b_j \mathbf{v}_j$ nằm trong hạt nhân cũng là một tổ hợp của các $\mathbf{k}_i$, và tính độc lập buộc mọi $b_j = 0$.

*Phép đếm.* Một ánh xạ đơn ánh giữ nguyên số chiều của miền xác định, theo `LinearMap.finrank_range_of_inj`. Ảnh của `T.domRestrict C` là `C.map T` theo `LinearMap.range_domRestrict`, và đó là ảnh của `T` theo `hspan`. Cuối cùng, `omega` kết hợp hai đẳng thức `hdim` và `hCdim` giữa các số tự nhiên.

@fig:fla-proof-outline cho thấy cấu trúc của chứng minh dưới dạng một cây. Chứng minh có khoảng hai mươi dòng, gần bằng độ dài chứng minh trong A1. Mỗi dòng của A1 trở thành một hoặc hai bước trong Lean, với một thay đổi về cách nhìn: một không gian con thay cho một danh sách vectơ.

::: figure fig:fla-proof-outline {fig=f4-fla-proof-outline width=1.0}
Chứng minh của `rank_nullity` dưới dạng một cây. Gốc là mục tiêu. Bước cuối `omega` của nó dùng hai phép đếm `hdim` và `hCdim`. Phép đếm `hCdim` dựa trên `hspan` (các ảnh sinh ra ảnh) và `hinj` (các ảnh độc lập). Mỗi nút ghi tên các bổ đề của Mathlib mà bước của nó dùng. Các màu ứng với ba phần của chứng minh của A1.
:::

Chứng minh dùng ba tiên đề của nhân kiểm tra, như Mục 3.7 đã giải thích. Tiên đề `Classical.choice` đến từ phần bù: Mathlib chọn một cơ sở để dựng nó.

```lean
#print axioms rank_nullity
```

```text
'F4.rank_nullity' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## Một chứng minh bằng thương

A2, Chương 2 xây dựng không gian thương $V/U$ của một không gian theo một không gian con, và chứng minh hai sự kiện về nó. Sự kiện thứ nhất là @thm:quo-dimension, công thức số chiều $\dim V/U + \dim U = \dim V$. Sự kiện thứ hai là @thm:quo-first-isomorphism, định lý đẳng cấu thứ nhất: $V/\ker T$ đẳng cấu với ảnh của $T$. Với hai sự kiện này, định lý hạng và số khuyết là một phép tính ngắn, và @fig:fla-quotient-proof cho thấy ý tưởng của nó.

::: figure fig:fla-quotient-proof {fig=f4-fla-quotient-proof width=1.0}
Chứng minh bằng thương. Bên trái: $V$, được cắt thành các lớp kề $\mathbf{v} + \ker T$, các mặt phẳng song song với hạt nhân. Ở giữa: thương $V \mathbin{/} \ker T$, với một điểm cho mỗi lớp kề. Bên phải: ảnh của $T$. Ánh xạ thương gửi mỗi mặt phẳng tới một điểm, và `LinearMap.quotKerEquivRange T` gửi các điểm của thương một đối một lên ảnh.
:::

```lean
theorem rank_nullity' [FiniteDimensional K V] (T : V →ₗ[K] W) :
    finrank K V = finrank K (LinearMap.ker T) + finrank K (LinearMap.range T) := by
  have h1 := Submodule.finrank_quotient_add_finrank (LinearMap.ker T)
  have h2 := LinearEquiv.finrank_eq (LinearMap.quotKerEquivRange T)
  omega

end F4
```

Giả thiết `h1` là công thức số chiều cho không gian con `LinearMap.ker T`, và `h2` nói rằng các không gian đẳng cấu có cùng số chiều. Mathlib viết thương là `V ⧸ LinearMap.ker T`, với các kiểu thương của Mục 8.6. Tactic `omega` xem hai đẳng thức và mục tiêu như các phương trình tuyến tính với ba ẩn là số tự nhiên, và giải chúng.

Chứng minh ngắn không miễn phí. Nó chuyển công việc vào hai định lý của A2, và A2 chứng minh công thức số chiều bằng phép mở rộng một cơ sở, như A1 làm. Độ dài của một chứng minh phụ thuộc vào thư viện bên dưới nó. Một công việc hình thức hóa chọn các chứng minh của mình với thư viện trong đầu, và chứng minh của A1 là chứng minh phù hợp với một thư viện có cơ sở nhưng không có thương.

## Định lý của Mathlib

Mathlib có định lý này dưới tên `LinearMap.finrank_range_add_finrank_ker`.

```lean
#check @LinearMap.finrank_range_add_finrank_ker
```

```text
@LinearMap.finrank_range_add_finrank_ker : ∀ {K : Type u_4} {V : Type u_5} [inst : Ring K] [HasRankNullity.{u_5, u_4} K]
  [StrongRankCondition K] [inst_3 : AddCommGroup V] [inst_4 : Module K V] {V₂ : Type u_6} [inst_5 : AddCommGroup V₂]
  [inst_6 : Module K V₂] [Module.Finite K V] (f : V →ₗ[K] V₂), finrank K ↥f.range + finrank K ↥f.ker = finrank K V
```

Ba điểm khác biệt nổi bật. Tổng có thứ tự ngược lại, hạng đứng trước, và đẳng thức có chiều ngược lại. Giả thiết về các vô hướng yếu hơn: một vành với các lớp `HasRankNullity` và `StrongRankCondition`, đúng với mọi trường và với một số vành khác. Và số chiều hữu hạn là lớp `Module.Finite`, trùng với `FiniteDimensional` khi vô hướng lấy trong một trường. Vậy `omega` hoặc `add_comm` biến định lý của Mathlib thành định lý của ta, và định lý của Mathlib bao quát nhiều trường hợp hơn. Khi một phát biểu của một cuốn sách có một dạng tổng quát trong Mathlib, một liên kết tới Mathlib theo kiểu của Chương 11 trỏ tới dạng đó.

::: check chk:fla-rank-nullity
1. Trong chứng minh thứ nhất, `have` nào tương ứng với khẳng định của A1 rằng các vectơ $T\mathbf{v}_j$ sinh ra ảnh?
2. Vì sao `rintro w ⟨v, rfl⟩` dùng được với mục tiêu `LinearMap.range T ≤ C.map T`?
3. Trong chứng minh thứ nhất, `omega` biết gì về `finrank K C`? Vì sao như vậy là đủ?
:::
