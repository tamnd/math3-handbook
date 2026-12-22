---
title: "Các phép biến đổi Riesz"
source: content/N13-harmonic-analysis/04-singular-integrals/06-hcz-riesz.md
source_hash: "1f95345e"
translator: agent
reviewed_by: ""
---

Các hàm lẻ đơn giản nhất trên mặt cầu là các tọa độ $\theta_j$. Chúng cho một toán tử với mỗi hướng.

::: definition def:hcz-riesz-transform (Các phép biến đổi Riesz) {lean="none: Mathlib has no singular integrals"}
Cho $c_n = \Gamma(\frac{n+1}{2}) \, \pi^{-(n+1)/2}$. Với $j = 1, \dots, n$ **phép biến đổi Riesz** $R_j$ là
$$ R_j f(x) = \lim_{\varepsilon \to 0} \, c_n \int_{|y| > \varepsilon} \frac{y_j}{|y|^{n+1}} \, f(x - y) \, dy , $$ {#eq:hcz-riesz-transform}
với giới hạn trong $L^p$ cho $f \in L^p(\mathbb{R}^n)$, $1 < p < \infty$, và theo độ đo cho $f \in L^1(\mathbb{R}^n)$.
:::

Nhân là $K(x) = \Omega(x / |x|) |x|^{-n}$ với $\Omega(\theta) = c_n \theta_j$, nên các giới hạn tồn tại theo @thm:hcz-main. Với $n = 1$, $2$, $3$ các hằng số là $c_1 = \frac1\pi = 0.3183$, $c_2 = \frac{1}{2\pi} = 0.1592$ và $c_3 = \frac{1}{\pi^2} = 0.1013$. Với $n = 1$ toán tử $R_1$ là biến đổi Hilbert.

::: proposition prop:hcz-riesz-symbol (Ký hiệu của các phép biến đổi Riesz) {lean="none: new; Mathlib has the multipliers of tempered distributions, but no Riesz transforms"}
Trên $L^2(\mathbb{R}^n)$ toán tử $R_j$ có nhân tử $-i \xi_j / |\xi|$. Với $1 < p < \infty$ và $f \in L^p(\mathbb{R}^n)$
$$ \sum_{j=1}^n R_j^2 f = -f . $$ {#eq:hcz-riesz-squares}
:::

::: proof
Theo @prop:hcz-symbol nhân tử là $-\frac{i\pi}{2} c_n V_j(\omega)$ với vectơ $V(\omega) = \int \theta \operatorname{sgn}(\omega \cdot \theta) \, d\sigma$. Mỗi ánh xạ trực giao cố định $\omega$ cũng cố định $V(\omega)$, theo tính bất biến của $\sigma$. Vậy $V(\omega) = a_n \omega$, ở đó $a_n = \omega \cdot V(\omega) = \int |\omega \cdot \theta| \, d\sigma = \int |\theta_1| \, d\sigma$. Để tìm $a_n$ ta lấy tích phân $|x_1| e^{-\pi |x|^2}$ trên $\mathbb{R}^n$ theo hai cách:
$$ \frac1\pi = 2 \int_0^\infty t e^{-\pi t^2} dt = a_n \int_0^\infty r^n e^{-\pi r^2} dr = a_n \, \frac{\Gamma(\frac{n+1}{2})}{2 \pi^{(n+1)/2}} = \frac{a_n c_n}{2} . $$ {#eq:hcz-riesz-constant}
Vậy $a_n c_n = \frac2\pi$, và nhân tử là $-i \omega_j$. Tổng các bình phương của các nhân tử là $-1$. Điều này cho @eq:hcz-riesz-squares trên $L^2$, và nhờ tính liên tục, trên $L^p$, ở đó $L^2 \cap L^p$ trù mật.
:::

::: corollary cor:hcz-riesz-norm (Các chuẩn không phụ thuộc vào số chiều) {lean="none: new; Mathlib has no Riesz transforms and no bound for the Hilbert transform on Lp"}
Cho $1 < p < \infty$. Với mọi $n$ và $j$, $\lVert R_j f \rVert_p \le \lVert H \rVert_p \lVert f \rVert_p$ với $f \in L^p(\mathbb{R}^n)$. Với $u \in \mathcal{S}(\mathbb{R}^n)$ và mọi $i$ và $j$
$$ \partial_i \partial_j u = -R_i R_j \Delta u , \qquad \lVert \partial_i \partial_j u \rVert_p \le \lVert H \rVert_p^2 \, \lVert \Delta u \rVert_p . $$ {#eq:hcz-second-derivatives}
:::

::: proof
Theo @eq:hcz-riesz-constant $\int |c_n \theta_j| \, d\sigma = c_n a_n = \frac2\pi$, và @thm:hcz-rotations cho thừa số $\frac\pi2 \cdot \frac2\pi = 1$. Nhân tử của $-R_i R_j$ là $\xi_i \xi_j / |\xi|^2$, nên đẳng thức chính là @eq:hcz-second-symbol. Bây giờ dùng cận thứ nhất hai lần.
:::

Điều này trả lời @eq:hcz-question. Với mỗi $p$ mà $1 < p < \infty$, mọi đạo hàm cấp hai bị chặn bởi Laplacian, với cùng một hằng số cho mọi số chiều. Với $p = 2$ hằng số là $1$, như trong @eq:hcz-second-l2.

Các phép biến đổi Riesz là sự tương tự đúng đắn của $H$ trong $\mathbb{R}^n$, vì chúng quay theo các tọa độ. Nhắc lại rằng $f_\rho(x) = f(\rho x)$.

::: proposition prop:hcz-riesz-rotation (Các toán tử quay theo các tọa độ) {lean="none: new; Mathlib has no Riesz transforms"}
Cho $n \ge 2$, và cho $T_1, \dots, T_n$ là các toán tử trên $L^2(\mathbb{R}^n)$ có các nhân tử bị chặn. Giả sử $T_j (f_r) = (T_j f)_r$ với mỗi số $r > 0$ và mọi $f$, và với mỗi ma trận trực giao $\rho = (\rho_{jk})$
$$ T_j (f_\rho) = \sum_{k=1}^n \rho_{kj} \, (T_k f)_\rho \qquad (j = 1, \dots, n) . $$ {#eq:hcz-covariance}
Khi đó có một $c \in \mathbb{C}$ với $T_j = c R_j$ với mọi $j$. Các phép biến đổi Riesz thỏa mãn các điều kiện này.
:::

Một toán tử bị chặn trên $L^2(\mathbb{R}^n)$ có một nhân tử bị chặn khi và chỉ khi nó giao hoán với các phép tịnh tiến, như Chương 3 đã dùng trên đường thẳng. Chứng minh của mệnh đề là @exr:hcz-riesz-rotation. Theo ngôn ngữ các nhân tử, @eq:hcz-covariance nói rằng $m(\rho\xi) = \rho \, m(\xi)$ với $m = (m_1, \dots, m_n)$. Vậy $m(\xi)$ được cố định bởi mọi $\rho$ cố định $\xi$, và nó là một bội của $\xi$. Trong mặt phẳng các phép phản xạ là cần thiết: cặp $(-R_2, R_1)$ thỏa mãn @eq:hcz-covariance với mọi phép quay.

::: example ex:hcz-square (Phép biến đổi Riesz của một hình vuông)
Cho $f$ là hàm chỉ thị của $Q = [0, 1]^2$. Vì $\frac{x_1 - y_1}{|x - y|^3} = \partial_{y_1} \frac{1}{|x - y|}$, ta có thể lấy tích phân theo $y_1$ trước. Với $x$ ngoài $Q$ và $x_1 \ne 0, 1$
$$ R_1 f(x) = \frac{1}{2\pi} \big( S(x_1 - 1) - S(x_1) \big) , \qquad S(a) = \operatorname{arsinh} \frac{x_2}{|a|} + \operatorname{arsinh} \frac{1 - x_2}{|a|} . $$ {#eq:hcz-square}
Công thức này cũng đúng bên trong $Q$: trên đường tròn $|x - y| = \varepsilon$ mà ta cắt ra, $\frac{1}{|x - y|}$ không đổi, nên đường tròn đóng góp $0$. Cho $a = |x_1 - 1|$ nhỏ và $0 < x_2 < 1$. Theo $\operatorname{arsinh} t = \log 2t + o(1)$ khi $t \to \infty$, $R_1 f(x) = \frac1\pi \log \frac1a + O(1)$. Vậy $R_1 f$ không bị chặn ở hai cạnh của hình vuông, dù $f$ bị chặn. Tại $(0.99, 0.5)$ giá trị là $1.31$, và tại tâm nó là $0$. Trong @fig:hcz-riesz ta vẽ hàm này.
:::

::: figure fig:hcz-riesz {fig=n13-hcz-riesz width=0.95}
Phép biến đổi Riesz $R_1 f$ của hàm chỉ thị $f$ của hình vuông đơn vị. Trái: các giá trị trong mặt phẳng, xanh là dương và đỏ là âm. Màu thay đổi ở các độ cao $\pm 0.05$, $\pm 0.1$, $\pm 0.2$, $\pm 0.4$ và $\pm 0.8$. Các giá trị lẻ đối với đường thẳng $x_1 = \frac12$. Phải: các giá trị trên đường thẳng $x_2 = \frac12$. Tại các cạnh $x_1 = 0$ (trục đứng) và $x_1 = 1$ (nét đứt) chúng tiến tới $-\infty$ và $\infty$ như một lôgarit.
:::

::: check chk:hcz-riesz
1. Chứng minh rằng $\langle R_j f, g \rangle = -\langle f, R_j g \rangle$ trên $L^2$, và rằng $R_j f$ là thực với $f$ thực.
2. Cho $u \in \mathcal{S}(\mathbb{R}^n)$ và cho $\Lambda u$ có biến đổi $2\pi |\xi| \, \hat u(\xi)$. Chứng minh rằng $\partial_j u = -R_j \Lambda u$ và $\Lambda u = \sum_j R_j \partial_j u$.
3. Tính $\lVert R_1 f \rVert_2^2 + \dots + \lVert R_n f \rVert_2^2$ với $f \in L^2$.
:::
