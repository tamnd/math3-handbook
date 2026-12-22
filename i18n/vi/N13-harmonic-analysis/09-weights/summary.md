---
title: "Tóm tắt"
source: content/N13-harmonic-analysis/09-weights/summary.md
source_hash: "76b83eb0"
translator: agent
reviewed_by: ""
---

- Hàm trọng $|x|^a$ cho một hàm cực đại bị chặn trên $L^p$ khi và chỉ khi $-n < a < n(p-1)$ (@prop:hwt-power).
- Điều kiện $A_p$ chặn $w_Q \, (v_Q)^{p-1}$ trên mọi hình lập phương, với hàm trọng đối ngẫu $v = w^{1-p'}$ (@def:hwt-ap). Điều kiện $A_1$ là $Mw \le Cw$ hầu khắp nơi (@def:hwt-a1).
- Điều kiện $A_p$ tương đương với cận yếu của $M$ trên $L^p(w)$ với $1 \le p < \infty$ (@thm:hwt-weak), và với cận mạnh với $1 < p < \infty$ (@thm:hwt-muckenhoupt).
- Mỗi trọng $A_p$ có tính chất Hölder ngược (@thm:hwt-reverse-holder). Vậy $w$ thuộc $A_q$ với một $q < p$ nào đó.
- Thuật toán Rubio de Francia cho các hàm trội thuộc $A_1$ (@lem:hwt-algorithm). Mỗi trọng $A_p$ là $w_1 w_2^{1-p}$ với $w_1$ và $w_2$ là các trọng $A_1$ (@thm:hwt-jones).
- Lôgarit của một trọng $A_2$ thuộc BMO. Với hàm thực $b \in \mathrm{BMO}$ và $c > 0$ nhỏ, hàm $e^{cb}$ là một trọng $A_2$ (@prop:hwt-log).
- Các toán tử Calderón-Zygmund bị chặn trên $L^p(w)$ với $w \in A_p$ và $1 < p < \infty$ (@thm:hwt-singular). Với biến đổi Hilbert đây cũng là điều kiện cần (@prop:hwt-necessary).
- Các cận trong $L^r(W)$ với mọi $W \in A_r$ và một $r$ cho các cận trong $L^p(w)$ với mọi $w \in A_p$ và mọi $p$ (@thm:hwt-extrapolation), và các cận cho các dãy hàm (@cor:hwt-vector).
- Chuẩn của $M$ trên $L^p(w)$ không quá $C [w]_{A_p}^{1/(p-1)}$ (@thm:hwt-buckley). Một toán tử thưa trên $L^2(w)$ có chuẩn không quá $\frac4\eta [w]_{A_2}$ (@thm:hwt-sparse).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $w(E)$ | tích phân của hàm trọng $w$ trên $E$ | @sec:hwt-opening |
| $L^p(w)$ | không gian $L^p$ của độ đo $w \, dx$ | @sec:hwt-opening |
| $[w]_{A_p}$ | đặc trưng $A_p$ của $w$ | @sec:hwt-condition |
| $v$ | hàm trọng đối ngẫu $w^{1-p'}$ | @sec:hwt-condition |
| $M_\mu$ | hàm cực đại của độ đo $\mu$ | @sec:hwt-weak |
| $D$, $\theta$ | các hằng số của @eq:hwt-a-infinity | @sec:hwt-reverse-holder |
| $\mathcal{R} h$ | tổng của thuật toán Rubio de Francia | @sec:hwt-factors |
| $M^\tau$ | hàm cực đại trên lưới $\mathcal{D}^\tau$ | @sec:hwt-sharp |
| $\mathcal{A}_{\mathcal{S}}$ | toán tử thưa của họ $\mathcal{S}$ | @sec:hwt-sharp |
