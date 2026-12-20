---
title: "Vũ trụ, tính phi vị từ và tính không phân biệt chứng minh"
source: content/F7-type-theory/10-universes/index.md
source_hash: "179090b7"
translator: agent
reviewed_by: ""
---

F4 đã gặp các vũ trụ của Lean dưới dạng một tháp: `Prop`, rồi `Type`, rồi `Type 1`, mỗi tầng là một hạng thức của tầng kế tiếp. F4 đã phát biểu rằng một lý thuyết kiểu có một kiểu của mọi kiểu thì không nhất quán, và để phần chứng minh lại cho tập này (@prop:typ-no-type-in-type). Chương này đưa ra chứng minh đó, và giải thích các quy tắc mà Lean dùng thay cho một kiểu của mọi kiểu (@fig:univ-opening).

::: figure fig:univ-opening {fig=f7-univ-opening width=1.0}
Các vũ trụ của Lean cùng một số kiểu của chúng. `Prop` chứa các mệnh đề, trong đó có `∀ p : Prop, p → p`, mệnh đề lượng hóa trên `Prop` mà vẫn nằm trong nó. `Type` chứa `ℕ`, `ℕ → Prop` và `Bool`. `Type 1` chứa `Type` và `∀ α : Type, α → α`, kiểu lượng hóa trên `Type` và vì thế đi lên một cấp. Mỗi vũ trụ là một hạng thức của vũ trụ ở trên nó.
:::

Gói Go `examples/F7/univ` quyết định các bất đẳng thức giữa các biểu thức cấp và chạy phép kiểm tra phép khử lớn trên các khai báo quy nạp. Nó cũng kiểm tra hạng thức của Hurkens trong bộ kiểm tra của Chương 7 với một kiểu của mọi kiểu, nơi hạng thức này rút gọn mãi không dừng. Lean 4.36.0 kiểm tra các vũ trụ của chương, và kiểm tra một chứng minh rằng một vũ trụ có một mã cho mỗi kiểu sẽ cho ra `False`.

## Mục tiêu

Sau chương này, bạn có thể:

- phân biệt vũ trụ dưới dạng kiểu với vũ trụ dưới dạng mã, và nói tính tích lũy thêm vào điều gì và `ULift` làm gì thay cho nó;
- tính vũ trụ của một kiểu Π trong Lean bằng `imax`, và quyết định một bất đẳng thức giữa các biểu thức cấp;
- giải thích vì sao một kiểu Π đi vào `Prop` là một mệnh đề, và điều này mang lại gì và phải trả giá gì;
- theo dõi dạng của Hurkens cho nghịch lý Girard từng hạng thức một, và nói vì sao hạng thức của nó không có dạng chuẩn tắc;
- phát biểu tính không phân biệt chứng minh theo định nghĩa, và quyết định những mệnh đề quy nạp nào được phép khử vào `Type`;
- đọc một vũ trụ như một tập hợp có cỡ không đạt tới được.

## Kiến thức cần có

Từ F4 bạn cần các vũ trụ của Lean (@def:typ-universe), tính không phân biệt chứng minh (@prop:typ-proof-irrelevance) và các kiểu quy nạp. Từ Chương 5 bạn cần các cách mã hóa dữ liệu và các phép nối trong Hệ F (@def:sysf-encoding, @prop:sysf-connectives). Từ Chương 7 bạn cần các hệ kiểu thuần (@def:dept-pts), các tính chất của chúng (@lem:dept-pts-basic, @thm:dept-subject-reduction) và phép tính các cấu trúc (@def:dept-coc). Từ Chương 8 bạn cần các khai báo quy nạp và các hàm đệ quy nguyên thủy (@def:indt-declaration, @def:indt-recursor).
