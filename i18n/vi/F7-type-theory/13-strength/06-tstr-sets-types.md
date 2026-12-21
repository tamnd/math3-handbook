---
title: "Liên kết: các lý thuyết tập hợp và các lý thuyết kiểu"
source: content/F7-type-theory/13-strength/06-tstr-sets-types.md
source_hash: "8c19f1f9"
translator: agent
reviewed_by: ""
---

Mục này so sánh lý thuyết tập hợp của F3 với lý thuyết kiểu. Các chương sau không phụ thuộc vào nó.

## Các lý thuyết tập hợp và các lý thuyết kiểu {#sec:tstr-link-f3 link=F3}

F3 đã phát biểu các tiên đề của [[zfc|ZFC]] và dựng phân cấp tích lũy, tức là các tầng $V_\alpha$ chứa mọi tập hợp (@def:cum-stage). F3 định nghĩa một [[inaccessible-cardinal|bản số không đạt tới được]] (@def:cum-inaccessible) và chỉ ra rằng $V_\kappa$ là một mô hình của ZFC khi $\kappa$ không đạt tới được (@thm:cum-inaccessible-model). Vậy nếu ZFC phi mâu thuẫn thì theo @thm:inc-second, ZFC không thể chứng minh rằng có một bản số không đạt tới được, và mỗi bản số không đạt tới được thêm độ mạnh phi mâu thuẫn.

Các vũ trụ của Lean khớp với các tầng tại các bản số không đạt tới được, như @sec:univ-sizes đã nói, nhưng chỉ khớp một phần. Trong ZFC, quan hệ thuộc là một quan hệ giữa hai tập hợp bất kỳ, và phát biểu $x \in y$ có thể sai. Trong Lean, $a : A$ là một phán đoán mà nhân kiểm tra xét, và mỗi hạng thức có một kiểu duy nhất, sai khác đẳng thức định nghĩa. Một tập hợp có thể là phần tử của nhiều tập hợp, nhưng một hạng thức của `Nat` không phải là một hạng thức của `Int`, và phải có một phép ép kiểu ánh xạ nó sang. Phân cấp của ZFC là tích lũy theo chính định nghĩa của nó, vì $V_\alpha \subseteq V_\beta$ với $\alpha < \beta$. Trong Lean, `Type u` không phải là một kiểu con của `Type (u + 1)`, và `ULift` đưa một kiểu lên cao hơn.

Theo các định lý của Werner, Định lý 20 còn ở dạng dự kiến của ông và khẳng định của Carneiro trong @sec:tstr-strength, hai nền tảng đan xen nhau: mỗi $\mathsf{ZFC}_n$ nằm dưới một $\mathrm{CIC}_m$ nào đó, và mỗi $\mathrm{CIC}_m$ nằm dưới một $\mathsf{ZFC}_n$ nào đó. Vậy không phân cấp nào, xét như một tổng thể, mạnh hơn phân cấp kia, và việc lựa chọn chủ yếu là chuyện hình thức của công việc.

Lý thuyết tập hợp thích hợp cho việc nghiên cứu vũ trụ các tập hợp: các bản số lớn, phương pháp cưỡng bức và các kết quả độc lập của F3. Lý thuyết kiểu thích hợp cho các chứng minh do máy kiểm tra. Mathlib dùng cả hai: nó được viết trong lý thuyết kiểu, và `ZFSet` cho một mô hình của lý thuyết tập hợp bên trong nó.

::: check chk:tstr-link-f3
1. Vì sao phân cấp các vũ trụ của Lean không tích lũy theo nghĩa của F3?
2. Một chứng minh trong ZFC dùng một bản số không đạt tới được. Có thể viết chứng minh đó trong Lean mà không thêm tiên đề mới nào không?
:::
