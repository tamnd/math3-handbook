---
title: "Tóm tắt"
source: content/G9-differential-topology/09-h-cobordism-theorem/summary.md
source_hash: "cbd652f8"
translator: agent
reviewed_by: ""
---

- Một h-cobordism là một đa tạp compact $W$ với $\partial W = V \sqcup V'$ sao cho cả hai phép bao hàm đều là tương đương đồng luân (@def:hcob-h-cobordism). Khi $W$, $V$ và $V'$ đơn liên, điều kiện $H_*(W, V) = 0$ là đủ (@prop:hcob-homology-form).
- Định lý h-cobordism: nếu ngoài ra $\dim W \geq 6$ thì $W$ vi phôi với $V \times [0, 1]$ (@thm:hcob-h-cobordism).
- Một $\lambda$-quai và một $(\lambda+1)$-quai khử lẫn nhau nếu mặt cầu dán của quai thứ hai gặp mặt cầu đai của quai thứ nhất tại đúng một điểm, một cách hoành. Khung pháp không quan trọng (@thm:hcob-first-cancellation, @cor:hcob-remove-pair).
- Hai giao điểm có dấu ngược nhau biến mất nếu có một đĩa Whitney giữa chúng. Đĩa này tồn tại khi số chiều ít nhất là $5$ nếu một vòng co rút được, và các dấu cho khung trên đĩa (@lem:hcob-disc-exists, @lem:hcob-frame, @thm:hcob-whitney-trick).
- Vậy một số giao $\pm 1$ là đủ cho một phép khử nếu $2 \leq \lambda \leq n - 4$, $n \geq 6$ và $V$ đơn liên (@thm:hcob-second-cancellation).
- Trong một $W$ đơn liên có số chiều ít nhất là $5$, ta có thể đổi mỗi 1-quai lấy một 3-quai (@prop:hcob-index-0-1). Lý do là các đường tròn đồng luân với nhau thì đẳng luân với nhau khi số chiều ít nhất là $4$ (@lem:hcob-circles).
- Các phép trượt và các lần đổi định hướng thực hiện được mỗi ma trận nguyên có định thức $\pm 1$ như một phép đổi cơ sở (@lem:hcob-elementary, @thm:hcob-basis).
- Một đa tạp compact có số chiều $n \geq 6$ có đồng điều của một điểm là một đĩa nếu nó và biên của nó đơn liên (@thm:hcob-disc).
- Một mặt cầu đồng luân có số chiều $n \geq 6$ được ghép từ hai đĩa với một ánh xạ dán là một vi phôi của $S^{n-1}$. Vậy nó đồng phôi với $S^n$, nhưng không phải lúc nào cũng vi phôi với $S^n$ (@thm:hcob-poincare).
- Các đa tạp đóng đơn liên có số chiều ít nhất là $5$ h-cobordant với nhau khi và chỉ khi chúng vi phôi với nhau (@cor:hcob-diffeomorphic).
- Với các nhóm cơ bản khác, độ xoắn trong $\operatorname{Wh}(\pi)$ là vật cản (@thm:hcob-s-cobordism). Khi $\dim W = 5$, định lý đúng với các đồng phôi và sai với các vi phôi (@thm:hcob-freedman-donaldson).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $V \sqcup V'$ | biên dưới và biên trên của một cobordism $W$ | @sec:hcob-statement |
| $C$, $C'$ | hai cung từ $p$ đến $q$ là biên của một đĩa Whitney | @sec:hcob-whitney |
| $D^n \cup_\varphi D^n$ | hai đĩa được dán bằng một vi phôi giữa các biên của chúng | @sec:hcob-spheres |
| $\mathbb{Z}[\pi]$ | vành nhóm của nhóm cơ bản | @sec:hcob-limits |
| $\operatorname{Wh}(\pi)$ | nhóm Whitehead của nhóm cơ bản | @sec:hcob-limits |
| $\tau(W, V)$ | độ xoắn của một h-cobordism | @sec:hcob-limits |
