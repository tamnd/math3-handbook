---
title: "Bài kiểm tra cột mốc"
source: content/F4-formal-mathematics/99-back/02-f4-milestone-check.md
source_hash: "5d6b9607"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này kiểm tra cột mốc của cuốn sách: bạn có thể hình thức hóa một chương của A1 từ đầu tới cuối, từ các định nghĩa tới định lý về hạng và số khuyết, theo phong cách của math3-lean. Bài có 15 câu hỏi, một hoặc hai câu cho mỗi chương. Hãy làm các câu hỏi cần Lean trong một dự án có Mathlib tại điểm ghim của sách, và làm các câu khác bằng bút chì. Hầu hết mọi người cần khoảng 90 phút. Đáp án nằm trong @sec:f4-milestone-answers, và mỗi đáp án nêu tên các mục cần đọc lại.

## Ngôn ngữ

1. Đặt con trỏ sau dòng `intro x hx` trong một chứng minh của mục tiêu `∀ x : ℕ, x > 0 → x ≠ 0`. Hãy ghi lại những gì khung infoview cho thấy. Tactic nào viết một `fun` vào hạng thức chứng minh?
2. Lean chấp nhận `example (n : ℕ) : n + 0 = n := rfl`, nhưng từ chối `example (n : ℕ) : 0 + n = n := rfl`. Hãy nói vì sao.
3. Hãy viết kiểu `¬p` dưới dạng một kiểu hàm. Sau đó cho một chứng minh bằng hạng thức của `p → ¬¬p`, không dùng tactic nào.
4. Hãy chứng minh `∀ (p q : Prop), p ∧ q → q ∧ p` hai lần: một lần với các tactic `intro`, `obtain` và `exact`, và một lần dưới dạng một hạng thức.
5. Các ánh xạ tuyến tính `V →ₗ[K] W` của Mathlib được đóng gói (bundled), nhưng `Continuous f` là một tính chất của một hàm. Hãy nói “đóng gói” có nghĩa gì ở đây, và vì sao Mathlib đóng gói các ánh xạ tuyến tính. Đối số `[Module K V]` trong ngoặc vuông yêu cầu Lean làm gì?

## Thư viện

6. Hãy đoán tên trong Mathlib của các phát biểu `a < b → a ≤ b` và `a + b = b + a`. Với `h : a < b`, `h.le` là viết tắt của gì, và vì sao Lean tìm ra nó?
7. Hãy viết một mẫu Loogle tìm phát biểu “ảnh của một hợp là hợp của các ảnh”. Hãy nêu tên bổ đề mà nó tìm được.
8. Hãy nêu một tactic đóng mỗi mục tiêu sau. Không dùng `exact?`.
    1. `(a + b) ^ 2 = a ^ 2 + 2 * a * b + b ^ 2`, với `a b : ℝ`
    2. `n - 1 ≥ 2`, với `n : ℕ` và `h : n ≥ 3`
    3. `x + y < 5`, với `x y : ℝ`, `h1 : x ≤ 2` và `h2 : y < 3`
    4. `Nat.Prime 97`
    5. `0 < x ^ 2 + 1`, với `x : ℝ`
9. Với mục tiêu 3 của câu 8, hãy cho chứng chỉ mà `linarith` tìm được: các hệ số của các giả thiết và của mục tiêu phủ định, và mâu thuẫn mà chúng cho.
10. Hãy chứng minh trong Lean rằng `f ⁻¹' (s ∩ t) = f ⁻¹' s ∩ f ⁻¹' t` với `f : α → β` và `s t : Set β`, dùng `ext` và không dùng `simp`.
11. Một hàm trên một kiểu thương được tạo bằng `Quotient.lift`. Lean yêu cầu chứng minh gì, và vì sao? Tiên đề nào của Lean đứng sau `Quotient.sound`?

## Một chương được hình thức hóa

12. Một người đọc phát biểu định lý về hạng và số khuyết trong Lean cho `T : V →ₗ[K] W` và quên giả thiết `[FiniteDimensional K V]`. Hãy cho một không gian `V` và một ánh xạ `T` mà với chúng phát biểu sai. Vì sao bộ kiểm tra không tìm ra lỗi này khi chứng minh là `sorry`?
13. Hãy chứng minh trong Lean rằng mỗi ánh xạ tuyến tính `T : (Fin 3 → ℝ) →ₗ[ℝ] (Fin 2 → ℝ)` có `1 ≤ Module.finrank ℝ (LinearMap.ker T)`. Hãy dùng định lý về hạng và số khuyết của Mathlib, `LinearMap.finrank_range_add_finrank_ker`, và cận `Submodule.finrank_le` trên một không gian con.

## Các dự án lớn

14. Một bản thiết kế có năm nút. Nút B dùng A, nút C dùng A, nút D dùng B và C, và nút E dùng D. Các nút A và B đã được chứng minh. Hãy cho một thứ tự tô pô của các nút, và nói những nút nào sẵn sàng. Bây giờ hai người có thể làm việc cùng lúc không?
15. Một định lý của math3-lean mang `@[book "thm:fla-rank-nullity"]`. Thuộc tính làm gì, và `bookexport` ghi gì cho nó? Công cụ `checkaxioms` từ chối định lý sau một thay đổi. Hãy nêu ba tiên đề mà nó chấp nhận, và cho hai nguyên nhân của việc từ chối.

## Bắt đầu từ đâu

Nếu bạn làm đúng từ 12 câu trở lên, bạn đã đạt cột mốc. Hãy hình thức hóa một chương của một tập khác mà bạn biết, theo cùng cách như Chương 9: lập kế hoạch các phát biểu, phát biểu chúng với `sorry`, đọc mỗi phát biểu đối chiếu với sách, rồi chứng minh chúng. Nếu bạn làm sai một câu, hãy đọc các mục mà đáp án của câu đó nêu tên, và làm lại câu hỏi.
