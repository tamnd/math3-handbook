---
title: "Tóm tắt"
source: content/N11-elliptic-equations/05-maximum-principles/summary.md
source_hash: "5140fe4f"
translator: agent
reviewed_by: ""
---

- Nguyên lý cực đại yếu: cho $U$ bị chặn, $b$ bị chặn và $Lu \le 0$. Khi đó $\max u = \max_{\partial U} u$ với $c = 0$, và $\max u \le \max_{\partial U} u_+$ với $c \ge 0$ (@thm:emx-weak). Với $c < 0$ điều này có thể sai (@ex:emx-sine). Nguyên lý này cho ta nguyên lý so sánh, tính duy nhất (@cor:emx-comparison) và cận $|u| \le \max_{\partial U} |u| + C \sup |f|$ (@prop:emx-bound).
- Bổ đề Hopf: tại một điểm cực đại trên biên có một hình cầu trong, đạo hàm theo hướng ra ngoài dương (@lem:emx-hopf). Nếu giá trị lớn nhất là $0$, dấu của $c$ không quan trọng.
- Nguyên lý cực đại mạnh: trong một $U$ liên thông, một giá trị lớn nhất $M$ đạt tại một điểm bên trong buộc $u = M$, khi $c = 0$, khi $c \ge 0$ và $M \ge 0$, hoặc khi $M = 0$ (@thm:emx-strong). Vậy một nghiệm trên $u \ge 0$ thì dương hoặc bằng $0$ (@cor:emx-positive).
- Với $c$ có dấu bất kỳ, nếu có một nghiệm trên dương trên $\bar U$ thì nguyên lý này đúng (@prop:emx-supersolution). Một nghiệm trên như vậy tồn tại trong các miền mỏng (@prop:emx-narrow). Với $-\Delta + c$, thể tích nhỏ là đủ (@prop:emx-small-volume).
- Với dạng divergence có các hệ số bị chặn và $c \ge 0$, nguyên lý đúng trong $H^1(U)$ (@thm:emx-weak-solutions). Vậy $Lu = \ell$ có đúng một nghiệm yếu trong $H_0^1(U)$ với mỗi $\ell \in H^{-1}(U)$ (@cor:emx-solvability).
- Nguyên lý cực đại cho $\zeta^2 |\nabla u|^2 + \lambda u^2$ chặn gradient ở bên trong một hình cầu (@prop:emx-bernstein).
- Một nghiệm dương của $-\Delta u = f(u)$ trong một hình cầu với $u = 0$ trên mặt cầu là một hàm xuyên tâm và giảm, với $f$ Lipschitz (@thm:emx-moving-planes). Trong một hình vành khăn điều này sai (@fig:emx-annulus).
- Giữa một nghiệm dưới và một nghiệm trên theo đúng thứ tự có một nghiệm, và một phép lặp tìm ra nghiệm nhỏ nhất và nghiệm lớn nhất (@thm:emx-iteration). Với $\mu > 0$, phương trình logistic có một nghiệm dương khi và chỉ khi $\mu > \lambda_1$ (@prop:emx-logistic).
- Một ma trận có các dấu đúng thì có một nguyên lý cực đại (@prop:emx-discrete). Sai phân trung tâm có các dấu đó khi và chỉ khi $|b| h \le 2$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $L_0$ | toán tử L bỏ số hạng cuối cu, viết là L_0 | @sec:emx-weak |
| $C_n$ | hằng số trong bất đẳng thức Poincaré theo thể tích, viết là C_n | @sec:emx-negative |
| $\Sigma_\lambda$ | chỏm của một hình cầu hoặc một miền, nơi x_1 lớn hơn lambda, viết là Sigma_lambda | @sec:emx-moving-planes |
| $x^\lambda$ | ảnh gương của x qua mặt phẳng x_1 = lambda, viết là x^lambda | @sec:emx-moving-planes |
| $w_\lambda$ | hàm u(x^lambda) - u(x) trên chỏm, viết là w_lambda | @sec:emx-moving-planes |
| $\underline u$ | một nghiệm dưới, nằm dưới nghiệm mà ta tìm | @sec:emx-iteration |
| $\bar u$ | một nghiệm trên, nằm trên nghiệm mà ta tìm | @sec:emx-iteration |
| $L_h$ | ma trận của một lược đồ sai phân với bước h, viết là L_h | @sec:emx-computing |
