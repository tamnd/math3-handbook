---
title: Tóm tắt
source: content/F7-type-theory/03-curry-howard/summary.md
source_hash: "a8a3e609"
translator: agent
reviewed_by: ""
---

- Diễn giải BHK đọc một chứng minh của một công thức như một phép dựng, và một chứng minh của một phép kéo theo như một phương pháp (@def:cuho-bhk). Logic trực giác là logic của cách đọc này.
- Các hạng thức chứng minh là các hạng thức có kiểu của Chương 2 cùng với $\bot$ và $\operatorname{abort}$ (@def:cuho-proof-term). Mỗi phép suy dẫn của suy diễn tự nhiên có một hạng thức chứng minh và mỗi hạng thức chứng minh có một phép suy dẫn (@alg:cuho-extract, @prop:cuho-proof-to-term, @fig:cuho-opening), nên một công thức suy dẫn được theo lối trực giác đúng khi nó có một hạng thức đóng (@thm:cuho-curry-howard).
- Một đường vòng là một phép loại bỏ một phép nối vừa được đưa vào ở bước trước, một abort hoặc một case, và việc loại bỏ nó là một bước rút gọn (@def:cuho-detour, @fig:cuho-detour, @alg:cuho-normalize). Mọi hạng thức chứng minh đều có một dạng chuẩn tắc (@thm:cuho-normalization, @lem:cuho-abort).
- Các hạng thức chuẩn tắc là các phép đưa vào, các xương sống, các abort của xương sống và các case trên xương sống (@lem:cuho-normal-shape), nên chúng có tính chất công thức con (@thm:cuho-subformula). Điều này làm cho logic phi mâu thuẫn (@prop:cuho-consistency) và cho nó tính chất tuyển (@prop:cuho-disjunction).
- Một cuộc tìm kiếm qua các hạng thức chuẩn tắc quyết định bài toán cư trú cho các công thức không có $\vee$ (@alg:cuho-inhabit, @thm:cuho-inhabitation-decidable, @fig:cuho-search), và cây thất bại của nó chỉ ra tại sao luật Peirce không có chứng minh (@prop:cuho-peirce). Với các công thức có phép nối duy nhất là $\to$ bài toán là PSPACE-đầy đủ (@thm:cuho-statman).
- Các mô hình Kripke (@def:cuho-kripke, @def:cuho-forcing, @lem:cuho-persistence, @fig:cuho-kripke) là đúng đắn (@prop:cuho-kripke-sound), và đầy đủ đối với các mô hình hữu hạn nhờ mô hình chính tắc gồm các lý thuyết nguyên tố (@thm:cuho-kripke-complete, @lem:cuho-prime, @lem:cuho-truth, @fig:cuho-canonical). Một chương trình tìm các phản mô hình (@alg:cuho-kripke).
- Phép dịch âm nhúng logic cổ điển vào logic trực giác (@def:cuho-negative, @lem:cuho-stable, @prop:cuho-double-negation). Các luật cổ điển là các kiểu của các toán tử điều khiển, và Lean lấy chúng từ các tiên đề không tính toán.
- Các hạng thức chứng minh của $\to$, $\wedge$ và một công thức đúng $\top$ tạo thành một phạm trù đóng Descartes, phạm trù tự do trên các nguyên tử, như mục liên kết tới F6 phát biểu.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\Gamma \vdash_{\mathrm{i}} A$ | $A$ có một phép suy dẫn trực giác từ $\Gamma$ | @sec:cuho-bhk |
| $\operatorname{abort}_A M$ | chứng minh của $A$ tạo từ một chứng minh $M$ của $\bot$ | @sec:cuho-correspondence |
| $\operatorname{inl}_B M$, $\operatorname{inr}_A M$ | các chứng minh của $A \vee B$ tạo từ các chứng minh của $A$ và của $B$ | @sec:cuho-correspondence |
| $\operatorname{case} M \operatorname{of} \operatorname{inl} x \Rightarrow N_1 \mid \operatorname{inr} y \Rightarrow N_2$ | chứng minh theo các trường hợp trên một chứng minh $M$ của một phép tuyển | @sec:cuho-correspondence |
| $E[M]$ | một phép loại bỏ với phần chính $M$ | @sec:cuho-normalization |
| $\operatorname{Sub}(A)$ | tập các công thức con của $A$ | @sec:cuho-normalization |
| $w \Vdash A$, $w \nVdash A$ | thế giới $w$ cưỡng bức $A$, không cưỡng bức $A$ | @sec:cuho-kripke |
| $A^{\mathrm{N}}$, $\Gamma^{\mathrm{N}}$ | phép dịch âm của một công thức, của một tập công thức | @sec:cuho-classical |
