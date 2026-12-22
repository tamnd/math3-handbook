---
title: "Ngoài các trọng số"
source: content/D5-coding-theory/10-macwilliams/07-macw-limits.md
source_hash: "35d20bf5"
translator: agent
reviewed_by: ""
---

Một đa thức trọng số đầy đủ có một biến cho mỗi chữ cái của $\mathbb{F}_q$, còn một đa thức trọng số đồng thời đếm các cặp từ lấy từ hai mã. Cả hai đều có các đồng nhất thức giống @eq:macw-identity, với cùng một chứng minh [@macwilliams1977]. P. Delsarte đặt các cặp từ ở khoảng cách $0, 1, \dots, n$ vào một lý thuyết tổng quát về các lược đồ kết hợp, với những số khác thay cho các $K_k(i)$ [@delsarte1973].

Trong Lean, Mathlib có các đặc trưng cộng tính dưới tên `AddChar`, và khẳng định của @prop:macw-character-sum là `AddChar.sum_eq_zero_iff_ne_zero`. Với $\mathbb{Z}/n$ có `ZMod.stdAddChar`. Phép đổi thứ tự hai tổng là `Finset.sum_comm`. Vào tháng 12 năm 2026, ta chưa tìm thấy đa thức trọng số hay đa thức Krawtchouk nào ở đó.

Chương này chưa chứng minh định lý Gleason hay các cận tiệm cận. Nó cũng không bàn đến các mã trên vành, hay các cận từ các bài toán quy hoạch nửa xác định.

## Trọng số như một biến ngẫu nhiên {#sec:macw-link-p1 link=P1}

Chọn một từ mã với xác suất như nhau. Trọng số của nó là một biến ngẫu nhiên, và [[moment|mômen]] cấp $r$ của nó là $\sum_i i^r A_i / |C|$. Giả sử mã đối ngẫu không có từ khác không nào có trọng số nhiều nhất là $r$. Khi đó, theo @prop:macw-pless, $r$ mômen đầu tiên trùng với các mômen của một [[binomial-distribution|phân phối nhị thức]] với các tham số $n$ và $1 - 1/q$.
