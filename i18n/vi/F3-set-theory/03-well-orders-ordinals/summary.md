---
title: Tóm tắt
source: content/F3-set-theory/03-well-orders-ordinals/summary.md
source_hash: "39ae7053"
translator: agent
reviewed_by: ""
---

- Một thứ tự tốt là một thứ tự tuyến tính ngặt trong đó mỗi tập con khác rỗng có một phần tử nhỏ nhất (@def:wo-well-order). Các thứ tự tuyến tính hữu hạn, $\mathbb{N}$, $\mathbb{N}$ với một điểm đặt sau nó, và các tích từ điển của các thứ tự tốt (@prop:wo-lex-product) là các thứ tự tốt. $\mathbb{Z}$ và các số hữu tỉ trong $[0, 1]$ thì không (@ex:wo-not-well). Một thứ tự tốt không có dãy giảm vô hạn nào (@prop:wo-basic-facts).
- @alg:wo-check quyết định một quan hệ hữu hạn có phải là thứ tự tốt hay không bằng cách lấy các phần tử nhỏ nhất, mỗi vòng một lần.
- Một đẳng cấu thứ tự là một song ánh tăng (@def:wo-isomorphism). Một đoạn đầu thực sự của một thứ tự tốt $W$ là một đoạn $W_a$ nằm dưới một điểm (@def:wo-initial-segment, @prop:wo-segments-are-wa).
- Một ánh xạ tăng từ một thứ tự tốt vào chính nó có $f(x) \ge x$ (@lem:wo-increasing). Vì vậy không thứ tự tốt nào đẳng cấu với một tập con của một trong các đoạn của nó (@prop:wo-no-segment-iso), và một đẳng cấu giữa các thứ tự tốt là duy nhất (@prop:wo-iso-unique).
- Với hai thứ tự tốt, thứ tự này đẳng cấu với thứ tự kia hoặc với một đoạn của thứ tự kia, và chỉ một trường hợp xảy ra (@thm:wo-comparison). Chứng minh viết phép ghép thành tập các cặp $(a, b)$ với $A_a \cong B_b$. @alg:wo-compare làm điều này cho các thứ tự hữu hạn.
- Một số thứ tự là một tập bắc cầu được sắp tốt bởi $\in$ (@def:wo-ordinal). Mỗi phần tử của một số thứ tự là một số thứ tự, chính là đoạn mà nó đánh dấu (@prop:wo-ordinal-elements). Các số thứ tự được sắp tuyến tính bởi $\in$, tức là bao hàm thực sự (@prop:wo-ordinal-trichotomy). Mỗi tập khác rỗng các số thứ tự có một phần tử nhỏ nhất, và mỗi tập các số thứ tự có một cận trên đúng, là hợp của nó (@prop:wo-sup).
- Mỗi thứ tự tốt đẳng cấu với đúng một số thứ tự, kiểu thứ tự của nó, nhờ tiên đề thay thế (@thm:wo-ordinal-type, @def:wo-order-type).
- Số kế tiếp của $\alpha$ là $\alpha \cup \{\alpha\}$ (@def:wo-successor). Mỗi số thứ tự là $0$, một số thứ tự kế tiếp hoặc một số thứ tự giới hạn (@def:wo-limit, @prop:wo-three-kinds). Số thứ tự giới hạn nhỏ nhất là $\omega$.
- Không có tập của mọi số thứ tự (@thm:wo-burali-forti), và một lớp các số thứ tự là một tập khi và chỉ khi nó bị chặn (@prop:wo-bounded).
- Mỗi thứ tự tuyến tính đếm được nhúng được vào $\mathbb{Q}$ (@thm:wo-countable-in-q). Các số thứ tự $\omega^2$, $\omega^n$ và $\omega^\omega$ là các tập số hữu tỉ với một quy tắc đơn giản. Các số thứ tự đếm được tạo thành số thứ tự $\omega_1$, số thứ tự không đếm được nhỏ nhất.
- Trong Mathlib, `IsWellOrder` là một thứ tự tốt, `Ordinal.type` và `Ordinal.typein` cho các kiểu thứ tự, `ZFSet.IsOrdinal` là định nghĩa von Neumann, và `not_small_ordinal` là nghịch lý Burali-Forti.
