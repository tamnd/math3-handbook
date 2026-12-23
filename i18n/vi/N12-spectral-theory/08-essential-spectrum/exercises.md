---
title: "Bài tập"
source: content/N12-spectral-theory/08-essential-spectrum/exercises.md
source_hash: "7c192896"
translator: agent
reviewed_by: ""
---

::: exercise exr:essp-projection {level=1}
Cho $P$ là một phép chiếu trực giao. Tìm $\sigma(P)$, $\sigma_d(P)$ và $\sigma_{ess}(P)$ khi ảnh và hạt nhân của $P$ hữu hạn chiều hay vô hạn chiều, trong cả bốn trường hợp.
:::

::: exercise exr:essp-compact {level=1}
Cho $T$ compact và tự liên hợp trên một không gian vô hạn chiều. Chứng minh rằng $\sigma_{ess}(T) = \{0\}$, trước hết từ @thm:essp-weyl rồi từ phần 2 của @prop:essp-characterization và các trị riêng của $T$.
:::

::: exercise exr:essp-multiplication {level=1}
Cho $A = M_x$ trên $L^2(0, 1)$ và $\lambda \in [0, 1]$. Chứng minh rằng $x_n = \sqrt n \, \chi_{I_n}$, với $I_n$ là một khoảng có độ dài $\frac1n$ trong $[0, 1]$ chứa $\lambda$, là một dãy Weyl kỳ dị của $\lambda$. Suy ra rằng $\sigma_{ess}(A) = [0, 1]$.
:::

::: exercise exr:essp-free-band {level=1}
Cho $v = 0$ trong @eq:essp-jacobi. Chứng minh rằng $\sigma(H) = [-2, 2]$ theo ba cách: từ $H(\theta) = 2 \cos\theta$, từ $\Delta(E) = E$, và từ @ex:essp-period-two với $a = 0$.
:::

::: exercise exr:essp-characterization {level=2}
Chứng minh @prop:essp-characterization. Với phần 1, dùng các phần 1 và 2 của @prop:spub-spectrum-support và thu nhỏ $\varepsilon$ cho đến khi $E((\lambda - \varepsilon, \lambda + \varepsilon)) = E(\{\lambda\})$. Với phần 3, chứng minh rằng tập các $\lambda$ trong phần 2 đóng.
:::

::: exercise exr:essp-compact-resolvent {level=2}
Chứng minh @cor:essp-compact-resolvent bằng @thm:spub-compact-resolvent. Nếu $\sigma_{ess}(A) = \emptyset$, phủ $[-n, n]$ bằng hữu hạn khoảng như trong phần 2 của @prop:essp-characterization, và chứng minh rằng $E([-n, n])$ có hạng hữu hạn. Sau đó dựng một dãy trực chuẩn đầy đủ gồm các vectơ riêng.
:::

::: exercise exr:essp-confining {level=2}
Chứng minh @thm:essp-confining theo các bước nêu sau phát biểu của nó. Chứng minh rằng một tập bị chặn trong $Q(q)$ thỏa mãn @eq:essp-tails và cận cho các phép tịnh tiến thì hoàn toàn bị chặn trong $L^2(\mathbb{R}^n)$, và suy ra rằng $(H + c + 1)^{-1/2}$ và do đó $(H + c + 1)^{-1}$ compact.
:::

::: exercise exr:essp-fredholm {level=2}
Chứng minh @prop:essp-fredholm. Với $\lambda \in \sigma_d(A)$, chứng minh bằng định lý phổ rằng ảnh của $A - \lambda$ là $\operatorname{ran} E(\{\lambda\})^\perp$. Với $\lambda \in \sigma_{ess}(A)$ và $\ker(A - \lambda)$ hữu hạn chiều, lấy một dãy Weyl kỳ dị trực giao với $\ker(A - \lambda)$, và chứng minh rằng ảnh của $A - \lambda$ không thể đóng.
:::

::: exercise exr:essp-sech-one {level=2}
Cho $H = -\frac{d^2}{dx^2} - 2 \operatorname{sech}^2 x$. Kiểm tra rằng $u = (\tanh x - ik) e^{ikx}$ là nghiệm của $H u = k^2 u$, và rằng $\operatorname{sech} x$ là hàm riêng duy nhất có trị riêng âm. So sánh $u$ khi $x \to \pm\infty$, và chứng minh rằng giếng này không phản xạ sóng: không có số hạng $e^{-ikx}$ ở phía nào cả.
:::

::: exercise exr:essp-sech-family {level=3}
Cho $H_n = -\frac{d^2}{dx^2} - n(n + 1) \operatorname{sech}^2 x$ và $a_n = \frac{d}{dx} + n \tanh x$. Chứng minh rằng $a_n^* a_n = H_n + n^2$ và $a_n a_n^* = H_{n-1} + n^2$, và rằng hạt nhân của $a_n$ sinh bởi $\operatorname{sech}^n x$. Suy ra bằng quy nạp rằng $\sigma_d(H_n) = \{ -1, -4, \ldots, -n^2 \}$, mỗi trị riêng đều đơn, và $\sigma_{ess}(H_n) = [0, \infty)$.
:::

::: exercise exr:essp-step {level=3}
Cho $V = -\chi_{(0, \infty)}$ trên $\mathbb{R}$. Chứng minh rằng $M_V$ có cận tương đối $0$ đối với $H_0 = -\frac{d^2}{dx^2}$, nhưng $\sigma_{ess}(H_0 + V) = [-1, \infty)$. Dùng các dãy Weyl ở $+\infty$ và $H_0 + V \ge -1$. Vì sao $M_V$ không compact tương đối đối với $H_0$?
:::

::: exercise exr:essp-jacobi-limit {level=3}
Cho $(H u)(n) = a_n u(n + 1) + a_{n-1} u(n - 1) + b_n u(n)$ trên $\ell^2(\mathbb{Z})$ với các số thực $a_n \to 1$ và $b_n \to b$ khi $|n| \to \infty$. Chứng minh rằng $H$ khác $H_b = H_{free} + b$ một toán tử compact, và rằng $\sigma_{ess}(H) = [b - 2, b + 2]$. Làm như vậy trên $\ell^2(\mathbb{N})$, bằng cách so sánh $H_{free}$ trên $\ell^2(\mathbb{Z})$ với các thu hẹp của nó lên hai nửa đường thẳng.
:::

::: exercise exr:essp-kronig-limit {level=3}
Trong mô hình Kronig-Penney với $\alpha > 0$, cho $f(k) = \cos k + \frac{\alpha}{2k} \sin k$. Chứng minh rằng tập các $k \in ((m - 1)\pi, m\pi]$ với $|f(k)| \le 1$ chứa $m\pi$ và nằm trong $[m\pi - \varepsilon_m(\alpha), m\pi]$ với $\varepsilon_m(\alpha) \to 0$ khi $\alpha \to \infty$. Vậy các dải co lại về các năng lượng $m^2 \pi^2$, là các trị riêng Dirichlet của $(0, 1)$. Giải thích điều này bằng điều kiện $u(n) = 0$ khi qua giới hạn.
:::

::: exercise exr:essp-period-three {level=3}
Cho $p = 3$. Viết ra $H(\theta)$, kiểm tra trực tiếp phần 1 của @thm:essp-floquet-bloch, và chứng minh rằng $\det (E - H(\theta)) = \Delta(E) - 2 \cos\theta$ với $\Delta(E) = (E - v_0)(E - v_1)(E - v_2) - (E - v_0) - (E - v_1) - (E - v_2)$. Với $v = (0, 0, c)$, chứng minh rằng các dải chạm nhau khi $c = 0$, và rằng khi $c \ne 0$ có ba dải tách nhau bởi hai khe. Một nghiệm của $\Delta \mp 2$ là nghiệm kép đúng khi $H(0)$ hoặc $H(\pi)$ có một trị riêng kép.
:::

::: exercise exr:essp-weyl-form {level=4 source=weyl1909}
Weyl [@weyl1909] nghiên cứu tập các điểm giới hạn của phổ của một toán tử tự liên hợp bị chặn $A$, cùng với các trị riêng có bội vô hạn của nó. Ông chứng minh rằng tập này không thay đổi khi thêm vào một toán tử tự liên hợp compact.

1. Chứng minh rằng tập này là $\sigma_{ess}(A)$, và suy ra kết quả của Weyl từ @thm:essp-weyl.
2. Cho $r_1, r_2, \ldots$ liệt kê các số hữu tỉ trong $[0, 1]$, và cho $D$ là toán tử đường chéo với các trị riêng $r_j$. Chứng minh rằng $\sigma_{ess}(D) = \sigma_{ess}(M_x) = [0, 1]$ trên $L^2(0, 1)$, mặc dù có một cơ sở trực chuẩn gồm các vectơ riêng của $D$, còn $M_x$ không có trị riêng nào.
3. Weyl cũng chứng minh rằng có thể chọn $D$ sao cho $M_x - U D U^{-1}$ compact với một toán tử unita $U$. Giải thích vì sao điều này không mâu thuẫn với @thm:essp-weyl.
:::

::: exercise exr:essp-kronig-wells {level=4 source=kronigpenney1931}
Kronig và Penney [@kronigpenney1931] lấy các rào thế có độ cao $V_0$ và độ rộng $b$ trong mỗi chu kỳ $1$.

1. Với $0 < E < V_0$, $k = \sqrt E$ và $\kappa = \sqrt{V_0 - E}$, chứng minh rằng
$$ \Delta(E) = 2 \cos (k(1 - b)) \cosh (\kappa b) + \frac{\kappa^2 - k^2}{k \kappa} \sin (k(1 - b)) \sinh (\kappa b) . $$
2. Cho $b \to 0$ với $V_0 b = \alpha$ cố định, và chứng minh rằng $\Delta(E) \to 2 \cos k + \frac{\alpha}{k} \sin k$, từ đó có @eq:essp-kronig-penney.
3. Trong mô hình giới hạn, chứng minh rằng không có phổ ở dưới $0$ khi $\alpha \ge 0$, và rằng khi $\alpha < 0$, dải thấp nhất bắt đầu tại $-\kappa^2 < 0$ với $2 \cosh \kappa + \frac{\alpha}{\kappa} \sinh \kappa = 2$.
:::

::: exercise exr:essp-box-sech {level=2 compute=true}
Dùng `BoxEigenvalues` của `examples/N12/essential`, tính bốn trị riêng thấp nhất của $-\frac{d^2}{dx^2} - 6 \operatorname{sech}^2 x$ trên $(-L, L)$ với $h = 10^{-3}$ cho $L = 5, 10, 20, 40$. Chứng tỏ rằng hai trị riêng đầu hội tụ tới $-4$ và $-1$, và so sánh các trị riêng còn lại với $\big( \frac{m\pi}{2(L - 3/2)} \big)^2$, $m = 1, 2$. Dùng các nghiệm $(3 \tanh^2 x - 3ik \tanh x - 1 - k^2) e^{ikx}$ để giải thích số $\frac32$.
:::

::: exercise exr:essp-lean-compact {level=2 lean=true}
Chứng minh trong Lean với Mathlib rằng với các ánh xạ tuyến tính liên tục $S$, $T$ trên một không gian định chuẩn trên $\mathbb{C}$, nếu $S$ và $T - S$ compact thì $T$ compact, dùng `IsCompactOperator.add`. Sau đó chứng minh rằng "$C - A$ compact" là một quan hệ bắc cầu. Theo @thm:essp-weyl, mọi toán tử tự liên hợp bị chặn trong cùng một lớp của quan hệ này có cùng phổ cốt yếu.
:::

## Cùng trao đổi

- Phổ cốt yếu ổn định, còn phổ rời rạc thì không. Một thí nghiệm đo phổ nào, và một máy tính tìm ra phổ nào?
- Một thế giảm dần không làm $[0, \infty)$ dịch chuyển, một thế tăng vô hạn xóa bỏ nó, một thế tuần hoàn cắt các khe vào nó. Một thế tăng vô hạn ở một phía và giảm dần ở phía kia thì làm gì?
- Dự án: dùng `Bands` của `examples/N12/essential`, tính các dải của $v(n) = 2 \cos (2\pi n q/p)$ cho các phân số $q/p$ với $p \le 30$, và vẽ chúng theo $q/p$. So sánh bức tranh này với toán tử hầu Mathieu được nêu trong @sec:essp-periodic.
