---
title: Cấu trúc, lớp và thể hiện
source: content/F4-formal-mathematics/04-structures-and-classes/index.md
source_hash: "a9ebc9d9"
translator: agent
reviewed_by: ""
---

Trong A1, một không gian vectơ là một tập với hai phép toán và tám tiên đề. Trong Mathlib, nó là một cấu trúc: một giá trị chứa các phép toán và các chứng minh của các tiên đề trong các trường của nó. Lean tự tìm các cấu trúc này cho bạn. Khi bạn viết `u + v` cho hai vectơ của `Fin 3 → ℝ`, Lean tra phép cộng trong một bảng các thể hiện, và khi một bổ đề về không gian vectơ cần `Module ℝ (Fin 3 → ℝ)`, Lean dựng nó từ những mảnh nhỏ hơn. @fig:cls-opening cho thấy một phần các lớp mà Mathlib dùng cho đại số.

::: figure fig:cls-opening {fig=f4-cls-opening width=1.0}
Một phần của hệ thống cấp bậc đại số của Mathlib. Một mũi tên liền đi từ một lớp tới một lớp mở rộng nó, và một số lớp ở giữa được lược bỏ. Các mũi tên nét đứt cho thấy `Module R M` cần `Semiring R` và `AddCommMonoid M` làm đối số. Bên phải là tám tiên đề của không gian vectơ trong A1, mỗi tiên đề kèm bổ đề Mathlib phát biểu nó.
:::

Chương này bắt đầu với các cấu trúc, tức các bản ghi của Lean, và với các kiểu con, gắn một chứng minh vào một giá trị. Mục 4.3 biến một cấu trúc thành một lớp, và Mục 4.4 nói Lean tìm các thể hiện của lớp như thế nào, và vì sao hai cách tìm cùng một thể hiện phải cho cùng một kết quả. Mục 4.5 đọc hệ thống cấp bậc trong hình, và so sánh `Module` với các tiên đề của A1. Hai mục cuối bàn về hai họ lớp mà bạn gặp trong mọi chứng minh: các phép ép kiểu, đưa một số từ `ℕ` sang `ℝ`, và các mệnh đề quyết định được, mà một chương trình có thể kiểm tra.

## Mục tiêu

Học xong chương này, bạn có thể:

- định nghĩa một cấu trúc có dữ liệu và chứng minh, dựng các giá trị của nó và dùng các phép chiếu của nó;
- dùng một kiểu con, và nói khi nào Mathlib đóng gói một ánh xạ cùng các chứng minh của nó;
- định nghĩa một lớp và các thể hiện của nó, và viết một hàm nhận một đối số thể hiện;
- đọc đầu ra của `#synth`, và giải thích Lean tìm một thể hiện như thế nào và một hình thoi là gì;
- đọc các trường của `Group` và `Module`, và đối chiếu chúng với các tiên đề của A3 và A1;
- chuyển giữa `ℕ`, `ℤ`, `ℚ` và `ℝ` bằng các phép ép kiểu, và rút gọn các phép ép kiểu bằng `push_cast` và `norm_cast`;
- nói khi nào một mệnh đề là quyết định được, và `decide` và `if` cần gì ở nó.

## Kiến thức cần có

Bạn cần Chương 2 và 3 của cuốn sách này: các kiểu quy nạp và các hàm tạo của chúng (@def:typ-inductive-type), và các chứng minh bằng tactic. Từ A1, bạn cần các tiên đề của không gian vectơ (@def:vector-space). Nhóm xuất hiện như một ví dụ; A3 trình bày lý thuyết của chúng, và ở đây bạn chỉ cần các tiên đề.
