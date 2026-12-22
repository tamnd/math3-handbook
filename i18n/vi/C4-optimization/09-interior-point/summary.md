---
title: "Tóm tắt"
source: content/C4-optimization/09-interior-point/summary.md
source_hash: "dcdabee8"
translator: agent
reviewed_by: ""
---

- Hàm phạt bậc hai $f + \frac\rho2 \lVert h \rVert^2$ biến một bài toán có ràng buộc đẳng thức thành các bài toán không ràng buộc. Các điểm cực tiểu của nó hội tụ tới một nghiệm khi $\rho \to \infty$, và $\rho h$ ước lượng các nhân tử, nhưng số điều kiện của ma trận Hesse tăng như $\rho$. Hàm phạt $\ell_1$ là chính xác với một $\rho$ hữu hạn, với cái giá là một điểm gãy (@def:ipm-quadratic-penalty, @thm:ipm-penalty-convergence, @prop:ipm-penalty-multiplier, @prop:ipm-penalty-conditioning, @prop:ipm-exact-penalty).
- Hàm Lagrange tăng cường thêm số hạng nhân tử $\langle \nu, h \rangle$. Phương pháp nhân tử cập nhật $\nu$ bằng $\rho h$, một bước leo trên một hàm đối ngẫu, và nó hội tụ với một $\rho$ vừa phải (@def:ipm-augmented-lagrangian, @alg:ipm-multipliers, @prop:ipm-multipliers-dual-ascent).
- Hàm chắn lôgarit $\varphi = -\sum_i \log(-g_i)$ là lồi. Các điểm cực tiểu $x^*(t)$ của $t f + \varphi$ tạo thành đường trung tâm, và mỗi điểm của nó cho một điểm đối ngẫu với khe đối ngẫu $m/t$. Phương pháp hàm chắn định tâm, tăng $t$ lên theo hệ số $\kappa$, rồi định tâm lại (@def:ipm-log-barrier, @def:ipm-central-path, @thm:ipm-central-path-gap, @alg:ipm-barrier, @cor:ipm-barrier-count).
- Một hàm tự tương hợp có $\lvert \phi''' \rvert \le 2 \phi''^{3/2}$ trên mọi đường thẳng. Phương pháp Newton tắt dần trên một hàm như vậy cần nhiều nhất $(f(x_0) - p^*)/\gamma + \log_2 \log_2 (1/\varepsilon)$ bước, và cận này không chứa hằng số nào của hàm (@def:ipm-self-concordant, @prop:ipm-self-concordant-calculus, @thm:ipm-self-concordant-newton).
- Với một quy hoạch tuyến tính, đường trung tâm được cho bởi $Ax = b$, $A^{\mathsf T} y + s = c$, $x_j s_j = \mu$. Phương pháp bước ngắn giữ các điểm lặp trong $\mathcal{N}_2(0.4)$, nhân $\mu$ với $1 - 0.4/\sqrt n$, và cần $2.5 \sqrt n \log(\mu_0/\varepsilon)$ bước (@prop:ipm-relaxed-kkt, @def:ipm-neighbourhood, @prop:ipm-newton-stays-near, @thm:ipm-short-step).
- Phương pháp Mehrotra xuất phát từ các điểm không chấp nhận được, chọn $\sigma = (\mu_a/\mu)^3$ từ một bước afin, hiệu chỉnh số hạng bậc hai, và giải các bài toán ngẫu nhiên của chương này trong $8$ đến $17$ bước (@alg:ipm-primal-dual).
- Quy hoạch nửa xác định và quy hoạch nón bậc hai thay góc tọa độ không âm bằng một nón tự đối ngẫu. Đối ngẫu yếu luôn đúng, và đối ngẫu mạnh đúng khi có tính chấp nhận được ngặt. Các hàm chắn $-\log(t^2 - \lVert x \rVert^2)$ và $-\log \det X$ cho khe đối ngẫu $\vartheta/t$ trên đường trung tâm (@def:ipm-sdp, @thm:ipm-sdp-duality, @prop:ipm-socp-barrier).
- Mỗi bước giải một hệ Newton, trong thực tế bằng hệ phương trình chuẩn $A D A^{\mathsf T} \Delta y = r$ và một phân tích Cholesky thưa với mẫu cố định.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $P_\rho$ | hàm phạt bậc hai $f + \frac\rho2 \lVert h \rVert^2$ với tham số phạt $\rho$ | @sec:ipm-penalty |
| $L_\rho(x, \nu)$ | hàm Lagrange tăng cường $f + \langle \nu, h \rangle + \frac\rho2 \lVert h \rVert^2$ | @sec:ipm-augmented |
| $\varphi$ | hàm chắn lôgarit $-\sum_i \log(-g_i)$ | @sec:ipm-barrier |
| $x^*(t)$ | điểm của đường trung tâm, điểm cực tiểu của $t f + \varphi$ | @sec:ipm-barrier |
| $\lambda^*(t)$ | điểm đối ngẫu $\lambda_i^*(t) = -1/(t g_i(x^*(t)))$ của đường trung tâm | @sec:ipm-barrier |
| $\kappa$ | hệ số tăng của tham số phạt hoặc tham số chắn | @sec:ipm-barrier |
| $\phi$ | thu hẹp $\phi(s) = f(x + s v)$ của $f$ lên một đường thẳng | @sec:ipm-self-concordance |
| $\mu$ | độ đo đối ngẫu $\langle x, s \rangle / n$ | @sec:ipm-path-following |
| $\theta$ | độ rộng của lân cận $\mathcal{N}_2(\theta)$ | @sec:ipm-path-following |
| $\mathcal{N}_2(\theta)$ | lân cận $\lVert XSe - \mu e \rVert \le \theta \mu$ của đường trung tâm | @sec:ipm-path-following |
| $\sigma$ | tham số định tâm, với mục tiêu $\sigma \mu$ | @sec:ipm-path-following |
| $r_p, r_d, r_c$ | các phần dư $b - Ax$, $c - A^{\mathsf T} y - s$ và $\sigma \mu e - XSe$ | @sec:ipm-path-following |
| $D$ | ma trận đường chéo $XS^{-1}$ của hệ phương trình chuẩn | Mục Liên hệ |
| $\vartheta$ | tham số của một hàm chắn với $\varphi(sx) = \varphi(x) - \vartheta \log s$ | @sec:ipm-conic |
