---
title: Tóm tắt
source: content/F7-type-theory/13-strength/summary.md
source_hash: "9cce6631"
translator: agent
reviewed_by: ""
---

- Một chứng minh tính phi mâu thuẫn cần một lý thuyết mạnh hơn (@prop:tstr-second-incompleteness). Tính phi mâu thuẫn tương đối và độ mạnh phi mâu thuẫn sắp thứ tự các lý thuyết (@fig:tstr-opening).
- Tính phi mâu thuẫn suy ra từ tính chuẩn hóa cùng với hình dạng của các hạng thức chuẩn tắc đóng (@thm:tstr-normalization-consistency), hoặc từ một mô hình (@fig:tstr-two-ways).
- Khi không có tiên đề, mỗi hạng thức đóng có kiểu `Nat` bằng đúng một chữ số (@def:tstr-canonicity, @thm:tstr-canonicity). Các tiên đề của Lean phá vỡ điều này (@prop:tstr-choice-breaks-canonicity, @fig:tstr-canonicity), và @alg:tstr-canonical tìm ra chỗ nó bị phá vỡ.
- Một mô hình tập hợp đọc Π như một tích các tập hợp (@def:tstr-set-model, @fig:tstr-set-model). Mô hình này đúng đắn (@thm:tstr-set-model), và các tiên đề của Lean đúng trong nó (@prop:tstr-axioms-sound). Trên một tập hữu hạn, nó tính được (@alg:tstr-finite-model, @fig:tstr-finite, @prop:tstr-finite-model).
- Các mô hình tập hợp của Lean cần các bản số không đạt tới được (@fig:tstr-universes). Lean nằm trên ZFC và nằm dưới ZFC có đủ nhiều bản số không đạt tới được (@thm:tstr-werner, @fig:tstr-werner, @thm:tstr-carneiro, @prop:tstr-lean-zfc).
- Lý thuyết kiểu Martin-Löf có một vũ trụ và các kiểu W diễn giải được CZF (@thm:tstr-aczel, @fig:tstr-aczel).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathrm{Con}_T$ | câu số học nói rằng lý thuyết $T$ phi mâu thuẫn | @sec:tstr-ways |
| $\underline{k}$ | chữ số của $k$ trong phép tính các cấu trúc quy nạp, tức là $\mathrm{Nat.succ}$ áp dụng $k$ lần vào $\mathrm{Nat.zero}$ | @sec:tstr-canonicity |
| $[\![A]\!]\gamma$ | tập hợp mà mô hình tập hợp gán cho kiểu $A$ tại môi trường $\gamma$ | @sec:tstr-set-model |
| $\mathsf{ZFC}_n$ | ZFC với tiên đề rằng có $n$ bản số không đạt tới được | @sec:tstr-strength |
| $\mathrm{CIC}_n$ | phép tính các cấu trúc quy nạp với $n$ vũ trụ $\mathrm{Type}_1$ tới $\mathrm{Type}_n$, theo cách đánh số của Werner | @sec:tstr-strength |
