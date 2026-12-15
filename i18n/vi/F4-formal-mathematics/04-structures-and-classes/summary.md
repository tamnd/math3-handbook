---
title: Tóm tắt
source: content/F4-formal-mathematics/04-structures-and-classes/summary.md
source_hash: "dd8eb765"
translator: agent
reviewed_by: ""
---

- Một cấu trúc là một kiểu quy nạp với một hàm tạo duy nhất, có các đối số là các trường có tên (@def:cls-structure). Lean định nghĩa một phép chiếu cho mỗi trường. Một giá trị được viết bằng hàm tạo, bằng dấu ngoặc nhọn, hoặc bằng tên các trường, và quy tắc eta đúng theo `rfl`.
- Một trường có thể chứa một chứng minh, nên một giá trị của cấu trúc mang theo chứng minh của nó. `Rat` chứa một tử số, một mẫu số, và các chứng minh rằng phân số đã tối giản. `extends` sao chép các trường của một cấu trúc cha, và một trường chung của hai cấu trúc cha chỉ xuất hiện một lần.
- Kiểu con `{x : α // p x}` chứa một giá trị và một chứng minh rằng `p` đúng với nó (@def:cls-subtype). Một kiểu con là một kiểu, còn một tập `{x | p x}` là một vị từ.
- Một khái niệm đóng gói giữ dữ liệu và các chứng minh của nó trong một cấu trúc, như các ánh xạ tuyến tính `V →ₗ[ℝ] W` (@def:cls-bundled). Mathlib đóng gói các ánh xạ mà nó hợp thành, và để các tính chất như `Continuous f` không đóng gói.
- Một lớp kiểu là một cấu trúc mà Lean tự tìm các giá trị của nó (@def:cls-type-class). Một thể hiện là một giá trị được khai báo của một lớp (@def:cls-instance). Một đối số trong dấu ngoặc vuông được tìm bằng tìm kiếm thể hiện. Các ký hiệu như `+` và các chữ số đi qua các lớp `HAdd`, `Add` và `OfNat`.
- Tìm kiếm thể hiện nối các thể hiện thành chuỗi, coi các đối số thể hiện là các mục tiêu mới, và quay lui khi một mục tiêu thất bại (@def:cls-instance-search, @alg:cls-instance-search). `#synth` cho thấy kết quả. Hai con đường tới một thể hiện tạo thành một hình thoi, và Mathlib làm cho hai giá trị bằng nhau theo `rfl`.
- Hệ thống cấp bậc đại số là một đồ thị các lớp nối với nhau bằng `extends` (@def:cls-algebraic-hierarchy). `Group.ofLeftAxioms` tạo một nhóm từ ba tiên đề (@prop:cls-group-from-monoid). `Module K V` cùng `Field K` và `AddCommGroup V` cho tám tiên đề của một không gian vectơ (@prop:cls-module-is-vector-space).
- Một phép ép kiểu là một hàm mà Lean chèn vào và hiển thị là `↑` (@def:cls-coercion). Các phép ép kiểu `Nat.cast`, `Int.cast` và `Rat.cast` nối `ℕ`, `ℤ`, `ℚ` và `ℝ`. Chúng bảo toàn phép cộng (@prop:cls-cast-add) và các phép toán khác, điều mà `push_cast`, `norm_cast` và `exact_mod_cast` sử dụng. Chúng không bảo toàn phép trừ của `ℕ`.
- Một mệnh đề là quyết định được khi một thể hiện của `Decidable p` cho một Boolean phản ánh nó (@def:cls-decidable). `if` và `decide` cần một thể hiện như vậy. Đẳng thức của các số thực chỉ quyết định được nhờ logic cổ điển, nên một định nghĩa kiểm tra nó phải là `noncomputable`.
