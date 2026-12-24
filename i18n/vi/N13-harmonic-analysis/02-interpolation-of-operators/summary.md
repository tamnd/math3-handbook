---
title: "Tóm tắt"
source: content/N13-harmonic-analysis/02-interpolation-of-operators/summary.md
source_hash: "fb862c75"
translator: agent
reviewed_by: ""
---

- Một cận từ $L^p$ đến $L^q$ là một điểm $(\frac1p, \frac1q)$ của biểu đồ kiểu (@def:hip-type).
- Với một hàm giải tích bị chặn trong một dải, lôgarit của cận trên đúng trên một đường thẳng đứng là hàm lồi (@thm:hip-three-lines). Hàm được phép tăng đến mức $\exp(A e^{a|y|})$ với $a < \pi$ (@prop:hip-growth).
- Một toán tử tuyến tính trên các hàm phức có các cận tại hai điểm thì có mọi cận ở giữa chúng, với hằng số $M_0^{1-\theta} M_1^\theta$ (@thm:hip-riesz-thorin). Từ đó ta có các bất đẳng thức Hausdorff-Young và Young (@cor:hip-hausdorff-young, @cor:hip-young).
- Tiêu chuẩn Schur chặn một toán tử bằng nhân của nó và hai hàm trọng (@prop:hip-schur), và cho chuẩn chính xác với $\frac{1}{x + y}$ (@prop:hip-hilbert-kernel).
- Một toán tử dưới tuyến tính có các cận yếu tại hai điểm với $p_j \le q_j$ và $q_0 \ne q_1$ thì có các cận mạnh ở giữa chúng (@thm:hip-marcinkiewicz).
- Bản sắp xếp lại $f^*$ có cùng hàm phân phối với $f$, và $t^{1/p} f^*(t)$ xác định các không gian Lorentz (@def:hip-rearrangement, @def:hip-lorentz).
- Với một toán tử tuyến tính, các cận yếu trên hàm chỉ thị là đủ nếu $p_0 \ne p_1$, $q_0 \ne q_1$, $q_j > 1$ và $p \le q$ (@thm:hip-restricted).
- Tích phân phân thứ đưa $L^p$ vào $L^q$ với $\frac1q = \frac1p - \frac an$ và $1 < p < \frac na$ (@thm:hip-hls).
- Định lý Riesz-Thorin cũng đúng cho một họ giải tích $T_z$ (@thm:hip-stein).
- Phương pháp lũy thừa cho các cận dưới của chuẩn của một ma trận, và cho chính chuẩn đó nếu các phần tử dương và $p \ge q$ (@alg:hip-norm, @prop:hip-power).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $S$ | dải đóng mà trên đó $\operatorname{Re} z$ nằm giữa 0 và 1 | @sec:hip-three-lines |
| $M_0, M_1$ | các cận tại hai đầu mút | @sec:hip-riesz-thorin |
| $f^*$ | bản sắp xếp lại giảm của $f$ | @sec:hip-lorentz |
| $L^{p,q}(\mu)$ | không gian Lorentz | @sec:hip-lorentz |
| $T_a$ | tích chập với lũy thừa $a - n$ của độ dài của $x$ | @sec:hip-fractional |
| $T_z$ | một họ giải tích các toán tử | @sec:hip-stein |
