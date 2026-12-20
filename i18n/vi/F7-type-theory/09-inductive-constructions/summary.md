---
title: Tóm tắt
source: content/F7-type-theory/09-inductive-constructions/summary.md
source_hash: "09a43da9"
translator: agent
reviewed_by: ""
---

- Phép tính các cấu trúc quy nạp là phép tính các cấu trúc với các loại $\mathrm{Sort}\,u$, một môi trường toàn cục gồm các định nghĩa và các khai báo quy nạp, và các bước δ cùng các bước ι (@fig:cic-opening, @fig:cic-family). Coq và Lean là hai phiên bản của nó.
- Phán đoán $\mathcal{E}; \Gamma \vdash t : A$ có một môi trường và một ngữ cảnh (@def:cic-environment). Một kiểu Π có cấp $\mathrm{imax}(u, v)$, nên `Prop` là phi vị từ, và phép chuyển đổi được sinh bởi β, δ, ι và η (@def:cic-judgement, @fig:cic-conversion).
- Một khai báo chấp nhận được khi nó định kiểu tốt, đồng nhất theo các tham số, dương ngặt, và vừa trong vũ trụ của nó (@def:cic-inductive). Các kiểu tương hỗ là một họ trên một chỉ số (@prop:cic-mutual), và các kiểu lồng là các kiểu tương hỗ (@def:cic-nested, @thm:cic-nested-reduction, @fig:cic-nested).
- Coq kiểm tra các điểm bất động bằng điều kiện canh (@def:cic-guard, @fig:cic-guard), còn Lean chỉ biết các hàm đệ quy nguyên thủy. Mỗi cái có thể được viết bằng cái kia (@prop:cic-recursor-guard).
- Phép rút gọn có tính hợp lưu (@thm:cic-confluence) và giữ nguyên kiểu (@thm:cic-subject-reduction), và kiểu là duy nhất sai khác phép chuyển đổi (@prop:cic-unique-type). Tính chuẩn hóa của Werner (@thm:cic-sn) làm cho việc kiểm tra kiểu quyết định được (@thm:cic-decidable).
- Nhân Go suy luận kiểu, rút gọn về dạng chuẩn tắc đầu yếu và kiểm tra chuyển đổi với phép rút gọn δ lười (@alg:cic-kernel, @alg:cic-whnf, @alg:cic-defeq, @fig:cic-kernel). Nó chấp nhận $n + 0 = n$ bằng phép chuyển đổi, từ chối $0 + n = n$ (@prop:cic-nat-add, @fig:cic-trace), và là đúng đắn (@prop:cic-kernel-sound).
- Trong Lean, đẳng thức định nghĩa không có tính bắc cầu (@prop:cic-transitivity, @fig:cic-transitivity), và có một hạng thức có kiểu không có dạng chuẩn tắc (@prop:cic-abel-coquand).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathcal{E}$ | một môi trường toàn cục gồm các tiên đề, định nghĩa và khai báo quy nạp | @sec:cic-rules |
| $\mathcal{E}; \Gamma \vdash t : A$ | $t$ có kiểu $A$ trong môi trường $\mathcal{E}$ với ngữ cảnh $\Gamma$ | @sec:cic-rules |
| $\mathrm{Sort}\,u$ | loại ở cấp $u$, với $\mathrm{Prop} = \mathrm{Sort}\,0$ và $\mathrm{Type}\,u = \mathrm{Sort}\,(u+1)$ | @sec:cic-rules |
| $\mathrm{imax}(u, v)$ | cấp của một kiểu Π: 0 nếu $v = 0$, và $\max(u, v)$ trong trường hợp còn lại | @sec:cic-rules |
| $c \to_\delta t$ | bước δ mở định nghĩa $c := t$ ra | @sec:cic-rules |
