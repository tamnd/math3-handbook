---
title: "Tóm tắt"
source: content/N16-ergodic-theory/02-recurrence/summary.md
source_hash: "74803d97"
translator: agent
reviewed_by: ""
---

- Nếu $T$ bảo toàn một độ đo hữu hạn thì hầu mọi điểm của $A$ quay lại $A$ vô hạn lần (@thm:prc-poincare). Trong một không gian mêtric compact, hầu mọi điểm là hồi quy (@cor:prc-recurrent-points).
- Phép biến đổi cảm sinh $T_A$ bảo toàn $\mu_A$ (@prop:prc-induced). Tích phân của $r_A$ trên $A$ là độ đo của tập các điểm có lúc đi vào $A$, nên trong một hệ ergodic thời gian quay lại trung bình là $1/\mu(A)$ (@thm:prc-kac).
- Một hệ ergodic không có nguyên tử có tháp Rokhlin với mỗi chiều cao, sai khác một tập nhỏ (@thm:prc-rokhlin).
- Tập $A$ gặp một $T^{-n}A$ nào đó theo một tập có độ đo dương với một $n \le 1/\mu(A)$ (@prop:prc-soon), và tập mọi $n$ có $\mu(A \cap T^{-n}A) > 0$ là syndetic (@thm:prc-difference).
- Một ánh xạ liên tục của một không gian mêtric compact có những điểm ở gần điểm xuất phát của chúng tại các thời điểm $n, 2n, \dots, kn$ (@thm:prc-multiple-recurrence). Điều này cho định lý van der Waerden (@thm:prc-vdw).
- Một ánh xạ bảo toàn một độ đo σ-hữu hạn tách thành phần không tiêu tán và phần tiêu tán (@thm:prc-hopf).
- Phân phối của một thời gian quay lại và các số $W(r, k)$ tính được (@alg:prc-returns, @alg:prc-vdw).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $r_A$ | thời gian quay lại tập $A$ | @sec:prc-return |
| $T_A$ | phép biến đổi cảm sinh của $T$ trên $A$ | @sec:prc-return |
| $\mu_A$ | độ đo $\mu$ trên $A$, chia cho $\mu(A)$ | @sec:prc-return |
| $R_A$ | tập các thời điểm mà một phần có độ đo dương của $A$ trở lại $A$ | @sec:prc-return-bounds |
| $W(r, k)$ | số van der Waerden cho $r$ màu và $k$ số hạng | @sec:prc-vdw |
