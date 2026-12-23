---
title: "Hồi quy Poincaré"
source: content/N16-ergodic-theory/02-recurrence/index.md
source_hash: "c3224a65"
translator: agent
reviewed_by: ""
---

Lấy một bức ảnh $124 \times 124$ điểm ảnh, và chuyển điểm ảnh $(i, j)$ tới $(2i + j, \, i + j)$, cả hai số lấy theo modulo $124$. Sau hai bước bức ảnh bị xé thành các dải (@fig:prc-opening), và sau năm bước nó trông như nhiễu. Cứ đi tiếp, và sau $15$ bước bức ảnh trở lại, đúng từng điểm ảnh. Vì sao bức ảnh phải trở lại, và điều này còn lại gì khi các điểm ảnh trở thành các điểm?

::: figure fig:prc-opening {fig=n16-prc-opening width=0.95}
Một bức ảnh $124 \times 124$ điểm ảnh dưới ánh xạ con mèo, tại các bước $0$, $1$, $2$, $5$, $10$ và $15$.
:::

Câu trả lời cần một ý tưởng: không gian có độ đo hữu hạn, nên đủ nhiều tập có độ đo bằng nhau thì phải gặp nhau. Poincaré dùng ý tưởng này năm 1890 trong công trình của ông về chuyển động của ba vật [@poincare1890]. Trên một không gian compact không có độ đo, ta cũng tìm được nhiều lần quay lại cùng một lúc, và nhờ chúng có định lý van der Waerden về các cấp số cộng.

## Mục tiêu

Sau chương này bạn có thể:

- chứng minh rằng hầu mọi điểm của một tập quay lại tập đó vô hạn lần;
- tính thời gian quay lại trung bình của một tập;
- dựng một tháp Rokhlin có chiều cao cho trước;
- tìm cận cho thời gian để một tập gặp lại chính nó;
- chứng minh định lý van der Waerden bằng một tập cực tiểu của phép dịch;
- tách một ánh xạ thành phần không tiêu tán và phần tiêu tán;
- tính phân phối của một thời gian quay lại, và tính các số van der Waerden bằng tìm kiếm.

## Kiến thức cần có

Từ Chương 1 bạn cần các hệ (@def:mps-system), các không gian chuẩn (@def:mps-standard), các hệ ergodic (@def:mps-ergodic, @thm:mps-ergodic-forms) và các ví dụ @thm:mps-rotation, @prop:mps-doubling và @prop:mps-bernoulli-ergodic. Từ N6 bạn cần tính liên tục của độ đo (@thm:salg-continuity) và sự hội tụ đơn điệu (@thm:mct-monotone). Mục 2.6 dùng các tập cực tiểu (@def:erg-minimal-set) và phép dịch (@def:symb-shift) của N10.

Một tập nghĩa là một tập đo được, và $T^{-n}A$ là tập các $x$ có $T^n x \in A$. Ta được phép bỏ đi một tập không trước khi gọi một ánh xạ là khả nghịch.
