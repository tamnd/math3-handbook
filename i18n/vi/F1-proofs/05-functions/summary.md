---
title: Tóm tắt
source: content/F1-proofs/05-functions/summary.md
source_hash: "270fd42f"
translator: agent
reviewed_by: ""
---

- Một hàm $f \colon A \to B$ gán cho mỗi phần tử $a$ của tập xác định $A$ đúng một giá trị $f(a)$ trong tập đích $B$ (@def:function). Đồ thị $\Gamma_f$ của nó là tập các cặp $(a, f(a))$, một tập con của $A \times B$ có một cặp ứng với mỗi $a$ (@def:graph-of-function). Hai hàm có cùng tập xác định và cùng tập đích là bằng nhau khi các giá trị của chúng trùng nhau (@prop:fun-equal-functions). Tập giá trị $f(A)$ là tập các giá trị.
- Ảnh $f(S)$ của một tập là tập các giá trị trên $S$. Nghịch ảnh $f^{-1}(T)$ là tập các phần tử mà $f$ đưa vào $T$, và nó tồn tại với mọi hàm. Nghịch ảnh giữ phép hợp, phép giao và phần bù (@prop:preimage-laws). Ảnh giữ phép hợp nhưng không giữ phép giao.
- Hàm hợp $g \circ f$ áp dụng $f$ trước rồi đến $g$ (@def:composition). Phép hợp hàm có tính kết hợp nhưng không có tính giao hoán, và các hàm đồng nhất $\operatorname{id}_A$ không làm thay đổi gì.
- Một hàm là đơn ánh nếu $f(a) = f(a')$ kéo theo $a = a'$, là toàn ánh nếu mỗi phần tử của tập đích là một giá trị, và là song ánh nếu cả hai điều đó cùng đúng. Hàm hợp giữ từng tính chất (@prop:comp-injective, @prop:comp-surjective). Các câu trả lời phụ thuộc vào tập xác định và tập đích.
- Một hàm có hàm ngược $f^{-1}$, với $f^{-1} \circ f = \operatorname{id}_A$ và $f \circ f^{-1} = \operatorname{id}_B$, khi và chỉ khi nó là song ánh (@thm:bijective-iff-inverse). Hàm ngược là duy nhất, đồ thị của nó là ảnh đối xứng qua $y = x$, và $(g \circ f)^{-1} = f^{-1} \circ g^{-1}$.
- Một nghịch đảo trái làm cho hàm là đơn ánh, và một nghịch đảo phải làm cho hàm là toàn ánh (@prop:left-inverse-injective). Mỗi đơn ánh trên một tập khác rỗng có một nghịch đảo trái, và mỗi toàn ánh có một nghịch đảo phải nhờ tiên đề chọn.
- Một dãy $(a_n)$ là một hàm trên $\mathbb{N}$, một danh sách có độ dài $n$ là một hàm trên $\{1, \dots, n\}$, và một họ được đánh chỉ số là một hàm trên tập chỉ số của nó. Có $n^m$ hàm từ một tập $m$ phần tử tới một tập $n$ phần tử.
- Trong Lean, các hàm từ `α` tới `β` tạo thành kiểu `α → β`, và `Function.Injective`, `Function.Surjective` của Mathlib là các định nghĩa của chương này.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $f \colon A \to B$ | một hàm $f$ từ tập xác định $A$ tới tập đích $B$ | @sec:rules-and-graphs |
| $f(a)$ | giá trị của $f$ tại $a$, hoặc ảnh của một tập | @sec:rules-and-graphs |
| $x \mapsto x^2$ | hàm đưa $x$ tới $x^2$ | @sec:rules-and-graphs |
| $\Gamma_f$ | đồ thị của hàm $f$ | @sec:rules-and-graphs |
| $f^{-1}(T)$ | nghịch ảnh của một tập $T$ qua $f$ | @sec:image-preimage |
| $g \circ f$ | hàm hợp của $g$ và $f$, trước hết $f$ rồi đến $g$ | @sec:composition |
| $\operatorname{id}_A$ | hàm đồng nhất của một tập $A$ | @sec:composition |
| $f^{-1}$ | hàm ngược của một song ánh $f$ | @sec:inverse-functions |
| $(a_n)$ | một dãy với các số hạng $a_n$ | @sec:sequences-families |
