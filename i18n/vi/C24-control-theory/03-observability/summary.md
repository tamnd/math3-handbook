---
title: Tóm tắt
source: content/C24-control-theory/03-observability/summary.md
source_hash: "796ebc11"
translator: agent
reviewed_by: ""
---

- Một trạm đo góc của một vệ tinh thấy toàn bộ trạng thái, còn một trạm đo khoảng cách thì bỏ sót góc (@sec:obsv-opening).
- Hai điểm xuất phát cho cùng một đầu ra khi và chỉ khi hiệu của chúng nằm trong $N(C, A) = \ker \mathcal{O}(C, A) = \ker M_T$. Không gian con này là không gian con bất biến lớn nhất của $A$ trong $\ker C$, và cặp quan sát được khi và chỉ khi $\operatorname{rank} \mathcal{O}(C, A) = n$ (@thm:obsv-kalman). Ma trận Gram $M_T$ khôi phục điểm xuất phát từ đầu ra (@prop:obsv-reconstruction).
- $(C, A)$ quan sát được khi và chỉ khi $(A^{\mathsf T}, C^{\mathsf T})$ điều khiển được. Ánh xạ $F$ là toàn ánh khi và chỉ khi bất đẳng thức quan sát đúng với cặp đối ngẫu (@eq:obsv-inequality, @thm:obsv-duality).
- Cặp quan sát được khi và chỉ khi không có vectơ riêng nào của $A$ nằm trong $\ker C$ (@prop:obsv-hautus). Cặp phát hiện được khi và chỉ khi mỗi trị riêng của $A_N$ có phần thực âm (@thm:obsv-detectable).
- Mỗi hệ tách thành bốn phần, và chỉ phần tới được và thấy được có mặt trong $G(s) = C(sI - A)^{-1} B + D$ và trong các tham số Markov $h_k$ (@thm:obsv-four-parts, @prop:obsv-external).
- Mỗi ma trận hữu tỉ hợp thức có một thể hiện (@prop:obsv-realization). Một thể hiện cực tiểu khi và chỉ khi nó điều khiển được và quan sát được, và hai thể hiện cực tiểu khác nhau bởi đúng một phép đổi tọa độ (@thm:obsv-minimal).
- Một dãy $h_k$ có một thể hiện khi và chỉ khi các hạng của các ma trận Hankel khối $H_{r,s}$ có một cận chung. Khi đó một phân tích thành tích của $H_{K,K}$ và ma trận dịch $H^\sigma_{K,K}$ cho một thể hiện cực tiểu (@thm:obsv-ho-kalman).
- Các mẫu với bước $h$ giữ tính quan sát được khi không có hai trị riêng khác nhau nào của $A$ cho cùng một $e^{\lambda h}$ (@prop:obsv-sampling). Với một hệ phi tuyến, $n$ đạo hàm độc lập tuyến tính $D(L_f^k g_j)(x^0)$ phân biệt các điểm xuất phát gần $x^0$ (@thm:obsv-nonlinear).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathcal{O}(C, A)$ | ma trận của tính quan sát được với các khối $C, CA, \dots, CA^{n-1}$ | @sec:obsv-observability |
| $N(C, A)$ | không gian con không quan sát được, hạt nhân của $\mathcal{O}(C, A)$ | @sec:obsv-observability |
| $M_T$ | ma trận Gram của tính quan sát được trên $[0, T]$ | @sec:obsv-observability |
| $F$ | ánh xạ biến một điều khiển $u \in L^2(0, T; \mathbb{R}^m)$ thành $\int_0^T e^{A(T - t)} B u(t) \, dt$ | @sec:obsv-duality |
| $A_N$ | ma trận của $A$ trên $N$ trong một cơ sở $V$ của $N$, với $AV = V A_N$ | @sec:obsv-detectability |
| $\Psi(t)$ | đáp ứng xung $C e^{At} B$ | @sec:obsv-external |
| $G(s)$ | ma trận hữu tỉ $C(sI - A)^{-1} B + D$ | @sec:obsv-external |
| $h_k$ | tham số Markov $C A^{k-1} B$ | @sec:obsv-external |
| $\mathcal{O}_K$, $\mathcal{C}_K$ | các ma trận với các khối $C, \dots, CA^{K-1}$ và $B, \dots, A^{K-1} B$ | @sec:obsv-minimal |
| $H_{r,s}$ | ma trận Hankel khối có khối $h_{i+j-1}$ tại vị trí $(i, j)$ | @sec:obsv-hankel |
| $H^\sigma_{r,s}$ | ma trận Hankel khối dịch có khối $h_{i+j}$ tại vị trí $(i, j)$ | @sec:obsv-hankel |
| $L_f \varphi$ | đạo hàm $D\varphi \cdot f$ của $\varphi$ dọc theo $f$ | @sec:obsv-sampling |
