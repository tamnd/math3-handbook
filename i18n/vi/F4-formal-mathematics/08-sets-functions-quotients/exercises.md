---
title: Bài tập
source: content/F4-formal-mathematics/08-sets-functions-quotients/exercises.md
source_hash: "217af249"
translator: agent
reviewed_by: ""
---

::: exercise exr:sfq-membership {level=1 lean=true}
Hãy chứng minh mỗi phát biểu hai lần: một lần bằng một hạng thức hoặc `intro`, và một lần bằng `decide` hoặc `simp` ở chỗ chúng dùng được.

```text
example : (6 : ℕ) ∈ {x : ℕ | x % 3 = 0} := sorry
example : (7 : ℕ) ∉ {x : ℕ | x % 2 = 0} := sorry
example : {x : ℕ | x < 3} ⊆ {x : ℕ | x < 5} := sorry
```
:::

::: exercise exr:sfq-set-identities {level=1 lean=true}
Với các tập hợp `s t : Set α`, hãy chứng minh `s ∩ (s ∪ t) = s` bằng `ext` và `rintro`, không dùng `simp`. Rồi chứng minh `(s ∩ t)ᶜ = sᶜ ∪ tᶜ` và `s \ t = s ∩ tᶜ` theo cách bất kỳ.
:::

::: exercise exr:sfq-finset-eval {level=1 lean=true}
Hãy đoán mỗi dòng in ra gì. Rồi chạy nó và so sánh.

```text
#eval ({5, 1, 5, 2} : Finset ℕ)
#eval ({5, 1, 5, 2} : Finset ℕ).card
#eval (Finset.range 6).filter (fun n => n % 2 = 1)
#eval ∑ i ∈ Finset.range 4, i ^ 2
#eval (Finset.univ : Finset (Fin 3))
```
:::

::: exercise exr:sfq-image-laws {level=2 lean=true}
Hãy chứng minh phần 5 của @thm:sfq-image-preimage, `f '' (s₁ ∩ s₂) ⊆ f '' s₁ ∩ f '' s₂`. Rồi chứng minh `f '' s ⊆ t ↔ s ⊆ f ⁻¹' t`, và tìm tên của nó trong Mathlib.
:::

::: exercise exr:sfq-interval-images {level=2 lean=true}
Hãy chứng minh `(fun x : ℝ => x + 1) '' Set.Icc 0 1 = Set.Icc 1 2`. Rồi chứng minh `(fun x : ℝ => x ^ 2) '' Set.Icc (-1) 1 = Set.Icc 0 1`. Với phát biểu thứ hai, đầu vào của `y` là `Real.sqrt y`, và bạn cần `Real.sq_sqrt`, `Real.sqrt_nonneg` và `Real.sqrt_le_one`.
:::

::: exercise exr:sfq-comp-injective {level=2 lean=true}
Hãy chứng minh @prop:comp-surjective của F1 trong Lean: hợp của các toàn ánh là toàn ánh. Rồi chứng minh rằng `f` là đơn ánh khi `g ∘ f` là đơn ánh, và đưa ra bằng lời một ví dụ trong đó `g ∘ f` là đơn ánh còn `g` thì không.
:::

::: exercise exr:sfq-bool-equiv {level=2 lean=true}
Hãy xây dựng một tương đương `F4.boolFin : Bool ≃ Fin 2` gửi `false` tới `0` và `true` tới `1`. Chứng minh `left_inv` bằng cách xét các trường hợp của giá trị Boole, và `right_inv` bằng `fin_cases`. Kiểm tra `F4.boolFin true` và `F4.boolFin.symm 0` bằng `#eval`.
:::

::: exercise exr:sfq-odd-sum {level=2 lean=true}
Hãy chứng minh `∑ i ∈ Finset.range n, (2 * i + 1) = n ^ 2` bằng quy nạp theo `n`.
:::

::: exercise exr:sfq-finite-set {level=2 lean=true}
Hãy chứng minh rằng tập `{n : ℕ | n ^ 2 < 50}` là hữu hạn. Trước hết, chỉ ra rằng nó là một tập con của `{n : ℕ | n < 8}`, rồi dùng `Set.Finite.subset` cùng `Set.finite_lt_nat`.
:::

::: exercise exr:sfq-subtype-injon {level=2 lean=true}
Hãy chứng minh `Set.InjOn (fun x : ℝ => x ^ 2) {x | x ≤ 0}` và `Set.MapsTo (fun x : ℝ => x ^ 2) {x | x ≤ 0} {x | 0 ≤ x}`. Rồi giải thích vì sao phát biểu thứ nhất không suy ra được từ ví dụ của Mục 8.5 mà không cần một chứng minh mới.
:::

::: exercise exr:sfq-propext {level=2 lean=true}
Hãy chứng minh `(p ∨ False) = p` với `p : Prop` bằng `propext`, và thêm một lần nữa bằng `simp`. Kiểm tra bằng `#print axioms` xem mỗi chứng minh dùng những tiên đề nào.
:::

::: exercise exr:sfq-mod-add {level=3 lean=true}
Với các định nghĩa của Mục 8.6, hãy định nghĩa `F4.Mod.add` và `F4.Mod.mul` bằng `Quotient.lift₂`. Chứng minh rằng chúng xác định tốt bằng `Int.ModEq.add` và `Int.ModEq.mul`. Rồi chứng minh `F4.Mod.add (F4.Mod.mk 5 3) (F4.Mod.mk 5 4) = F4.Mod.mk 5 2` và `F4.Mod.mul (F4.Mod.mk 5 3) (F4.Mod.mk 5 4) = F4.Mod.mk 5 2`.
:::

::: exercise exr:sfq-frac-add {level=3 lean=true}
Với các định nghĩa của Mục 8.6, hãy định nghĩa phép cộng `F4.Q.add` trên `F4.Q` theo quy tắc $\frac{a}{b} + \frac{c}{d} = \frac{ad + cb}{bd}$, và chứng minh rằng nó xác định tốt. So sánh chứng minh với chứng minh của phần 1 của @prop:rat-pair-field-ops trong F1.
:::

::: exercise exr:sfq-pigeonhole {level=3 lean=true}
(a) Cho `s : Finset ℕ` có 6 phần tử. Hãy chứng minh rằng có `x ≠ y` trong `s` với `(5 : ℤ) ∣ (x : ℤ) - y`. (b) Hãy chỉ ra rằng 5 phần tử là không đủ: chứng minh rằng không có hai phần tử khác nhau nào của `Finset.range 5` có cùng số dư modulo 5.
:::

::: exercise exr:sfq-parity-equiv {level=3 lean=true}
Với các định nghĩa của Mục 8.6, hãy xây dựng một tương đương `F4.Mod 2 ≃ Bool`. Ánh xạ tới `Bool` là một phép nâng của `fun a => decide (a % 2 = 1)`, và ánh xạ ngược gửi `false` tới lớp của `0` và `true` tới lớp của `1`. Dùng `Quotient.ind` và `Int.emod_two_eq_zero_or_one` cho `left_inv`.
:::

::: exercise exr:sfq-multiset-sum {level=3 lean=true}
(a) Hãy định nghĩa số phần tử của một đa tập, `F4.mlen : Multiset ℕ → ℕ`, là một phép nâng của `List.length`, và chứng minh `F4.mlen [3, 1, 4] = 3`. (b) Hãy chỉ ra rằng mục đầu tiên `List.head?` không xác định tốt trên các đa tập: đưa ra hai danh sách là hoán vị của nhau và có mục đầu tiên khác nhau.
:::

::: exercise exr:sfq-funext {level=4 source=avigad2024tpil lean=true}
Hãy chứng minh tính ngoại diên của hàm từ `Quot.sound` trong Lean, theo chứng minh của @prop:sfq-funext-from-quot. Phát biểu nó dưới tên `F4.funext'` cho `f g : (x : α) → β x` với `α : Type` và `β : α → Type`, và không dùng `funext` hay tactic `funext`. Kiểm tra bằng `#print axioms` rằng chứng minh của bạn chỉ dùng `Quot.sound`.
:::

::: exercise exr:sfq-cantor {level=4 source=mathlib2020 lean=true}
Hãy chứng minh @thm:cantor-power-set của F1 cho các kiểu: không hàm `f : α → Set α` nào là toàn ánh. Dùng tập `{a | a ∉ f a}`. Rồi tìm định lý đó trong Mathlib, và so sánh phát biểu của nó với phát biểu của bạn.
:::
