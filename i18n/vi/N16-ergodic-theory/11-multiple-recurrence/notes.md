---
title: "Ghi chú và lịch sử"
source: content/N16-ergodic-theory/11-multiple-recurrence/notes.md
source_hash: "c49818d5"
translator: agent
reviewed_by: ""
---

## Lịch sử

Erdős và Turán đặt câu hỏi về độ lớn của $r_3(N)$ năm 1936 [@erdosturan1936]. Cận dưới của Behrend có từ năm 1946 [@behrend1946]. Năm 1953, Roth chứng minh rằng $r_3(N)/N$ dần tới $0$ [@roth1953], và bài báo của Szemerédi cho mọi độ dài ra đời năm 1975 [@szemeredi1975]. Chứng minh của Furstenberg có từ năm 1977 [@furstenberg1977]. Một bài báo thứ hai, viết cùng Katznelson và Ornstein, trình bày chứng minh ergodic [@furstenbergkatznelsonornstein1982]. Năm 1959, Varnavides chỉ ra rằng một tập có mật độ dương chứa nhiều cấp số cộng ba số hạng, chứ không chỉ một [@varnavides1959] (@exr:fmr-many).

## Đi tiếp đến đâu

D8 nghiên cứu những câu hỏi như vậy bằng các tổng hữu hạn và biến đổi Fourier. Ở đó chứng minh của định lý Roth cho một cận của $r_3(N)$, điều mà chứng minh của ta không cho. N43 nghiên cứu các ánh xạ giao hoán và các nhóm lũy linh.

## Sách khác

Einsiedler và Ward đưa ra cùng chứng minh này với nhiều ví dụ hơn [@einsiedler2011, Chapter 7]. Cuốn sách của Furstenberg xét các ánh xạ giao hoán [@furstenberg1981, Chapters 6 and 7]. Các bài giảng của Tao so sánh chứng minh ergodic với các chứng minh khác [@tao2009, Chapter 2].

Mathlib có định lý Roth dưới tên `roth_3ap_theorem_nat`. Nó có cận của Behrend dưới tên `Behrend.roth_lower_bound`, với cùng hằng số $4$ như @prop:fmr-behrend [@mathlib2026]. Ta không tìm thấy ở đó định lý Szemerédi hay nguyên lý tương ứng.
