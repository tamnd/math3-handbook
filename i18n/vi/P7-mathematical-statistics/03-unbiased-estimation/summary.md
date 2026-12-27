---
title: "Tóm tắt"
source: content/P7-mathematical-statistics/03-unbiased-estimation/summary.md
source_hash: "77308665"
translator: agent
reviewed_by: ""
---

- Một ước lượng không chệch là tốt nhất tại $\theta_0$ khi và chỉ khi nó không tương quan với mọi ước lượng của số 0 có phương sai hữu hạn tại đó (@thm:unbi-zero-covariance). Một hàm không chệch của một thống kê đủ và đầy đủ là tốt nhất với mọi tổn thất lồi (@thm:unbi-convex-loss).
- Ước lượng tốt nhất có thể vô dụng, như $(-2)^X$ (@ex:unbi-useless).
- Dưới các điều kiện thông tin (@def:unbi-regular), ta có thể đưa đạo hàm vào trong tích phân (@lem:unbi-interchange). Một thống kê làm mất đi trung bình của hiệp phương sai có điều kiện của hàm điểm (@thm:unbi-information-loss).
- Ma trận hiệp phương sai của $T$ ít nhất là $\dot\psi I^{-1} \dot\psi^{\mathsf T}$ (@thm:unbi-cramer-rao). Một tham số phiền nhiễu chưa biết làm thông tin giảm xuống $I_{11 \cdot 2}$ (@prop:unbi-nuisance).
- Hai phân phối cho một cận không dùng đạo hàm (@thm:unbi-hcr).
- Nhờ một tiên nghiệm, ta có một cận cho mọi ước lượng (@thm:unbi-van-trees), và một cận địa phương khi $n$ lớn (@cor:unbi-local).
- Các thống kê U là không chệch tốt nhất nếu ta chỉ giả thiết có một mật độ (@thm:unbi-u-best). Khi $n$ lớn, phương sai của chúng khoảng $r^2 \zeta_1/n$ (@thm:unbi-u-variance).
- Trong mô hình hiệu ứng ngẫu nhiên cân bằng, các ước lượng thường dùng của các thành phần phương sai là không chệch tốt nhất (@thm:unbi-variance-components), nhưng một trong chúng có thể âm.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $s_\theta$, $I(\theta)$ | hàm điểm và ma trận thông tin | @sec:unbi-information |
| $I_T(\theta)$ | thông tin trong thống kê $T$ | @sec:unbi-information |
| $\tilde s_1$, $I_{11 \cdot 2}$ | hàm điểm hiệu quả và thông tin hiệu quả | @sec:unbi-cramer-rao |
| $J(w)$ | thông tin trong mật độ tiên nghiệm $w$ | @sec:unbi-van-trees |
| $U_n$, $\zeta_c$ | thống kê U, phương sai của hạch khi $c$ đối số đã biết | @sec:unbi-u-statistics |
| $\sigma_A^2$ | phương sai của hiệu ứng của các lô | @sec:unbi-random-effects |
