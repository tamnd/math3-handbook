---
title: "Tóm tắt"
source: content/G8-riemannian-geometry/05-jacobi-fields/summary.md
source_hash: "6e155e0d"
translator: agent
reviewed_by: ""
---

- Các họ đường trắc địa có trường biến phân với $J'' + R(J, \gamma')\gamma' = 0$, và mỗi nghiệm đến từ một họ (@thm:jac-equation). Các nghiệm tạo thành một không gian có số chiều $2n$. Với hai nghiệm bất kỳ, $\langle J', V \rangle - \langle J, V' \rangle$ là hằng số (@lem:jac-wronskian).
- Vectơ $d(\exp_p)_{tv}(tw)$ là trường Jacobi với $J(0) = 0$ và $J'(0) = w$ (@prop:jac-dexp). Với độ cong hằng, nó là $\mathrm{sn}_k(t) E(t)$ (@prop:jac-constant).
- Các điểm liên hợp với $p$ là các giá trị tới hạn của $\exp_p$. Bội không quá $n - 1$, và chỉ có hữu hạn điểm như vậy trên một đường trắc địa compact (@thm:jac-conjugate-critical).
- Ta có $|J|^2 = t^2 - \frac{1}{3} K t^4 + O(t^5)$ (@prop:jac-taylor). Nếu $K \le 0$, thì không có điểm liên hợp nào và $|J| \ge t|w|$ (@prop:jac-nonpositive).
- Ma trận $U = A'A^{-1}$ thỏa mãn $U' + U^2 + R_\gamma = 0$ (@prop:jac-radial). Vậy $\theta^{1/(n-1)}$ lõm cho đến điểm liên hợp đầu tiên nếu $\operatorname{Ric} \ge 0$ (@prop:jac-volume-density).
- Nếu phép vận chuyển song song dọc theo các tia biến $R$ thành $\bar{R}$, thì $\exp_{\bar{p}} \circ \, L \circ (\exp_p)^{-1}$ là một phép đẳng cự giữa các hình cầu chuẩn tắc (@thm:jac-cartan). Chỉ cần hai độ cong là cùng một hằng số (@thm:jac-local-isometry).
- Trường Killing là trường Jacobi (@prop:jac-killing). Trong $\mathbb{C}P^n$, các điểm liên hợp ở $\frac{\pi}{2}$ với bội $1$ và ở $\pi$ với bội $2n - 1$ (@ex:jac-cpn).
- Các tiêu điểm của một siêu mặt trong $\mathbb{R}^n$ là các tâm cong của nó (@ex:jac-centres).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $J$ | một trường Jacobi dọc theo một đường trắc địa | @sec:jac-equation |
| $R_\gamma$ | ánh xạ đối xứng $X \mapsto R(X, \gamma')\gamma'$ | @sec:jac-equation |
| $A'A^{-1}$ | ma trận $U$ của phương trình độ cong xuyên tâm | @sec:jac-volume |
| $\theta$ | mật độ thể tích $\det A$ | @sec:jac-volume |
