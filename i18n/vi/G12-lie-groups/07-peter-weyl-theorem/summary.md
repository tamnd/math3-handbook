---
title: "Tóm tắt"
source: content/G12-lie-groups/07-peter-weyl-theorem/summary.md
source_hash: "855acafa"
translator: agent
reviewed_by: ""
---

- Các hệ số ma trận của các biểu diễn bất khả quy khác nhau trực giao với nhau, và các hệ số của $V$ có trung bình bình phương $\lVert v \rVert^2\lVert w \rVert^2/d_V$ (@thm:pewe-orthogonality).
- Đặc trưng xác định một biểu diễn, sai khác một đẳng cấu (@cor:pewe-characters).
- Toán tử $h \mapsto k * h$ với một $k$ liên tục là compact và giao hoán với các phép tịnh tiến $R_a$ (@lem:pewe-compact). Các không gian riêng của nó ứng với các trị riêng $\ne 0$ gồm các hệ số ma trận.
- Các hệ số ma trận sinh ra một không gian con trù mật của $C(G)$ và của $L^2(G)$ (@thm:pewe-peter-weyl).
- Một nhóm Lie compact là một nhóm đóng các ma trận unita (@cor:pewe-faithful). Một nhóm compact không có nhóm con nhỏ là một nhóm Lie (@cor:pewe-compact-lie).
- $f = \sum_V d_V \, f * \chi_V$ trong $L^2(G)$ (@thm:pewe-plancherel), và hội tụ đều với $f$ trơn trên một nhóm Lie (@prop:pewe-smooth-series). Các đặc trưng là một cơ sở trực chuẩn của các hàm lớp (@cor:pewe-class-functions).
- Một biểu diễn unita của một nhóm compact là một tổng trực giao của các biểu diễn bất khả quy hữu hạn chiều (@thm:pewe-unitary).
- Số lần $V$ xuất hiện trong $L^2(G/H)$ là số chiều của $V^H$ (@thm:pewe-frobenius).
- Với một bước ngẫu nhiên bất biến dưới phép liên hợp, sau $n$ lần nhân, khoảng cách đến độ đo Haar nhiều nhất là $\frac12\big( \sum_{V \ne 1} d_V^2|r_V|^{2n} \big)^{1/2}$ (@thm:pewe-random-walk).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $d_V$, $\chi_V$ | số chiều và đặc trưng của $V$ | @sec:pewe-orthogonality |
| $\varphi_{v,w}$ | hệ số ma trận $\langle v, gw \rangle$ | @sec:pewe-orthogonality |
| $\mathcal{M}(V)$ | không gian sinh bởi các hệ số ma trận của $V$ | @sec:pewe-orthogonality |
| $\mathcal{R}(G)$ | đại số các hàm biểu diễn | @sec:pewe-orthogonality |
| $\widehat{G}$ | tập các lớp biểu diễn bất khả quy của $G$ | @sec:pewe-orthogonality |
| $L_a$, $R_a$ | các phép tịnh tiến $h(a^{-1}g)$ và $h(ga)$ | @sec:pewe-convolution |
| $f * h$ | tích chập trên $G$ | @sec:pewe-convolution |
| $T_k$ | toán tử $h \mapsto k * h$ | @sec:pewe-convolution |
| $\hat f(V)$ | hệ số Fourier của $f$, một ánh xạ tuyến tính của $V$ | @sec:pewe-plancherel |
| $\operatorname{Hom}_G(V, H)$ | không gian các $G$-ánh xạ $V \to H$ | @sec:pewe-unitary |
| $\operatorname{Ind}_H^G$ | biểu diễn cảm sinh, như trong $\operatorname{Ind}_H^G E$ | @sec:pewe-frobenius |
| $\mu_n$ | phân phối của bước ngẫu nhiên sau $n$ bước | @sec:pewe-random-walk |
| $r_V$ | nhân tử trên $V$ ứng với một lần nhân của bước ngẫu nhiên | @sec:pewe-random-walk |
| $d_{TV}(\mu_n, \mu_G)$ | khoảng cách biến phân toàn phần | @sec:pewe-random-walk |
