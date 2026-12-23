---
title: "Bài tập"
source: content/N12-spectral-theory/02-self-adjointness/exercises.md
source_hash: "f1bb60d5"
translator: agent
reviewed_by: ""
---

::: exercise exr:sadj-multiplication-adjoint {level=1}
Cho $(X, \mu)$ là một không gian độ đo $\sigma$-hữu hạn và $g$ là một hàm đo được trên $X$, hữu hạn hầu khắp nơi. Chứng minh rằng $M_g^* = M_{\bar g}$. Với bao hàm $M_g^* \subset M_{\bar g}$, thử định nghĩa với các hàm $\chi_{X_n} h$, trong đó $X_n = \{ |g| \le n \}$.
:::

::: exercise exr:sadj-derivative-adjoint {level=1}
Cho $D = \frac{d}{dx}$ trên $H^1(0, 1)$. Chứng minh rằng $D^*$ là $-\frac{d}{dx}$ trên $H^1_0(0, 1) = \{ u \in H^1(0, 1) : u(0) = u(1) = 0 \}$. Suy ra từ @thm:sadj-closable kết quả của @exr:ubd-closure-cc: bao đóng của $-i \frac{d}{dx}$ trên $C_c^\infty(0, 1)$, vốn không đóng theo @ex:ubd-cc-not-closed, là $-i \frac{d}{dx}$ trên $H^1_0(0, 1)$.
:::

::: exercise exr:sadj-real-spectrum {level=1}
Cho $A = M_x$ trên $L^2(0, 1)$. Chứng minh rằng $A$ bị chặn và tự liên hợp, rằng $\sigma(A) = [0, 1]$, và rằng $A$ không có trị riêng. Tìm một hàm $f \in L^2(0, 1)$ không nằm trong ảnh của $A - \frac{1}{2}$.
:::

::: exercise exr:sadj-half-line-indices {level=1}
1. Tìm các chỉ số khuyết của $-i \frac{d}{dx}$ trên $C_c^\infty(0, \infty)$ và trên $C_c^\infty(-\infty, 0)$, và chỉ ra rằng không toán tử nào trong hai toán tử này có một mở rộng tự liên hợp.
2. Chứng minh rằng $-\frac{d^2}{dx^2}$ trên $C_c^\infty(0, \infty)$ có các chỉ số $(1, 1)$.
:::

::: exercise exr:sadj-adjoint-graph {level=2}
Chứng minh @prop:sadj-adjoint-graph. Trước hết chỉ ra rằng $J(x, y) = (-y, x)$ là unita trên $\mathcal{H} \oplus \mathcal{H}$ với $J^2 = -1$, và rằng $(J M)^\perp = J (M^\perp)$ với mọi không gian con $M$.
:::

::: exercise exr:sadj-maximal {level=2}
Chứng minh @prop:sadj-maximal. Suy ra rằng hai toán tử tự liên hợp khác nhau không bao giờ là mở rộng của nhau, và rằng bao đóng của $-i \frac{d}{dx}$ trên $C_c^\infty(0, 1)$, tức là $-i \frac{d}{dx}$ trên $H^1_0(0, 1)$, không tự liên hợp.
:::

::: exercise exr:sadj-neumann-domain {level=2}
Cho $A$ là bao đóng của $-\frac{d^2}{dx^2}$ trên $C_c^\infty(0, 1)$, và cho $\omega = \frac{1 - i}{\sqrt 2}$, để $\omega^2 = -i$. Cho $c_+ = \cosh \omega(x - \frac{1}{2})$, $s_+ = \sinh \omega(x - \frac{1}{2})$, và cho $c_-$, $s_-$ là các hàm đó với $\bar\omega$ thay cho $\omega$.

1. Chứng minh rằng $c_\pm, s_\pm$ là một cơ sở trực giao của $K_\pm$, và rằng $\lVert c_+ \rVert = \lVert c_- \rVert$ và $\lVert s_+ \rVert = \lVert s_- \rVert$.
2. Tìm ánh xạ unita $U : K_+ \to K_-$ của @thm:sadj-extensions mà $A_U$ là mở rộng Neumann, $u'(0) = u'(1) = 0$.
:::

::: exercise exr:sadj-bounded-perturbation {level=2}
Cho $A$ tự liên hợp và $B$ bị chặn và tự liên hợp với $D(B) = \mathcal{H}$. Chứng minh rằng $A + B$ trên $D(A)$ là tự liên hợp, và rằng $\sigma(A + B) \subset \mathbb{R}$. $-\frac{d^2}{dx^2} + q$ trên $H^2(\mathbb{R})$ có tự liên hợp với mọi $q$ thực, liên tục, bị chặn không?
:::

::: exercise exr:sadj-bounded-below {level=2}
Chứng minh @prop:sadj-bounded-below. Cho $\lambda < -C$ và cho $u$ là nghiệm của $\tau u = \lambda u$ với $u(0) = u'(0) = 1$. Chứng minh rằng $u \ge 1$ trên $[0, \infty)$, và kết luận bằng @thm:sadj-weyl-alternative.
:::

::: exercise exr:sadj-inverse-square {level=3}
Chứng minh @prop:sadj-inverse-square. Xét riêng các trường hợp $c > -\frac{1}{4}$, $c = -\frac{1}{4}$ (khi các nghiệm là $x^{1/2}$ và $x^{1/2} \log x$) và $c < -\frac{1}{4}$ (khi các số mũ là phức).
:::

::: exercise exr:sadj-point-interaction {level=3}
Cho $A = -\frac{d^2}{dx^2}$ trên $C_c^\infty(\mathbb{R} \setminus \{0\})$.

1. Chứng minh rằng $A^*$ là $-\frac{d^2}{dx^2}$ trên các $u \in L^2(\mathbb{R})$ có các thu hẹp xuống $(-\infty, 0)$ và $(0, \infty)$ nằm trong $H^2$, và rằng các chỉ số của $A$ là $(2, 2)$.
2. Với $\alpha$ thực, cho $B_\alpha$ là $A^*$ trên các $u$ với $u(0+) = u(0-)$ và $u'(0+) - u'(0-) = \alpha u(0)$. Chứng minh rằng $B_\alpha$ là một mở rộng tự liên hợp của $A$.
3. Với $\alpha < 0$, chứng minh rằng $B_\alpha$ có đúng một trị riêng, $-\frac{\alpha^2}{4}$, với hàm riêng $e^{\alpha |x| / 2}$.
:::

::: exercise exr:sadj-two-intervals {level=3}
Cho $I = (0, 1) \cup (2, 3)$ và $A = -i \frac{d}{dx}$ trên $C_c^\infty(I)$ trong $L^2(I)$. Với $u$ trong miền xác định của $A^*$, đặt $b_{\mathrm{in}}(u) = (u(0), u(2))$ và $b_{\mathrm{out}}(u) = (u(1), u(3))$.

1. Chứng minh rằng $A$ có các chỉ số $(2, 2)$.
2. Chứng minh rằng các mở rộng tự liên hợp của $A$ là các thu hẹp của $A^*$ xuống $\{ u : b_{\mathrm{out}}(u) = U b_{\mathrm{in}}(u) \}$, mỗi ma trận unita $U$ cỡ $2 \times 2$ cho một mở rộng.
3. Những $U$ nào cho các mở rộng là tổng của các mở rộng trên $(0, 1)$ và trên $(2, 3)$? Những $U$ nào mô tả một vòng tròn duy nhất có độ dài $2$?
:::

::: exercise exr:sadj-astara {level=3}
Cho $A$ đóng và có miền xác định trù mật, và cho $A^* A$ có miền xác định $\{ x \in D(A) : A x \in D(A^*) \}$.

1. Dùng @prop:sadj-adjoint-graph để chỉ ra rằng mọi $h \in \mathcal{H}$ viết được thành $h = x + A^* A x$ với $x \in D(A^* A)$.
2. Chứng minh rằng $D(A^* A)$ trù mật và $A^* A$ đối xứng với $\langle x, A^* A x \rangle \ge 0$.
3. Kết luận rằng $A^* A$ là tự liên hợp.
:::

::: exercise exr:sadj-punctured-laplacian {level=3}
Cho $A = -\Delta$ trên $C_c^\infty(\mathbb{R}^3 \setminus \{0\})$ và $\omega = \frac{1 - i}{\sqrt 2}$. Chứng minh rằng $u(x) = \frac{e^{-\omega |x|}}{|x|}$ nằm trong $L^2(\mathbb{R}^3)$ và trong $\ker(A^* - i)$. Suy ra rằng $A$ không tự liên hợp cốt yếu, mặc dù $-\Delta$ trên $C_c^\infty(\mathbb{R}^3)$ thì có (@prop:sadj-laplacian). Dùng $\Delta \frac{f(r)}{r} = \frac{f''(r)}{r}$ với $r = |x| > 0$.
:::

::: exercise exr:sadj-weyl-1910 {level=4 source=weyl1910b}
Weyl chứng minh định lý luân phiên bằng các đường tròn của @lem:sadj-weyl-circles và nghiên cứu điểm $m_\infty$ của trường hợp điểm giới hạn. Giữ ký hiệu của @sec:sadj-weyl, với $P_b = \int_0^b |\varphi|^2$.

1. Chứng minh rằng $\operatorname{Im}(\overline{\psi_m(b)} \psi_m'(b)) = -y P_b \big( |m - c_b|^2 - r_b^2 \big)$, trong đó $c_b$ và $r_b$ là tâm và bán kính của $D_b$.
2. Cho $m_\infty \in D_\infty$. Chứng minh rằng $0 \le \operatorname{Im}(\overline{\psi(b)} \psi'(b)) \le \frac{1}{4 y P_b}$ với $\psi = \psi_{m_\infty}$.
3. Trong trường hợp điểm giới hạn, chứng minh rằng $\operatorname{Im} m_\infty = y \int_0^\infty |\psi_{m_\infty}|^2$, và rằng $\psi_{m_\infty}$ là nghiệm duy nhất, sai khác một nhân tử, của $\tau u = z u$ trong $L^2(0, \infty)$.
4. Kiểm tra phần 3 với $q = 0$, $z = i$ và $\alpha = 0$.
:::

::: exercise exr:sadj-von-neumann-1930 {level=4 source=vonneumann1930}
Von Neumann mô tả mọi mở rộng đối xứng đóng, không chỉ các mở rộng tự liên hợp. Cho $A$ đóng và đối xứng.

1. Chứng minh rằng các mở rộng đối xứng đóng $B$ của $A$ tương ứng với các phép đẳng cự $W$ từ một không gian con đóng $D_W \subset K_+$ vào $K_-$, bởi $D(B) = \{ x + u + W u : x \in D(A), \ u \in D_W \}$.
2. Chứng minh rằng $A$ không có mở rộng đối xứng thực sự khi và chỉ khi $n_+ = 0$ hoặc $n_- = 0$.
3. Chứng minh rằng bao đóng của $-i \frac{d}{dx}$ trên $C_c^\infty(0, \infty)$ không có mở rộng đối xứng thực sự và không tự liên hợp.
:::

::: exercise exr:sadj-robin-compute {level=2 compute=true}
Dùng `RobinEigenvalues` của `examples/N12/extensions` để tính ba trị riêng đầu tiên của các mở rộng Robin $u'(0) = h u(0)$, $u'(1) = -h u(1)$ của $-\frac{d^2}{dx^2}$ trên $(0, 1)$ với $41$ giá trị $h = -10, -9.5, \dots, 10$.

1. Kiểm tra rằng các trị riêng tăng theo $h$, và tìm nơi $\lambda_2$ đi qua $0$.
2. Với $h = 10^2, 10^3, 10^4$, so sánh $\lambda_k(h)$ với các giá trị Dirichlet $(k\pi)^2$, và chỉ ra bằng số rằng $h \big( 1 - \lambda_k(h) / (k\pi)^2 \big)$ dần tới $4$.
3. Với $h = -10, -20, -40$, so sánh $\lambda_1$ và $\lambda_2$ với $-h^2$, và $\lambda_3$ với $\pi^2$.
:::

::: exercise exr:sadj-lean {level=2 lean=true}
Trong Mathlib, một toán tử có miền xác định là một `LinearPMap`, viết là `E →ₗ.[ℂ] E`, và `IsSelfAdjoint A` có nghĩa là `A† = A` với toán tử liên hợp `A†` của nó. Phát biểu trong Lean rằng một `A` tự liên hợp trên một không gian Hilbert phức là đóng, và chứng minh nó bằng `IsSelfAdjoint.isClosed`. Đây là phát biểu nào của chương?
:::

## Cùng trao đổi

- Một nhà vật lý viết “toán tử động lượng $p = -i \frac{d}{dx}$”. Giải thích cho một bạn cùng lớp vì sao điều này chưa định nghĩa một toán tử trên $L^2(0, 1)$, và việc chọn $\theta$ có nghĩa gì với một hạt trên một vòng tròn.
- Đối xứng và tự liên hợp là như nhau với các ma trận và với các toán tử bị chặn. Thảo luận xem bước nào của định lý phổ cho ma trận sẽ không còn đúng với $A_c$ trên $(0, 1)$.
- Trong trường hợp đường tròn giới hạn, một hạt cổ điển tới vô cùng trong thời gian hữu hạn. Thảo luận vì sao khi đó cơ học lượng tử cần một điều kiện biên ở vô cùng, và điều đó có thể có ý nghĩa vật lý gì.
- Dự án: tính các đường tròn Weyl với $q(x) = -x^\gamma$ cho vài giá trị $\gamma$ giữa $1$ và $3$, và đoán xem trường hợp điểm giới hạn kết thúc ở đâu.
