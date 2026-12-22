---
title: "Bài tập"
source: content/N8-fourier-analysis/05-fourier-transform/exercises.md
source_hash: "9d20a89d"
translator: agent
reviewed_by: ""
---

::: exercise exr:ftr-exp-scaled {level=1}
Cho $a > 0$. Tính trực tiếp biến đổi của $e^{-a|x|}$ trên $\mathbb{R}$, rồi tính lại từ phần 2 của @ex:ftr-four bằng phần 3 của @prop:ftr-rules. Kiểm tra rằng giá trị của nó tại $\xi = 0$ là $\int e^{-a|x|} \, dx$.
:::

::: exercise exr:ftr-gaussian-scaled {level=1}
Cho $a > 0$. Dùng @thm:ftr-gaussian để tìm biến đổi của $e^{-\pi a x^2}$ và của $e^{-x^2/2}$ trên $\mathbb{R}$. Với $a$ nào thì $e^{-\pi a x^2}$ là biến đổi của chính nó?
:::

::: exercise exr:ftr-interval {level=1}
Cho $a < b$. Tính trực tiếp biến đổi của $\mathbf{1}_{[a, b]}$. Sau đó suy ra nó từ hàm hộp $\chi$ bằng các phần 1 và 3 của @prop:ftr-rules. Kiểm tra rằng nó bị chặn bởi $b - a$ và dần tới $0$, như @thm:ftr-riemann-lebesgue nói.
:::

::: exercise exr:ftr-modulated {level=1}
Cho $a > 0$. Tìm biến đổi của $e^{-\pi x^2} \cos 2\pi a x$ bằng phần 2 của @prop:ftr-rules. Vẽ phác nó với $a = 2$, và cho biết khối lượng của nó nằm ở đâu.
:::

::: exercise exr:ftr-triangle {level=2}
1. Tính $\hat \Lambda$ với $\Lambda(x) = \max(1 - |x|, 0)$ bằng cách lấy tích phân trực tiếp, và so sánh với Mục 5.7.
2. Chứng tỏ rằng $\Lambda * \Lambda$ có biến đổi $\big( \frac{\sin \pi \xi}{\pi \xi} \big)^4$, và suy ra $\int_{-\infty}^{\infty} \big( \frac{\sin \pi \xi}{\pi \xi} \big)^4 d\xi = \int \Lambda^2 = \frac23$.
:::

::: exercise exr:ftr-derivative-gaussian {level=2}
Cho $g(x) = e^{-\pi x^2}$.

1. Chứng tỏ bằng phần 2 của @prop:ftr-derivative rằng $x g$ có biến đổi $-i \xi \, e^{-\pi \xi^2}$.
2. Chứng tỏ rằng $x^2 g$ có biến đổi $\big( \frac{1}{2\pi} - \xi^2 \big) e^{-\pi \xi^2}$.
3. Suy ra rằng $h(x) = \big( x^2 - \frac{1}{4\pi} \big) g(x)$ thỏa mãn $\hat h = -h$, và $x g$ thỏa mãn $\widehat{xg} = -i \, x g$ như các hàm số.
:::

::: exercise exr:ftr-slow-decay {level=2}
Cho $0 < a \le 1$ và $f_a(x) = x^{a-1} e^{-x}$ với $x > 0$, còn $f_a(x) = 0$ với $x \le 0$.

1. Chứng tỏ rằng $f_a \in L^1(\mathbb{R})$ và $\hat f_a(\xi) = \Gamma(a) (1 + 2\pi i \xi)^{-a}$, với lũy thừa chính. Trước hết, chứng minh đẳng thức với biến thực $s > 0$ trong $\int_0^\infty x^{a-1} e^{-sx} \, dx = \Gamma(a) s^{-a}$, rồi mở rộng nó cho $\operatorname{Re} s > 0$ bằng định lý đồng nhất.
2. Suy ra rằng $|\hat f_a(\xi)|$ có cỡ $|\xi|^{-a}$, nên $\hat f_a \notin L^1$. Cho trước $p > 0$, tìm một hàm khả tích $f$ có biến đổi không phải là $O(|\xi|^{-p})$.
:::

::: exercise exr:ftr-radial-plane {level=2}
Cho $f(x) = g(|x|)$ xuyên tâm và khả tích trên $\mathbb{R}^2$, và đặt $J_0(z) = \frac{1}{2\pi} \int_0^{2\pi} e^{-iz\cos\theta} \, d\theta$.

1. Chứng tỏ bằng tọa độ cực rằng $\hat f(\xi) = 2\pi \int_0^\infty g(r) J_0(2\pi |\xi| r) \, r \, dr$.
2. Áp dụng phần 1 cho $e^{-\pi |x|^2}$ và cho $e^{-|x|}$, và viết ra hai tích phân chứa $J_0$ mà @thm:ftr-gaussian và @eq:ftr-exp-rn tính được.
:::

::: exercise exr:ftr-multiplication-check {level=2}
Áp dụng @thm:ftr-multiplication cho $f(x) = e^{-|x|}$ và hàm hộp $g = \chi$ để chứng tỏ rằng
$$ \int_{-\infty}^{\infty} e^{-|x|} \, \frac{\sin \pi x}{\pi x} \, dx = \frac{2}{\pi} \arctan \pi . $$
:::

::: exercise exr:ftr-heat {level=2}
Cho $f \in \mathcal{S}(\mathbb{R})$. Giả sử $u(t, x)$ là nghiệm của $\partial_t u = \partial_x^2 u$ với $t > 0$, trong đó $u(t, \cdot) \in \mathcal{S}(\mathbb{R})$, được phép lấy đạo hàm dưới dấu tích phân, và $u(t, \cdot) \to f$ trong $L^1$ khi $t \to 0$.

1. Chứng tỏ rằng $\hat u(t, \xi) = e^{-4\pi^2 t \xi^2} \hat f(\xi)$.
2. Suy ra $u(t, \cdot) = H_t * f$ với $H_t(x) = \frac{1}{\sqrt{4\pi t}} e^{-x^2/(4t)}$, và liên hệ $H_t$ với nhân $G_\delta$ của @eq:ftr-gauss-kernel.
:::

::: exercise exr:ftr-lean {level=2 lean=true}
Trong Mathlib, `𝓕 f` là biến đổi của `f : ℝ → ℂ` với nhân `𝐞 (-⟪x, ξ⟫)`, tức là $e^{-2\pi i x\xi}$, và `Real.zero_at_infty_fourier` là bổ đề Riemann-Lebesgue. Phát biểu trong Lean rằng `𝓕 f` dần tới `0` dọc theo `cocompact ℝ`, chứng minh điều đó bằng cách áp dụng bổ đề, và giải thích vì sao bổ đề không cần giả thiết `f` khả tích.
:::

::: exercise exr:ftr-trapezoid {level=2 compute=true}
Chạy `Transform` của `examples/N8/ftrans` trên $e^{-|x|}$ với $A = 40$ và $M = 8000$, nên $h = 0.01$, tại $\xi = 0, 0.25, \dots, 2.25$. Kiểm tra rằng sai số gần với $\frac{h^2}{6} = 1.6667 \cdot 10^{-5}$ tại mọi điểm. Sau đó chứng minh rằng tổng hình thang trên toàn bộ $h\mathbb{Z}$ bằng $\frac{h(1 - q^2)}{1 - 2q\cos 2\pi h \xi + q^2}$ với $q = e^{-h}$, bằng cách tính tổng hai chuỗi hình học. Tìm giá trị $h \coth \frac{h}{2}$ của nó tại $\xi = 0$, và khai triển theo $h$ để giải thích sai số $\frac{h^2}{6}$.
:::

::: exercise exr:ftr-rl-translation {level=3}
Đưa ra một chứng minh thứ hai cho giới hạn trong @thm:ftr-riemann-lebesgue. Với $\xi \ne 0$, đặt $h = \frac{\xi}{2|\xi|^2}$.

1. Chứng tỏ rằng $e^{-2\pi i h \cdot \xi} = -1$, và suy ra $\hat f(\xi) = -\int f(x - h) e^{-2\pi i x \cdot \xi} \, dx$.
2. Suy ra $|\hat f(\xi)| \le \frac12 \lVert f - f(\cdot - h) \rVert_1$, và kết luận bằng @prop:lsp-translation.
:::

::: exercise exr:ftr-schwartz-bounds {level=3}
Cho $n = 1$ và $f \in \mathcal{S}(\mathbb{R})$.

1. Chứng tỏ rằng $\lVert f \rVert_1 \le \pi \big( \lVert f \rVert_{0,0} + \lVert f \rVert_{2,0} \big)$.
2. Dùng @eq:ftr-schwartz-rule để chứng minh $\lVert \hat f \rVert_{1,1} \le \pi \big( \lVert f \rVert_{0,0} + \lVert f \rVert_{1,1} + \lVert f \rVert_{2,0} + \lVert f \rVert_{3,1} \big)$.
3. Tính cả hai vế với $f(x) = e^{-\pi x^2}$.
:::

::: exercise exr:ftr-abel-inversion {level=3}
Chứng minh phần 2 của @thm:ftr-inversion cho $n = 1$ với $e^{-2\pi t |\xi|}$ thay cho thừa số Gauss. Đặt $P_t(x) = \frac{t}{\pi(t^2 + x^2)}$ với $t > 0$.

1. Chứng tỏ rằng $\hat P_t(\xi) = e^{-2\pi t |\xi|}$, và các $P_t$ là các nhân tốt khi $t \to 0$.
2. Chứng tỏ rằng $\int \hat f(\xi) e^{-2\pi t|\xi|} e^{2\pi i x \xi} \, d\xi = (P_t * f)(x)$, và kết thúc như trong chứng minh của @thm:ftr-inversion.
:::

::: exercise exr:ftr-gaussian-ode {level=3}
Chứng minh phần 1 của @thm:ftr-gaussian mà không dùng chu tuyến. Cho $g(x) = e^{-\pi x^2}$.

1. Chứng tỏ rằng $g' = -2\pi x g$, và dùng cả hai phần của @prop:ftr-derivative để được $\hat g\,' = -2\pi \xi \, \hat g$.
2. Suy ra $\hat g(\xi) = \hat g(0) e^{-\pi \xi^2}$, và tìm $\hat g(0)$ từ @thm:gaussian-integral.
3. Suy ra phần 2 của @thm:ftr-gaussian bằng @thm:fub-fubini và phần 3 của @prop:ftr-rules.
:::

::: exercise exr:ftr-fourier-integral {level=4 source=fourier1822}
Trong Chương IX của Théorie analytique, Fourier viết một hàm chẵn $F$ trên đường thẳng thành
$$ \frac{\pi}{2} F(x) = \int_0^\infty \cos qx \Big( \int_0^\infty F(\alpha) \cos q\alpha \, d\alpha \Big) dq . $$
Trong Điều 346, ông tìm ra nó bằng cách thay tích phân ngoài bằng một tổng với bước nhỏ theo $q$, gần giống như trong @eq:ftr-riemann-sum.

1. Chứng tỏ rằng với $F$ chẵn và $F, \hat F \in L^1$, công thức là phần 2 của @thm:ftr-inversion.
2. Viết dạng tổng quát cho $F$ không chẵn cũng không lẻ, như Fourier đã làm bằng cách tách $F$ thành phần chẵn và phần lẻ của nó.
3. Đọc bước chuyển của Fourier giữa tổng và tích phân, và cho biết nó dùng phép đổi thứ tự giới hạn nào mà không chứng minh. Chứng tỏ rằng công thức đúng tại mọi điểm với hàm hộp $\chi$ theo nghĩa suy rộng của @prop:ftr-dirichlet-integral.
:::

::: exercise exr:ftr-schwartz-book {level=4 source=schwartz1950}
Trong Chương VII của tập hai cuốn Théorie des distributions, Schwartz định nghĩa $\mathcal{S}$ bằng cách đòi hỏi $x^\alpha \partial^\beta f(x) \to 0$ khi $|x| \to \infty$ với mọi $\alpha$ và $\beta$.

1. Chứng tỏ rằng điều này cho cùng một không gian như @def:ftr-schwartz, và cùng một sự hội tụ của dãy.
2. Chứng tỏ rằng nếu $f_k \to f$ trong $\mathcal{S}(\mathbb{R}^n)$ thì $f_k \to f$ trong $L^p(\mathbb{R}^n)$ với $1 \le p \le \infty$. Cùng với @prop:ftr-schwartz-dense, $\mathcal{S}(\mathbb{R}^n)$ là một không gian con trù mật của $L^p$ với $p < \infty$, có sự hội tụ mịn hơn.
3. Schwartz chứng minh rằng phép biến đổi ánh xạ $\mathcal{S}$ lên chính nó trước khi ông biến đổi các phân bố. Giải thích vì sao biến đổi của một phân bố tăng chậm, $\hat T(\varphi) = T(\hat\varphi)$, cần cả @thm:ftr-schwartz-invariant lẫn @thm:ftr-multiplication.
:::

## Cùng trao đổi

- Ở đây, biến đổi của một hàm trên đường thẳng có được như giới hạn của các hệ số Fourier với chu kỳ ngày càng dài. Hãy giải thích cho một bạn cùng lớp vì sao tổng theo $n$ trở thành tích phân theo $\xi$, và cái gì giữ vai trò của $\frac{1}{L}$.
- Một hàm hẹp có biến đổi rộng, và một hàm trơn có biến đổi giảm nhanh. Dùng @fig:ftr-dilation và @fig:ftr-smoothness để giải thích cả hai sự đánh đổi bằng lời, không dùng công thức.
- Định lý tích chập biến một phép toán khó thành một tích. Thảo luận vì sao hàm Gauss, là biến đổi của chính nó, là lựa chọn tự nhiên cho nhân làm trơn trong chứng minh phép nghịch đảo.
- Biến đổi của hàm hộp không khả tích, vậy mà hàm hộp được khôi phục tại mọi điểm. Thảo luận “được khôi phục” nghĩa là gì trong @thm:ftr-inversion và trong @prop:ftr-dirichlet-integral.
- Dự án: viết một chương trình tính biến đổi của một hàm cho bởi các mẫu, bằng @alg:ftr-quadrature, và nghịch đảo nó bằng @alg:ftr-inverse. Thử với hàm hộp, hàm tam giác và $e^{-|x|}$, và trình bày sai số của cả lượt đi và về phụ thuộc thế nào vào $h$, $A$ và $R$.
