---
title: Tóm tắt
source: content/F4-formal-mathematics/08-sets-functions-quotients/summary.md
source_hash: "530c60fd"
translator: agent
reviewed_by: ""
---

- Một tập hợp `s : Set α` là một vị từ trên kiểu `α` (@def:sfq-set-as-predicate), và `x ∈ s` là vị từ đó tại `x`. Hãy chứng minh các đẳng thức tập hợp bằng `ext`, rồi bằng `rintro` và các hàm dựng ẩn danh, hoặc bằng `simp` và `tauto`.
- Ảnh `f '' s` và nghịch ảnh `f ⁻¹' t` là các tập hợp được định nghĩa bằng `∃` và bằng việc `f x` thuộc tập kia. Mẫu `⟨x, hx, rfl⟩` tách ra và dựng nên việc thuộc một ảnh (@thm:sfq-image-preimage).
- `Function.Injective`, `Function.Surjective` và `Function.Bijective` là các mệnh đề. Một `Equiv` (@def:sfq-equiv) là dữ liệu: một ánh xạ, ánh xạ ngược của nó và hai chứng minh. Một ánh xạ song ánh cho một `Equiv` chỉ khi có `Classical.choice` (@thm:sfq-bijective-equiv), và kết quả là `noncomputable`.
- Một `Finset` (@def:sfq-finset) là một đa tập không lặp lại, và một đa tập là một thương của các danh sách. Các tập hữu hạn tường minh tính toán được, và chúng mang theo tổng, kích thước và nguyên lý chuồng bồ câu (@prop:sfq-pigeonhole). Một `Fintype` là một kiểu kèm một tập hữu hạn tường minh gồm mọi hạng thức của nó, còn `Set.Finite` là một mệnh đề.
- Một tập hợp trở thành một kiểu qua phép ép kiểu `↥s`, mà các hạng thức của nó là các cặp gồm một giá trị và một chứng minh của việc thuộc. Hãy phát biểu các tính chất trên một tập hợp bằng `Set.InjOn` và `Set.MapsTo`, và dùng kiểu con ở chỗ cần một kiểu.
- Một setoid (@def:sfq-setoid) cho một kiểu thương (@def:sfq-quotient-type) cùng `Quotient.mk` và `Quotient.sound`. Một hàm trên một thương là một phép nâng (@def:sfq-quotient-lift), và Lean đòi chứng minh rằng nó xác định tốt. Phép nâng là ánh xạ duy nhất có các giá trị đó trên các lớp (@thm:sfq-lift).
- Tính ngoại diên của hàm (@def:sfq-funext) là một định lý của Lean, được chứng minh từ `Quot.sound` (@prop:sfq-funext-from-quot). Tính ngoại diên của mệnh đề (@def:sfq-propext) là tiên đề `propext`. `Set.ext` dùng cả hai.
