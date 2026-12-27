---
title: "Tóm tắt"
source: content/N24-integral-equations/08-riemann-hilbert/summary.md
source_hash: "21b21a24"
translator: agent
reviewed_by: ""
---

- Trong bài toán Riemann-Hilbert, ta tìm một hàm $\Phi$ chỉnh hình ở phía trong và ở phía ngoài $\Gamma$, có các giới hạn liên tục từ hai phía với $\Phi^+ = G\Phi^- + g$, và có bậc hữu hạn ở vô cực (@def:rhpr-problem). Ta đếm nghiệm trong ba lớp: có bậc hữu hạn, bị chặn ở vô cực, và $\Phi(\infty) = 0$.
- Chỉ số $\kappa = \operatorname{wind} G$ là số vòng quay của $G(t)$ quanh 0 khi $t$ chạy một vòng trên $\Gamma$, với miền trong ở bên trái. Chỉ số của một tích bằng tổng các chỉ số, và chỉ số không đổi khi hệ số thay đổi ít. Hàm $G$ có một lôgarit liên tục trên $\Gamma$ khi và chỉ khi $\kappa = 0$, và lôgarit này liên tục Hölder nếu $G$ liên tục Hölder (@prop:rhpr-index).
- Nghiệm chính tắc $X$ được tính từ tích phân Cauchy của $\log(t^{-\kappa}G)$. Nghiệm này không có không điểm, $X^+ = GX^-$, và $z^\kappa X(z) \to 1$ ở vô cực. Các tính chất này xác định nó (@thm:rhpr-canonical). Với một $G$ hữu tỉ, ta có thể đọc nó từ các không điểm và cực điểm.
- Mọi nghiệm của bài toán thuần nhất là $XP$, trong đó $P$ là đa thức. Với $\kappa \ge 0$, các nghiệm bị chặn ở vô cực tạo thành một không gian có số chiều $\kappa + 1$, và các nghiệm có $\Phi(\infty) = 0$ tạo thành một không gian có số chiều $\kappa$ (@thm:rhpr-homogeneous).
- Khi có vế phải $g$, các nghiệm là $X(\Psi + P)$, trong đó $\Psi$ là tích phân Cauchy của $\frac{g}{X^+}$. Với $\kappa$ âm, các mômen đầu tiên của $\frac{g}{X^+}$ phải bằng 0. Số hằng số trừ đi số điều kiện là $\kappa + 1$ đối với các nghiệm bị chặn và là $\kappa$ khi $\Phi(\infty) = 0$ (@thm:rhpr-nonhomogeneous).
- Phương trình $a\varphi + bS\varphi = f$ với $a^2 \ne b^2$ là một bài toán như vậy với $G = \frac{a - b}{a + b}$ và $\Phi(\infty) = 0$. Phương trình này có nghiệm ở dạng đóng, và $aI + bS$ là một toán tử Fredholm trên $C^\alpha(\Gamma)$ có chỉ số $\kappa$ (@thm:rhpr-dominant).
- Trên một cung, ta phải nói rõ $\Phi$ gần như bị chặn tại những đầu mút nào. Mỗi lớp trong bốn lớp có nghiệm chính tắc riêng và chỉ số riêng của lớp, và khi đó mọi số đếm giống như trên một đường cong kín (@thm:rhpr-arcs). Với $G = -1$ trên $[-1, 1]$, bốn hàm là $(z + 1)^{\pm 1/2} (z - 1)^{\pm 1/2}$. Một bước nhảy của $G$ trên một đường cong kín được xử lý theo cùng cách.
- Bài toán Hilbert $\operatorname{Re}(\bar\lambda F) = c$ trong hình tròn, với $\kappa = \operatorname{wind} \lambda$, có $2\kappa + 1$ tham số thực tự do khi $\kappa \ge 0$, và $-2\kappa - 1$ điều kiện thực khi $\kappa < 0$ (@thm:rhpr-hilbert). Bài toán Dirichlet có chỉ số 0.
- Với một ma trận $G$, phân tích $G = X^+ \operatorname{diag}(t^{\kappa_1}, \ldots, t^{\kappa_N}) X^-$ tách bài toán thành từng bài toán riêng lẻ (@thm:rhpr-birkhoff). Các chỉ số riêng đếm các nghiệm (@prop:rhpr-partial-indices). Tổng của chúng là $\operatorname{wind} \det G$ và tổng này ổn định, nhưng từng số có thể nhảy (@ex:rhpr-partial-indices).
- Nếu $G = I + \Delta$ trên đường tròn đơn vị với $\sup|\Delta| = \delta < 1$, thì có đúng một nghiệm với $\Phi(\infty) = I$ theo nghĩa $L^2$. Một chuỗi Neumann cho nghiệm này, và $\Phi - I$ có cỡ $\delta$ (@thm:rhpr-small-norm).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\Gamma$, $D$ | một đường cong kín thuộc lớp $C^2$ với miền trong $D$ ở bên trái; trong @sec:rhpr-arcs, $\Gamma$ là một cung | @sec:rhpr-opening |
| $G$ | hệ số trong $\Phi^+ = G\Phi^- + g$ | @sec:rhpr-opening |
| $g$ | vế phải trong $\Phi^+ = G\Phi^- + g$ | @sec:rhpr-opening |
| $\kappa$, $\operatorname{wind} G$ | chỉ số của hệ số | @sec:rhpr-index |
| $X$ | nghiệm chính tắc, với các giới hạn $X^+$ và $X^-$ trên $\Gamma$ | @sec:rhpr-homogeneous |
| $\Omega$ | tích phân Cauchy của $\log(t^{-\kappa}G)$ | @sec:rhpr-homogeneous |
| $\Psi$, $\mu_m$ | tích phân Cauchy của $\frac{g}{X^+}$ và các mômen $\int_\Gamma \frac{g}{X^+} \tau^m \, d\tau$ | @sec:rhpr-nonhomogeneous |
| $Z$ | hàm $(a + b)X^+ = (a - b)X^-$ | @sec:rhpr-dominant |
| $B$ | tập các đầu mút của một cung mà tại đó $\Phi$ gần như bị chặn | @sec:rhpr-arcs |
| $\gamma_a$, $\gamma_b$ | các số mũ của nghiệm chính tắc tại các đầu mút của một cung | @sec:rhpr-arcs |
| $\lambda$ | hướng trong bài toán Hilbert | @sec:rhpr-hilbert |
| $H$ | toán tử Schwarz: $Hw$ là hàm chỉnh hình trong hình tròn có phần thực $w$ trên đường tròn và $\operatorname{Im}(Hw)(0) = 0$ | @sec:rhpr-hilbert |
| $\kappa_1, \ldots, \kappa_N$ | các chỉ số riêng của một ma trận $G$ | @sec:rhpr-matrix |
| $\Delta$, $\delta$ | ma trận $G - I$ và giá trị lớn nhất của chuẩn của nó | @sec:rhpr-small-norm |
