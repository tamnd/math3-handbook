---
title: Lớp, vũ trụ và những gì Lean thêm vào
source: content/F3-set-theory/11-sets-in-lean/07-stl-comparison.md
source_hash: "0e9a93e4"
translator: agent
reviewed_by: ""
---

ZFC và Lean gặp cùng một vấn đề theo hai cách. Có những tập hợp quá lớn để là đối tượng: lớp của mọi tập trong ZFC, và kiểu của mọi kiểu trong Lean.

## Lớp thực sự và vũ trụ

Trong ZFC, một lớp là một công thức, và một lớp thực sự là một lớp không phải là tập (@def:zfc-class). Lớp $V$ của mọi tập là lớp thực sự (@thm:zfc-no-universal-set), và lớp của mọi số thứ tự cũng vậy (@thm:wo-burali-forti). ZFC không có đối tượng nào cho một lớp thực sự. Một phát biểu về $V$ là một phát biểu về một công thức, và một chứng minh về mọi số thứ tự là một sơ đồ các chứng minh.

Lean thay các lớp thực sự bằng các vũ trụ của @def:stl-universe-level. Tập hợp mọi kiểu của `Type 0` là một đối tượng, chính `Type 0`, nhưng nó nằm ở tầng cao hơn một bậc, trong `Type 1`. Các số thứ tự của `Type 0` tạo thành kiểu `Ordinal.{0}`, cũng nằm trong `Type 1`, và @prop:stl-not-small nói rằng nó không thể đi xuống `Type 0`. Bằng cách này nghịch lý Burali-Forti và nghịch lý Russell trở thành các sự kiện về các tầng.

```lean
open ZFClass in
example : (Set.univ : ZFClass.{0}) ᶜ∉ Set.univ := ZFClass.univ_notCMem_univ
example : Type 1 := Type 0
example (x : ZFSet.{0}) : ZFClass.{0} := {y | y ∈ x}
example : ¬ Small.{0} Ordinal.{0} := not_small_ordinal
example : Cardinal.IsInaccessible Cardinal.univ.{0, 1} := Cardinal.IsInaccessible.univ
```

Ví dụ thứ ba tạo một lớp từ mỗi tập của `ZFSet`, lớp các phần tử của nó, như trong ZFC. Ví dụ cuối nhìn vào bản số của `Cardinal.{0}`, được xem trong `Cardinal.{1}`. Mathlib chứng minh rằng bản số này không đạt tới được, theo nghĩa của @def:cum-inaccessible. Theo Mục 10.5, ZFC không chứng minh được rằng có một bản số không đạt tới được, nếu ZFC phi mâu thuẫn. Vậy Lean cùng với Mathlib chứng minh một phát biểu về các bản số mà ZFC không chứng minh. Ở đây ta không so sánh hai hệ thống thêm nữa, vì điều đó cần một nghiên cứu cẩn thận về logic của Lean, và cuốn sách này không có nguồn nào cho việc đó.

## Những gì các kiểu che đi và những gì chúng cho thấy

Các kiểu che đi một số câu hỏi của ZFC. Trong ZFC, $3 \in 4$ đúng và $3 \in \pi$ có một câu trả lời phụ thuộc vào cách mã hóa các số thực. Trong Lean, không câu hỏi nào trong hai câu này viết ra được, vì `3 : ℕ` và `π : ℝ` không phải là các tập. Phần lớn toán học không cần những câu hỏi này, và các kiểu giữ chúng tránh xa.

Các kiểu cũng cho thấy một số cấu trúc mà ZFC để ngầm. Mỗi đối tượng của Lean mang theo kiểu của nó, nên một hàm, một tập và một số không bao giờ bị lẫn với nhau. Bản số của một kiểu được định nghĩa cho mọi kiểu cùng một lúc, bằng một thương, trong khi Chương 6 cần tiên đề chọn để chọn một số thứ tự đầu cho mỗi tập. Khi một phát biểu thực sự cần các tập của ZFC, như trong Chương 1, 2 và 10, mô hình `ZFSet` của Mục 11.5 có sẵn ở đó.

Hai nền tảng thống nhất với nhau về toán học của tập sách này. Mỗi định lý của Chương 3 đến 9 mà các mục Lean đã phát biểu, từ phép so sánh các thứ tự tốt đến định lý König, đều đúng trong Mathlib dưới dạng của chương này.

::: check chk:stl-comparison
1. Đối tượng nào của Lean đóng vai trò của lớp thực sự gồm mọi số thứ tự của `Type 0`?
2. Vì sao Lean không thể tạo phát biểu `3 ∈ π`?
3. `Cardinal.IsInaccessible.univ` nói gì, bằng lời?
:::
