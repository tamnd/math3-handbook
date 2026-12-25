---
title: "Tóm tắt"
source: content/C6-signal-processing/07-wavelets/summary.md
source_hash: "4b425cb1"
translator: agent
reviewed_by: ""
---

- Một bước của biến đổi Haar đưa mỗi cặp đến tổng và hiệu của nó, chia cho $\sqrt2$. Nó giữ nguyên năng lượng (@prop:wvlt-haar-step). Một bản ghi có một bước nhảy có nhiều nhất một hiệu khác không ở mỗi tỉ lệ.
- Một giải tích đa phân giải là một họ các không gian $V_j$ lớn dần cùng với một hàm tỉ lệ $\varphi$. Bộ lọc của nó thỏa mãn $|m_0(\omega)|^2 + |m_0(\omega + \pi)|^2 = 1$ (@prop:wvlt-refinement).
- Bộ lọc $g[n] = (-1)^n \overline{h[1 - n]}$ cho một sóng con $\psi$, và tất cả các $\psi_{j, k}$ là một cơ sở trực chuẩn của $L^2(\mathbb{R})$ (@thm:wvlt-mallat-meyer).
- Các bộ lọc kèm phép giảm mẫu tính mọi hệ số của $N$ mẫu với ít hơn $4LN$ phép tính, và phép tăng mẫu đưa chúng trở lại (@thm:wvlt-fast).
- Một bộ lọc gương liên hợp hữu hạn có tổng $\sqrt2$ cho một hàm tỉ lệ có giá bị chặn, nếu $m_0$ không có không điểm nào trong $[-\frac\pi2, \frac\pi2]$ (@thm:wvlt-cohen). Thuật toán tầng tính các giá trị của hàm này.
- $\psi$ có ít nhất $p$ mômen triệt tiêu khi và chỉ khi $m_0$ có một không điểm cấp ít nhất $p$ tại $\pi$ (@prop:wvlt-strang-fix). Khi đó các hệ số của một hàm Hölder bậc $\alpha \le p$ không vượt quá $C \, 2^{-j(\alpha + 1/2)}$ (@thm:wvlt-decay). Tại một bước nhảy chúng giảm như $2^{-j/2}$.
- Để có $p$ mômen triệt tiêu, một bộ lọc thực cần $2p$ hệ số, và $2p$ hệ số là đủ (@thm:wvlt-daubechies).
- Các bộ lọc thực đối xứng khác với những bộ lọc có hai hệ số cần hai cặp bộ lọc (@prop:wvlt-symmetric). Sơ đồ nâng dựng các phép biến đổi từ những bước dễ hoàn tác, kể cả với số nguyên (@prop:wvlt-lifting).
- Trong mặt phẳng có ba loại chi tiết, cho các cạnh nằm ngang, thẳng đứng và xiên (@prop:wvlt-two-dimensions).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $f_{j, k}$ | hàm $f$ ở tỉ lệ $j$, dời đi $k$ | @sec:wvlt-mra |
| $\varphi$ | hàm tỉ lệ | @sec:wvlt-mra |
| $\psi$ | sóng con | @sec:wvlt-basis |
| $V_j$ | không gian của tỉ lệ $j$ | @sec:wvlt-mra |
| $W_j$ | các chi tiết giữa $V_j$ và $V_{j+1}$ | @sec:wvlt-basis |
| $P_j$ | phép chiếu trực giao lên $V_j$ | @sec:wvlt-mra |
| $h$ | bộ lọc thông thấp của hàm tỉ lệ | @sec:wvlt-mra |
| $g$ | bộ lọc thông cao của sóng con | @sec:wvlt-basis |
| $m_0$, $m_1$ | các biến đổi của $h$ và $g$, chia cho căn bậc hai của 2 | @sec:wvlt-basis |
| $a_j[k]$ | các trung bình ở tỉ lệ $j$ | @sec:wvlt-fast |
| $d_j[k]$ | các chi tiết ở tỉ lệ $j$ | @sec:wvlt-fast |
| $\Phi$ | tích vô hạn, biến đổi của hàm tỉ lệ | @sec:wvlt-cascade |
| $B_p$ | đa thức nhỏ nhất cho $p$ mômen triệt tiêu | @sec:wvlt-daubechies |
| $\tilde h$ | bộ lọc thông thấp của phần phân tích trong một cặp bộ lọc song trực giao | @sec:wvlt-lifting |
| $\tilde\psi$ | sóng con của phần phân tích trong một cặp song trực giao | @sec:wvlt-lifting |
