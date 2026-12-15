---
title: Tóm tắt
source: content/F4-formal-mathematics/02-terms-and-types/summary.md
source_hash: "2052849b"
translator: agent
reviewed_by: ""
---

- Mỗi hạng thức của Lean có một kiểu, và `#check` cho thấy kiểu đó (@def:typ-typed-term). Một kiểu không phải là một tập hợp: `3 : ℕ` là một phán đoán, không phải một mệnh đề. Chữ số của các kiểu khác nhau là các hạng thức khác nhau, và một phép ép kiểu `↑` chuyển một hạng thức sang một kiểu khác.
- Một hàm kiểu `α → β` được viết là `fun x => t` và được áp dụng bằng cách viết nó trước đối số của nó (@def:typ-function-type). Một hàm hai đối số có kiểu `α → β → γ`, đọc là `α → (β → γ)`.
- Trong một kiểu hàm phụ thuộc `(x : α) → β x`, kiểu của giá trị phụ thuộc vào đối số (@def:typ-dependent-function-type). `∀ x, P x` là một kiểu như vậy, với các chứng minh làm giá trị. Các đối số trong ngoặc nhọn là đối số ẩn, và Lean tìm chúng bằng phép hợp nhất.
- Các kiểu nằm trong các vũ trụ: `Prop : Type`, `Type : Type 1`, và cứ thế (@def:typ-universe). Không có kiểu của mọi kiểu, vì một lý thuyết kiểu có `U : U` là mâu thuẫn (@prop:typ-no-type-in-type).
- Một mệnh đề là một kiểu trong `Prop`, và một chứng minh của nó là một hạng thức của kiểu đó (@def:typ-propositions-as-types). Phép kéo theo và `∀` là các kiểu hàm, `∧` và `∃` là các cặp, `∨` có hai hàm tạo, `False` không có hàm tạo nào, và `¬p` là `p → False`. Hai chứng minh bất kỳ của một mệnh đề đều bằng nhau (@prop:typ-proof-irrelevance).
- Kiểm tra một chứng minh là tính kiểu của một hạng thức, bằng một quy tắc cho mỗi dạng hạng thức (@alg:typ-type-check).
- Một kiểu quy nạp được cho bởi các hàm tạo của nó, và các hạng thức của nó là các cây hữu hạn gồm các hàm tạo (@def:typ-inductive-type). `ℕ`, `List`, `Option`, `Or`, `And`, `False`, `Exists` và `Eq` là các kiểu quy nạp. Các hàm đi ra từ chúng được định nghĩa bằng cách xét trường hợp.
- Hàm đệ quy nguyên thủy của một kiểu quy nạp cho mọi phép đệ quy cấu trúc trên kiểu đó (@def:typ-recursor). Với `ℕ` nó là định lý đệ quy của F1, và hàm mà nó cho là duy nhất (@thm:typ-nat-rec). Quy nạp là đệ quy vào `Prop`. Một phép đệ quy không có tính cấu trúc cần một độ đo giảm dần.
- Hai hạng thức bằng nhau theo định nghĩa khi phép tính đưa chúng về cùng một hạng thức, và khi đó `rfl` chứng minh phương trình giữa chúng (@def:typ-definitional-equality). `n + 0 = n` đúng nhờ tính toán, nhưng `0 + n = n` cần quy nạp (@prop:typ-zero-add).
