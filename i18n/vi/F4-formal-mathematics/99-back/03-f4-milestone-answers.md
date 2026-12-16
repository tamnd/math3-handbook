---
title: "Đáp án bài kiểm tra cột mốc"
source: content/F4-formal-mathematics/99-back/03-f4-milestone-answers.md
source_hash: "f1addb6f"
translator: agent
reviewed_by: ""
---

Đây là đáp án của @sec:f4-milestone-check. Các đáp án bằng Lean đã được kiểm tra tại điểm ghim của sách. Sau mỗi đáp án, phần trong ngoặc nêu tên các mục cần đọc lại. Một chứng minh khác mà Lean chấp nhận cũng đúng.

## Ngôn ngữ

1. Khung infoview cho thấy ngữ cảnh `x : ℕ` và `hx : x > 0`, rồi dấu chữ T ngang và đích: `⊢ x ≠ 0`. Tactic `intro` viết một `fun` vào hạng thức chứng minh, mỗi tên một `fun`. (@sec:ide-infoview và @sec:tac-basic.)
2. Phép cộng trên `ℕ` được định nghĩa bằng đệ quy theo đối số thứ hai, nên `n + 0` tính ra `n`, và hai vế bằng nhau theo định nghĩa. Hạng thức `0 + n` không tính được, vì `n` là một biến và phép đệ quy không thể đi một bước trên nó. Vậy `0 + n = n` cần một chứng minh bằng quy nạp, như `Nat.zero_add`. (@sec:typ-recursion và @sec:typ-defeq.)
3. Kiểu `¬p` là `p → False`. Một chứng minh bằng hạng thức của `p → ¬¬p` là `fun hp hnp => hnp hp`: nó nhận một chứng minh `hp : p` và một chứng minh `hnp : p → False`, và áp dụng `hnp` cho `hp` để được một hạng thức của `False`. (@sec:typ-propositions và @sec:tac-terms.)
4. Đây là hai chứng minh.

    ```lean
    example : ∀ (p q : Prop), p ∧ q → q ∧ p := by
      intro p q h
      obtain ⟨hp, hq⟩ := h
      exact ⟨hq, hp⟩

    example : ∀ (p q : Prop), p ∧ q → q ∧ p :=
      fun _ _ ⟨hp, hq⟩ => ⟨hq, hp⟩
    ```

    Hạng thức này là hạng thức chứng minh mà các tactic dựng, được viết bằng tay. (@sec:tac-basic, @sec:tac-terms và @sec:tac-translate.)
5. Một ánh xạ tuyến tính đóng gói là một giá trị của một cấu trúc chứa hàm và các chứng minh của hai luật. Mathlib đóng gói các ánh xạ mà nó hay hợp thành. Khi đó `f.comp g` và `f + g` lại là các ánh xạ đóng gói, với các chứng minh được làm một lần trong thư viện, và một bổ đề nhận một đối số ở chỗ dạng không đóng gói cần hai. Đối số `[Module K V]` yêu cầu Lean tìm một thể hiện của lớp `Module K V` bằng tìm kiếm thể hiện. (@sec:cls-subtypes, @sec:cls-classes và @sec:cls-search.)

## Thư viện

6. Các tên là `le_of_lt` và `add_comm`: kết luận đứng trước, rồi đến `_of_` và giả thiết. Hạng thức `h.le` là viết tắt của `LT.lt.le h`. Đầu của kiểu của `h` là `LT.lt`, nên ký hiệu chấm tìm `le` trong không gian tên `LT.lt`, và Mathlib đặt `le_of_lt` ở đó dưới tên `LT.lt.le`. (@sec:mlib-naming và @sec:mlib-namespaces.)
7. Truy vấn `⊢ ?f '' (?s ∪ ?t) = ?f '' ?s ∪ ?f '' ?t` tìm kết luận này, với cùng ánh xạ và cùng các tập ở mọi chỗ. Trong các câu trả lời của nó có `Set.image_union`. Hãy kiểm tra tên bằng `#check` trong dự án của bạn. (@sec:srch-pattern và @sec:srch-guess.)
8. Các tactic sau đóng năm mục tiêu. (@sec:auto-numbers, @sec:auto-algebra và @sec:auto-inequalities.)
    1. `ring`, vì hai vế có cùng dạng chuẩn tắc trong một vành giao hoán.
    2. `omega`, tactic biết phép trừ của `ℕ`.
    3. `linarith`.
    4. `norm_num`.
    5. `positivity`.
9. Mục tiêu phủ định là $x + y \ge 5$. Cộng $1$ lần $2 - x \ge 0$, $1$ lần $3 - y > 0$ và $1$ lần $x + y - 5 \ge 0$. Tổng là $0 > 0$, một mâu thuẫn. Vậy các hệ số là $1$, $1$ và $1$. (@sec:auto-inequalities.)
10. Một nghịch ảnh được định nghĩa bằng quan hệ thuộc của `f x`, nên cả hai vế của quan hệ thuộc là các cặp của cùng hai chứng minh.

    ```lean
    example {α β : Type*} (f : α → β) (s t : Set β) :
        f ⁻¹' (s ∩ t) = f ⁻¹' s ∩ f ⁻¹' t := by
      ext x
      constructor
      · intro h
        exact ⟨h.1, h.2⟩
      · rintro ⟨hs, ht⟩
        exact ⟨hs, ht⟩
    ```

    (@sec:sfq-sets và @sec:sfq-images.)
11. Lean yêu cầu một chứng minh rằng hàm có cùng giá trị trên hai phần tử có quan hệ với nhau. Không có nó, giá trị trên một lớp sẽ phụ thuộc vào phần tử mà ta chọn từ lớp đó, và hàm sẽ không được định nghĩa tốt. `Quotient.sound` đến từ `Quot.sound`, một trong ba tiên đề của Lean. (@sec:sfq-quotients và @sec:tac-kernel.)

## Một chương được hình thức hóa

12. Lấy `V` là tích `K × (ℕ → K)`, có số chiều vô hạn, và `T` là phép chiếu lên thừa số thứ hai. Trong Mathlib, `Module.finrank` bằng $0$ với một không gian có số chiều vô hạn. Hạt nhân `K × {0}` có `finrank` bằng $1$, ảnh `ℕ → K` có `finrank` bằng $0$, và `V` có `finrank` bằng $0$, nên phát biểu nói rằng $0 = 1 + 0$. Bộ kiểm tra chấp nhận mỗi phát biểu có chứng minh là `sorry`, dù đúng hay sai. Chỉ một người đọc so sánh phát biểu với A1 mới tìm ra lỗi. (@sec:fla-plan và @sec:fla-dimension.)
13. Định lý của Mathlib cho `finrank (range T) + finrank (ker T) = 3`. Ảnh là một không gian con của `Fin 2 → ℝ`, nên `Submodule.finrank_le` chặn `finrank` của nó bởi 2. Sau đó `omega` hoàn tất.

    ```lean
    example (T : (Fin 3 → ℝ) →ₗ[ℝ] (Fin 2 → ℝ)) :
        1 ≤ Module.finrank ℝ (LinearMap.ker T) := by
      have h := LinearMap.finrank_range_add_finrank_ker T
      have h2 := Submodule.finrank_le (LinearMap.range T)
      simp only [Module.finrank_fin_fun] at h h2
      omega
    ```

    Vậy hạt nhân không bằng không, và không ánh xạ tuyến tính nào từ $\mathbb{R}^3$ vào $\mathbb{R}^2$ là đơn ánh. (@sec:fla-rank-nullity và @sec:fla-corollaries.)

## Các dự án lớn

14. Một thứ tự tô pô là A, B, C, D, E. Nút C sẵn sàng, vì nó chỉ dùng A, và A đã được chứng minh. Các nút D và E chưa sẵn sàng, vì D dùng C và E dùng D. Vậy chỉ có một nút sẵn sàng, và bây giờ chỉ một người có thể làm việc. Khi C được chứng minh, D sẵn sàng. (@sec:blue-blueprint.)
15. Thuộc tính liên kết khai báo với nhãn `thm:fla-rank-nullity` của sổ tay, và kiểm tra rằng nhãn có dạng `kind:slug`. `bookexport` ghi một mục với nhãn, tên, tệp, các dòng, phát biểu, các tiên đề, loại và trạng thái. `checkaxioms` chỉ chấp nhận `propext`, `Classical.choice` và `Quot.sound`. Một `sorry` trong chứng minh thêm `sorryAx`, và một chứng minh bằng `native_decide` thêm một tiên đề tin vào trình biên dịch. Mỗi điều đó làm `checkaxioms` từ chối định lý. (@sec:m3l-attribute và @sec:m3l-checks.)
