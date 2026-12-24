---
title: Tóm tắt
source: content/F7-type-theory/10-universes/summary.md
source_hash: "8b66ecd2"
translator: agent
reviewed_by: ""
---

- Một kiểu của mọi kiểu làm cho một lý thuyết kiểu không nhất quán, nên Lean dựng một tháp các vũ trụ, với `Prop : Type`, `Type : Type 1`, và cứ thế (@sec:univ-why, @fig:univ-opening).
- Các vũ trụ tích lũy đặt mỗi kiểu của một vũ trụ vào vũ trụ kế tiếp (@def:univ-cumulative, @fig:univ-cumulative). Lean nâng các kiểu bằng `ULift` và `PLift` thay cho quy tắc này (@prop:univ-ulift).
- Một kiểu Π nằm ở $\mathrm{imax}$ của các cấp của các thành phần của nó, nên một kiểu Π đi vào `Prop` là một mệnh đề (@def:univ-level, @def:univ-imax, @fig:univ-imax, @prop:univ-imax-prop).
- Quan hệ $l \le m$ giữa các cấp được quyết định bằng cách chia thành $2^n$ trường hợp (@alg:univ-levels, @thm:univ-level-decidable, @fig:univ-constraints). Một khai báo có các biến cấp có một thể hiện ở mỗi cấp (@prop:univ-polymorphism).
- `Prop` là phi vị từ (@prop:univ-prop-impredicative, @fig:univ-prop), điều này mang các cách mã hóa của Hệ F trở lại. Cái giá là `Or` và phần lớn các mệnh đề khác không có phép khử lớn (@thm:univ-no-large-or).
- Với `Type : Type`, hạng thức của Hurkens chứng minh $\bot$ (@thm:univ-hurkens, @fig:univ-hurkens). Mọi hệ có $s : s$ và $(s, s)$ đều không nhất quán, và hạng thức đó không có dạng chuẩn tắc (@thm:univ-girard, @alg:univ-hurkens, @fig:univ-loop).
- Hai chứng minh bất kỳ của một mệnh đề đều bằng nhau theo định nghĩa trong Lean (@prop:univ-irrelevance). Chỉ một mệnh đề không có hàm tạo nào, hoặc có một hàm tạo mà các đối số là chứng minh hoặc chỉ số, mới khử được vào mọi loại (@def:univ-subsingleton-elim, @thm:univ-subsingleton, @alg:univ-subsingleton, @fig:univ-elimination). Vì vậy `∃` giấu nhân chứng của nó (@prop:univ-exists-truncated).
- Trong mô hình tập hợp, `Prop` là tập gồm hai giá trị chân lý và `Type u` là một tầng $V_\kappa$ tại một bản số không đạt tới được (@fig:univ-sizes).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $*$, $\square$, $\triangle$ | các loại của hệ $\lambda U^-$ của Hurkens | @sec:univ-girard-paradox |
| $\mathrm{El}$ | phép giải mã của một vũ trụ kiểu Tarski | @sec:univ-hierarchy |
| $\mathrm{imax}\,l\,m$ | cấp bằng 0 nếu $m$ bằng 0, và bằng giá trị lớn nhất của $l$ và $m$ trong trường hợp còn lại | @sec:univ-levels |
| $[\![l]\!]_\rho$ | giá trị của một biểu thức cấp tại một phép gán $\rho$ | @sec:univ-levels |
| $l \le m$, $l \equiv m$ | bất đẳng thức và tương đương giữa các cấp với mọi phép gán | @sec:univ-levels |
| $\bot$, $\neg A$ | $\Pi q{:}*.\,q$ và $A \to \bot$ | @sec:univ-girard-paradox |
| $\mathcal{P}X$ | các vị từ $X \to *$ trên $X$ | @sec:univ-girard-paradox |
