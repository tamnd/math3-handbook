---
title: Tóm tắt
source: content/F4-formal-mathematics/03-tactic-and-term-proofs/summary.md
source_hash: "e620f39d"
translator: agent
reviewed_by: ""
---

- Một trạng thái tactic là một danh sách các mục tiêu, mỗi mục tiêu gồm một ngữ cảnh các giả thiết và một kiểu đích (@def:tac-tactic-state). Một tactic tác động lên mục tiêu đầu tiên. Nó có thể đóng mục tiêu, thay đổi nó, hoặc tách nó thành nhiều mục tiêu.
- Mỗi mục tiêu là một lỗ trong một hạng thức chưa hoàn thành. Một chứng minh bằng tactic lấp các lỗ, và khi không còn mục tiêu nào, hạng thức là hạng thức chứng minh (@def:tac-proof-term, @def:tac-tactic-proof). `#print` cho thấy nó.
- Mỗi tactic cơ bản viết một mẩu hạng thức nhỏ. `intro` viết một `fun`, `apply` một phép áp dụng, còn `constructor` và `use` một hàm tạo. `obtain` viết các hàm khử, `left` và `right` các phép nhúng của `∨`, và `exfalso` phép khử của `False`. `by_contra` viết một chứng minh bằng phản chứng, và `induction` viết hàm đệ quy nguyên thủy.
- Một chứng minh bằng hạng thức viết trực tiếp hạng thức, với hàm tạo vô danh, `fun` có mẫu, `match`, `▸`, `have` và `show ... from` (@def:tac-term-proof). Một khối `by` có thể lấp một phần của hạng thức, còn `exact` và `refine` đặt hạng thức vào một chứng minh bằng tactic.
- `show_term` in ra hạng thức mà một khối tactic dựng nên, còn `exact?` và `apply?` tìm trong thư viện một bổ đề đóng được mục tiêu.
- Đẳng thức là kiểu quy nạp `Eq` với hàm tạo duy nhất `Eq.refl`. Một phép viết lại trừu tượng hóa mục tiêu thành một motive, và hạng thức của nó là `Eq.mpr (congrArg P h)` áp dụng vào một chứng minh của mục tiêu mới (@prop:tac-rw-is-eq-rec). `funext`, `ext`, `congr` và `calc` là các công cụ khác cho phương trình.
- Một chứng minh dài có cấu trúc nhờ `have` và `suffices`, các dấu chấm tập trung, `case`, `all_goals` và `<;>`, cùng tên cho các giả thiết mà nó dùng về sau.
- Sự tinh chế biến văn bản mã nguồn thành một hạng thức, và nó chạy các tactic (@def:tac-elaboration). Nhân kiểm tra kiểm tra hạng thức và so sánh kiểu của nó với mệnh đề (@def:tac-proof-kernel). Vậy không cần tin các tactic: đây là tiêu chuẩn de Bruijn (@rem:tac-de-bruijn). Bộ máy của @alg:tac-goal-engine cho thấy điều đó bằng Go.
- Lean tin ba tiên đề: `propext`, `Quot.sound` và `Classical.choice` (@def:tac-standard-axioms). Luật bài trung là một định lý của chúng (@prop:tac-em-from-choice). `#print axioms` liệt kê các tiên đề mà một định lý dùng, và một chứng minh bằng `native_decide` thêm một tiên đề tin vào trình biên dịch.
