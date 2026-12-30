---
title: Một sàng trong Lean
source: content/F10-topos-theory/12-topos-mathlib/01-tmlb-opening.md
source_hash: "b2796154"
translator: agent
reviewed_by: ""
---

Mục này cố định các quy ước của chương và nêu tên các tệp của Mathlib mà chương đọc. Sau đó mục này đọc định nghĩa đầu tiên của chủ đề, định nghĩa sàng, và phép kéo lùi của nó.

## Commit và ký hiệu

Thư viện thay đổi mỗi tuần, và một tên có thể chuyển chỗ hoặc đổi khác. Vì vậy mỗi sự kiện trong chương này mang theo một phiên bản: Mathlib tại commit `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`, ngày 16 tháng 11 năm 2026, với Lean 4.36.0 [@mathlib2026]. Mỗi đoạn mã hoặc trích mã nguồn tại commit đó, đã bỏ các chú thích và các thuộc tính, hoặc là một đoạn mã thử mà máy thử nghiệm của chúng tôi đã biên dịch với commit đó. Các đoạn mã của Mục 12.4 cũng bỏ thân của bốn khai báo. Mỗi đoạn mã thử cần dòng `open CategoryTheory` và tên các vũ trụ của nó, chẳng hạn `universe u v`, và các đoạn mã bỏ qua các dòng này. Một đường dẫn như `Sites/Sheaf.lean` là tương đối so với thư mục `Mathlib/CategoryTheory`.

Từ F6 Chương 13 bạn cần ký hiệu của Mathlib cho phạm trù (@sec:ctml-categories). Tập sách F4 dạy chính ngôn ngữ Lean. Một [[category|phạm trù]] là một kiểu `C : Type u` cùng một thể hiện `[Category.{v} C]`. Vậy các vật sống trong vũ trụ `u`, và mỗi kiểu cấu xạ `X ⟶ Y` sống trong `v`. Cấu xạ đồng nhất là `𝟙 X`, một hàm tử là `F : C ⥤ D`, và phạm trù đối là `Cᵒᵖ`. Một [[presheaf|tiền bó]] các kiểu là một [[functor|hàm tử]] `Cᵒᵖ ⥤ Type w`. Phép hợp thành là chỗ duy nhất mà hai cách ký hiệu khác nhau. Mathlib viết `f ≫ g` cho “trước là `f`, rồi đến `g`”. Tập sách này viết $fg$ cho “trước là $g$, rồi đến $f$” (@sec:pshf-varying-sets). Vậy hợp thành $fg$ của sách này là `g ≫ f` trong Lean. Mỗi công thức của chương này đảo thứ tự khi nó chuyển từ giấy sang Lean.

## Các tệp

@fig:tmlb-import-graph cho thấy các tệp mà chương này đọc. Một mũi tên từ một tệp đến một tệp khác nghĩa là tệp thứ hai nhập tệp thứ nhất, trực tiếp hoặc qua các tệp khác. Các sàng đứng đầu, rồi đến các tôpô và các bó. Phép bó hóa cần các bó. Bộ phân loại của các bó, trong `Topos/Sheaf.lean`, cần phần lớn các tệp khác.

::: figure fig:tmlb-import-graph {fig=f10-tmlb-import-graph width=0.95}
Các tệp của Mathlib mà chương này đọc. Các đường dẫn là tương đối so với `Mathlib/CategoryTheory/Sites`, nhưng hai tệp có màu là tương đối so với `Mathlib/CategoryTheory`. Một mũi tên đi từ một tệp đến một tệp phụ thuộc vào nó. Hình chỉ vẽ các mũi tên không suy ra được từ các mũi tên khác. Tệp của bộ phân loại vật con không phụ thuộc vào các site. Tệp `Topos/Sheaf.lean` nối hai nhánh này lại.
:::

## Tiền sàng và sàng

Một [[sieve|sàng]] trên $c$ là một tập các mũi tên vào $c$ đóng với phép hợp thành bên phải (@def:pshf-sieve). Mathlib dựng khái niệm này trong hai bước. Một tiền sàng là một vị từ trên các mũi tên vào `X`: với mỗi vật `Y`, một mệnh đề cho mỗi mũi tên `Y ⟶ X`.

```lean
def Presieve (X : C) :=
  ∀ ⦃Y⦄, (Y ⟶ X) → Prop
deriving CompleteLattice, Inhabited
```

Một tiền sàng là một họ mũi tên vào `X` không kèm điều kiện đóng nào, chẳng hạn một họ phủ của một cơ sở (@def:gtop-pretopology). Các mũi tên của `Y ⟶ X` lập thành một kiểu, và một vị từ trên một kiểu cũng chính là một tập con. Vậy một tiền sàng trên `X` là một tập các mũi tên vào `X`. Thứ tự là phép bao hàm, và `deriving CompleteLattice` cho giao và hợp của mỗi họ tiền sàng. Một sàng thêm điều kiện đóng.

```lean
structure Sieve {C : Type u₁} [Category.{v₁} C] (X : C) where
  arrows : Presieve X
  downward_closed : ∀ {Y Z f} (_ : arrows f) (g : Z ⟶ Y), arrows (g ≫ f)
```

Trường `downward_closed` nói rằng: nếu `f : Y ⟶ X` nằm trong sàng và `g : Z ⟶ Y`, thì `g ≫ f` nằm trong sàng. Trong ký hiệu của sách này, từ $f \in S$ suy ra $fg \in S$. Đây là điều kiện của @def:pshf-sieve, với hợp thành viết theo thứ tự của Lean. Một phép ép kiểu cho phép bạn viết `S f` thay cho `S.arrows f`. Hai sàng có cùng các mũi tên thì bằng nhau, vì trường thứ hai là một chứng minh, và hai chứng minh của một mệnh đề thì bằng nhau. Vậy một hạng thức của `Sieve X` cũng chính là một sàng trên `X` theo nghĩa của Chương 1.

Ở đây Mathlib không đòi hỏi một [[small-category|phạm trù nhỏ]]. Các sàng trên `X` lập thành một kiểu trong vũ trụ `max u₁ v₁`, và điều này không làm thay đổi định nghĩa. Kích thước chỉ xuất hiện về sau, khi một phép dựng lấy một đối giới hạn trên các sàng phủ (Mục 12.3).

## Phép kéo lùi

Với $f \colon d \to c$, kéo lùi của một sàng $S$ trên $c$ là $f^* S = \{ g : fg \in S \}$ (@def:pshf-sieve). Trong Lean, điều kiện $fg \in S$ được viết là `S (g ≫ f)`.

```lean
def pullback (h : Y ⟶ X) (S : Sieve X) : Sieve Y where
  arrows _ sl := S (sl ≫ h)
  downward_closed g := by simp [g]
```

Việc thuộc `S.pullback h`, khi mở định nghĩa, chính là việc thuộc `S`, không cần bước chứng minh nào. Lean chấp nhận `Iff.rfl` làm chứng minh của `S.pullback f g ↔ S (g ≫ f)`, nên hai vế bằng nhau theo định nghĩa. Trường thứ hai gọi `simp`, tactic này dùng tính kết hợp `(k ≫ g) ≫ h = k ≫ (g ≫ h)` rồi dùng tính đóng của `S`.

Kéo lùi của sàng cực đại là sàng cực đại (@sec:pshf-sieves). Chứng minh trong Mathlib chỉ có một dòng.

```lean
theorem pullback_top {f : Y ⟶ X} : (⊤ : Sieve X).pullback f = ⊤ :=
  top_unique fun _ _ => id
```

Bổ đề `top_unique` đúng trong mỗi thứ tự bộ phận có phần tử lớn nhất: từ `⊤ ≤ a` nó cho `a = ⊤`. Vậy chứng minh phải cho `⊤ ≤ (⊤ : Sieve X).pullback f`. Điều này nói rằng: với mỗi `Y`, mỗi mũi tên `g` vào nguồn của `f`, và mỗi chứng minh của `⊤ g`, có một chứng minh của `(⊤.pullback f) g`. Theo định nghĩa của `pullback`, mệnh đề thứ hai là `⊤ (g ≫ f)`. Cả hai đều là mệnh đề `True`, nên hàm đồng nhất `id` biến chứng minh thứ nhất thành chứng minh thứ hai. Chứng minh ngắn vì Lean tự mở các định nghĩa. Mathlib cũng có `pullback_id` và `pullback_comp`, đó là các quy tắc $1^* S = S$ và $(fg)^* S = g^* (f^* S)$ của @prop:gtop-sieve-pullback.

::: example ex:tmlb-pullback (Phép kéo lùi trong năm dòng)
Bạn có thể tự viết phép kéo lùi và so sánh nó với thư viện. Đoạn mã thử dưới đây định nghĩa `pull` và chứng minh rằng nó là `Sieve.pullback`, bằng `rfl`.

```lean
def pull {X Y : C} (f : Y ⟶ X) (S : Sieve X) : Sieve Y where
  arrows _ g := S.arrows (g ≫ f)
  downward_closed {_ _ g} h k := by
    simpa using S.downward_closed h k

example {X Y : C} (f : Y ⟶ X) (S : Sieve X) : pull f S = S.pullback f := rfl
```

Chứng minh tính đóng nhận `h`, một chứng minh rằng `g ≫ f` nằm trong `S`, và một mũi tên `k`. Trường của `S` cho `k ≫ (g ≫ f)` nằm trong `S`, và `simpa` chuyển dấu ngoặc thành `(k ≫ g) ≫ f`. Lean chấp nhận `rfl` vì hai định nghĩa có cùng các mũi tên, và các trường thứ hai là các chứng minh.
:::

::: check chk:tmlb-opening
Cho `S : Sieve X`, cho `f : Y ⟶ X` với `S f`, và cho `g : Z ⟶ Y`. Hãy viết hạng thức chứng minh `S (g ≫ f)`. Ký hiệu `g ≫ f` là hợp thành nào của sách này?
:::
