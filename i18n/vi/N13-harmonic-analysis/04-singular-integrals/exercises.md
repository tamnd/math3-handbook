---
title: "Bài tập"
source: content/N13-harmonic-analysis/04-singular-integrals/exercises.md
source_hash: "75b2eb6a"
translator: agent
reviewed_by: ""
---

::: exercise exr:hcz-block {level=1}
Tìm phân tích của $f = 1_{[0, 1]}$ trên đường thẳng ở độ cao $\alpha = \frac18$.
:::

::: exercise exr:hcz-mean-zero {level=1}
Những nhân nào sau đây trong mặt phẳng có trung bình $0$ trên đường tròn đơn vị: $\frac{x_1}{|x|^3}$, $\frac{x_1^2}{|x|^4}$, $\frac{x_1^2 x_2}{|x|^5}$, $\frac{x_1^4 - x_2^4}{|x|^6}$? Bội nào của $\frac{1}{|x|^2}$ sửa được các nhân còn lại?
:::

::: exercise exr:hcz-r1r2 {level=1}
Tìm ký hiệu của $R_1 R_2$ trên $\mathbb{R}^n$, và nhân của nó trong mặt phẳng.
:::

::: exercise exr:hcz-scaling {level=1}
Cho $1 < p, q < \infty$. Cho $T$ là tích phân kỳ dị của một nhân với $K(rx) = r^{-n} K(x)$, và giả sử $\lVert Tf \rVert_q \le C \lVert f \rVert_p$ với mọi $f \in C^1(\mathbb{R}^n)$ có giá compact. Chứng minh rằng $p = q$ hoặc $T = 0$.
:::

::: exercise exr:hcz-gradient {level=2}
Cho $k \in C^1(\mathbb{R}^n \setminus \{0\})$ với $|k(x)| \le A |x|^{-n}$ và $|\nabla k(x)| \le A |x|^{-n-1}$. Chứng minh rằng $k(x - y)$ là một nhân Calderón-Zygmund với các hằng số $2^{n+1} A$ và $\delta = 1$. Vậy nó thỏa mãn điều kiện Hörmander.
:::

::: exercise exr:hcz-riesz-lower {level=2}
Cho $1 < p < \infty$. Chứng minh rằng $\lVert f \rVert_p \le C_p \sum_{j=1}^n \lVert R_j f \rVert_p$ với $f \in L^p(\mathbb{R}^n)$, với một hằng số không phụ thuộc vào $n$.
:::

::: exercise exr:hcz-ball {level=2}
Cho $B$ là hình tròn đơn vị trong mặt phẳng. Chứng minh rằng $R_1 1_B$ không bị chặn.
:::

::: exercise exr:hcz-not-l1 {level=2}
Cho $f \in L^1(\mathbb{R}^n)$ với $f \ge 0$ và $\int f \, dx > 0$. Chứng minh rằng $R_1 f$ không thuộc $L^1(\mathbb{R}^n)$. Hãy so sánh $R_1 f$ với $|x|^{-n}$ ở xa $0$ trong một hình nón.
:::

::: exercise exr:hcz-cauchy-riemann {level=2}
Cho $1 < p < \infty$. Chứng minh rằng $\lVert \partial_j u \rVert_p \le C_p \lVert \partial_1 u + i \partial_2 u \rVert_p$ với $u \in \mathcal{S}(\mathbb{R}^2)$ và $j = 1, 2$.
:::

::: exercise exr:hcz-l2 {level=3}
Chứng minh @lem:hcz-l2 theo hướng của Mục 4.4.
:::

::: exercise exr:hcz-riesz-rotation {level=3}
Chứng minh @prop:hcz-riesz-rotation.
:::

::: exercise exr:hcz-sequence {level=3}
1. Cho $K$ thỏa mãn @eq:hcz-size, @eq:hcz-smooth và @eq:hcz-cancel. Chứng minh rằng có một dãy $\varepsilon_k \to 0$ sao cho $T_{\varepsilon_k} f$ hội tụ trong $L^p$ với mọi $f \in L^p$ và $1 < p < \infty$.
2. Cho $K(x) = |x|^{-n+is}$ với $s > 0$. Chứng minh rằng $\varepsilon_k = e^{-2\pi k/s}$ là một dãy như vậy. So sánh giới hạn của nó với giới hạn ứng với $\varepsilon_k' = e^{-(2\pi k + \psi)/s}$.
:::

::: exercise exr:hcz-holder {level=3}
Cho $T$ như trong @cor:hcz-pointwise, với các hằng số $A$ và $\delta$, và cho $0 < a < \delta$. Cho $f$ có giá compact và $|f(x) - f(y)| \le |x - y|^a$ với mọi $x$ và $y$. Chứng minh rằng, sau khi thay đổi trên một tập có độ đo không, $|Tf(x) - Tf(w)| \le C |x - w|^a$, ở đó $C$ chỉ phụ thuộc vào $n$, $A$, $\delta$ và $a$.
:::

::: exercise exr:hcz-doubling {level=3}
Cho $\mu \ne 0$ là một độ đo Radon trên $\mathbb{R}^n$ với $\mu(2Q) \le A \mu(Q)$ với mọi hình lập phương $Q$, ở đó $2Q$ có cùng tâm và có cạnh gấp đôi. Cho $f \in L^1(\mu)$ và $\alpha > 0$. Tìm một phân tích $f = g + \sum_k b_k$ như trong các phần 1 đến 3 của @thm:hcz-decomposition, cho độ đo $\mu$. Hằng số nào thay thế $2^n$?
:::

::: exercise exr:hcz-dini {level=4 source=calderonzygmund1952}
Cho $\Omega$ liên tục trên $S^{n-1}$ với trung bình $0$, cho $w(t)$ là giá trị lớn nhất của $|\Omega(\theta) - \Omega(\theta')|$ với $|\theta - \theta'| \le t$, và giả sử $\int_0^1 w(t) \frac{dt}{t} < \infty$. Calderón và Zygmund đã chứng minh cho các nhân này các cận trên $L^p$, cận yếu, và sự hội tụ hầu khắp nơi. Hãy chứng minh hai loại cận đó.
:::

::: exercise exr:hcz-llogl {level=4 source=calderonzygmund1956}
Cho $n \ge 2$, và cho $\Omega$ chẵn với trung bình $0$ và $\int |\Omega| \log(2 + |\Omega|) \, d\sigma < \infty$. Không có độ trơn nào được cho.

1. Chứng minh rằng công thức @eq:hcz-symbol cho một $m$ bị chặn, và rằng các tích phân bị cắt $T_{\varepsilon,R} f$ hội tụ trong $L^2$ tới toán tử $T$ có nhân tử $m$.
2. Bài báo chứng minh rằng $R_j T$ có một nhân $\Omega_j(x / |x|) |x|^{-n}$ với $\Omega_j$ lẻ và khả tích. Dùng điều này để chặn $T$ trên $L^p$ với $1 < p < \infty$.
:::

::: exercise exr:hcz-compute {level=2 compute=true}
Trên xuyến cho $s = \sin^2 \pi x_1 + \sin^2 \pi x_2$. Cho $f_\varepsilon$ là $(\varepsilon^2 + s)^{-2}$ trừ đi trung bình của nó, và $h_\varepsilon = \frac{\sin 2\pi x_1 \, \sin 2\pi x_2}{\varepsilon^2 + s}$. Cho $\Delta u = f_\varepsilon$ hoặc $\Delta u = h_\varepsilon$. Tính $\lVert \partial_1 \partial_2 u \rVert_p / \lVert \Delta u \rVert_p$ với $p = 1.1$, $2$, $8$ và $\varepsilon = 0.4$, $0.2$, $0.1$. Cận nào đúng với $p = 2$? So sánh với @ex:hcz-endpoints.
:::

::: exercise exr:hcz-lean {level=3 lean=true}
Cho một bảng các số hữu tỉ $a_j \ge 0$. Viết trong Lean một hàm đệ quy tìm các khối nhị phân lớn nhất có trung bình lớn hơn $\alpha$ trong một khối có độ dài $2^m$. Chứng minh rằng mỗi trung bình lớn hơn $\alpha$, rằng nó không quá $2\alpha$ nếu trung bình trên cả khối không quá $\alpha$, và rằng $a_j \le \alpha$ ở ngoài các khối. Thử hàm đó với @ex:hcz-one-cube.
:::

::: lean exr:hcz-lean
:::

## Cùng trao đổi

- Giải thích cho một người bạn vì sao một phần xấu có tích phân $0$ thì dễ xử lý với $T$ hơn là giá trị tuyệt đối của nó.
- Thảo luận: mỗi điều kiện trong ba điều kiện trên $K$ được dùng ở đâu, và điều gì sai nếu thiếu nó?
- Dạy phương pháp quay bằng một hình vẽ các đường thẳng trong mặt phẳng. Vì sao nó cần một nhân lẻ?
- Dự án: sửa chương trình của Mục 4.9 để nó giải $\Delta u = f$ trên hình xuyến, và vẽ $u$ cùng các đạo hàm cấp hai của nó với một hàm $f$ có bước nhảy.
