---
title: Tóm tắt
source: content/P4-stochastic-processes/11-brownian-paths/summary.md
source_hash: "a2f46e86"
translator: agent
reviewed_by: ""
---

- Chuyển động sau một thời điểm cố định $s$ là một chuyển động Brown độc lập với $\mathcal{F}_{s+}$ (@prop:bpth-markov). Do đó mỗi biến cố của $\mathcal{F}_{0+}$ có xác suất $0$ hoặc $1$ (@thm:bpth-blumenthal), và hầu chắc chắn quỹ đạo có vô hạn không điểm trong mỗi khoảng $(0, \varepsilon)$ (@cor:bpth-zeros-near-zero).
- Hầu chắc chắn số gia lớn nhất trên một khoảng thời gian $h$ trong $[0, 1]$, chia cho $\sqrt{2 h \log(1/h)}$, dần về $1$ khi $h \downarrow 0$ (@thm:bpth-levy-modulus).
- Hầu chắc chắn giới hạn trên của $B_t / \sqrt{2 t \log \log t}$ khi $t \to \infty$ bằng $1$, và giới hạn dưới bằng $-1$ (@thm:bpth-lil). Tại một thời điểm cố định $s$, các số gia $B_{s+h} - B_s$ tuân theo cùng luật đó với $\sqrt{2 h \log \log(1/h)}$ khi $h \downarrow 0$ (@cor:bpth-local-lil).
- Hầu chắc chắn quỹ đạo không đơn điệu trên bất kỳ khoảng nào có độ dài dương (@prop:bpth-nowhere-monotone). Hầu chắc chắn mọi cực đại địa phương đều ngặt, và tập các thời điểm cực đại địa phương là đếm được và trù mật (@prop:bpth-local-maxima).
- Hầu chắc chắn quỹ đạo không có điểm tăng nào (@prop:bpth-no-increase, chứng minh ở dạng phác thảo).
- Hầu chắc chắn tập không điểm là tập đóng, không bị chặn và có độ đo Lebesgue $0$ (@prop:bpth-zero-set).
- Hầu chắc chắn tổng các số gia tuyệt đối trên các bước $2^{-n}$ tính đến $t$ tăng như $\sqrt{2/\pi} \, t \, 2^{n/2}$ với mọi $t > 0$ (@prop:bpth-infinite-variation). Hầu chắc chắn $\int_0^t B \, dB$ không phải là một tích phân Riemann-Stieltjes (@ex:bpth-stieltjes).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $B$ | một chuyển động Brown | @sec:bpth-opening |
| $M(h)$ | số gia lớn nhất trên một khoảng thời gian $h$ trong $[0, 1]$ | @sec:bpth-opening |
| $\mathcal{F}_{t+}$ | giới hạn phải của bộ lọc của $B$ tại $t$ | @sec:bpth-blumenthal |
| $g(h)$ | hàm $\sqrt{2 h \log(1/h)}$ | @sec:bpth-modulus |
| $\omega(h)$ | số gia lớn nhất trên một khoảng thời gian không quá $h$ trong $[0, 1]$ | @sec:bpth-modulus |
| $\psi(t)$ | hàm $\sqrt{2 t \log \log t}$ | @sec:bpth-lil |
| $M_{a,b}$ | giá trị lớn nhất của $B$ trên $[a, b]$ | @sec:bpth-nowhere |
| $S_k$ | vị trí của một bước ngẫu nhiên sau $k$ bước | @sec:bpth-increase |
| $\mathcal{Z}$ | tập không điểm của $B$ | @sec:bpth-zeros |
| $V_n(t)$ | tổng các số gia tuyệt đối trên các bước $2^{-n}$ tính đến $t$ | @sec:bpth-variation |
